import numpy as np
import matplotlib.pyplot as plt

Vth = 2.5       
Rth = 220     

RL = np.arange(1, 501, 1) #valores para r da carga

P = (Vth**2 * RL) / (Rth + RL)**2 #pot carga

indice_max = np.argmax(P) #index do maior valor de P

RL_max = RL[indice_max]
P_max = P[indice_max]


#print(f"Resistência de carga para máxima potência: {RL_max:.2f} Ω")
#print(f"Potência máxima: {P_max:.4f} W")

plt.plot(RL, P, label="Potência na carga")

plt.scatter(RL_max, P_max, color="red", zorder=5, label=f"Máximo: RL = {RL_max:.1f} Ω") #ponto máximo

plt.xlabel("Resistência de carga (Ω)")
plt.ylabel("Potência na carga (W)")
plt.title("Máxima transferência de potência")
plt.grid()
plt.legend()
plt.show()