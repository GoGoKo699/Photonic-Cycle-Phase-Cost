#!/usr/bin/env python3
"""Enumerate Fourier photon occupations and threshold records for small instances."""

import argparse
import itertools
import json
import math
from collections import Counter, defaultdict


def cycle_matchings(vertices, photon_count):
    edges = tuple(
        (label, (label + 1) % photon_count)
        for label in vertices
        if (label + 1) % photon_count in vertices
    )

    yield ()
    for size in range(1, len(vertices) // 2 + 1):
        for matching in itertools.combinations(edges, size):
            endpoints = {label for edge in matching for label in edge}
            if len(endpoints) == 2 * size:
                yield matching


def baseline_density(labels, vertices, photon_count, swap_weight):
    """Average the Gram matching terms over assignments of photons to slots."""
    if len(labels) < 2 or swap_weight == 0:
        return 1.0
    assignments = tuple(itertools.permutations(vertices))
    matchings = tuple(cycle_matchings(vertices, photon_count))
    density = 0.0
    for assignment in assignments:
        output = dict(zip(assignment, labels))
        density += sum(
            swap_weight ** len(matching)
            * math.cos(math.tau * sum(output[j] - output[k] for j, k in matching) / photon_count)
            for matching in matchings
        )
    return density / len(assignments)


def sector_records(fanout, vertices, swap_weight):
    photon_count = len(fanout)
    photons_present = len(vertices)
    detector_labels = tuple(label for label, copies in enumerate(fanout) for _ in range(copies))
    detector_probabilities = tuple(1 / (photon_count * fanout[label]) for label in detector_labels)
    normalizer = math.factorial(photons_present)
    for record in itertools.combinations_with_replacement(range(len(detector_labels)), photons_present):
        labels = tuple(detector_labels[detector] for detector in record)
        repeated_orderings = math.prod(
            math.factorial(count) for count in Counter(record).values()
        )
        reference_probability = (
            normalizer * math.prod(detector_probabilities[detector] for detector in record)
            / repeated_orderings
        )
        baseline = reference_probability * baseline_density(
            labels, vertices, photon_count, swap_weight
        )
        derivative = 0.0
        if photons_present == photon_count:
            derivative = 2 * reference_probability * math.cos(
                math.tau * sum(labels) / photon_count
            )
        yield frozenset(record), baseline, derivative


def fisher(baseline, derivative, support_size=None):
    return math.fsum(
        value**2 / baseline[record]
        for record, value in derivative.items()
        if value and (support_size is None or len(record) == support_size)
    )


def enumerate_receiver(fanout, swap_weight, transmission):
    photon_count = len(fanout)
    vertices = tuple(range(photon_count))
    intact_probability = transmission**photon_count
    intact_baseline = defaultdict(float)
    intact_derivative = defaultdict(float)
    loss_baseline = defaultdict(float)
    loss_derivative = defaultdict(float)
    pnr_terms = []

    for size in range(photon_count + 1):
        sector_weight = transmission**size * (1 - transmission)**(photon_count - size)
        for occupied in itertools.combinations(vertices, size):
            sector_baseline = 0.0
            sector_derivative = 0.0
            for support, baseline, derivative in sector_records(fanout, occupied, swap_weight):
                sector_baseline += baseline
                sector_derivative += derivative
                if size == photon_count:
                    intact_baseline[support] += baseline
                    intact_derivative[support] += derivative
                    pnr_terms.append(derivative**2 / baseline)
                else:
                    assert derivative == 0
                loss_baseline[support] += sector_weight * baseline
                loss_derivative[support] += sector_weight * derivative
            assert math.isclose(sector_baseline, 1.0, abs_tol=1e-12)
            assert math.isclose(sector_derivative, 0.0, abs_tol=1e-12)

    assert math.isclose(sum(intact_baseline.values()), 1.0, abs_tol=1e-12)
    assert math.isclose(sum(loss_baseline.values()), 1.0, abs_tol=1e-12)
    number_resolving = math.fsum(pnr_terms)
    threshold = fisher(intact_baseline, intact_derivative)
    threshold_n_clicks = fisher(intact_baseline, intact_derivative, photon_count)
    lossy_threshold = fisher(loss_baseline, loss_derivative)
    lossy_threshold_n_clicks = fisher(loss_baseline, loss_derivative, photon_count)
    assert threshold <= number_resolving + 1e-12
    assert lossy_threshold <= intact_probability * threshold + 1e-12
    assert lossy_threshold >= lossy_threshold_n_clicks - 1e-12
    assert math.isclose(
        lossy_threshold_n_clicks, intact_probability * threshold_n_clicks, abs_tol=1e-12
    )
    for support, value in intact_derivative.items():
        assert math.isclose(loss_derivative[support], intact_probability * value, abs_tol=1e-12)
    return {
        "n": photon_count,
        "detectors": sum(fanout),
        "fanout": fanout,
        "swap_weight": swap_weight,
        "transmission": transmission,
        "pnr_intact": number_resolving,
        "pnr_lossy": intact_probability * number_resolving,
        "threshold_intact": threshold,
        "threshold_intact_n_clicks": threshold_n_clicks,
        "threshold_lossy": lossy_threshold,
        "threshold_lossy_n_clicks": lossy_threshold_n_clicks,
    }


def run():
    equal = enumerate_receiver((2, 2, 2, 2), 0.0, 0.7)
    opposite = enumerate_receiver((2, 1, 2, 1), 0.0, 0.7)
    adjacent = enumerate_receiver((2, 2, 1, 1), 0.0, 0.7)
    overlap = enumerate_receiver((2, 2, 2, 2), 0.03, 0.7)
    unrefined = enumerate_receiver((2, 1, 1, 2), 0.03, 0.7)
    odd = enumerate_receiver((2, 2, 2, 2, 2), 0.0, 0.7)
    results = [equal, opposite, adjacent, overlap, unrefined, odd]

    for case in (equal, opposite, adjacent, odd):
        assert math.isclose(case["pnr_intact"], 2.0, abs_tol=1e-12)
    assert math.isclose(equal["threshold_intact"], 17 / 14, abs_tol=1e-12)
    assert opposite["threshold_intact"] > adjacent["threshold_intact"]
    assert equal["threshold_intact"] > equal["threshold_intact_n_clicks"]
    assert equal["threshold_lossy"] < equal["transmission"]**equal["n"] * equal["threshold_intact"]
    assert overlap["pnr_intact"] > 2.0
    assert math.isclose(overlap["pnr_intact"], unrefined["pnr_intact"], abs_tol=1e-12)
    assert overlap["threshold_intact"] > unrefined["threshold_intact"]
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--json", action="store_true", help="print the enumerated results")
    args = parser.parse_args()
    cases = run()
    if args.json:
        print(json.dumps(cases, indent=2))
    else:
        print(f"Passed {len(cases)} Fourier threshold cases.")
