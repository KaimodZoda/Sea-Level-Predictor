import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot

    x = df['Year']
    y = df['CSIRO Adjusted Sea Level']

    fig, ax = plt.subplots(figsize=(10, 8))
    ax.scatter(x, y, label='Original Data')

    # Create first line of best fit
    slope, intercept, r_value, p_value, std_err = linregress(x, y)
    x_future = list(range(int(x.min()), 2051))

    line1_y = [slope * year + intercept for year in x_future]
    ax.plot(x_future, line1_y,
        color='red',
        label=f'Fit (All Data) - Projected Sea Level in 2050: {slope * 2050 + intercept:.2f} inches',
        linewidth=2)

    # Create second line of best fit
    df_recent = df[df['Year'] >= 2000]
    x_recent = df_recent['Year']
    y_recent = df_recent['CSIRO Adjusted Sea Level']

    slope_recent, intercept_recent, r_value_recent, p_value_recent, std_err_recent = linregress(x_recent, y_recent)
    x_recent_future = list(range(2000, 2051))

    line2_y = [slope_recent * year + intercept_recent for year in x_recent_future]
    ax.plot(x_recent_future, line2_y,
        color='green',
        label=f'Fit (Since 2000) - Projected Sea Level in 2050: {slope_recent * 2050 + intercept_recent:.2f} inches',
        linewidth=2)
    # Add labels and title
    ax.set_title('Rise in Sea Level')
    ax.set_xlabel('Year')
    ax.set_ylabel('Sea Level (inches)')
    ax.grid(True, linestyle='--', alpha=0.6)
    
    plt.legend(loc='upper left', fontsize=10)
    plt.tight_layout()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()