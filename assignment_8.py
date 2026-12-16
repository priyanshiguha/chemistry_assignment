"""
Assignment 8: IR Functional Group Identification
Identifies probable functional groups using the sample values/ranges
provided in the assignment sheet.
"""

# The assignment gives C=O at 1700 cm^-1 as a sample value,
# O-H at 3200-3600 cm^-1, and C-H at 2850-3000 cm^-1.
IR_DATA = {
    "C=O": (1700, 1700),
    "O-H": (3200, 3600),
    "C-H": (2850, 3000),
}


def identify_groups(peak):
    matches = []
    for group, (lower, upper) in IR_DATA.items():
        if lower <= peak <= upper:
            matches.append(group)
    return matches


def main():
    print("IR FUNCTIONAL GROUP IDENTIFICATION")
    print("Reference data:")
    print("1. C=O : 1700 cm^-1")
    print("2. O-H : 3200-3600 cm^-1")
    print("3. C-H : 2850-3000 cm^-1")

    try:
        peak = float(input("\nEnter IR peak value in cm^-1: "))
        if peak <= 0:
            print("Error: IR peak value must be greater than zero.")
            return

        matches = identify_groups(peak)
        if matches:
            print("Probable functional group(s): " + ", ".join(matches))
        else:
            print("No match found in the sample data provided.")

    except ValueError:
        print("Error: Please enter a valid number.")


if __name__ == "__main__":
    main()
