import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress
import numpy as np
def draw_plot():
    # Read data from file

    df = pd.read_csv('epa-sea-level.csv')


    # Create scatter plot

    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']

    fig ,ax = plt.subplots()
    plt.scatter(x,y)


    # Create first line of best fit

    res = linregress(x,y)
    x_pred = np.arange(1880,2051)
    y_pred = res.slope * x_pred + res.intercept
    plt.plot(x_pred,y_pred , color = 'red')


    # Create second line of best fit

    SecDef = df.loc[df['Year'] >= 2000]
    N_X  = SecDef['Year']
    N_Y = SecDef['CSIRO Adjusted Sea Level']
    res2 = linregress(N_X,N_Y)
    N_XPred = np.arange(2000,2051)
    N_YPred = res2.slope * N_XPred + res2.intercept
    plt.plot(N_XPred,N_YPred, 'green')


    # Add labels and title

    ax.set_xlabel("Year")
    ax.set_ylabel("Sea Level (inches)")
    ax.set_title('Rise in Sea Level')

    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()