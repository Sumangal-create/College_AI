graph={
    'A':['B','C'],
    'B':['D','P'],
    'C':['Q','R'],
    'D':['E','F'],
    'Q':['L','M'],
    'R':[],
    'P':[],
    'L':[],
    'M':[],
    'E':[],
    'F':[]
}

h={
    'A':1,
    'B':2,
    'C':3,
    'D':4,
    'E':4,
    'F':0,
    'P':6,
    'Q':3,
    'R':6,
    'L':8,
    'M':7
}

source='A'
goal='F'

open_list=[source]
visited=[]
parent={}

while open_list:
    current=min(open_list,key=lambda node: h[node])
    open_list.remove(current)
    visited.append(current)

    print(f"Open List: {open_list}")

    if current==goal:
        break

    for node in graph[current]:
        if node not in visited and node not in open_list:
            open_list.append[node]
            parent[node]=current

    open_list.sort(key=lambda node: h[node])

path=[]
node=goal

while node!=goal:
    path.append(node)
    node=parent[node]

path.append(source)
path.reverse()

print(f"Path ->".join(path))