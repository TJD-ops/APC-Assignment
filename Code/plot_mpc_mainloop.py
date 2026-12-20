import numpy as np
import matplotlib

matplotlib.use('TkAgg')
import matplotlib.pyplot as plt
import random
from casadi import *
#from matplotlib import rcParams

def plot_init(N_sim, N, System):
    plt.ion()
    #rcParams['text.usetex'] = True

    nr_plots = 3
    
    fig, ax = plt.subplots(nr_plots, 1, figsize=(10, 8), sharex=True)
    #t = np.arange(N_sim)
    t = np.arange(N_sim+N+1)
    kwargs = {'linestyle': '--'}

    j = 0

    # states
    lines_x = []
    lines_x_pred = []
    states = ['c_A','c_B','T_R','T_J']
    for k in range(System['nx']):
        line, = ax[j].plot(t, np.full(N_sim+N+1, np.nan), label = states[k])
        lines_x.append(line)

        line_pred, = ax[j].plot(t, np.full(N_sim + N + 1, np.nan), **kwargs, color = line.get_color())
        lines_x_pred.append(line_pred)

    j+= 1

    #control inputs
    lines_u = []
    lines_u_pred = []
    inputs = ['F','Q_C']

    for k in range(System['nu']):
        line, = ax[j].step(t, np.full(N_sim+N+1, np.nan), label = inputs[k])
        lines_u.append(line)

        line_pred, = ax[j].step(t, np.full(N_sim + N + 1, np.nan), **kwargs, color = line.get_color())
        lines_u_pred.append(line_pred)

    j += 1

    
    #closed-loop cost
    line_J, = ax[j].plot(t, np.full(N_sim + N + 1, np.nan), label='closed-loop cost')
    j += 1

    # algebraic states - use them if they are of interest --> z_plot = True
    z_plot = False

    if z_plot:
        lines_z = []
        lines_z_pred = []
        z = ['z1']
        for k in range(System['nz']):
            line, = ax[j].plot(t, np.full(N_sim + N + 1, np.nan), label=z[k])
            lines_z.append(line)

            line_pred, = ax[j].plot(t, np.full(N_sim + N + 1, np.nan), **kwargs, color=line.get_color())
            lines_z_pred.append(line_pred)
        j += 1
    else: #dummy values if the algebraic states are not plottet
        lines_z = [1]
        lines_z_pred = [1]

    for i in range(j): 
        ax[i].legend()

    fig.tight_layout()

    ax[0].set_ylabel('states [-]')
    ax[1].set_ylabel('control input')
    ax[2].set_ylabel('closed-loop cost [-]')
    
    ax[j-1].set_xlabel('symulation time step')

    lines = {'lines_x': lines_x, 'lines_x_pred': lines_x_pred, 'lines_u': lines_u, 'lines_u_pred': lines_u_pred,
             'lines_z': lines_z, 'lines_z_pred': lines_z_pred, 'line_J': line_J, 'ax': ax, 'z_plot': z_plot}

    return lines

def plot_update(lines, System, results, prediction, N, i):
    for k in range(System['nx']):
        y = lines['lines_x'][k].get_ydata()
        y[i] = results['res_x'][k, i]
        lines['lines_x'][k].set_ydata(y)

    for k in range(System['nx']):
        y = lines['lines_x_pred'][k].get_ydata()
        y[i:i+N+1] = prediction['x_pred'][:,k]
        y[:i] = np.full(i, np.nan)
        lines['lines_x_pred'][k].set_ydata(y)

    for k in range(System['nu']):
        y = lines['lines_u_pred'][k].get_ydata()
        y[i:i+N] = prediction['u_pred'][:,k]
        y[:i] = np.full(i, np.nan)
        lines['lines_u_pred'][k].set_ydata(y)

    for k in range(System['nu']):
        y = lines['lines_u'][k].get_ydata()
        y[i] = results['res_u'][k, i]
        lines['lines_u'][k].set_ydata(y)

    if lines['z_plot']:
        for k in range(System['nz']):
            y = lines['lines_z'][k].get_ydata()
            y[i] = results['res_z'][k,i]
            lines['lines_z'][k].set_ydata(y)

        for k in range(System['nz']):
            y = lines['lines_z_pred'][k].get_ydata()
            y[i:i+N] = prediction['z_pred'][:,k]
            y[:i] = np.full(i, np.nan)
            lines['lines_z_pred'][k].set_ydata(y)

    y = lines['line_J'].get_ydata()
    y[i] = results['res_J'][i]
    lines['line_J'].set_ydata(y)

    for a in lines['ax'].flatten():
        a.relim()
        a.autoscale_view()

    plt.pause(0.1)