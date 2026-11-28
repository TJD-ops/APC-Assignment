import numpy as np
from casadi import *

def Model():
    #defining the time step
    delta_t = 1  #[h]

    ##Defining states and inputs

    #states
    x1 = SX.sym('state1',1,1)  #[-]
    x2 = SX.sym('state2',1,1) #[-]
    x = vertcat(x1,x2)
    nx = x.shape[0]

    #inputs
    u1 = SX.sym('input1',1,1)  #[A]
    u2 = SX.sym('input2', 1, 1)  # [A]
    u = vertcat(u1,u2)
    nu = u.shape[0]

    #Algebraic variable - if other measures than the states and inputs are to be considered in the cost function
    z1 = SX.sym('z1',1,1)  
    z = vertcat(z1)
    nz = z.shape[0]

    # System parameters: Battery system
    # e.g. linear system: x_dot = A@x + B@u; y = C@x

    A = np.matrix('-1 0; 0 -1')
    B = np.matrix('1 0.3; 0.2 1')
    D = np.matrix('1; 1')
    C = np.matrix('0 1')

    #System equation:
    # I would recommend to use full discretization: first explicit Euler --> orthogonal collocation 
    f_x = x + (A@x + B@u)*delta_t

    #for nonlinear systems:
    # x1_next = f1(x,u)
    # x2_next = f2(x,u) ...

    # f_x = vertcat(x1_next, x2_next, ...)

    #System = Function('System',[x,u], [x_next])
    Model = Function('Model', [x,u,z], [f_x])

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