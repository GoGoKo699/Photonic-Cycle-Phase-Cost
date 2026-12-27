#!/usr/bin/env python3
"""Finite checks of the one-photon-per-input cycle model."""

import argparse
from itertools import combinations, permutations, product
import json
from math import factorial, sqrt
from pathlib import Path

import numpy as np
from scipy.linalg import eigvalsh, solve

if __package__:
    from .dark_counts import run as check_dark_counts
    from .threshold_readout import run as check_threshold_readout
else:
    from dark_counts import run as check_dark_counts
    from threshold_readout import run as check_threshold_readout


def input_gram(n, overlap, phase_sign):
    gram = np.eye(n)
    for index in range(n):
        neighbor = (index + 1) % n
        sign = phase_sign if neighbor == 0 else 1
        gram[index, neighbor] = gram[neighbor, index] = sign * overlap
    return gram


def spatial_state(gram):
    """Trace the internal labels from the symmetrized product explicitly."""
    labels = np.array(list(permutations(range(len(gram)))), dtype=int)
    overlaps = gram[labels[None, :, :], labels[:, None, :]]
    return labels, overlaps.prod(axis=2) / len(labels)


def permutation_matrix(labels, mode_permutation):
    """Apply a spatial mode permutation in every particle slot."""
    indices = {tuple(row): index for index, row in enumerate(labels)}
    destination = [indices[tuple(mode_permutation[row])] for row in labels]
    matrix = np.zeros((len(labels), len(labels)))
    matrix[destination, np.arange(len(labels))] = 1
    return matrix


def matching_operator(n, s, *, cycle):
    labels = np.array(list(permutations(range(n))), dtype=int)
    edges = [(index, index + 1) for index in range(n - 1)]
    if cycle:
        edges.append((n - 1, 0))

    baseline = np.zeros((len(labels), len(labels)))
    for size in range(len(edges) + 1):
        for matching in combinations(edges, size):
            if len({vertex for edge in matching for vertex in edge}) != 2 * size:
                continue
            mode_permutation = np.arange(n)
            for first, second in matching:
                mode_permutation[first], mode_permutation[second] = second, first
            baseline += s**size * permutation_matrix(labels, mode_permutation)
    return labels, baseline


def inverse_trace(matrix):
    # Every diagonal entry is equal by invariance under relabeling particle
    # slots. One solve evaluates the normalized inverse trace.
    identity_vector = np.eye(len(matrix))[:, 0]
    return float(solve(matrix, identity_vector, assume_a="pos")[0])


def check_path_steps(n, overlap):
    s = overlap**2
    root = (1 + sqrt(1 - 4 * s)) / 2
    q = s / root
    lower = 1 + s**2 / (1 + q)**3
    upper = 1 + s**2 / (1 - q)**3
    previous = 1.0
    ratios = []
    for size in range(2, n + 1):
        _, path = matching_operator(size, s, cycle=False)
        next_trace = inverse_trace(path)
        ratio = next_trace / previous
        assert lower - 1e-10 <= ratio <= upper + 1e-10, (size, overlap, ratio)
        ratios.append(ratio)
        previous = next_trace
    return ratios


def check_fourier(labels, plus, minus, overlap):
    """Compute all indexed output probabilities, then form occupation residues."""
    n = labels.shape[1]
    outputs = np.array(list(product(range(n), repeat=n)))
    phase = 2j * np.pi / n
    fourier = np.exp(phase * (outputs @ labels.T)) / n ** (n / 2)
    residues = outputs.sum(axis=1) % n
    cosine = 2 * np.cos(2 * np.pi * np.arange(n) / n)
    probabilities = []

    for state, sign in ((plus, 1), (minus, -1)):
        output_probs = np.einsum("ij,ij->i", fourier @ state, fourier.conj()).real
        assert output_probs.min() >= -1e-12
        np.testing.assert_allclose(output_probs.sum(), 1, atol=1e-12)
        measured = np.bincount(residues, weights=output_probs, minlength=n)
        expected = (1 + sign * overlap**n * cosine) / n
        np.testing.assert_allclose(measured, expected, atol=1e-12, rtol=0)
        probabilities.append(output_probs)

    # Indexed slots give the same information as the full occupation record:
    # all orderings of each occupation vector have equal probability.
    baseline = (probabilities[0] + probabilities[1]) / 2
    derivative = (probabilities[0] - probabilities[1]) / (2 * overlap**n)
    baseline_ratio = baseline * n**n
    assert baseline_ratio.min() >= 1 - 2 * overlap**2 - 1e-12
    information = float(np.sum(derivative**2 / baseline))
    assert information <= 2 / (1 - 2 * overlap**2) + 1e-9
    return information, float(baseline_ratio.min())


