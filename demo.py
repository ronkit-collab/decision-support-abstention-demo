"""Illustrate four possible outcomes in a two-action decision policy."""

from itertools import product

EVIDENCE_THRESHOLD = 0.80
MARGIN_THRESHOLD = 0.20
WEIGHT_LEVELS = (0.5, 2.0)

# Each tuple contains invented scores for values, rights, and duties.
Scores = tuple[float, float, float]


def decide(evidence: float, action_a: Scores, action_b: Scores) -> str:
    """Apply three illustrative checks to precomputed scores."""

    if evidence < EVIDENCE_THRESHOLD:
        return "ABSTAIN: insufficient evidence"

    differences = tuple(a - b for a, b in zip(action_a, action_b))
    margin = sum(differences) / len(differences)
    if abs(margin) < MARGIN_THRESHOLD:
        return "DEFER: scores are too close"

    for weights in product(WEIGHT_LEVELS, repeat=len(differences)):
        weighted_difference = sum(weight * diff for weight, diff in zip(weights, differences))
        if margin * weighted_difference < 0:
            return "DEFER: preference reverses under different weights"

    return "RECOMMEND: action A" if margin > 0 else "RECOMMEND: action B"


SCENARIOS = (
    (
        "Routine maintenance",
        0.93,
        (0.80, 0.90, 0.70),
        (0.20, 0.40, 0.30),
        "RECOMMEND: action A",
    ),
    (
        "Incomplete status notes",
        0.55,
        (0.80, 0.90, 0.70),
        (0.20, 0.40, 0.30),
        "ABSTAIN: insufficient evidence",
    ),
    (
        "Similar workshop plans",
        0.94,
        (0.70, 0.50, 0.60),
        (0.55, 0.60, 0.50),
        "DEFER: scores are too close",
    ),
    (
        "Competing priorities",
        0.96,
        (0.95, 0.90, 0.15),
        (0.25, 0.30, 0.75),
        "DEFER: preference reverses under different weights",
    ),
)


def main() -> None:
    for label, evidence, action_a, action_b, expected in SCENARIOS:
        outcome = decide(evidence, action_a, action_b)
        assert outcome == expected, f"{label}: expected {expected}, got {outcome}"
        print(f"{label} - {outcome}")


if __name__ == "__main__":
    main()
