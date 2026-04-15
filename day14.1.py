import matplotlib.pyplot as plt

# First Graph 
plt.bar(["A", "B", "C"], [3, 6, 9])
plt.title("Graph 1")
plt.savefig("graphs/graph1.png")
plt.close()

# Swcond Graph
plt.plot([1, 2, 3], [2, 4, 6])
plt.title("Graph 2")
plt.savefig("graphs/graph2.png")
plt.close()

# Third Graph
plt.pie([30, 40, 30], labels=["X", "Y", "Z"], autopct="%1.1f%%")
plt.title("Graph 3")
plt.savefig("graphs/graph3.png")
plt.close()