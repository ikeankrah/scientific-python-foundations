# Plot functions

Plots four mathematical functions, sin(x), cos(x), x² and eˣ, each on its own graph, and saves every graph as a PNG image. Each graph has axis labels, a title and a grid.

## How to run

Install the required packages, then run the script:

pip install -r requirements.txt  
python plot_functions.py  
This creates sin.png, cos.png, square.png and exp.png in the same folder.

## How it works

- np.linspace creates the x-values, and NumPy calculates the y-values for every x at once.
- One function, plot_function(func, x, title, ylabel, filename), draws and saves a graph for any function it is given, so the plotting code is written only once.
- The script calls it four times, with np.sin, np.cos, square and np.exp.

## Output

![Sine function](sin.png)
![Cosine function](cos.png)
![Square function](square.png)
![Exponential function](exp.png)

## What I learned

### NumPy

- np.linspace(start, stop, num) gives num evenly spaced points and includes the stop value. More points make a smoother curve, so I used 200.
- Functions like np.sin, np.cos and np.exp, and operations like x ** 2, are applied to every value in an array at once, with no loop.
- np.sin and np.cos use radians, so one full wave runs from 0 to 2π.

### Passing a function as an argument

- A function can be given to another function as an argument. In plot_function(np.sin, x_trig, ...), np.sin is written without brackets and separated from the other arguments by commas, because I am passing the function itself and not calling it.
- Inside plot_function, func(x) is the line that actually calls it.

### Matplotlib

- plt.figure() starts a fresh, empty graph and plt.close() closes it. Without these two lines, every plot is drawn on the same figure, so the four graphs end up combined into one messy picture.
- plt.grid(True) adds grid lines, which make values easier to read from the graph.
- plt.savefig(filename, dpi=300, bbox_inches="tight") saves the graph as an image. dpi=300 gives a sharp, print-quality picture, and bbox_inches="tight" trims the empty border so labels are not cut off.
- plt.savefig must come before plt.close() or plt.show(), because the figure is cleared afterwards and the saved image could be blank.