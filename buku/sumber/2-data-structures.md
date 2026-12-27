# Data Structures: A Study Book

## How to use this book

Read one chapter, run its code, then do its exercises on paper before checking the answer key. The book follows the topics of [Data Structures - Full Course for Beginners](https://www.youtube.com/watch?v=J2fol8eWo64) by Tech With Tim, and each chapter links to the matching part of the video. The explanations, examples and exercises were written for this book.

| Chapter | Topic | Video starts at |
| --- | --- | --- |
| 1 | Measuring speed with Big O | Not covered |
| 2 | Arrays | [1:59](https://www.youtube.com/watch?v=J2fol8eWo64&t=119s) |
| 3 | Linked lists | [21:07](https://www.youtube.com/watch?v=J2fol8eWo64&t=1267s) |
| 4 | Queues and stacks | [45:42](https://www.youtube.com/watch?v=J2fol8eWo64&t=2742s) |
| 5 | Binary trees | [1:08:36](https://www.youtube.com/watch?v=J2fol8eWo64&t=4116s) |
| 6 | Binary search trees | [1:51:53](https://www.youtube.com/watch?v=J2fol8eWo64&t=6713s) |
| 7 | Heaps | [2:20:07](https://www.youtube.com/watch?v=J2fol8eWo64&t=8407s) |
| 8 | Graphs | [2:46:58](https://www.youtube.com/watch?v=J2fol8eWo64&t=10018s) |
| 9 | Hashing | [3:02:42](https://www.youtube.com/watch?v=J2fol8eWo64&t=10962s) |
| 10 | Choosing a structure | Not covered |

A line marked "Exam note" shows where the video simplifies something and gives the textbook version.

## Chapter 1: Measuring speed with Big O

Big O describes how the work grows as the data grows. It ignores the speed of your computer and looks only at the pattern.

Suppose you search a list of patient names from top to bottom. With 100 names you check up to 100. With 1,000 names you check up to 1,000. The work grows in step with n, the number of items, so the search is O(n).

| Big O | Name | Steps when n = 1,000 | Example |
| --- | --- | --- | --- |
| O(1) | Constant | 1 | Read an array item by index |
| O(log n) | Logarithmic | about 10 | Search a balanced search tree |
| O(n) | Linear | 1,000 | Scan a list |
| O(n log n) | Linearithmic | about 10,000 | Heap sort |
| O(n²) | Quadratic | 1,000,000 | Compare every pair |

Two rules cover most cases:

- **Drop constants.** Two passes over a list cost 2n steps, which is still O(n).
- **Keep the biggest term.** n² + n is O(n²), because n hardly matters once n is large.

To find the Big O of code, count how often the innermost line runs.

```python
def has_duplicate_slow(items):          # O(n²)
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if items[i] == items[j]:
                return True
    return False

def has_duplicate_fast(items):          # O(n) on average
    seen = set()
    for item in items:
        if item in seen:
            return True
        seen.add(item)
    return False
```

Both functions give the same answer. The second is faster only because it uses a better data structure, which is the point of this whole subject.

### Exercises

1. A loop runs n times, and a separate loop after it runs n times. What is the total Big O?
2. A loop halves n each time until it reaches 1. What is its Big O?
3. Simplify O(3n² + 50n + 200).

## Chapter 2: Arrays

An array stores items side by side in memory. That one fact explains everything it is good and bad at.

### Why reading is fast

If the first item is at address 1000 and each item takes 8 bytes, item 5 is at 1000 + 5 × 8 = 1040. The computer calculates the address and goes straight there. The size of the array makes no difference, so reading or changing an item by index is O(1).

### Why inserting is slow

There are no gaps between items. To insert at the front, every item must first move one place to the right.

```
Before:            [ 10 | 20 | 30 |    ]
Shift right:       [    | 10 | 20 | 30 ]
Insert 5 at front: [  5 | 10 | 20 | 30 ]
```

With n items that is n moves, so it is O(n). Deleting from the front has the same problem in reverse. Working at the end is cheap because nothing has to move.

### Fixed and dynamic arrays

A fixed array never changes size. A dynamic array, such as a Python list, looks as if it grows. In fact it creates a bigger array and copies everything across when it runs out of room.

How much bigger matters a great deal. This code counts the copies needed to append 1,000 items.

```python
def copies_needed(n, grow):
    capacity, size, copies = 1, 0, 0
    for _ in range(n):
        if size == capacity:
            copies += size
            capacity = grow(capacity)
        size += 1
    return copies

print(copies_needed(1000, lambda c: c + 1))   # 499500
print(copies_needed(1000, lambda c: c * 2))   # 1023
```

With doubling, the total copying is about one copy per item. So an append is O(1) amortised, meaning on average over many appends, even though a single append is sometimes O(n).

### Exercises

1. An array of 6 items gets a new item at index 2. How many existing items move?
2. Why is it cheaper to delete the last item than the first?
3. With doubling from capacity 1, how many copies are made while appending 8 items?

## Chapter 3: Linked lists

A linked list gives up fast reading to get cheap insertion. Its items can sit anywhere in memory, and each one points to the next.

```
head
 |
[ 7 ] -> [ 3 ] -> [ 9 ] -> None
```

Each box is a node with a value and a `next` pointer. You keep only the head and reach everything else by walking.

```python
class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = None

    def add_front(self, value):              # O(1)
        self.head = Node(value, self.head)

    def find(self, value):                   # O(n)
        node = self.head
        while node and node.value != value:
            node = node.next
        return node

    def delete(self, value):                 # O(n)
        previous, node = None, self.head
        while node and node.value != value:
            previous, node = node, node.next
        if node is None:
            return False
        if previous is None:
            self.head = node.next
        else:
            previous.next = node.next
        return True

    def to_list(self):
        values, node = [], self.head
        while node:
            values.append(node.value)
            node = node.next
        return values
```

Deleting means making the previous node skip over the unwanted one. Nothing shifts. The O(n) cost comes from finding the node, and the change itself is O(1).

### Keeping a tail pointer

If you also store the last node, adding at the end becomes O(1). Some lists go further and point the last node back to the first, which makes a circular list. Storing only the tail then gives you both ends, because the head is `tail.next`.

**Exam note.** The video says a circular singly linked list can remove its last item in O(1). It cannot. You need the node before the tail, and finding it takes O(n). Adding at either end and removing the first item are O(1).

### Doubly linked lists

A doubly linked node also has a `prev` pointer. Now you can move both ways, and you can remove a node you already hold in O(1) because it knows both neighbours.

```
None <- [ 7 ] <-> [ 3 ] <-> [ 9 ] -> None
```

The price is extra memory and more pointers to update. Inserting between two nodes changes four pointers. Set the two on the new node first, so that you never lose the rest of the list.

### Exercises

1. Start with an empty `LinkedList` and call `add_front` with 1, then 2, then 3. What does `to_list()` return?
2. Why can you not jump straight to the fifth item of a linked list?
3. You hold a node in the middle of a list and want to remove it. Why is a doubly linked list better?

## Chapter 4: Queues and stacks

Queues and stacks limit where you may add and remove. That limit is what makes them fast and easy to reason about.

### Queue: first in, first out

Think of patients taking numbers at a counter. The first to arrive is served first.

| Operation | Meaning | Cost |
| --- | --- | --- |
| Enqueue | Add at the back | O(1) |
| Dequeue | Remove from the front | O(1) |
| Peek | Look at the front | O(1) |

These costs depend on how the queue is built. With a plain array, one end always needs shifting, so either enqueue or dequeue becomes O(n). A linked list with a tail pointer avoids this. In Python, use `deque`.

```python
from collections import deque

queue = deque()
queue.append("Ali")
queue.append("Mei")
queue.append("Siva")
print(queue.popleft())   # Ali
print(queue[0])          # Mei
```

### Stack: last in, first out

Think of a pile of plates. You take the one you put down last. A Python list works well, because push and pop both happen at the end.

Stacks suit anything that must be undone in reverse order: the back button, undo, and nested function calls. Checking brackets is a classic use.

```python
def balanced(text):
    pairs = {")": "(", "]": "[", "}": "{"}
    stack = []
    for ch in text:
        if ch in "([{":
            stack.append(ch)
        elif ch in pairs:
            if not stack or stack.pop() != pairs[ch]:
                return False
    return not stack

print(balanced("(a[0] + b)"))   # True
print(balanced("(a[0) + b]"))   # False
```

### A queue from two stacks

This question is popular in exams and interviews. The video makes push slow and pop fast. The version below is better: it moves items only when the output stack is empty, so each item moves once.

```python
class QueueFromStacks:
    def __init__(self):
        self.inbox, self.outbox = [], []

    def enqueue(self, item):
        self.inbox.append(item)

    def dequeue(self):
        if not self.outbox:
            while self.inbox:
                self.outbox.append(self.inbox.pop())
        return self.outbox.pop()
```

Pouring one stack into another reverses the order, which turns last-in-first-out into first-in-first-out. Both operations are O(1) amortised.

### Exercises

1. Enqueue 4, 5, 6, dequeue once, then enqueue 7. What is in the queue, front first?
2. Push 4, 5, 6, pop twice, then push 7. What is in the stack, bottom first?
3. Queue or stack: a printer handling jobs in the order they arrive?

## Chapter 5: Binary trees

A binary tree is a set of linked nodes in which each node has at most two children, called left and right.

```
          50            depth 0
        /    \
      30      70        depth 1
     /  \    /  \
   20   40  60   80     depth 2
```

- The **root** is the top node, 50.
- A **leaf** has no children: 20, 40, 60 and 80.
- The **depth** of a node is the number of edges between it and the root.
- The **height** of the tree is its largest depth, which is 2 here.

A tree of height h holds at most 2^(h+1) − 1 nodes. With height 2 that is 7, so this tree is full to capacity. At the other extreme, n nodes in a single line give a height of n − 1.

### Visiting every node

There are two families of traversal. Breadth-first goes row by row and uses a queue. Depth-first follows a branch to the bottom before trying the next, and uses a stack or recursion.

```python
from collections import deque

class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def level_order(root):
    result, queue = [], deque([root] if root else [])
    while queue:
        node = queue.popleft()
        result.append(node.value)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return result

def pre_order(node):
    return [node.value] + pre_order(node.left) + pre_order(node.right) if node else []

def in_order(node):
    return in_order(node.left) + [node.value] + in_order(node.right) if node else []

def post_order(node):
    return post_order(node.left) + post_order(node.right) + [node.value] if node else []
```

| Traversal | Rule | Result for the tree above | Typical use |
| --- | --- | --- | --- |
| Level order | Row by row | 50, 30, 70, 20, 40, 60, 80 | Shortest path in steps |
| Pre-order | Node, left, right | 50, 30, 20, 40, 70, 60, 80 | Copying a tree |
| In-order | Left, node, right | 20, 30, 40, 50, 60, 70, 80 | Sorted output from a search tree |
| Post-order | Left, right, node | 20, 40, 30, 60, 80, 70, 50 | Deleting a tree |

To remember them, look at where the node itself comes: first in pre-order, in the middle in in-order, last in post-order. All three are depth-first.

### Types of binary tree

| Type | Test |
| --- | --- |
| Full | Every node has 0 or 2 children |
| Complete | Every level is filled except possibly the last, which fills from the left |
| Balanced | At every node, the left and right heights differ by at most 1 |
| Perfect | Every level is completely filled |

Check balance at every node. A tree can look even at the root and still be lopsided lower down.

### Exercises

1. What is the maximum number of nodes in a tree of height 5?
2. A root A has children B and C. B has children D and E. Give the pre-order and post-order.
3. Is the tree in exercise 2 full, complete, balanced or perfect?

## Chapter 6: Binary search trees

A binary search tree adds one rule: everything in a node's left subtree is smaller, and everything in its right subtree is larger. Each comparison then lets you ignore a whole branch.

The tree in Chapter 5 follows this rule. To find 60, start at 50 and go right, reach 70 and go left, and arrive at 60. That is three nodes instead of seven.

```python
class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value, self.left, self.right = value, left, right

def insert(node, value):
    if node is None:
        return TreeNode(value)
    if value < node.value:
        node.left = insert(node.left, value)
    elif value > node.value:
        node.right = insert(node.right, value)
    return node

def search(node, value):
    while node and node.value != value:
        node = node.left if value < node.value else node.right
    return node

def delete(node, value):
    if node is None:
        return None
    if value < node.value:
        node.left = delete(node.left, value)
    elif value > node.value:
        node.right = delete(node.right, value)
    elif node.left is None:
        return node.right
    elif node.right is None:
        return node.left
    else:
        biggest = node.left
        while biggest.right:
            biggest = biggest.right
        node.value = biggest.value
        node.left = delete(node.left, biggest.value)
    return node
```

This version ignores duplicates. If you need them, choose one side and always use it.

### Deleting a node

1. **No children.** Remove the parent's link.
2. **One child.** Link the parent straight to that child.
3. **Two children.** Copy in the largest value from the left subtree, then delete that value from the left subtree. The smallest value in the right subtree works equally well.

Case 3 always reduces to case 1 or 2, because the largest value on the left cannot have a right child.

### Shape decides speed

Search, insert and delete each follow one path, so they cost O(h).

| Insertion order | Shape | Height | Search cost |
| --- | --- | --- | --- |
| 50, 30, 70, 20, 40, 60, 80 | Balanced | 2 | O(log n) |
| 20, 30, 40, 50, 60, 70, 80 | Straight line | 6 | O(n) |

The values are the same, and only the order differs. Self-balancing trees, such as AVL and red-black trees, rearrange themselves to keep the height near log2 n.

### Exercises

1. Insert 15, 8, 22, 4, 11, 19, 30, 9 into an empty tree. What is its height?
2. Give the in-order traversal of that tree without drawing it.
3. Delete 15 using the method in this chapter. What is the new root?

## Chapter 7: Heaps

A heap answers one question very quickly: what is the largest item, or the smallest? In a max heap every parent is at least as large as its children, so the largest item is always at the root.

A heap is not sorted. Siblings have no order between them, and finding any item other than the root means scanning.

### A tree inside an array

A heap is always a complete tree, so its levels can be laid end to end in an array with no gaps. Simple arithmetic replaces pointers.

```
         12                index:  0   1   2   3   4
        /  \               array: [12,  9,  3,  5,  7]
       9    3
      / \
     5   7
```

| For the node at index i | Index |
| --- | --- |
| Left child | 2i + 1 |
| Right child | 2i + 2 |
| Parent | (i − 1) // 2 |

### Insert and extract

To insert, add the item at the end and sift it up while it is larger than its parent. To extract the maximum, take the root, move the last item into its place, and sift it down by swapping with the larger child.

```python
class MaxHeap:
    def __init__(self):
        self.a = []

    def insert(self, value):
        a = self.a
        a.append(value)
        i = len(a) - 1
        while i > 0 and a[i] > a[(i - 1) // 2]:
            parent = (i - 1) // 2
            a[i], a[parent] = a[parent], a[i]
            i = parent

    def extract_max(self):
        a = self.a
        top, last = a[0], a.pop()
        if a:
            a[0] = last
            i = 0
            while True:
                largest = i
                for child in (2 * i + 1, 2 * i + 2):
                    if child < len(a) and a[child] > a[largest]:
                        largest = child
                if largest == i:
                    break
                a[i], a[largest] = a[largest], a[i]
                i = largest
        return top

heap = MaxHeap()
for value in [5, 9, 3, 12, 7]:
    heap.insert(value)
print(heap.a)               # [12, 9, 3, 5, 7]
print(heap.extract_max())   # 12
print(heap.a)               # [9, 7, 3, 5]
```

Each operation follows one path between the root and a leaf. A complete tree has a height of about log2 n, so both are O(log n).

### Heap sort and priority queues

Extract the maximum repeatedly and the items come out in descending order. That is n extractions at O(log n) each, so heap sort is O(n log n).

Heaps also run priority queues, where the most urgent item goes first whatever the arrival order. An emergency department works like this: triage level decides, not arrival time. Python's `heapq` is a min heap, so level 1 comes out before level 3.

```python
import heapq

waiting = []
heapq.heappush(waiting, (3, "sprained ankle"))
heapq.heappush(waiting, (1, "cardiac arrest"))
heapq.heappush(waiting, (2, "asthma attack"))
print(heapq.heappop(waiting))   # (1, 'cardiac arrest')
```

**Exam note.** Building a heap by inserting items one at a time takes O(n log n). Sifting down from the last parent to the root builds it in O(n).

### Exercises

1. Is [20, 15, 18, 8, 16] a valid max heap?
2. In a heap array, what are the parent and children of index 4?
3. Insert 14 into the max heap [12, 9, 3, 5, 7]. What is the array afterwards?

## Chapter 8: Graphs

A graph is a set of vertices joined by edges. Trees and linked lists are special cases of graphs. Use a graph whenever the connections matter as much as the items, as in road maps, social networks and patient referrals.

### Vocabulary

| Term | Meaning |
| --- | --- |
| Adjacent | Two vertices joined directly by an edge |
| Directed | Edges work one way, like a one-way street |
| Undirected | Edges work both ways |
| Weighted | Edges carry a number, such as distance or time |
| Cycle | A path that returns to its start without reusing an edge |
| Connected | Every vertex can reach every other (undirected graphs) |

**Exam note.** The video says an undirected graph always has a cycle, because you can go along an edge and back. The standard definition does not allow this, so a tree is an undirected graph with no cycle. Also, a graph can be disconnected even when every vertex has an edge: two separate triangles are one example.

### Two ways to store a graph

This directed, weighted graph has four edges: A to B (5), A to C (2), B to D (1) and C to D (7).

The adjacency matrix has one row and one column per vertex. Read it from row to column.

| | A | B | C | D |
| --- | --- | --- | --- | --- |
| A | 0 | 5 | 2 | 0 |
| B | 0 | 0 | 0 | 1 |
| C | 0 | 0 | 0 | 7 |
| D | 0 | 0 | 0 | 0 |

The adjacency list stores only the edges that exist.

```python
graph = {
    "A": [("B", 5), ("C", 2)],
    "B": [("D", 1)],
    "C": [("D", 7)],
    "D": [],
}
```

| | Matrix | List |
| --- | --- | --- |
| Space | O(V²) | O(V + E) |
| Is there an edge from A to B? | O(1) | O(neighbours of A) |
| List the neighbours of A | O(V) | O(neighbours of A) |

Most real graphs have few edges compared with V², so the list is the usual choice.

### Walking through a graph

Breadth-first search works as it does on a tree, with one addition. A graph can lead you back to a vertex you have already seen, so you must remember the visited ones.

```python
from collections import deque

def fewest_steps(graph, start, goal):
    queue, visited = deque([[start]]), {start}
    while queue:
        path = queue.popleft()
        if path[-1] == goal:
            return path
        for neighbour, _ in graph[path[-1]]:
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])
    return None

graph = {
    "A": [("B", 5), ("C", 2)],
    "B": [("D", 1)],
    "C": [("D", 7)],
    "D": [],
}
print(fewest_steps(graph, "A", "D"))   # ['A', 'B', 'D']
```

This finds the path with the fewest edges and ignores weights. For the lowest total weight you need Dijkstra's algorithm.

### Exercises

1. An undirected graph has edges 1–2, 2–3 and 3–1. Does it have a cycle?
2. How many cells does the adjacency matrix of a 50-vertex graph have?
3. In the example graph, what is the total weight of each path from A to D?

## Chapter 9: Hashing

A hash table finds an item by calculating where it should be, instead of looking for it. That makes adding, finding and removing O(1) on average.

### How it works

1. Pass the key to a hash function, which returns a number.
2. Take the remainder after dividing by the number of slots. That is the index.
3. Store the key and value there. To look it up later, repeat the same calculation.

A good hash function always gives the same result for the same key, is quick to compute, and spreads keys evenly.

### Collisions

There are far more possible keys than slots, so two keys will sometimes get the same index. This is a collision, and every real hash table must handle it.

- **Chaining** keeps a short list in each slot and adds colliding items to it.
- **Open addressing** looks for another free slot, following a fixed pattern.

```python
class HashTable:
    def __init__(self, slots=8):
        self.slots = [[] for _ in range(slots)]

    def _bucket(self, key):
        return self.slots[hash(key) % len(self.slots)]

    def put(self, key, value):
        bucket = self._bucket(key)
        for i, (k, _) in enumerate(bucket):
            if k == key:
                bucket[i] = (key, value)
                return
        bucket.append((key, value))

    def get(self, key):
        for k, value in self._bucket(key):
            if k == key:
                return value
        return None
```

If every key lands in one slot, the table becomes a plain list and lookups fall to O(n). Real tables avoid this by growing when they get too full.

Python's `dict` and `set` are hash tables. Neither keeps items in sorted order, so use another structure if you need the next larger value.

### Exercises

1. A table has 10 slots and uses the key modulo 10 as its index. Which of 12, 25, 32 and 47 collide?
2. Why must a hash function give the same output for the same key every time?
3. Name one task that a binary search tree does better than a hash table.

## Chapter 10: Choosing a structure

Start with the operation you will do most often, then pick the structure that makes it cheap.

| If you mostly need to | Use | Cost |
| --- | --- | --- |
| Read by position | Array | O(1) |
| Look up by key | Hash table | O(1) average |
| Serve in arrival order | Queue | O(1) |
| Undo the latest action | Stack | O(1) |
| Get the most urgent item | Heap | O(log n) to remove |
| Keep data sorted while it changes | Balanced search tree | O(log n) |
| Insert or remove beside an item you hold | Doubly linked list | O(1) |
| Model connections | Graph | Depends on the algorithm |

Real programs combine them. A clinic system might use a hash table to find a patient by ID, a queue for the counter and a heap for triage, all holding the same patients.

### Exercises

1. You need to check whether an ID has already been registered, thousands of times a day. Which structure?
2. A music player needs next, previous and "insert after this song". Which structure?
3. A leaderboard must always show the single highest score, and scores are added constantly. Which structure?

## Final quiz

Allow 15 minutes and keep the book closed.

1. Why is reading an array item by index O(1)?
2. What does `pop(0)` cost on a Python list of n items, and what should you use instead?
3. Push 1, 2, 3 onto a stack, pop once, then push 4. What do the next two pops return?
4. What is the maximum number of nodes in a binary tree of height 4?
5. Which traversal of a binary search tree gives sorted output?
6. You insert 1, 2, 3, 4, 5 in order into a plain binary search tree. What is the worst-case search cost, and why?
7. Which two values can replace a deleted search tree node that has two children?
8. In a heap array, where are the children of index 3?
9. A graph has many vertices and few edges. Which representation saves space?
10. What is a hash collision?

## Answer key

### Chapter exercises

**Chapter 1**

1. O(n). The total is 2n steps, and constants are dropped.
2. O(log n). For example, 1,000 reaches 1 after about 10 halvings.
3. O(n²).

**Chapter 2**

1. Four items move: those at indexes 2, 3, 4 and 5.
2. Deleting the last item moves nothing. Deleting the first shifts all the others.
3. Seven copies: 1, then 2, then 4.

**Chapter 3**

1. [3, 2, 1].
2. The nodes can be anywhere in memory, so the only way to the fifth is through the first four.
3. The node has a pointer to the previous node, so removal is O(1). A singly linked list has to search for it.

**Chapter 4**

1. 5, 6, 7.
2. 4, 7.
3. Queue.

**Chapter 5**

1. 2^6 − 1 = 63.
2. Pre-order: A, B, D, E, C. Post-order: D, E, B, C, A.
3. It is full, complete and balanced. It is not perfect, because C has no children.

**Chapter 6**

1. The height is 3, along the path 15, 8, 11, 9.
2. 4, 8, 9, 11, 15, 19, 22, 30. In-order on a search tree is always sorted.
3. 11, the largest value in the left subtree.

**Chapter 7**

1. No. The parent of index 4 is index 1, and 16 is larger than 15.
2. The parent is index 1. The children are indexes 9 and 10.
3. [14, 9, 12, 5, 7, 3].

**Chapter 8**

1. Yes: 1, 2, 3 and back to 1.
2. 2,500, which is 50 × 50.
3. A, B, D totals 6. A, C, D totals 9.

**Chapter 9**

1. 12 and 32, which both map to index 2.
2. Otherwise you would look in a different place from where you stored the item.
3. Listing items in sorted order. Finding the next larger value is another.

**Chapter 10**

1. A hash table, such as a Python `set`.
2. A doubly linked list.
3. A max heap.

### Final quiz

1. Its address is calculated from the start address and the index.
2. O(n), because every other item shifts. Use `collections.deque`.
3. 4, then 2.
4. 31.
5. In-order.
6. O(n), because the tree is a straight line.
7. The largest value on its left or the smallest value on its right.
8. Indexes 7 and 8.
9. An adjacency list.
10. Two different keys mapping to the same index.

Score 9 or 10: move on. Score 6 to 8: reread the chapters you missed. Below 6: redo the exercises before continuing.

## What to study next

These Tech With Tim videos build on this book, in a sensible order.

| Video | Length | Builds on |
| --- | --- | --- |
| [Famous Computer Science Algorithms](https://www.youtube.com/watch?v=fKcfaAPyPUQ) | 2 h 34 min | All chapters |
| [Sorting Algorithm Visualizer](https://www.youtube.com/watch?v=twRidO-_vqQ) | 1 h 16 min | Chapters 1 and 2 |
| [A* Pathfinding Visualization](https://www.youtube.com/watch?v=JtiK0DOeI4A) | 1 h 33 min | Chapters 7 and 8 |
| [Learn NumPy](https://www.youtube.com/watch?v=zI5ducyfyNc) | 41 min | Chapter 2 |

