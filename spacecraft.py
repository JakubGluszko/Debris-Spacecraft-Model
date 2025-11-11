import gravity as gr
import numpy as np
import matplotlib.pyplot as plt

class Spacecraft(gr.Gravity):
    def __init__(self, V0=[0], dt=0.1, t0=0, h=0.0, m=1.0):
        super().__init__(V0, dt, t0, h)
        self.m = m # When F is non null the mass plays a role
        self.F_r = 0
        self.F_theta = 0
        self.t_thrust = 0
         
    def F(self, t, v):
        """ Solve the system of four first order differential equations.
            return : list of derivatives
        """
        # Set state
        z = v[0]; vz = v[1]; phi = v[2]; vphi = v[3]
        
        # Precalculate r and dtheta/dt
        r = self.r_0 + z
        dtheta = self.omega_0 + vphi
        
        # Set forces to 0 after t_thrust
        if t > self.t_thrust:
            self.F_r = 0
            self.F_theta = 0
        
        # Compute the derivatives
        eq1 = vz
        eq2 = -self.G*self.M_E / r**2 + r*dtheta**2 + self.F_r / self.m
        eq3 = vphi
        eq4 = -2 * dtheta*vz / r + self.F_theta / (self.m*r)
              
        return np.array([eq1, eq2, eq3, eq4])

    def min_dist_to_target(self, Fr, Ftheta, t_thrust, tmax, dt, gdt=1):
        """ Integrate equation and determine min distance to target.
            param Fr       : radial thrust (perpendicular to orbit)
            param Ftheta   : horizontal thrust (parralel to orbit)
            param t_thrust : duration of thrust
            param tmax     : duration of integration
            param dt       : integration time step
        """
        # Set parameters
        self.F_r = Fr
        self.F_theta = Ftheta
        self.t_thrust = t_thrust
        
        # Set initial conditions
        z0 = -1000
        v_z0 = 0
        phi0 = -2000 / self.r_0
        v_phi0 = np.sqrt(self.G*self.M_E / (self.r_0 + z0)**3) - self.omega_0

        self.reset([z0, v_z0, phi0, v_phi0], dt)
        self.iterate(tmax, gdt)
        
        return self.min_min()
    
if __name__ == "__main__":
    dt = 0.1
    gdt = 1
    s = Spacecraft([0,0,0,0], dt, 0, 4e5, 4000.) # Initial conditions set later
    tmax = 4000
    
    # Case 1
    Fr = 50
    Ftheta = 100.
    t_thrust = 100

    tmin, dmin = s.min_dist_to_target(Fr, Ftheta, t_thrust, tmax, dt, gdt)
            
    print(f"Fr={Fr} Ftheta={Ftheta} t_thrust={t_thrust}")
    print(f"dmin={dmin}, tmin={tmin}"\
          f" Fuel={(abs(Fr) + abs(Ftheta)) * t_thrust}")
    s.plot(1, 3, "blue")

    # Case 2
    Fr = 25
    Ftheta = 50.
    t_thrust = 200

    tmin, dmin = s.min_dist_to_target(Fr, Ftheta, t_thrust, tmax, dt, gdt)
            
    print(f"Fr={Fr} Ftheta={Ftheta} t_thrust={t_thrust}")
    print(f"dmin={dmin}, tmin={tmin}"\
          f" Fuel={(abs(Fr) + abs(Ftheta)) * t_thrust}")
    s.plot(1, 3, "green")

    # Case 3
    Fr = 10
    Ftheta = 20.
    t_thrust = 500

    tmin, dmin = s.min_dist_to_target(Fr, Ftheta, t_thrust, tmax, dt, gdt)
            
    print(f"Fr={Fr} Ftheta={Ftheta} t_thrust={t_thrust}")
    print(f"dmin={dmin}, tmin={tmin}"\
          f" Fuel={(abs(Fr) + abs(Ftheta)) * t_thrust}")
    s.plot(1, 3, "red")

    # Formatting and plot
    plt.xlabel("phi", fontsize=22)
    plt.ylabel("z", fontsize=22)
    plt.plot(0, 0, "r+")
    plt.tight_layout(rect=[0,0,1,1])
    plt.show()