# 3. DSA - Data Structures and Algorithms

> Status: Done - revision. For each subtopic, say the real-life example and the Big-O out loud, then solve `practice_problems.py`.

## Why it matters (real life)

A data structure is **how you arrange things**; an algorithm is **the steps to
get something done**. A shop that keeps bills in date order finds a bill in
seconds; a shop that throws them in a sack searches for an hour. Same bills,
different arrangement. DSA is also what most coding interviews test.

## Subdivisions

| # | Subtopic | Real-life example | Key syntax / idea |
|---|----------|-------------------|-------------------|
| 1 | Big-O (time and space) | Finding a name: read every page vs open the phone book in the middle | `O(1)`, `O(log n)`, `O(n)`, `O(n log n)`, `O(n^2)` |
| 2 | Arrays / lists | Seats in a cinema row, numbered from 0 | `a[i]`, `a.append(x)`, slicing |
| 3 | Strings | Letters on a name board | `s[::-1]`, `s.count()`, two-pointer palindrome |
| 4 | Hashing (dict / set) | Library index card: jump straight to the shelf | `x in my_set`, `d.get(k)` -> `O(1)` |
| 5 | Two pointers | Two people searching a sorted shelf from both ends | `left, right = 0, len(a) - 1` |
| 6 | Sliding window | Best 7-day sales in a month | add the new day, drop the oldest day |
| 7 | Stack (LIFO) | Pile of plates; browser back button | `stack.append()`, `stack.pop()` |
| 8 | Queue (FIFO) | Ticket counter line | `deque.append()`, `deque.popleft()` |
| 9 | Linked list | Train coaches joined one to the next | `node.next` |
| 10 | Recursion | Russian dolls; folders inside folders | base case + smaller call |
| 11 | Sorting | Arranging answer sheets by roll number | `sorted(a, key=...)`, merge sort |
| 12 | Binary search | Looking up a word in a dictionary | `mid = (low + high) // 2` |
| 13 | Trees (BST, traversals) | Family tree; folders on your computer | `node.left`, `node.right`, in-order |
| 14 | Graphs (BFS / DFS) | Metro map: stations and lines | adjacency dict, BFS with a queue |

## Syntax cheat sheet

### Big-O of common Python operations
| Operation | Big-O | Why |
|-----------|-------|-----|
| `a[i]`, `a.append(x)`, `a.pop()` | O(1) | jump straight to the end / position |
| `a.insert(0, x)`, `a.pop(0)` | O(n) | every item shifts one place |
| `x in a_list` | O(n) | checks one by one |
| `x in a_set`, `d[key]`, `d.get(key)` | O(1) | hashing jumps straight to it |
| `sorted(a)`, `a.sort()` | O(n log n) | |
| `deque.append(x)`, `deque.popleft()` | O(1) | made for queues |
| a loop inside a loop over the same list | O(n^2) | n x n steps |

### Stack and queue
```python
stack = []
stack.append("page1")     # push
top = stack.pop()         # pop the LAST one added (LIFO)
stack[-1] if stack else None   # peek without removing

from collections import deque
queue = deque()
queue.append("Arun")      # join at the back
first = queue.popleft()   # serve from the front (FIFO), O(1)
```

### Hashing patterns
```python
seen = set()
for x in items:
    if x in seen:          # "have I seen this before?" in O(1)
        print("duplicate", x)
    seen.add(x)

count = {}
for x in items:
    count[x] = count.get(x, 0) + 1     # frequency counter
```

### Two pointers and sliding window
```python
left, right = 0, len(a) - 1            # two pointers from both ends (sorted list)
while left < right:
    total = a[left] + a[right]
    if total == target: break
    elif total < target: left += 1
    else: right -= 1

window = sum(a[:k])                    # sliding window of size k
best = window
for i in range(k, len(a)):
    window += a[i] - a[i - k]          # add the new day, remove the oldest day
    best = max(best, window)
```

### Binary search (sorted list)
```python
def binary_search(a, target):
    low, high = 0, len(a) - 1
    while low <= high:
        mid = (low + high) // 2
        if a[mid] == target:
            return mid
        elif a[mid] < target:
            low = mid + 1              # target is in the right half
        else:
            high = mid - 1             # target is in the left half
    return -1                          # O(log n): halves the work every step
```

### Linked list
```python
class Node:
    def __init__(self, value):
        self.value = value
        self.next = None               # link to the next node

head = Node(1); head.next = Node(2)    # 1 -> 2
current = head
while current:                         # walk the list
    print(current.value)
    current = current.next
```

### Recursion
```python
def factorial(n):
    if n <= 1:                         # BASE CASE: stop here
        return 1
    return n * factorial(n - 1)        # RECURSIVE CASE: a smaller problem
```

### Sorting with a key
```python
students = [("Ravi", 88), ("Anu", 95)]
sorted(students, key=lambda s: s[1], reverse=True)   # by marks, high to low
sorted(students, key=lambda s: (-s[1], s[0]))        # marks high to low, then name A-Z
```

### Tree (binary search tree)
```python
class TreeNode:
    def __init__(self, value):
        self.value, self.left, self.right = value, None, None

def inorder(node):                     # left, root, right -> sorted order for a BST
    if node is None:
        return []
    return inorder(node.left) + [node.value] + inorder(node.right)
```

### Graph: BFS (shortest path in steps) and DFS
```python
from collections import deque
graph = {"A": ["B", "C"], "B": ["A", "D"], "C": ["A"], "D": ["B"]}

def bfs(start):
    visited = {start}
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph[node]:
            if nxt not in visited:
                visited.add(nxt)
                queue.append(nxt)
    return visited

def dfs(node, visited=None):
    visited = visited if visited is not None else set()
    visited.add(node)
    for nxt in graph[node]:
        if nxt not in visited:
            dfs(nxt, visited)
    return visited
```

## Practice

Copy the practice file into your own folder and solve it there (see
[../README.md](../README.md)):

```
mkdir learning/03_dsa/my_solutions
copy learning/03_dsa/practice_problems.py learning/03_dsa/my_solutions/
python learning/03_dsa/my_solutions/practice_problems.py
```

Above every solution, write its Big-O as a comment, for example
`# Time: O(n)  Space: O(n)`. The self-check tests correctness;
`/review-practice` checks your Big-O.

| # | Problem | Practises | Level |
|---|---------|-----------|-------|
| 1 | Browser back button | stack | Easy |
| 2 | Railway ticket counter | queue (`deque`) | Easy |
| 3 | Merge two token counters | two pointers | Easy |
| 4 | Exam rank list | sorting with a key | Easy |
| 5 | Two gifts within budget | hashing (dict) | Medium |
| 6 | Best sales streak | sliding window | Medium |
| 7 | Phones within budget | binary search | Medium |
| 8 | Reverse the train | linked list | Medium |
| 9 | Folder size | recursion (tree) | Hard |
| 10 | Fewest metro stops | graph BFS | Hard |

## Final projects

1. **Undo / redo text editor** - two stacks: typing pushes to undo, undo moves the
   change to redo. Print the text after every command.
2. **Hospital token system** - a queue for normal patients and a priority queue
   (`heapq`) for emergencies; always serve emergencies first.
3. **Metro route planner** - load stations and lines from a file into a graph,
   then print the route with the fewest stops (BFS) and where to change lines.
