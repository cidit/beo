
from matplotlib import pyplot as plt
import numpy as np

GRAVITY = 9.81 # m/s^2


def trajectory(
    initial_pos: np.ndarray, # vector in meters
    instant_velocity: np.ndarray, # vector in meters per second
    ) -> None:                               
    """
    crée un tableau matplotlib qui montre la trajectoire de l'objet jusqu'a ce qu'il touche le sol.
    """
    NUM_OF_SAMPLES = 100
    
    # must figure out how to describe a parabola using a tangent and the rate of change
    # first, figure out height over time
    # then find height according to position?
    
    STUDY_PERIOD = 1 # seconds
    x = np.linspace(0, STUDY_PERIOD, NUM_OF_SAMPLES) # height over time
    
    # dont know if 5 is a long enough distance, have to calculate the end position
    # x = np.linspace(initial_pos[0], initial_pos[0]+5, NUM_OF_SAMPLES) # height over horizontal position
    
    # the tangent following the initial velocity
    y = x*instant_velocity[1]/instant_velocity[0] + initial_pos[1]
    
    g = y -GRAVITY*x**2
    
    d = x*instant_velocity[0]
    
    _fig = plt.figure(figsize=(4, 6))
    # plt.plot(x, y)
    # plt.plot(x, g)
    # plt.xlabel("time (s)")
    
    g = g[g>=0]
    
    plt.plot(d[:len(g)], g)
    plt.xlabel("distance (m)")
    
    plt.ylabel("height (m)")
    plt.show()


trajectory(initial_pos=np.array((5, 4)), 
           instant_velocity=np.array((2, 10)),)
