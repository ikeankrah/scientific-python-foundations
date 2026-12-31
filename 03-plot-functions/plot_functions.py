from matplotlib import pyplot as plt
import numpy as np

# This is a function with 5 parameters.
# func is the parameter for the functions, x is for the x-values,
# title is for the title of the plot and filename is for the
# name of the file created containing the plot.
def plot_function(func, x, title, ylabel, filename):
    # Defines the y-values as a function of x-values
    y = func(x)
    # Creates a new blank figure that can hold one or more plots
    plt.figure()
    plt.plot(x, y)
    plt.xlabel("x")
    plt.ylabel(ylabel)
    plt.title(title)
    plt.grid(True)
    plt.savefig(filename, dpi=300, bbox_inches='tight')
    # closes the currently active figure
    plt.close()

def square(x):
    return x**2

# Generated and defined x-values
x_trig = np.linspace(0, 2 * np.pi, 200)
x_poly = np.linspace(-5, 5, 200)
x_exp = np.linspace(0, 5, 200)

# This is a function that has no parameter but contains a function
# that is called multiply times.
def run_plot():
    plot_function(np.sin, x_trig, "Sine function", "sin(x)", "sin.png")
    plot_function(np.cos, x_trig, "Cosine function", "cos(x)", "cos.png")
    plot_function(square, x_poly, "Square function", "x^2", "square.png")
    plot_function(np.exp, x_exp, "Exponential function", "e^x", "exp.png")

# This means only generate and save the four PNG charts (sin.png, cos.png, square.png,
# exp.png) if you run this file directly, and not if another python file imports it.
# Importing the file gives you access to every function in this file except run_plot().
if __name__ == "__main__":
    run_plot()



