import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
from collections import deque
import heapq
import random
from time import sleep

class Node:
    def __init__(self, state, cost, parent=None):
        self.state = state
        self.cost = cost
        self.parent = parent

    def __lt__(self, other):
        return self.cost < other.cost

# Search Algorithms (including BFS and DFS)
def search_with_closed_list(start, goal, graph):
    open_list = [Node(start, 0)]
    closed_list = set()
    
    while open_list:
        current = heapq.heappop(open_list)
        
        if current.state == goal:
            return current.cost
        if current.state in closed_list:
            continue
        closed_list.add(current.state)
        
        for neighbor, cost in graph[current.state]:
            if neighbor not in closed_list:
                heapq.heappush(open_list, Node(neighbor, current.cost + cost, current))
    
    return None

def search_with_open_list(start, goal, graph):
    open_list = [Node(start, 0)]
    
    while open_list:
        current = heapq.heappop(open_list)
        
        if current.state == goal:
            return current.cost
        
        for neighbor, cost in graph[current.state]:
            heapq.heappush(open_list, Node(neighbor, current.cost + cost, current))
    
    return None

def uniform_cost_search(start, goal, graph):
    open_list = [Node(start, 0)]
    cost_so_far = {start: 0}
    
    while open_list:
        current = heapq.heappop(open_list)
        
        if current.state == goal:
            return current.cost
        
        for neighbor, cost in graph[current.state]:
            new_cost = current.cost + cost
            if neighbor not in cost_so_far or new_cost < cost_so_far[neighbor]:
                cost_so_far[neighbor] = new_cost
                heapq.heappush(open_list, Node(neighbor, new_cost, current))
    
    return None

def random_search(start, goal, graph):
    current = start
    steps = 0
    
    while steps < 100:
        if current == goal:
            return steps
        if not graph[current]:
            current = start
            steps = 0
            continue
        
        current = random.choice(graph[current])
        steps += 1
    
    return None

def bfs(start, goal, graph):
    open_list = deque([start])
    parent_map = {start: None}
    
    while open_list:
        current = open_list.popleft()
        
        if current == goal:
            return parent_map
        
        for neighbor, _ in graph[current]:
            if neighbor not in parent_map:
                parent_map[neighbor] = current
                open_list.append(neighbor)
    
    return None

def dfs(start, goal, graph):
    open_list = [start]
    parent_map = {start: None}
    
    while open_list:
        current = open_list.pop()
        
        if current == goal:
            return parent_map
        
        for neighbor, _ in graph[current]:
            if neighbor not in parent_map:
                parent_map[neighbor] = current
                open_list.append(neighbor)
    
    return None

# Visualization Function
def visualize_search(graph, search_result, visited_nodes):
    G = nx.Graph()
    for node, neighbors in graph.items():
        for neighbor, _ in neighbors:
            G.add_edge(node, neighbor)

    pos = nx.spring_layout(G)
    
    plt.figure(figsize=(8, 6))
    
    # Draw nodes and edges
    nx.draw_networkx_edges(G, pos, alpha=0.5)
    nx.draw_networkx_labels(G, pos)
    nx.draw_networkx_nodes(G, pos, node_size=500, node_color='lightblue')

    # Highlight the visited nodes
    nx.draw_networkx_nodes(G, pos, nodelist=visited_nodes, node_size=700, node_color='yellow')
    
    # Display the result and animate the process
    if search_result is not None:
        st.success(f"Goal reached with cost: {search_result}")
    else:
        st.error("Goal not reachable")

    st.pyplot(plt)
    sleep(1)  # Simulate animation step-by-step

# Streamlit UI
def main():
    graph = {
        0: [(1, 2), (2, 4)],
        1: [(3, 5)],
        2: [(3, 1)],
        3: [(4, 3)],
    }
    
    st.title("Search Algorithm Visualization")
    
    algorithm = st.selectbox("Select Algorithm", [
        "Closed List Search", "Open List Search", "Uniform Cost Search", 
        "Random Search", "BFS", "DFS"])
    
    start = st.number_input("Enter start node", min_value=0, max_value=4, value=0)
    goal = st.number_input("Enter goal node", min_value=0, max_value=4, value=4)
    
    if st.button("Run Search"):
        visited_nodes = []
        search_result = None
        
        if algorithm == "Closed List Search":
            search_result = search_with_closed_list(start, goal, graph)
        elif algorithm == "Open List Search":
            search_result = search_with_open_list(start, goal, graph)
        elif algorithm == "Uniform Cost Search":
            search_result = uniform_cost_search(start, goal, graph)
        elif algorithm == "Random Search":
            search_result = random_search(start, goal, graph)
        elif algorithm == "BFS":
            search_result = bfs(start, goal, graph)
        elif algorithm == "DFS":
            search_result = dfs(start, goal, graph)
        
        visualize_search(graph, search_result, visited_nodes)

if __name__ == "__main__":
    main()
