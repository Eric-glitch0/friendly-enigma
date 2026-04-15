# Day 14: Data Visualization with Matplotlib
import matplotlib.pyplot as plt

# Data for plotting
x = [1, 2, 3, 4, 5]
y1 = [2, 4, 6, 8, 10]
y2 = [1, 4, 9, 16, 25]

# Plot first line graph
plt.plot(x, y1, label="y = 2x")
plt.plot(x, y2, label="y = x^2")
plt.title("Line Graph Example")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.legend()

# Save line graph
plt.savefig("graphs/line_graphs.png")
plt.close() # close the figure so the next on starts fresh

# Bar graph example
x_label = ["A", "B", "C", "D"]
values = [3, 7, 5, 10]

plt.bar(x_label, values)
plt.title("Bar Graph Example")
plt.xlabel("Categories")
plt.ylabel("Values")

plt.savefig("graphs/bar_graph.png")
plt.close()

# Pie chart example
sizes = [30, 25, 20, 25]
labels = ["Apples", "Bananas", "Cherries", "Dates"]

plt.pie(sizes, labels=labels, autopct="%1.1f%%")
plt.title("Pie Chart Example")

plt.savefig("graphs/pie_chart.png")
plt.close()
