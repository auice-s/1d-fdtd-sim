import tick_update as update
import matplotlib.pyplot as plt
import math
import pandas as pd


## 
nodes = 50 # rand
ticks = 50 # rand
dif_time=1 # losowa liczba
dif_space=1 # losowa liczba

permeability_0 = 4*(math.pi)*(10**(-7)) # prozni
permeability = permeability_0*1 # przenikalność magnetyczna, mu

permittivity_0 = 1 # prozni
permittivity = permittivity_0 * 1 # przenikalność elektryczna, epsilon

impedance_0 = math.sqrt(permeability_0/permittivity_0) # eta_0

S_c=1

# żeby nie szlo do inf trzeba spelnic rownanie odpowwiednie (patrz strona 7 -> doczytac)
dif_time=impedance_0*permittivity_0*S_c*dif_space

# creating the dataframe
grid=pd.DataFrame(data={
    "e_y": [0.]*nodes,
    "h_z": [0.]*nodes,
}).transpose()

# providing the starting state
grid.loc["h_z",1]=1
grid.loc["h_z",2]=2

# going through 20*8=160 ticks of simulation (without an additive source) and plotting the results
fig,axs=plt.subplots(20,1)
for j in range(20):
  for i in range(8):
    grid=update.tick_update_e(grid,dif_time,dif_space,permeability)
    grid=update.tick_update_h(grid,dif_time,dif_space,permittivity)
  axs[j].plot(grid.loc["e_y"])
plt.show()
