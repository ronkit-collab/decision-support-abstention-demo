# Value-Based Arbitration

A small Python demo inspired by my MSc Data Science capstone. It compares two possible actions and decides when there is enough evidence to recommend one.

## Run it

Use Python 3.9 or newer. No dependencies are required.

```sh
python demo.py
```

The script checks four fictional scenarios using invented scores for values, rights, and duties.

| Condition | Outcome |
| --- | --- |
| The evidence score is below the threshold | Abstain |
| The equally weighted scores are too close | Defer |
| The preferred action changes when category weights vary | Defer |
| The evidence supports a clear, stable preference | Recommend the higher-scoring action |

This example uses precomputed synthetic scores to illustrate the decision policy.
