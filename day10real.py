
import math, time

# Extremely scuffed minheap implementation based solely on memory
class HeapNode:
    def __init__(self, contents, value):
        self.contents = contents
        self.value = value
        self.left = None
        self.right = None

    def __str__(self):
        return str(self.contents) + " " + str(self.left) + " " + str(self.right)

class MinHeap:
    def __init__(self):
        self.min = None
        self.len = 0

    def insert(self, contents, value):
        #self.min.insert(contents, value)
        self.len += 1
        insertion_node = self.min
        insert_val = value
        insert_contents = contents
        if insertion_node == None:
            self.min = HeapNode(insert_contents, insert_val)
            return
        while True:
            if insert_val < insertion_node.value:
                insertion_node.value, insert_val = insert_val, insertion_node.value
                insertion_node.contents, insert_contents = insert_contents, insertion_node.contents
            if insertion_node.left == None or insertion_node.left.value == None:
                insertion_node.left = HeapNode(insert_contents, insert_val)
                break
            if insertion_node.right == None or insertion_node.right.value == None:
                insertion_node.right = HeapNode(insert_contents, insert_val)
                break
            if insertion_node.left.value < insertion_node.right.value:
                insertion_node = insertion_node.right
            else:
                insertion_node = insertion_node.left

    def pop(self):
        if self.len == 0:
            return None
        self.len -= 1
        to_return = self.min.contents
        if self.len == 0:
            self.min = None
            return to_return
        ntr = self.min
        while True:
            if ntr == None or ((ntr.left == None or ntr.left.contents == None) and (ntr.right == None or ntr.right.contents == None)):
               # if ntr != None:
                    #ntr.contents, ntr.value, ntr.left, ntr.right = None,None,None,None
                break
            if ntr.left == None or ntr.left.contents == None:
                ntr.contents, ntr.value, ntr.left, ntr.right = ntr.right.contents, ntr.right.value, ntr.right.left, ntr.right.right
                ntr = ntr.right
                break
            if ntr.right == None or ntr.right.contents == None:
                ntr.contents, ntr.value, ntr.left, ntr.right = ntr.left.contents, ntr.left.value, ntr.left.left, ntr.left.right                
                ntr = ntr.left
                break
            if ntr.left.value < ntr.right.value:
                ntr.contents, ntr.value = ntr.left.contents, ntr.left.value     
                ntr.left.contents, ntr.left.value = None, None
                ntr = ntr.left
            else:
                ntr.contents, ntr.value = ntr.right.contents, ntr.right.value
                ntr.right.contents, ntr.right.value = None, None
                ntr = ntr.right
        return to_return


CRYSTAL = "#"
ROBOT = "@"
PATH = "."
SHELTER = "S"
transitions = {(1,0), (-1,0), (0,1), (0,-1)}

# represent mazes as state machines to make tracking easier
def build_state_machine(region, robot):
    seen = set()
    stack = [robot]
    state_machine = {}
    while len(stack) > 0:
        cur = stack.pop()
        seen.add(cur)
        i,j = cur
        if region[i][j] == SHELTER:
            end_state = (i,j)
        state_machine[cur] = {}
        for ii,jj in transitions:
            if region[i+ii][j+jj] != CRYSTAL:
                state_machine[cur][(ii,jj)] = (i+ii,j+jj)
                if (i+ii,j+jj) not in seen:
                    stack.append((i+ii,j+jj))
            else:
                # transition back to current state
                state_machine[cur][(ii,jj)] = cur
    return (robot, end_state, state_machine)

def get_all_state_machines(region):
    machines = []
    for i in range(len(region)):
        for j in range(len(region[0])):
            if region[i][j] == ROBOT:
                machines.append(build_state_machine(region, (i,j)))
    return machines


#to be used as A* heuristic
def compute_all_distances_to_shelter(region, shelter, distance_to_shelter):
    # do bfs backwards from end
    distance_to_shelter[shelter] = 0
    queue = [shelter]
    while len(queue) > 0:
        cur = queue.pop(0)
        i,j = cur
        for ii,jj in transitions:
            if region[i+ii][j+jj] == CRYSTAL:
                continue
            if (i+ii,j+jj) not in distance_to_shelter:
                distance_to_shelter[(i+ii,j+jj)] = distance_to_shelter[cur] + 1
                queue.append((i+ii,j+jj))
    return distance_to_shelter


def heuristic(state_tuple, distance_to_shelter):
    return max([distance_to_shelter[s] for s in state_tuple])


# A* using the maximum remaining steps to the finish across constituent mazes
def a_star(robots, shelters, graphs, distance_to_shelter):
    g_score = {}
    f_score = {}
    g_score[robots] = 0
    f_score[robots] = heuristic(robots, distance_to_shelter)
    min_heap = MinHeap()
    open_set = set()
    min_heap.insert(robots, f_score[robots])
    open_set.add(robots)
    
    while min_heap.len > 0:
        cur = min_heap.pop()
        open_set.remove(cur)
        if cur == shelters:
            return g_score[cur]
        for t in transitions:
            new_node = tuple([graphs[n][cur[n]][t] for n in range(len(cur))])
            if g_score[cur] + 1 < g_score.get(new_node, math.inf):
                g_score[new_node] = g_score[cur] + 1
                f_score[new_node] = g_score[new_node]+ heuristic(new_node, distance_to_shelter)
                if new_node not in open_set:
                    min_heap.insert(new_node, f_score[new_node])
                    open_set.add(new_node)

t1 = time.perf_counter()
file = open("day10in.txt", "r")
lines = file.readlines()

p1 = 1
p2 = 1
regions = []
region = []
for line in lines:
    line = line.strip()
    if len(line) == 0:
        regions.append(region)
        region = []
        continue
    region.append(list(line))

regions.append(region)


for region in regions:
    machines = get_all_state_machines(region)
    robots = []
    shelters = []
    graphs = []
    p1_cost = 0
    distance_to_shelter = {}
    for s,e,g in machines:
        distance_to_shelter = compute_all_distances_to_shelter(region, e, distance_to_shelter)
        p1_cost += distance_to_shelter[s]
        robots.append(s)
        shelters.append(e)
        graphs.append(g)

    p1 *= p1_cost
    p2 *= a_star(tuple(robots), tuple(shelters), tuple(graphs), distance_to_shelter)

print("Part 1:", p1)
print("Part 2:", p2)

t2 = time.perf_counter()
print(f"Elapsed: {t2 - t1:.6f} seconds")