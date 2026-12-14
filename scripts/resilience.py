"""Exact probability that all sites miss a recovery target, conditional on one disruption."""
import argparse
import csv
import io
from fractions import Fraction as F
from itertools import product
from math import prod
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def all_miss(required, local, outages):
    """Sum over independent input outages. Local failures are conditionally independent.

    required[i] names indispensable inputs for site i. local[i] is its failure
    probability when those inputs work. Use rational values for exact results.
    Time grows exponentially in the number of distinct inputs.
    """
    if not required or len(required) != len(local):
        raise ValueError("Supply one local probability for every site")
    if set().union(*required) != set(outages):
        raise ValueError("Name each required input and its outage probability exactly once")
    if any(not 0 <= p <= 1 for p in (*local, *outages.values())):
        raise ValueError("Probabilities must lie in [0, 1]")
    total = F(0)
    for mask in product((False, True), repeat=len(outages)):
        down = {key for key, failed in zip(outages, mask) if failed}
        weight = prod(c if key in down else 1 - c for key, c in outages.items())
        total += weight * prod(p for needs, p in zip(required, local) if down.isdisjoint(needs))
    return total


# Labels G and A/B/C refer to input events, numbers refer to sites.
LAYOUTS = {
    "global": (("G", "A"), ("G", "B"), ("G", "C")),
    "pairwise": (("A", "B"), ("A", "C"), ("B", "C")),
}
INPUT_RISK = F(1, 25)
LOCAL_RISK = F(3, 128)


def homogeneous(required, local, outage):
    inputs = set().union(*required)
    return all_miss(required, [local] * len(required), {j: outage for j in sorted(inputs)})


def scenarios():
    """Yield the paper's designs, then vary common risk at fixed site marginal."""
    for n in range(1, 5):
        yield "separate", tuple((i,) for i in "ABCD"[:n]), F(1, 20), F(1, 19)
        yield "shared", (("G",),) * n, F(1, 20), F(1, 19)
    yield "two_pairs", (("A",), ("A",), ("B",), ("B",)), F(1, 20), F(1, 19)
    for name, required in LAYOUTS.items():
        yield name, required, LOCAL_RISK, INPUT_RISK
    for c in (F(0), F(1, 100), F(1, 19), F(9, 100), F(1, 10)):
        yield "sensitivity", (("G",),) * 4, (F(1, 10) - c) / (1 - c), c


def table():
    output = io.StringIO()
    writer = csv.writer(output, lineterminator="\n")
    writer.writerow(("design", "sites", "required_by_site", "local", "input_outage",
                     "site_miss", "all_miss_exact", "all_miss_percent"))
    for design, required, local, outage in scenarios():
        risk = homogeneous(required, local, outage)
        marginals = {homogeneous([site], local, outage) for site in required}
        if marginals != {F(1, 10)}:
            raise ValueError(f"Site risks changed in {design}")
        writer.writerow((design, len(required), "|".join("+".join(s) for s in required),
                         local, outage, marginals.pop(), risk, f"{float(100 * risk):.8f}"))
    return output.getvalue()


def outputs():
    if __package__:
        from .resilience_figure import figure
    else:
        from resilience_figure import figure
    risks = {name: homogeneous(layout, LOCAL_RISK, INPUT_RISK) for name, layout in LAYOUTS.items()}
    return {
        "verification/resilience.csv": table(),
        "assets/resilience-en.svg": figure(LAYOUTS, risks, "en"),
        "assets/resilience-zh-TW.svg": figure(LAYOUTS, risks, "zh-TW"),
        "latex/resilience-figure.tex": figure(LAYOUTS, risks, "tex"),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--write", action="store_true", help="Regenerate the tracked table and figures")
    mode.add_argument("--check", action="store_true", help="Check tracked outputs without writing")
    args = parser.parse_args()
    if not (args.write or args.check):
        print(table(), end="")
        return
    for name, content in outputs().items():
        path = ROOT / name
        if args.write:
            path.write_text(content, encoding="utf-8")
        elif not path.exists() or path.read_text(encoding="utf-8") != content:
            raise SystemExit(f"Stale model output: {name}. Run make resilience and inspect the diff.")
    print("Recomputed 16 recovery scenarios and both dependency diagrams in all three formats.")


if __name__ == "__main__":
    main()
