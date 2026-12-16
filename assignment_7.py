"""
Assignment 7: Beer-Lambert Law Calculator
Calculates concentration using A = epsilon * c * l.
"""

def main():
    print("BEER-LAMBERT LAW CONCENTRATION CALCULATOR")
    try:
        absorbance = float(input("Enter absorbance (A): "))
        molar_absorptivity = float(input("Enter molar absorptivity (epsilon, L mol^-1 cm^-1): "))
        path_length = float(input("Enter path length (l, cm): "))

        if absorbance < 0:
            print("Error: Absorbance cannot be negative.")
            return
        if molar_absorptivity <= 0 or path_length <= 0:
            print("Error: Molar absorptivity and path length must be greater than zero.")
            return

        concentration = absorbance / (molar_absorptivity * path_length)

        print(f"\nConcentration: {concentration:.6g} mol/L")

    except ValueError:
        print("Error: Please enter valid numerical values.")


if __name__ == "__main__":
    main()
