# Automatic Logic Gate Identifier

A Raspberry Pi-based system designed to  identify unknown logic gates by applying reading outputs
and comparing the resulting truth table against known logic gates.

## Supported Logic Gates

- AND
- OR
- NAND
- NOR
- XOR
- XNOR
- NOT A
- NOT B
- BUFFER A
- BUFFER B
- Single-input NOT
- Single-input BUFFER

## Technologies

- Python
- Raspberry Pi 4 Model B
- GPIO
- Breadboard and discrete electronic components

## Project Progress

- [x] Truth table generation
- [x] Logic gate identification algorithm
- [x] Software test implementation
- [x] Raspberry Pi GPIO integration
- [x] Physical logic gate construction
- [x] Hardware verification
- [x] Circuit documentation

## Project Structure

- `src` — Core identification software
- `tests` — Software testing
- `hardware` — Hardware implementation
- `docs` — Circuit diagrams and documentation

## System Features

- Configurable GPIO pins
- Single-input and two-input testing
- Configurable sample count
- Majority voting
- Signal stability detection
- CSV result export
- Command-line interface

## System Architecture

```mermaid
flowchart TD
    A[Command-Line Interface] --> B[Input Combination Generation]
    B --> C[Raspberry Pi GPIO Outputs]
    C --> D[Physical Logic Gate]
    D --> E[Raspberry Pi GPIO Input]
    E --> F[Sampling and Majority Voting]
    F --> G[Truth Table Generation]
    G --> H[Logic Gate Identification]
    H --> I[Consistency Verification]
    I --> J[Terminal Results]
    I --> K[Optional CSV Export]
```

## Hardware Implementation

Three physical logic gates were constructed using discrete NPN
transistors and 10 kΩ resistors.

| Gate | Configuration |
|---|---|
| NAND | Two NPN transistors in series |
| NOR | Two NPN transistors in parallel |
| NOT | Single NPN transistor |

All circuits operate using 3.3 V logic levels.

## Hardware Verification

| Gate | Expected Truth Table | Observed Truth Table | Result |
|---|---|---|---|
| NAND | 1110 | 1110 | PASS |
| NOR | 1000 | 1000 | PASS |
| NOT | 10 | 10 | PASS |

## Physical Implementation

### NAND Gate

![NAND Breadboard](docs/images/nand-breadboard.jpeg)

### NOR Gate

![NOR Breadboard](docs/images/nor-breadboard.jpeg)

### NOT Gate

![NOT Breadboard](docs/images/not-breadboard.jpeg)

## Technical Documentation

- [Circuit Theory and Electrical Analysis](docs/circuit-theory.md)
- [Hardware Setup](docs/hardware-setup.md)
- [Testing and Verification](docs/test-results.md)
- [KiCad Schematics](docs/schematics/)
- [Hardware Photographs](docs/images/)
- [Experimental Results](docs/results/)

