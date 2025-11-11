import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def func(h, a, l, s):
    """ Evaluate the atmospheric density.
        param h       : altitude in km (ind. var.)
        param a, l, s : to be fitted
        return        : density = ae^(-hl) + B(h/h0)^(-s) in kg/m^3
    """
    B = 8.82e7 # B fixed (in kg/m^3)
    h0 = 1     # In km
    
    return a*np.exp(-h*l) + B*(h/h0)**(-s)
    
# Extract data
h, dens = zip(*np.genfromtxt("data/AthmDensity.csv",\
                             delimiter =",", skip_header=1))
    
# Fit the data to the function
popt, pcov = curve_fit(func, h, dens, p0=[1.946, 0.15, 7.57])

# Formatting
plt.figure(figsize=(7,5))
plt.xlabel("h (km)", fontsize=22)
plt.ylabel("dens (kg/m$^3$)", fontsize=22)
plt.xticks(fontsize=22)
plt.yticks(fontsize=22)
plt.yscale("log")

# Plot data points and the fitted function
plt.semilogy(h, dens, "b*")
plt.semilogy(h, func(np.array(h), *popt), "r")
plt.tight_layout(rect=[0, 0, 1, 1])
plt.show()

# Print values of a, l, and s
print(f"a = {popt[0]}\nl = {popt[1]}\ns = {popt[2]}")