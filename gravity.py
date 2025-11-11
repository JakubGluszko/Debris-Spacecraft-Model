from ode_rk4 import *
import numpy as np
import matplotlib.pyplot as plt

class Gravity(ODE_RK4):
    def __init__(self, V0=[0], dt=0.1, t0=0, h=0.0):
        """ Set the parameters.
            V0 : initial conditions for z, vz, phi, vphi
            dt : integration time step
            t0 : initial time
            h  : altitude of the target orbit
        """
        super().__init__(V0, dt, t0)
        self.h = h
        self.G = 6.673e-11
        self.M_E = 5.97e24
        self.R_E = 6370e3
        self.r_0 = self.R_E+h
        self.omega_0 = np.sqrt(self.G*self.M_E / self.r_0**3)
        self.F_r = 0
        self.F_theta = 0
        self.m = 1
        self.t_last = 0
        self.d_last = -1
        self.d_butlast = -1
        self.d_min = []
        self.d_max = []

    def reset(self, V0, dt, t0=0):
        """ Reset the integration parameters; see __init__ for more info.
        """
        super().reset(V0, dt, t0)
        self.t_last = 0
        self.d_last = -1
        self.d_butlast = -1
        self.d_min = []
        self.d_max = []
      
    def F(self, t, v):
        """ Solve the system of four first order differential equations.
            return : list of derivatives
        """
        # Set state
        z = v[0]; vz = v[1]; phi = v[2]; vphi = v[3]
        
        # Precalculate r and dtheta/dt
        r = self.r_0 + z
        dtheta = self.omega_0 + vphi
        
        # Compute the derivatives
        eq1 = vz
        eq2 = -self.G*self.M_E / r**2 + r*dtheta**2 + self.F_r / self.m
        eq3 = vphi
        eq4 = -2 * dtheta*vz / r + self.F_theta / (self.m*r)
              
        return np.array([eq1, eq2, eq3, eq4])

    def dist_2_reference(self):
        """ Compute distance between spacecraft and reference trajectory,
            given by d = sqrt(r_0^2 + (r_0+z)^2 - 2r_0(r_0+z)cos(phi)).
            return : distance as a float
        """
        # Set position
        z = self.V[0]   # Radial
        phi = self.V[2] # Angular
        
        r = self.r_0 + z
        return np.sqrt(self.r_0**2 + r**2 -2*self.r_0*r*np.cos(phi))
  
    def post_integration_step(self):
        """ Determine when the spacecraft reaches a local minimum distance
            to the reference trajectory.
        """
        d_curr = self.dist_2_reference() # Current distance
        
        # Test if there are at least 3 values
        if self.d_butlast != -1 and self.d_last != -1:
            # Test for local minimum
            if d_curr >= self.d_last <= self.d_butlast:
                self.d_min.append([self.t_last, self.d_last])
                
        # Update
        self.t_last = self.t
        self.d_butlast = self.d_last
        self.d_last = d_curr
      
    def min_min(self, t_after=0):
        """ Determine the smallest distance between the spacecraft and the
            reference trajectory after the time t_after.
            return : list [t, d] containing the smallest distance d and the
            time t at which it occurred
        """
        # Ignore values before t_after
        valid = [i for i in self.d_min if i[0] >= t_after]
        
        # Check list is non-empty
        if valid:
            t_list, d_list = zip(*valid)
            index = d_list.index(min(d_list)) # Index of minimum distance
            
            return [t_list[index], d_list[index]]
        
        return