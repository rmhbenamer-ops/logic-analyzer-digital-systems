from gpiozero import DigitalOutputDevice, DigitalInputDevice
from time import sleep

def configure_gpio(pin_a=17, pin_b=27, pin_y=22):
    global A, B, Y

    A = DigitalOutputDevice(pin_a)
    B = DigitalOutputDevice(pin_b)
    Y = DigitalInputDevice(pin_y, pull_up=None, active_state=True)

#Simple single readings
"""def read_gate(a, b):
    A.value = a
    B.value = b
    sleep(0.01)
    return Y.value
    """

#Multiple readings
"""def read_gate_multiple(a, b, num_samples=10):
    A.value = a
    B.value = b
    sleep(0.01)

    samples = []

    #Sampling
    for i in range(num_samples):
        samples.append(Y.value)
        sleep(0.01)

    # Use majority to determine the logic output
    if sum(samples) > num_samples / 2:
        return 1
    elif sum(samples) < num_samples / 2:
        return 0
    else:
        return None
"""

#Unstable sign detection
def read_gate_multiple(a, b, num_samples=10):
    if num_samples <= 0:
        raise ValueError("Number of samples must be positive")

    # Set GPIO inputs and allow the circuit to settle
    A.value = a
    B.value = b
    sleep(0.01)

    samples = []

    # Collect multiple readings
    for i in range(num_samples):
        samples.append(Y.value)
        sleep(0.01)

    # Count HIGH and LOW readings
    #Sum adds the 1 signals 
    high_count = sum(samples)
    low_count = num_samples - high_count

    # Calculate agreement percentage
    #Full agreement if all samples (same combination)are the same
    agreement = max(high_count, low_count) / num_samples * 100

    # Detect inconsistency 
    if agreement < 100:
        print(f"Warning: Unstable signal for A={a}, B={b}")

    print(f"A={a}, B={b} | Sample agreement: {agreement:.1f}%")

    # Determine output using majority 
    if high_count > low_count:
        return 1
    elif low_count > high_count:
        return 0
    else:
        return None  # Inconclusive 

#General cleanup
def cleanup_gpio():
    A.close()
    B.close()
    Y.close()