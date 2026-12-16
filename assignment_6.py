"""
Assignment 6: Wavelength to Frequency Conversion
Converts wavelength (micrometres) into frequency (Hz) and wavenumber (cm^-1).
"""

SPEED_OF_LIGHT = 3.0e8  # metres per second


def main():
    print("WAVELENGTH TO FREQUENCY CONVERTER")
    try:
        wavelength_um = float(input("Enter wavelength in micrometres (um): "))

        if wavelength_um <= 0:
            print("Error: Wavelength must be greater than zero.")
            return

        wavelength_m = wavelength_um * 1e-6
        frequency_hz = SPEED_OF_LIGHT / wavelength_m
        wavenumber_cm = 1e4 / wavelength_um

        print(f"\nWavelength: {wavelength_um:g} um")
        print(f"Frequency: {frequency_hz:.6e} Hz")
        print(f"Wavenumber: {wavenumber_cm:.2f} cm^-1")

    except ValueError:
        print("Error: Please enter a valid number.")


if __name__ == "__main__":
    main()
