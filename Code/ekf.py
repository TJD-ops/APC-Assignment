import numpy as np
import matplotlib.pyplot as plt
from casadi import *
from model import Model

# Modell laden und symbolische Variablen

System = Model()          
nx = System['nx']         
nu = System['nu']         
nz = System['nz']         

# Platzhalter für CasADI
x = SX.sym('x', nx, 1)
u = SX.sym('u', nu, 1)
z = SX.sym('z', nz, 1)


cA0_nom = 5.1 # mol/L


# Systemgleichung
x_next = System['Model'](x, u, z)
system = Function('system', [x, u, z], [x_next])

# Messgleichung
y = vertcat(x[2], x[3])
ny = y.shape[0]    
measurement = Function('measurement', [x], [y])

# Jacobi Matrizen 
A_fun = Function('A_fun', [x, u, z], [jacobian(x_next, x)])
C_fun = Function('C_fun', [x], [jacobian(y, x)])


#%%  EKF-Schritte
def ekf_correction(x_hat_minus, P_minus, y_meas, R):
    """
    Korrekturschritt: Die Vorhersage x_hat_minus wird mit der Messung y_meas
    verbessert.
    Eingabe:  x_hat_minus (nx,1)  vorhergesagter Zustand x_k^-
              P_minus     (nx,nx) vorhergesagte Kovarianz P_k^-
              y_meas      (ny,1)  gemessene Temperaturen
              R           (ny,ny) Kovarianz des Messrauschens
    Ausgabe:  x_hat (nx,1), P (nx,nx)  korrigierte Schaetzung und Kovarianz
    """
    C = C_fun(x_hat_minus).full()                        

    # Kalman-Verstaerkung
    S = C @ P_minus @ C.T + R                           
    L = P_minus @ C.T @ np.linalg.inv(S)

    # Innovation = Messung minus das was das Modell als Messung erwartet
    innovation = y_meas - measurement(x_hat_minus).full()

    # Schaetzung korrigieren
    x_hat = x_hat_minus + L @ innovation

    P = (np.eye(len(x_hat)) - L @ C) @ P_minus
    return x_hat, P


def ekf_prediction(x_hat, P, u_k, Q, z_k):
    """
    Vorhersageschritt: Mit dem Modell einen Schritt in die Zukunft rechnen.
    Eingabe:  x_hat (nx,1), P (nx,nx)  aktuelle (korrigierte) Schaetzung
              u_k   (nu,1)             angelegter Eingang
              Q     (nx,nx)            Kovarianz des Prozessrauschens
              z_k   (nz,1)             angenommene Stoergroesse (cA0)
    Ausgabe:  x_hat_minus, P_minus     Vorhersage fuer k+1
    """
    A = A_fun(x_hat, u_k, z_k).full()                 
    x_hat_minus = system(x_hat, u_k, z_k).full()        
    P_minus = A @ P @ A.T + Q                       
    return x_hat_minus, P_minus


#%%Tuning 
# R: Messrauschen (aus der Aufgabe)
sigma_y = 0.5
R = np.diag([sigma_y**2, sigma_y**2])

# Q: Prozessrauschen = wie sehr misstrauen wir dem Modell pro Schritt?
#groesser - EKF folgt den Messungen schneller, Schaetzung wird unruhiger
#kleiner - Schaetzung glatter, reagiert aber langsamer
Q = np.diag([1e-4, 1e-4, 1e-2, 1e-2]) # [cA, cB, thetaR, thetaJ]

# P0: Unsicherheit der Startschaetzung (gross = "wir wissen es nicht genau")
P0 = np.diag([0.5, 0.5, 1.0, 1.0])




