from pyscript import display, document
import numpy as np #np is the alias
import matplotlib.pyplot as plt #plt is the alias

def sample_numpy(e):
    document.getElementById('output').innerHTML = " "


    apples = np.array(['Mon', 'Tues', 'Wed', 'Thurs', 'Fri', 'Sat', 'Sun'])
    sold_apples = np.array([6, 5, 3, 4, 5, 7, 6])
    sample_graph = plt.plot(apples, sold_apples)
    plt.show(sample_graph)

plt.title("Apples Sold")  # adding the graph title
plt.xlabel("Days")  # adding the x label
plt.ylabel("Number of Apples")  # adding the y label