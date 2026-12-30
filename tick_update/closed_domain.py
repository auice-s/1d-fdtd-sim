"""
This file includes code that updates the grid by one tick, including the possibility of applying an additive source, that assumes that the boundary node's field on the left (electric field) and on the right (magnetic field) always equals zero. That can be compared to a situation in which material around the observed area is a perfect electric conductor on the left and perfect magnetic conductor on the right. 
"""
import pandas as pd
import math

def tick_update_e(grid : pd.DataFrame, d_time : float, d_space : float, permittivity : float):
  """
  calculates values of electric field vectors half-tick later then the current state, based on the current state of the magnetic field. Returns DataFrame with results.
  """

  
  grid_new=grid.copy()
  for i in range(grid.shape[1]):

    if not i == 0:
      grid_new.loc["e_y",i]-=((d_time)/(d_space*permittivity))*(grid_new.loc["h_z",i]-grid_new.loc["h_z",i-1])

    else:

      grid_new.loc["e_y",i]=0


  return grid_new

def tick_update_h(grid : pd.DataFrame, d_time : float, d_space : float, permeability : float):
  """
  calculates values of magnetic field vectors half-tick later then the current state, based on the current state of the electric field. Returns DataFrame with results.
  """
  
  grid_new=grid.copy()

  for i in range(grid.shape[1]):

    if not i == grid_new.columns[-1]:
      grid_new.loc["h_z",i]-=((d_time)/(d_space*permeability))*(grid_new.loc["e_y",i+1]-grid_new.loc["e_y",i])

    else:
      grid_new.loc["h_z",i]=0

  return(grid_new)

def tick_source_e(grid : pd.DataFrame, node : int, func, current_tick):
  """
  simulates a source of electric field by adding a value provided by [func] based on the current tick to the value of electric vector in the provided node. Returns the changed DataFrame.  
  """
  grid_new=grid.copy()
  grid_new.loc["e_y",node]+=func(current_tick)
  return grid_new

def tick_update(grid : pd.DataFrame, d_time : float, d_space : float, permittivity : float, permeability : float,source_exists : bool, source_node : int, source_func, tick_current):
  """
  takes a dataframe with the current state of the grid and returns a dataframe that has been progressed by a full tick.
  """
  grid_new=grid.copy()
  if source_exists:
    grid_new=tick_source_e(grid_new,source_node,source_func,tick_current)
  grid_new=tick_update_e(grid_new,d_time,d_space,permittivity)
  grid_new=tick_update_h(grid_new,d_time,d_space,permeability)
  return grid_new
