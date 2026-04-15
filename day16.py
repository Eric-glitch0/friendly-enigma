import matplotlib.pyplot as plt

# Line Graph
x = [1, 2, 3, 4, 5]
y = [2, 4, 6, 8, 10]

plt.plot(x, y, marker='o')
plt.title("Line Graph Example")
plt.xlabel("x-axis")
plt.ylabel("y-axis")
plt.savefig("line_graph.png")
plt.close()

with open("line_graph_data.txt", "w") as f:
    f.write("X values: " + str(x) + "\n")
    f.write("Y values: " + str(y) + "\n")

# Bar Graph 

categories = ["A", "B", "C", "D"]
values = [5, 7, 4, 9]

plt.bar(categories, values)
plt.title("Bar Graph Example")
plt.savefig("bar_graph.png")
plt.close()

with open("bar_graph_data.txt", "w") as f:
    f.write("Categories: " + str(categories) + "\n")
    f.write("Values: " + str(values) + "\n")

# LOG FILE

with open("graph_log.txt", "a") as log:
    log.write("Line graph saved as line_graph.png\n")
    log.write("Bar graph saved as bar_graph.png\n")

# LOG CONTENT
with open("graph_log.txt", "r") as log:
    print("Log File Content:")
    print(log.read())
    