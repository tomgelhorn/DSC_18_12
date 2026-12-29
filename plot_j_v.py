import matplotlib.pyplot as plt
import numpy as np

input_file = r"C:\Users\gelto\Desktop\code\data\V_sweep_task_6.dat"

data = np.loadtxt(input_file, comments="#")

voltage = data[:, 0]
anode_current = data[:, 1]
cathode_current = data[:, 2]

plt.plot(voltage, cathode_current)
plt.xlabel("Voltage (V)")
plt.ylabel("anode current (A/cm^2)")
plt.title("J–V characteristic")
plt.grid(True)
plt.show()
