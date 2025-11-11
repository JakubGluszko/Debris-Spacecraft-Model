import numpy as np
import matplotlib.pyplot as plt

def func(m_A, h):
    """ Evaluate the time of re-entry of a piece of debris.
        param m_A : mass-area ratio
        param h   : altitude in m
        return    : time = m/(4ABsqrt(GM_ER_E))h0^(s+1)/(s+1) in years
    """
    const = 1 / (4 * 4.63e30 * np.sqrt(6.673e-11 * 5.97e24 * 6.37e6))
    s = 7.57
    
    return m_A*const*h**(s+1) / (s+1) / (3600 * 24 * 365)

h = np.linspace(300e3, 1000e3, 100) # Altitude in m
h_km = h/1e3                        # Altitude in km for use in plot
m_A = [27, 50, 5.4, 544.66]         # Values of mass-area ratio

# Formatting
plt.figure(figsize=(9, 6))
plt.xlabel("h (km)", fontsize=22)
plt.ylabel("t (years)", fontsize=22)
plt.xticks(fontsize=22)
plt.yticks(fontsize=22)
plt.yscale("log")

# Plot for different values of m_A
plt.plot(h_km, func(m_A[0], h), "black", label="Cube")
plt.plot(h_km, func(m_A[1], h), "green", label="Rod")
plt.plot(h_km, func(m_A[2], h), "blue", label="Plate")
plt.plot(h_km, func(m_A[3], h), "red", label="Gemini")
plt.legend()
plt.tight_layout(rect=[0, 0, 1, 1])
plt.savefig("m_A.pdf")
plt.show()