def check_erasure(plus_gram, minus_gram):
    n = len(plus_gram)
    sectors = 0
    for size in range(n):
        for kept in combinations(range(n), size):
            indices = np.ix_(kept, kept) if kept else np.ix_([], [])
            _, plus = spatial_state(plus_gram[indices])
            _, minus = spatial_state(minus_gram[indices])
            np.testing.assert_allclose(plus, minus, atol=1e-12, rtol=0)
            sectors += 1
    return sectors


def check_cycle(n, overlap):
    dimension = factorial(n)
    s = overlap**2
    labels, baseline = matching_operator(n, s, cycle=True)
    cycle_permutation = (np.arange(n) + 1) % n
    rotation = permutation_matrix(labels, cycle_permutation)
    signal = rotation + rotation.T

    plus_gram = input_gram(n, overlap, 1)
    minus_gram = input_gram(n, overlap, -1)
    for gram in (plus_gram, minus_gram):
        assert eigvalsh(gram)[0] > 0
    _, plus = spatial_state(plus_gram)
    _, minus = spatial_state(minus_gram)
    np.testing.assert_allclose(plus, (baseline + overlap**n * signal) / dimension)
    np.testing.assert_allclose(minus, (baseline - overlap**n * signal) / dimension)
    np.testing.assert_allclose(baseline @ signal, signal @ baseline, atol=1e-12)

    root = (1 + sqrt(1 - 4 * s)) / 2
    expected_floor = root**n + (1 - root)**n
    floor = float(eigvalsh(baseline, subset_by_index=[0, 0])[0])
    np.testing.assert_allclose(floor, expected_floor, atol=1e-11)
    signs = np.array([
        (-1) ** sum(row[first] > row[second] for first, second in combinations(range(n), 2))
        for row in labels
    ])
    np.testing.assert_allclose(baseline @ signs, floor * signs, atol=1e-11)

    # The product and Fisher operators are also invariant under slot relabeling.
    fisher = float(signal[:, 0] @ solve(baseline, signal[:, 0], assume_a="pos"))
    np.testing.assert_allclose(signal[:, 0] @ signal[:, 0], 2, atol=1e-12)
    np.testing.assert_allclose((signal @ signal)[:, 0] @ baseline[:, 0], 2, atol=1e-12)
    assert 2 - 1e-10 <= fisher <= 2 + 4 * (inverse_trace(baseline) - 1) + 1e-10
    if n >= 5:
        assert fisher >= 2 * (1 - overlap**4)**(-(n // 2)) - 1e-10

    q = s / root
    wrap = s / root**2
    lower = (1 + s**2 / (1 + q)**3)**(n - 2) / ((1 + q) * (1 + wrap))
    upper = (1 + s**2 / (1 - q)**3)**(n - 2) / ((1 - q) * (1 - wrap))
    assert lower - 1e-10 <= fisher / 2 <= upper + 1e-10

    result = {
        "photon_count": n,
        "overlap_amplitude": overlap,
        "minimum_baseline_eigenvalue": floor,
        "spatial_fisher": fisher,
        "modular_fisher": 2.0,
        "path_inverse_trace_ratios": check_path_steps(n, overlap),
        "phase_blind_proper_subsets": check_erasure(plus_gram, minus_gram),
    }
    if n <= 5:
        full_fourier, minimum_ratio = check_fourier(labels, plus, minus, overlap)
        assert 2 - 1e-9 <= full_fourier <= fisher + 1e-9
        result["full_fourier_fisher"] = full_fourier
        result["minimum_fourier_baseline_over_distinguishable"] = minimum_ratio
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, help="Write the JSON results to this path.")
    args = parser.parse_args()
    results = [
        check_cycle(n, overlap)
        for n in (4, 5, 6)
        for overlap in (0.15, 0.35, 0.49)
    ]
    threshold_cases = check_threshold_readout()
    payload = json.dumps({
        "status": "passed",
        "cases": results,
        "threshold_cases": threshold_cases,
        "dark_counts": check_dark_counts(),
    }, indent=2) + "\n"
    if args.output is None:
        print(payload, end="")
    else:
        args.output.write_text(payload, encoding="utf-8")
        print(
            f"{len(results)} cycle cases and {len(threshold_cases)} threshold cases plus dark-count checks passed. "
            f"Results written to {args.output}."
        )


if __name__ == "__main__":
    main()
