# Testing and Verification

## 1. Testing Methodology

The Raspberry Pi generates all possible input combinations for the connected logic gate and reads the resulting output through GPIO 22.

Multiple samples are collected and majority determines the output value, while sample agreement is used to detect instability.

The generated truth table is compared against predefined logic patterns.

## 2. Hardware Testing

### NAND Gate

| A | B | Expected | Observed |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 1 | 1 |
| 1 | 0 | 1 | 1 |
| 1 | 1 | 0 | 0 |

Identified gate: NAND

Result: PASS

### NOR Gate

| A | B | Expected | Observed |
|---|---|---|---|
| 0 | 0 | 1 | 1 |
| 0 | 1 | 0 | 0 |
| 1 | 0 | 0 | 0 |
| 1 | 1 | 0 | 0 |

Identified gate: NOR

Result: PASS

### NOT Gate

| A | Expected | Observed |
|---|---|---|
| 0 | 1 | 1 |
| 1 | 0 | 0 |

Identified gate: NOT

Result: PASS

## 3. Software Testing

Automated unit tests cover:

- Logic gate identification
- Single-input gate identification
- Unknown truth table handling
- Inconclusive output handling
- Truth table generation

## 4. Repeated Verification

The application supports multiple testing cycles.

Example command:

`python3 -m src.main --inputs 1 --samples 20 --cycles 3 --csv not_results.csv`

Results can be exported to a CSV file for further analysis.

Terminal screenshots are available in the `docs/results/` directory.

Physical circuit photographs are available in the `docs/images/` directory.

## 5. Testing Limitations

- Physical hardware testing was limited to NAND, NOR and NOT gates.
- Additional gate types are supported through software truth table matching.
