# Import graphing packages
import matplotlib.pyplot as plt
import numpy as np

#Define the definitely operator as square
def defin(x):
    return x**2
    
#Define the borderline operator as not defintely...
def bord_min(x):
    return min(1-defin(x), 1-defin(1-x)) 
    
#Define the borderline operator independently
def bord(x):
    return 1 - 4*(x-.5)**2

#Define the function which plots the values  
def plot_values(*args):
    plt.clf()
    xcoord=[]
    ycoord=[]

    for x in np.linspace(0,1,1000):
        y = None
        for exp in args[::-1]:
            if y == None:
                y = exp(x)
            else:
                y = exp(y) 
        xcoord.append(x)
        ycoord.append(y)
    
    plt.ylim(0,1.02)
    plt.plot(xcoord,ycoord)
    plt.show()

#Plot the values for the expression of your choice. 
# To plot 'definitely' use plot_values(defin)
# To plot 'borderline' use plot_values(bord_min) or plot_values(bord)
# To plot 'defintely borderline' use: 
## plot_values(defin, bord_min) to plot for definition 1 of borderline
## plot_values(defin, bord_min) to plot for definition 2 of borderline

plot_values(defin, bord_min)

