import matplotlib.pyplot as plt
import numpy as np

input_file = r"C:\Users\gelto\Desktop\code\data\Sun1p5am.dat"

data = np.loadtxt(input_file, comments="#")

wavelength = data[:, 0]
intensity = data[:, 1]
integral = np.trapezoid(intensity, wavelength)/1000  # Convert to W/m^2

plt.plot(wavelength, intensity)
plt.xlabel("Wavelength (nm)")
plt.ylabel("Intensity (mW/m^2/nm)")
plt.text(1200, 1100, f"Light intensity: {integral:.2f} W/m^2", fontsize=10)
plt.title("Spectrum")
plt.grid(True)
plt.show()
