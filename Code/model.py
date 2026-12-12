import numpy as np
from casadi import *

def Model():
    # Defining the time step
    delta_t = 0.005  #[h]

    ## Defining states and inputs

    # States
    c_A = SX.sym('Concentration A',1,1)  # mol/L
    c_B = SX.sym('Concentration B',1,1) # mol/L
    T_R = SX.sym('Reactor Temperature',1,1) # °C
    T_J = SX.sym('Jacket Temperature',1,1) # °C
    
    x = vertcat(c_A,c_B,T_R,T_J)
    nx = x.shape[0]

    # Inputs
    F = SX.sym('Normalized Inflow Rate',1,1)  # 1/h
    Q_C = SX.sym('Cooling Rate', 1, 1)  # kJ/h
    u = vertcat(F, Q_C)
    nu = u.shape[0]

    # Algebraic variables - if other measures than the states and inputs are to be considered in the cost function
    z1 = SX.sym('z1', 1, 1)
    z = vertcat(z1)
    nz = z.shape[0]

    # Defining parameters for the system
    rho   = 0.9352      # kg/L
    A_R   = 0.215       # m^2
    k_W   = 4032.0      # kJ/(h m^2 K)
    V_R   = 10.01       # L
    m_J   = 5.0         # kg
    Cp    = 3.01        # kJ/(kg K)
    Cp_J  = 2.0         # kJ/(kg K)
    EA1_R = 9758.3      # K
    EA2_R = 9758.3      # K
    EA3_R = 8560.0      # K
    k0_1  = 1.287e12    # 1/h
    k0_2  = 1.287e12    # 1/h
    k0_3  = 9.043e9     # L/(mol h)
    dH_1  = 4.2         # kJ/mol
    dH_2  = -11.0       # kJ/mol
    dH_3  = -41.85      # kJ/mol
    T_0 = 130.0     # °C
    c_A0    = 5.1       # mol/L (nominal)

    # Reaction rates
    k1 = k0_1 * exp(-EA1_R / (T_R + 273.15))
    k2 = k0_2 * exp(-EA2_R / (T_R + 273.15))
    k3 = k0_3 * exp(-EA3_R / (T_R + 273.15))
    
    # Differential equations
    dc_A = F*(c_A0 - c_A) - k1*c_A - k3*c_A**2
    dc_B = -F*c_B + k1*c_A - k2*c_B
    dT_R = (F*(T_0 - T_R)
            + k_W*A_R/(rho*Cp*V_R) * (T_J - T_R)
            - (k1*c_A*dH_1 + k2*c_B*dH_2 + k3*c_A**2*dH_3) / (rho*Cp))
    dT_J = 1/(m_J*Cp_J) * (Q_C + k_W*A_R*(T_R - T_J))

    x_dot = vertcat(dc_A, dc_B, dT_R, dT_J)


    # System equation:
    x_next = x + x_dot * delta_t
    Model = Function('Model', [x,u,z], [x_next])

    # Defining the cost function as standard quadratic: J = x^T Q x + Δu^T R Δu

    # defining the Q Matrix as diagonal with the same values
    Q = 1
    Q = Q*np.diag(np.ones(nx))

    # defining the reference state
    x_ref = 0.5*np.ones((nx,1))

    #defining the stage cost function
    stage_cost =  (x-x_ref).T@Q@(x-x_ref)  #cost for the control effort is defined in the optimization problem (Optimization.py)
    stage_cost_fcn = Function('stage_cost_fcn',[x,u,z], [stage_cost])

    #defining terminal cost -- same as the stage cost, but for the last predictied state
    terminal_cost = (x-x_ref).T@Q@(x-x_ref)
    terminal_cost_fcn = Function('terminal_cost_fcn',[x], [terminal_cost])

    #System constrains

    #state constrains
    lb_x = 0.2*np.ones((nx,1)) #lower
    

    lb_x = [lb_x]
    lb_x = np.concatenate(lb_x)

    ub_x = 0.8*np.ones((nx,1)) #upper

    ub_x = [ub_x]
    ub_x = np.concatenate(ub_x)

    #input constrains
    lb_u = 0 * np.ones((nu,1))

    lb_u = [lb_u]#lower
    lb_u = np.concatenate(lb_u)

    ub_u = np.ones((nu,1))
    
    ub_u = [ub_u] #upper
    ub_u = np.concatenate(ub_u)

    #algebraic variable constrains (Choose very high and low Values or calculate max and min values that should appear)
    #the algebraic values set as an equality constraint to their function in Optimization.py
    lb_z = -1 * np.ones((nz,1))

    lb_z = [lb_z]#lower
    lb_z = np.concatenate(lb_z)

    ub_z = 1 * np.ones((nz,1))
    
    ub_z = [ub_z] #upper
    ub_z = np.concatenate(ub_z)

    System = {'Model': Model, 'nx': nx, 'nu': nu, 'nz': nz,
              'lb_x':lb_x, 'ub_x': ub_x, 'lb_u': lb_u, 'ub_u': ub_u, 'lb_z': lb_z, 'ub_z': ub_z,
              'stage_cost': stage_cost_fcn, 'terminal_cost': terminal_cost_fcn}
    
    return System