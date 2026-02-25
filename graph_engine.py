import networkx as nx
import matplotlib.pyplot as plt
import os

def generate_graph(username):
    G = nx.Graph()

    platforms = ["GitHub", "LinkedIn", "Twitter"]

    G.add_node(username)

    for platform in platforms:
        G.add_node(platform)
        G.add_edge(username, platform)

    if not os.path.exists("static"):
        os.makedirs("static")

    plt.figure()
    nx.draw(G, with_labels=True)
    plt.savefig("static/graph.png")
    plt.close()