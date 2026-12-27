# Algorithms: A Study Book

This is Book 3 of a five-book series. It covers recursion, searching, sorting, shortest paths, spanning trees and dynamic programming, with tested Python code.

## How to use this book

Read Book 2 on data structures first, because these algorithms use stacks, queues, heaps and graphs. Trace each algorithm on paper before running it. The topics follow three Tech With Tim videos. The explanations, examples and exercises were written for this book, and the code is in Python although the first video uses JavaScript.

| Video | Length | Chapters |
| --- | --- | --- |
| [Famous Computer Science Algorithms](https://www.youtube.com/watch?v=fKcfaAPyPUQ) | 2 h 34 min | 1 to 6, 8 and 9 |
| [Sorting Algorithm Visualizer](https://www.youtube.com/watch?v=twRidO-_vqQ) | 1 h 16 min | 4 |
| [A* Pathfinding Visualization](https://www.youtube.com/watch?v=JtiK0DOeI4A) | 1 h 33 min | 7 |

## Chapter 1: Recursion

Video: [1:20](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=80s)

A recursive function solves a problem by calling itself on a smaller version. It needs two parts:

- **Base case:** the version small enough to answer directly.
- **Recursive case:** a step that moves closer to the base case.

```python
def factorial(n):
    if n <= 1:                       # base case
        return 1
    return n * factorial(n - 1)      # recursive case

print(factorial(5))   # 120
```

Python remembers each unfinished call on the call stack. Four calls wait while `factorial(1)` finishes, then the answers come back in reverse:

```
factorial(5) = 5 * factorial(4)
                   4 * factorial(3)
                       3 * factorial(2)
                           2 * factorial(1)
                               1
```

Without a base case the calls never stop, and Python raises a `RecursionError`.

### Repeated work

Each Fibonacci number is the sum of the two before it. The direct version recalculates the same values again and again. Memoisation stores each answer the first time.

```python
calls = 0

def fib_slow(n):
    global calls
    calls += 1
    return n if n < 2 else fib_slow(n - 1) + fib_slow(n - 2)

def fib_fast(n, memo=None):
    memo = {} if memo is None else memo
    if n < 2:
        return n
    if n not in memo:
        memo[n] = fib_fast(n - 1, memo) + fib_fast(n - 2, memo)
    return memo[n]

print(fib_slow(20), calls)   # 6765 21891
print(fib_fast(20))          # 6765
```

The slow version made 21,891 calls for the twentieth number. Its cost grows exponentially. The memoised version is O(n).

### Exercises

1. What happens if you remove the base case from `factorial`?
2. Write a recursive function that adds up a list.
3. Why is `fib_fast(50)` instant while `fib_slow(50)` is not?

## Chapter 2: Linear and binary search

Video: [31:56](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=1916s)

Linear search checks items one by one and works on any list in O(n). Binary search needs a sorted list. It looks at the middle and throws away the half that cannot contain the target.

```python
def binary_search(items, target):
    low, high = 0, len(items) - 1
    while low <= high:
        middle = (low + high) // 2
        if items[middle] == target:
            return middle
        if items[middle] < target:
            low = middle + 1
        else:
            high = middle - 1
    return -1

data = [2, 5, 8, 12, 16, 23, 38]
print(binary_search(data, 23))   # 5
print(binary_search(data, 7))    # -1
```

Looking for 23:

| Step | low | high | middle | Value | Action |
| --- | --- | --- | --- | --- | --- |
| 1 | 0 | 6 | 3 | 12 | Too small, go right |
| 2 | 4 | 6 | 5 | 23 | Found |

Each step halves what is left, so the cost is O(log n). A million items need at most 20 steps.

Two mistakes are common: writing `low < high`, which misses a one-item range, and moving to `middle` instead of `middle + 1`, which can loop forever.

### Exercises

1. Why must the list be sorted?
2. How many steps at most for 1,000 items?
3. You will search an unsorted list once. Should you sort it first?

## Chapter 3: Searching a maze with BFS and DFS

Video: [38:30](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=2310s)

A maze is a graph in disguise. Each open cell is a vertex, and neighbouring open cells are joined by edges.

- **Breadth-first search (BFS)** uses a queue and spreads out evenly, so the first route it finds has the fewest steps.
- **Depth-first search (DFS)** uses a stack and follows one route until it is stuck. It finds a route, not always the shortest.

```python
from collections import deque

def solve(maze, start, goal, breadth_first=True):
    waiting, came_from = deque([start]), {start: None}
    while waiting:
        cell = waiting.popleft() if breadth_first else waiting.pop()
        if cell == goal:
            path = []
            while cell:
                path.append(cell)
                cell = came_from[cell]
            return path[::-1]
        r, c = cell
        for nr, nc in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            inside = 0 <= nr < len(maze) and 0 <= nc < len(maze[0])
            if inside and maze[nr][nc] != "#" and (nr, nc) not in came_from:
                came_from[(nr, nc)] = cell
                waiting.append((nr, nc))
    return None

maze = ["....",
        ".##.",
        "....",
        ".#.."]
print(len(solve(maze, (0, 0), (0, 3))) - 1)                        # 3
print(len(solve(maze, (0, 0), (0, 3), breadth_first=False)) >= 4)  # True
```

One line changes between the two algorithms: which end you take from. The `came_from` dictionary does two jobs. It marks visited cells, so you never go round in circles, and it lets you rebuild the route backwards.

Both cost O(V + E).

### Exercises

1. Which would you use for the fewest moves out of a maze?
2. What goes wrong without a record of visited cells?
3. Why does the path need reversing at the end?

## Chapter 4: Simple sorts, and watching them work

Video: [1:08:41](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=4121s) and the visualizer at [45:06](https://www.youtube.com/watch?v=twRidO-_vqQ&t=2706s)

Two properties describe any sorting algorithm:

- **Stable:** items that compare equal keep their original order. This matters when you sort by name and then by department.
- **In place:** it rearranges the original list and needs almost no extra memory.

| Sort | Idea | Best case | Worst case | Stable |
| --- | --- | --- | --- | --- |
| Selection | Find the smallest remaining item and move it to the front | O(n²) | O(n²) | No |
| Bubble | Swap neighbours that are out of order, so the largest rises to the end | O(n) with early exit | O(n²) | Yes |
| Insertion | Insert each item into its place in the sorted part | O(n) | O(n²) | Yes |

```python
def bubble_sort(a):
    for end in range(len(a) - 1, 0, -1):
        swapped = False
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                swapped = True
        if not swapped:            # already sorted
            break
    return a

def insertion_sort(a):
    for i in range(1, len(a)):
        value, j = a[i], i
        while j > 0 and a[j - 1] > value:
            a[j] = a[j - 1]
            j -= 1
        a[j] = value
    return a

print(bubble_sort([4, 6, 1, 2, 3, 9]))      # [1, 2, 3, 4, 6, 9]
print(insertion_sort([4, 6, 1, 2, 3, 9]))   # [1, 2, 3, 4, 6, 9]
```

Insertion sort is worth remembering. It is quick on short or nearly sorted lists.

### The visualizer project

The visualizer draws each number as a bar and shows the swaps as they happen. The problem is that a normal sort finishes before the screen can update. A generator solves it: `yield` pauses the function after each swap, and the main loop asks for the next step once per frame.

```python
def bubble_steps(a):
    for end in range(len(a) - 1, 0, -1):
        for i in range(end):
            if a[i] > a[i + 1]:
                a[i], a[i + 1] = a[i + 1], a[i]
                yield i, i + 1          # pause here, draw, then carry on

numbers = [3, 1, 2]
steps = bubble_steps(numbers)
print(next(steps), numbers)   # (0, 1) [1, 3, 2]
print(next(steps), numbers)   # (1, 2) [1, 2, 3]
```

In Pygame, each frame calls `next(steps)`, draws the bars, and stops when Python raises `StopIteration`.

### Exercises

1. Show the list `[5, 1, 4, 2]` after one full pass of bubble sort.
2. Which simple sort is best when the list is almost sorted?
3. Why does the visualizer use `yield` rather than `return`?

## Chapter 5: Fast sorts

Video: [1:33:00](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=5580s)

The fast sorts split the work instead of comparing every pair.

### Merge sort

Split the list in half, sort each half, then merge them by repeatedly taking the smaller front item.

```python
def merge_sort(a):
    if len(a) <= 1:
        return a
    middle = len(a) // 2
    left, right = merge_sort(a[:middle]), merge_sort(a[middle:])
    merged, i, j = [], 0, 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:        # <= keeps it stable
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    return merged + left[i:] + right[j:]

print(merge_sort([38, 27, 43, 3, 9]))   # [3, 9, 27, 38, 43]
```

There are about log2 n levels of splitting, and each level handles all n items, so the cost is always O(n log n).

### Quicksort

Pick a pivot, put smaller items on its left and larger ones on its right, then sort each side.

```python
import random

def quick_sort(a, low=0, high=None):
    high = len(a) - 1 if high is None else high
    if low < high:
        pick = random.randint(low, high)
        a[pick], a[high] = a[high], a[pick]
        pivot, wall = a[high], low
        for i in range(low, high):
            if a[i] < pivot:
                a[i], a[wall] = a[wall], a[i]
                wall += 1
        a[wall], a[high] = a[high], a[wall]
        quick_sort(a, low, wall - 1)
        quick_sort(a, wall + 1, high)
    return a

print(quick_sort([38, 27, 43, 3, 9]))   # [3, 9, 27, 38, 43]
```

### Comparison

| Sort | Average | Worst | Extra memory | Stable |
| --- | --- | --- | --- | --- |
| Merge | O(n log n) | O(n log n) | O(n) | Yes |
| Quick | O(n log n) | O(n²) | O(log n) | No |
| Heap | O(n log n) | O(n log n) | O(1) | No |

**Exam note.** Quicksort is often quoted as O(n log n), but that is its average. If the pivot is always the smallest or largest item, for example the last item of an already sorted list, it becomes O(n²). A random pivot makes that very unlikely.

In real code, use Python's built-in `sorted()`. It is stable, runs in O(n log n) at worst, and is very fast on data that is already partly in order.

### Exercises

1. Which fast sort would you choose if equal items must keep their order?
2. What input makes quicksort slow when the last item is always the pivot?
3. How many levels of splitting does merge sort need for 16 items?

## Chapter 6: Dijkstra's shortest paths

Video: [1:45:50](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=6350s)

BFS finds the fewest edges. When edges have different lengths, use Dijkstra's algorithm to find the smallest total distance from one vertex to every other.

1. Set the start's distance to 0 and all others to infinity.
2. Take the unvisited vertex with the smallest distance.
3. For each neighbour, see whether going through this vertex is shorter. If so, update it.
4. Repeat until nothing is left.

A min heap makes step 2 fast.

```python
import heapq

def dijkstra(graph, start):
    distance = {v: float("inf") for v in graph}
    previous = {v: None for v in graph}
    distance[start] = 0
    heap = [(0, start)]
    while heap:
        d, vertex = heapq.heappop(heap)
        if d > distance[vertex]:
            continue                      # an old, longer entry
        for neighbour, weight in graph[vertex]:
            if d + weight < distance[neighbour]:
                distance[neighbour] = d + weight
                previous[neighbour] = vertex
                heapq.heappush(heap, (d + weight, neighbour))
    return distance, previous

roads = {
    "A": [("B", 4), ("C", 1)],
    "B": [("A", 4), ("C", 2), ("D", 5)],
    "C": [("A", 1), ("B", 2), ("D", 8)],
    "D": [("B", 5), ("C", 8)],
}
distance, previous = dijkstra(roads, "A")
print(distance)   # {'A': 0, 'B': 3, 'C': 1, 'D': 8}
```

| Vertex taken | A | B | C | D |
| --- | --- | --- | --- | --- |
| Start | 0 | ∞ | ∞ | ∞ |
| A | 0 | 4 | 1 | ∞ |
| C | 0 | 3 | 1 | 9 |
| B | 0 | 3 | 1 | 8 |
| D | 0 | 3 | 1 | 8 |

To rebuild the route to D, follow `previous` backwards: D, B, C, A.

With a heap the cost is O((V + E) log V).

**Exam note.** Dijkstra's algorithm needs every weight to be zero or more. With negative weights, use Bellman-Ford.

### Exercises

1. Why was B's distance changed from 4 to 3?
2. What is the shortest route from A to D?
3. When does BFS give the same answer as Dijkstra?

## Chapter 7: A* pathfinding

Video: [3:17](https://www.youtube.com/watch?v=JtiK0DOeI4A&t=197s)

Dijkstra spreads out in every direction. A* adds a guess about how far the goal is, so it searches towards it. For each vertex n:

```
f(n) = g(n) + h(n)
```

- **g(n)** is the real shortest distance found so far from the start.
- **h(n)** is a heuristic, an estimate of the distance left.
- **f(n)** is the estimated total. A* always explores the lowest f next.

On a grid where you can move in four directions, use the Manhattan distance: the difference in rows plus the difference in columns.

```python
import heapq

def a_star(maze, start, goal, use_guess=True):
    def h(cell):
        return abs(cell[0] - goal[0]) + abs(cell[1] - goal[1]) if use_guess else 0

    g, came_from = {start: 0}, {start: None}
    open_set, explored = [(h(start), start)], set()
    while open_set:
        _, cell = heapq.heappop(open_set)
        if cell in explored:
            continue
        explored.add(cell)
        if cell == goal:
            return g[cell], len(explored)
        r, c = cell
        for nxt in [(r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)]:
            nr, nc = nxt
            if not (0 <= nr < len(maze) and 0 <= nc < len(maze[0])) or maze[nr][nc] == "#":
                continue
            if g[cell] + 1 < g.get(nxt, float("inf")):
                g[nxt] = g[cell] + 1
                came_from[nxt] = cell
                heapq.heappush(open_set, (g[nxt] + h(nxt), nxt))
    return None

grid = ["." * 20 for _ in range(20)]
print(a_star(grid, (10, 2), (10, 17)))                   # (15, 16)
print(a_star(grid, (10, 2), (10, 17), use_guess=False)[1] > 200)   # True
```

Both versions find the same 15-step route. With the guess, A* explored 16 cells. Without it, the search is Dijkstra's algorithm and explored more than 200.

A* finds the shortest route only if the heuristic never overestimates. Such a heuristic is called admissible. Manhattan distance is admissible for four-direction moves because no route can be shorter. If you allow diagonal moves it overestimates, so you need another formula.

The video turns this into a Pygame program in which you draw walls and watch the search. The algorithm is the same. The extra work is drawing the grid and handling mouse clicks.

### Exercises

1. What does A* become when h is always 0?
2. A cell has g = 6 and is 3 rows and 2 columns from the goal. What is its f?
3. What can go wrong if h overestimates?

## Chapter 8: Minimum spanning trees

Video: [2:06:10](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=7570s)

Suppose you must connect every clinic in a district with cable as cheaply as possible. A spanning tree connects every vertex with no cycle, so it always has V − 1 edges. The minimum spanning tree has the smallest total weight.

Kruskal's algorithm is greedy:

1. Sort the edges from lightest to heaviest.
2. Take each edge in turn, and keep it unless it forms a cycle.
3. Stop when you have V − 1 edges.

To detect cycles, keep track of which group each vertex is in. An edge between two vertices of the same group would close a loop. This structure is called union-find.

```python
def kruskal(vertices, edges):
    parent = {v: v for v in vertices}

    def find(v):
        while parent[v] != v:
            parent[v] = parent[parent[v]]
            v = parent[v]
        return v

    tree, total = [], 0
    for weight, a, b in sorted(edges):
        root_a, root_b = find(a), find(b)
        if root_a != root_b:
            parent[root_a] = root_b
            tree.append((a, b, weight))
            total += weight
    return tree, total

edges = [(4, "A", "B"), (1, "A", "C"), (2, "B", "C"), (5, "B", "D"), (8, "C", "D")]
print(kruskal("ABCD", edges))
# ([('A', 'C', 1), ('B', 'C', 2), ('B', 'D', 5)], 8)
```

A–B with weight 4 was rejected because A and B were already connected through C.

Sorting dominates, so the cost is O(E log E). Prim's algorithm solves the same problem by growing one tree outwards.

A minimum spanning tree is not a set of shortest paths. It minimises the total cable, not the distance between two particular clinics.

### Exercises

1. How many edges are in a spanning tree of 10 vertices?
2. What makes Kruskal's algorithm greedy?
3. Does the minimum spanning tree give the shortest route between any two vertices?

## Chapter 9: Dynamic programming

Video: [2:16:32](https://www.youtube.com/watch?v=fKcfaAPyPUQ&t=8192s)

Dynamic programming solves a problem by storing the answers to smaller parts. Use it when the parts overlap, and when the best overall answer is built from the best answers to the parts. Memoised Fibonacci in Chapter 1 was a first example.

### Smallest sum of neighbouring items

Given a list, find the smallest sum of any unbroken run. Checking every run means a lot of repeated adding. Ask a smaller question instead: what is the smallest run that ends exactly here?

There are only two choices. Start fresh with this item, or add it to the best run ending just before it.

```python
def min_run(numbers):
    best_here = best = numbers[0]
    for n in numbers[1:]:
        best_here = min(n, best_here + n)
        best = min(best, best_here)
    return best

print(min_run([3, -4, 2, -3, -1, 7, -5]))   # -6
```

| Item | 3 | −4 | 2 | −3 | −1 | 7 | −5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Best run ending here | 3 | −4 | −2 | −5 | −6 | 1 | −5 |
| Best so far | 3 | −4 | −4 | −5 | −6 | −6 | −6 |

One pass, so O(n). Replace `min` with `max` and it finds the largest run, which is known as Kadane's algorithm.

### A second example: fewest coins

This one is not in the video. The fewest coins for an amount is one coin plus the fewest for what is left. Being greedy, by always taking the biggest coin, can fail.

```python
def fewest_coins(coins, amount):
    need = [0] + [float("inf")] * amount
    for value in range(1, amount + 1):
        for coin in coins:
            if coin <= value:
                need[value] = min(need[value], need[value - coin] + 1)
    return need[amount]

print(fewest_coins([1, 3, 4], 6))   # 2
```

Greedy takes 4 + 1 + 1, which is three coins. The best answer is 3 + 3.

### Exercises

1. What is the smallest run in `[2, -1, -3, 4, -2]`?
2. In `min_run`, why compare `n` with `best_here + n`?
3. What are the two signs that dynamic programming may help?

## Chapter 10: Choosing an algorithm

| Problem | Use | Cost |
| --- | --- | --- |
| Find an item in sorted data | Binary search | O(log n) |
| Find an item in unsorted data, once | Linear search | O(n) |
| Fewest steps in a maze or network | BFS | O(V + E) |
| Shortest distance, weights of zero or more | Dijkstra | O((V + E) log V) |
| Shortest route to one known goal on a map | A* | Often far less than Dijkstra |
| Cheapest way to connect everything | Kruskal | O(E log E) |
| Sort, equal items must stay in order | Merge sort or `sorted()` | O(n log n) |
| Best choice built from overlapping parts | Dynamic programming | Depends on the number of parts |

## Final quiz

1. What two parts does every recursive function need?
2. What must be true before you can use binary search?
3. Which data structure does BFS use? And DFS?
4. What does a stable sort guarantee?
5. What is quicksort's worst case?
6. Why does Dijkstra's algorithm use a heap?
7. In A*, what do g and h stand for?
8. When is a heuristic admissible?
9. How does Kruskal's algorithm avoid cycles?
10. What does memoisation store?

## Answer key

### Chapter exercises

**Chapter 1**

1. It calls itself until Python stops it with a `RecursionError`.
2. `return 0 if not a else a[0] + total(a[1:])`, inside `def total(a)`.
3. The fast version works out each value once. The slow version repeats the same work billions of times.

**Chapter 2**

1. The algorithm discards a half based on order. Without order, the target could be in the discarded half.
2. Ten, because 2^10 = 1,024.
3. No. Sorting costs O(n log n), more than one O(n) search. Sort only if you will search many times.

**Chapter 3**

1. BFS.
2. The search can go round in circles forever.
3. It was collected by walking backwards from the goal to the start.

**Chapter 4**

1. [1, 4, 2, 5].
2. Insertion sort, which is close to O(n) there.
3. `return` would end the function. `yield` pauses it so that the screen can be drawn, then lets it continue.

**Chapter 5**

1. Merge sort.
2. A list that is already sorted, or sorted in reverse.
3. Four, because 2^4 = 16.

**Chapter 6**

1. Going through C costs 1 + 2 = 3, which is less than the direct 4.
2. A, C, B, D, with total 8.
3. When every edge has the same positive weight.

**Chapter 7**

1. Dijkstra's algorithm.
2. 6 + 3 + 2 = 11.
3. It may skip the best route and return a longer one.

**Chapter 8**

1. Nine.
2. It always takes the cheapest available edge and never changes its mind.
3. No. It minimises the total weight of the whole tree.

**Chapter 9**

1. −4, from −1 and −3.
2. To decide whether extending the previous run helps, or starting fresh is better.
3. The parts overlap, and the best answer can be built from the best answers to the parts.

### Final quiz

1. A base case and a recursive case.
2. The data must be sorted.
3. BFS uses a queue, and DFS uses a stack.
4. Equal items keep their original order.
5. O(n²).
6. To take the closest unvisited vertex quickly.
7. g is the real distance from the start, and h is the estimated distance to the goal.
8. When it never overestimates.
9. It skips an edge if both ends are already in the same group.
10. Answers to parts already solved, so that they are not worked out again.

Next: Book 4, Python for AI: A Study Book.
