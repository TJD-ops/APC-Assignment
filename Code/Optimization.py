from casadi import *
from Model import *
import numpy as np
import matplotlib
matplotlib.use('TkAgg')

def Opitmization_prob(N, System):
    #Stacked
    X = SX.sym('X', (N+1)*System['nx'],1) #(x1, x2)
    U = SX.sym('U', (N+1)*System['nu'],1) #(u1, u2)
    Z = SX.sym('Z', (N)*System['nz'],1) #(z1)
    #Initialize the variables
    J = 0
    #box constraints of the states and inputs
    lb_X = []
    ub_X = []
    lb_U = []
    ub_U = []
    lb_Z = []
    ub_Z = []
    #constraint functions
    g = []
    lb_g = []
    ub_g = []

    #setting the first inputs as the previous input
    u_prev = U[:System['nu']] # this value will be the last input made to the system 
    lb_U.append(System['lb_u'])
    ub_U.append(System['ub_u'])

    #preparing the prediction horizon and setting up the cost function
    for k in range(N):
        x_k = X[k*System['nx']:(k+1)*System['nx'],:]
        x_k_next = X[(k+1)*System['nx']:(k+2)*System['nx'],:]
        u_k = U[(k+1)*System['nu']:(k+2)*System['nu'],:] # starts at (k+1) due to u_prev occupying U[0:nu]
        z_k = Z[k*System['nz']:(k+1)*System['nz'],:]

        u_diff = fabs(u_k - u_prev)

        R = 10
        R = R * np.diag(np.ones(System['nu']))

        J += System['stage_cost'](x_k,u_k,z_k) + u_diff.T@R@u_diff #P_pv,P_wind,P_bat_tot_ch,P_fuel, P_bat_tot_dis,P_elect, P_load

        u_prev = u_k

        x_k_next_calc = System['Model'](x_k, u_k, z_k).reshape((System['nx'],1))

        #equality constraint ensuring system dynamics
        g.append(x_k_next - x_k_next_calc)
        lb_g.append(np.zeros((System['nx'], 1)))
        ub_g.append(np.zeros((System['nx'], 1)))

        #equality constraint setting the algebraic variable
        # g.append()

        lb_X.append(System['lb_x'])
        ub_X.append(System['ub_x'])
        lb_U.append(System['lb_u'])
        ub_U.append(System['ub_u'])
        lb_Z.append(System['lb_z'])
        ub_Z.append(System['ub_z'])

    x_terminal = X[N*System['nx']:(N+1)*System['nx'],:]
    J += System['terminal_cost'](x_terminal)
    lb_X.append(System['lb_x'])
    ub_X.append(System['ub_x'])

    #creating the solver for the optimization problem
    lbx = vertcat(*lb_X , *lb_U, *lb_Z)
    ubx = vertcat(*ub_X, *ub_U, *ub_Z)

    inp_x = vertcat(X,U,Z)
    g = vertcat(*g)
    lbg = vertcat(*lb_g)
    ubg = vertcat(*ub_g)

    prob ={'x': inp_x, 'f': J, 'g':g}
    #solver = nlpsol('solver', 'bonmin', prob, {"discrete" : discrete})
    solver = nlpsol('solver', 'ipopt', prob)

    return solver, lbx, ubx, lbg, ubg