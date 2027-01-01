# Hardware Setup

## 1. Components

- Raspberry Pi 4 Model B
- Breadboard
- NPN bipolar junction transistors
- 10 kΩ base resistors
- 10 kΩ pull-up resistors
- Jumper wires

## 2. GPIO Pin Configuration

| Function | BCM GPIO | Physical pin |
|---|---|---|
| Input A | GPIO 17 | 11 |
| Input B | GPIO 27 | 13 |
| Output Y | GPIO 22 | 15 |
| 3.3 V supply | — | 1 |
| Ground | — | 6 |

## 3. Circuit Configuration

### NAND Gate

- Two NPN transistors connected in series.
- Each base is connected to its respective GPIO output through a 10 kΩ resistor.
- A 10 kΩ pull-up resistor connects the output node to 3.3 V.

### NOR Gate

- Two NPN transistors connected in parallel.
- Both collectors share the output node.
- Both emitters are connected to ground.
- Each base has an independent 10 kΩ resistor.
- A 10 kΩ pull-up resistor connects the output node to 3.3 V.

### NOT Gate

- One NPN transistor with its emitter connected to ground.
- GPIO 17 controls the base through a 10 kΩ resistor.
- A 10 kΩ pull-up resistor connects the collector to 3.3 V.
- GPIO 22 reads the collector voltage.
- Input B is not connected to the circuit.

## 4. Electrical Safety

- Use only 3.3 V logic levels and maintain a common ground.
- Verify transistor pinouts before connecting components.
- Disconnect power before modifying circuit connections.

## 5. Circuit Schematics

The KiCad source schematic and exported PDF are available in the schematics directory.

## 6. Physical Implementation

Photographs of the breadboard circuits and Raspberry Pi integration are available in the images directory.