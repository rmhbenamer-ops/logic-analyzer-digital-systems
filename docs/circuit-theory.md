# Circuit Theory and Electrical Analysis

## 1. Design Overview

The automatic logic gate identifier uses a Raspberry Pi 4 to generate digital input combinations and measure the output of transistor-based logic circuits.

The hardware implements NAND, NOR and NOT gates using NPN bipolar junction transistors (BJTs), base resistors and pull-up resistors.

## 2. Electrical Specifications

| Parameter | Nominal value |
|---|---|
| Supply voltage | 3.3 V |
| Logic HIGH | 3.3 V nominal |
| Logic LOW | 0 V nominal |
| Base resistance | 10 kΩ |
| Pull-up resistance | 10 kΩ |
| Transistor type | NPN BJT |

## 3. Transistor Switching

The NPN transistor operates as a electrically controlled switch with three terminals:
- Base (B): controls the transistor.
- Collector (C): where conventional collector current enters.
- Emitter (E): where current exits.

- Cutoff:  negligible base current causes the collector-emitter path to behave like an open switch. 
- Saturation: sufficient base current causes the collector-emitter path to behave approximately like a closed switch.

The pull-up resistor establishes a HIGH output when the pull-down path is not conducting.

## 4. Electrical Calculations

### Base current

Assuming a base-emitter voltage of 0.7 V and a grounded emitter:
(0.7 V is assumed because the base-emitter junction behaves similarly to a forward-biased silicon diode.)

I_B = (3.3 − 0.7) / 10,000

I_B ≈ 0.26 mA

The upper transistor in the NAND circuit has a non-grounded emitter, so its actual base current differs. The collector-emitter voltage of Q2 must be accounted for when both transistors are conducting due to their series connection.

### Pull-up current

Approximating the conducting transistor path as an ideal switch:

I_R = 3.3 / 10,000

I_R ≈ 0.33 mA

This represents the approximate maximum current through the pull-up resistor when a complete conducting path is established.

### Maximum pull-up resistor power

P = V² / R

P = 3.3² / 10,000

P ≈ 1.09 mW

These calculations are theoretical estimates based on nominal component values, not measured electrical characteristics.

## 5. Logic Gate Implementations

When a complete path occurs the output is connected to ground leading to a LOW (0) output.

### NAND Gate

Two NPN transistors are connected in series. Both transistors must conduct to establish a pull-down path.

The output remains HIGH (1) if either transistor is an open switch. When both transistors conduct, a complete series path to ground is established, pulling the output LOW (0).

Expected truth table: [1, 1, 1, 0]

### NOR Gate

Two NPN transistors are connected in parallel. Either conducting transistor can establish a pull-down path.

The output remains HIGH (1) only when both branches are open. Due to the parallel configuration, even if one branch is open, the other can provide a conducting path to ground, pulling the output LOW (0).

Expected truth table: [1, 0, 0, 0]

### NOT Gate

A single NPN transistor inverts the input signal.

When the transistor acts as an open switch, the pull-up resistor maintains a HIGH (1) output. When the transistor conducts, a complete path to ground is established, pulling the output LOW (0).

Expected truth table: [1, 0]

## 6. Design Limitations

- Transistor switching introduces propagation delays.
- Resistor tolerances affect circuit current.
- Breadboard connections may introduce electrical noise.
- Software majority voting reduces sensitivity to inconsistent readings but does not eliminate electrical faults.
