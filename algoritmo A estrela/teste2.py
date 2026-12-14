import sys,math
from queue import PriorityQueue

frontier = PriorityQueue()
frontier.put((5, 5))
frontier.put((10, 10))
frontier.put((7, 7))
frontier.put((8, 8))
frontier.put((0, 1))
frontier.put((1, 0))

print(frontier.get())
print(frontier.get())
print(frontier.get())
print(frontier.get())