#!/usr/bin/env python3
"""Check the dark-count model, projections and choice of active width."""

from fractions import Fraction
from itertools import combinations, product
import json
import math

if __package__:
    from .threshold_readout import sector_records
else:
    from threshold_readout import sector_records


def four_photon_laws(width, eta, dark, overlap):
    """Exact probabilities per support, grouped by four parent multiplicities.

    First use the events that the entire click record lies inside a specified
    set. Sum the identity, four swaps and two perfect matchings over the
    permitted outputs. The two orientations give the derivative. Then invert
    the containment probabilities one Fourier parent at a time.
    """
    ports = 4 * width
    laws = {}
    for counts in product(range(width + 1), repeat=4):
        total = sum(counts)
        x, y = counts[0] - counts[2], counts[1] - counts[3]
        u = 1 - eta + eta * total / ports
        w = (eta * overlap / ports)**2 * (x*x + y*y)
        silent = (1 - dark)**(ports - total)
        baseline = silent * (u**4 + 4*u*u*w + 2*w*w)
        derivative = silent * 2 * (eta / ports)**4 * (x**4 - 6*x*x*y*y + y**4)
        laws[counts] = (baseline, derivative)

    for j in range(4):
        updated = {}
        for counts in laws:
            a = b = 0
            for h in range(counts[j] + 1):
                smaller = counts[:j] + (h,) + counts[j+1:]
                coefficient = (-1)**(counts[j] - h) * math.comb(counts[j], h)
                p, dp = laws[smaller]
                a += coefficient * p
                b += coefficient * dp
            updated[counts] = (a, b)
        laws = updated
    return laws


def direct_check(eta, dark, overlap):
    """Compare the exact transform to forward propagation for every 8-port mask."""
    width = 2
    laws = four_photon_laws(width, eta, dark, overlap)
    eta, dark, overlap = map(float, (eta, dark, overlap))
    p, dp = [0.] * 256, [0.] * 256
    for h in range(5):
        for survivors in combinations(range(4), h):
            factor = eta**h * (1-eta)**(4-h)
            for occupied, a, b in sector_records((width,)*4, survivors, overlap**2):
                mask = sum(1 << index for index in occupied)
                p[mask] += factor*a
                dp[mask] += factor*b
    for j in range(8):
        bit = 1 << j
        for mask in range(256):
            if not mask & bit:
                for values in (p, dp):
                    values[mask | bit] += dark * values[mask]
                    values[mask] *= 1 - dark
    error = 0.
    for mask in range(256):
        counts = tuple(((mask >> (2*j)) & 3).bit_count() for j in range(4))
        a, b = laws[counts]
        error = max(error, abs(p[mask] - float(a)), abs(dp[mask] - float(b)))
    assert error < 1e-13
    return error


def four_photon_info(eta, dark, overlap):
    width = 4
    laws = four_photon_laws(width, eta, dark, overlap)
    mass = slope = total = four = four_mass = 0
    for counts, (a, b) in laws.items():
        weight = math.prod(math.comb(width, k) for k in counts)
        assert a >= 0 and (a or not b)
        mass += weight * a
        slope += weight * b
        if a:
            total += weight * b*b/a
            if sum(counts) == 4:
                four += weight * b*b/a
                four_mass += weight * a
    assert mass == 1 and slope == 0
    return total, four, four_mass


def count_recurrence(n):
    """Distinguishable reference, m=n², per-photon loss 1/n and dark 1/n².

    Evolve distinct true clicks. To reach exactly n, add the required number
    of darks from the empty ports by an ordinary binomial probability.
    """
    m = n*n
    eta, dark = 1-1/n, 1/m
    p = [1.] + [0.] * n
    for j in range(n):
        for k in range(j, -1, -1):
            arrival = p[k] * eta * (1-k/m)
            p[k+1] += arrival
            p[k] -= arrival
    count_n = clean = p[n] * (1-dark)**(m-n)
    weight = (1-dark)**(m-n)
    for deficit in range(1, n+1):
        weight *= dark * (m-n+deficit) / deficit
        count_n += p[n-deficit] * weight
    return clean, count_n


def limit_information(alpha, c, gamma):
    """Weak-overlap equal fanout. Sum positive terms in the contamination factor."""
    x, b = gamma + 0.5/alpha, c*alpha
    total = term = 1.
    for j in range(1, 100):
        term *= x*b/(j*j)
        total += term
        if term < 1e-16 * total:
            return 2 * math.exp(-x-b) / total
    raise ArithmeticError("test range exceeded")


def peak_width(gamma):
    """Search the information directly, without differentiating the series."""
    low, high = 0.1, 2.
    for _ in range(65):
        a, b = (2*low+high)/3, (low+2*high)/3
        if limit_information(a, 1, gamma) < limit_information(b, 1, gamma):
            low = a
        else:
            high = b
    return (low + high)/2


def phase_checks():
    """Test the two-center obstruction and the loss from one fake label."""
    for roots in ((1, 1j, -1, -1j), (1, -1)):
        z, v = 1, -1
        assert sum(roots) == 0
        second = sum(u*u for u in roots)/len(roots)
        squared = sum(abs((u-z)*(u-v))**2 for u in roots)/len(roots)
        if second == 0:
            assert squared == 1 + abs(z+v)**2 + abs(z*v)**2
        else:
            assert squared == 0  # One vanishing moment permits two centers.
    # Conditional light-port probabilities. Retain ties in the unordered pair.
    law = [(1, 0.5), (1j, 0.25), (-1, 0.25)]
    norm = sum(p*q*abs((u+v)/2)**2 for u, p in law for v, q in law)
    mean = sum(p*u for u, p in law)
    assert math.isclose(1-norm, (1-abs(mean)**2)/2)


def run():
    phase_checks()
    ideal = four_photon_info(Fraction(1), Fraction(0), Fraction(0))
    assert ideal[:2] == (Fraction(87, 56), Fraction(693, 512))
    parameters = Fraction(3, 4), Fraction(1, 16), Fraction(1, 4)
    error = direct_check(*parameters)
    total, four, prob = map(float, four_photon_info(*parameters))
    assert math.isclose(total, 0.0737574574885832, abs_tol=1e-13, rel_tol=0)
    assert math.isclose(four, 0.0589637382916044, abs_tol=1e-13, rel_tol=0)
    assert total > four

    target = limit_information(1, 1, 1)
    convergence = []
    for n in (64, 256, 1024):
        clean, count_n = count_recurrence(n)
        # This tests the count weight in the asymptotic projection. It is
        # not the exact finite Fisher information from all click patterns.
        weight = 2*clean**2 / count_n
        convergence.append(dict(n=n, clean=clean, count_n=count_n, weight=weight))
    assert abs(weight-target) < 0.0004
    assert abs(2*clean-target) > 0.1  # Falsify the flagged-clean shortcut.
    assert math.isclose(peak_width(0), 1/math.sqrt(2), abs_tol=1e-7)
    optimum = peak_width(1)
    assert math.isclose(optimum, 0.54396217, abs_tol=1e-7)
    assert limit_information(optimum, 1, 1) > target
    return dict(eight_port_max_error=error, sixteen_port_information=total,
                four_click_information=four, four_click_probability=prob,
                count_weights=convergence, limiting_information=target,
                optimal_width=optimum, optimized_information=limit_information(optimum, 1, 1))


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
