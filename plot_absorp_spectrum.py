import matplotlib.pyplot as plt
import numpy as np

input_file = r"C:\Users\gelto\Desktop\code\data\N719.dat"

data = np.loadtxt(input_file, comments="#")

wavelength = data[:, 0]
intensity = data[:, 1]


fig, ax = plt.subplots()

visible_bands = [
    (380, 450, "#7f00ff", "Violet"),
    (450, 475, "#0000ff", "Blue"),
    (475, 500, "#00fff7", "Turquoise"),
    (500, 560, "#00a000", "Green"),
    (560, 580, "#ffff00", "Yellow"),
    (580, 600, "#ff8c00", "Orange"),
    (600, 750, "#ff0000", "Red"),
]
for start, end, color, label in visible_bands:
    ax.axvspan(start, end, color=color, alpha=0.16, zorder=0)
    ax.text(
        (start + end) / 2,
        0.72,
        label,
        transform=ax.get_xaxis_transform(),
        rotation=90,
        ha="center",
        va="center",
        fontsize=8,
        zorder=3,
    )

ax.plot(wavelength, intensity, zorder=2)
plt.xlabel("Wavelength (nm)")
plt.ylabel("Intensity (um^-1)")
plt.title("Spectrum")
ax.grid(True)
plt.show()
