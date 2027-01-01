from email import parser
from src.identifier import generate_truth_table, identify_gate, identify_single_input
from src.gpio_interface import configure_gpio, read_gate_multiple, cleanup_gpio
import argparse
import csv
from datetime import datetime


def main():
    parser = argparse.ArgumentParser(
        description="Automatic Logic Gate Identifier"
    )
    parser.add_argument("--inputs", type=int,choices=[1, 2], default=2)
    parser.add_argument("--pin-a", type=int, default=17)
    parser.add_argument("--pin-b", type=int, default=27)
    parser.add_argument("--pin-y", type=int, default=22)
    parser.add_argument("--samples", type=int, default=10)
    parser.add_argument("--cycles", type=int, default=1)
    parser.add_argument("--csv", type=str, default=None)

    args = parser.parse_args()

    if args.cycles <= 0:
        parser.error("Cycles must be positive")
    if args.samples <= 0:
        parser.error("--samples must be positive")

    if len({args.pin_a, args.pin_b, args.pin_y}) != 3:
        parser.error("GPIO pins must be distinct")

    configure_gpio(args.pin_a, args.pin_b, args.pin_y)
    try:
        def custom_read(a, b):
            return read_gate_multiple(a, b, args.samples)

        results = []
        records = []

        #Repeat testing
        for cycle in range(1, args.cycles + 1):

            print(f"\nVerification cycle {cycle}/{args.cycles}")

            #Checks single or two input
            if args.inputs == 1:
                outputs = [
                    custom_read(0, 0),
                    custom_read(1, 0)
                ]
                gate_name = identify_single_input(outputs)

            else:
                outputs = generate_truth_table(custom_read)
                gate_name = identify_gate(outputs)

            print("Truth table:", outputs)
            print("Identified gate:", gate_name)

            #Appends reuslt per cycle
            results.append(gate_name)

            #Appends to records for CSV export
            #Format: Timestamp, Cycle, Inputs, Samples, Truth Table, Identified Gate
            records.append([datetime.now().isoformat(timespec="seconds"),cycle,args.inputs,
                    args.samples,str(outputs),gate_name
            ])

        # Check consistency across cycles
        #All cycles provide same results
        if len(set(results)) == 1 and results[0] != "UNKNOWN":
            print("\nConsistent identification:", results[0])
        else:
            print("\nVerification inconclusive")

        # Export results to CSV upon completion of loop
        if args.csv:
            with open(args.csv, "w", newline="") as file:
                writer = csv.writer(file)
                #Headings for CSV file
                writer.writerow([
                    "Timestamp",
                    "Cycle",
                    "Inputs",
                    "Samples",
                    "Truth Table",
                    "Identified Gate"
                ])
                #Write records to CSV
                writer.writerows(records)

            print("Results saved!", args.csv)
    #Cleanup mandatory 
    finally:
        cleanup_gpio()

if __name__ == "__main__":
    main()
