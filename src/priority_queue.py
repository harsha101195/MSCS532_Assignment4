
from dataclasses import dataclass, field
from typing import List, Optional

@dataclass(order=True)
class Task:
    priority: int
    task_id: int = field(compare=False)
    arrival_time: float = field(default=0.0, compare=False)
    deadline: Optional[float] = field(default=None, compare=False)
    payload: Optional[dict] = field(default=None, compare=False)

class BinaryHeapPQ:
    def __init__(self, is_max_heap: bool = True):
        self.data: List[Task] = []
        self.is_max_heap = is_max_heap

    def compare(self, a: Task, b: Task) -> bool:
        return a.priority > b.priority if self.is_max_heap else a.priority < b.priority

    def parent(self, i): return (i - 1) // 2
    def left(self, i): return 2 * i + 1
    def right(self, i): return 2 * i + 2

    def insert(self, task: Task):
        self.data.append(task)
        i = len(self.data) - 1
        while i > 0 and self.compare(self.data[i], self.data[self.parent(i)]):
            p = self.parent(i)
            self.data[i], self.data[p] = self.data[p], self.data[i]
            i = p

    def is_empty(self) -> bool:
        return len(self.data) == 0

    def peek(self):
        return self.data[0] if self.data else None

    def extract_top(self):
        if self.is_empty():
            return None
        top = self.data[0]
        last = self.data.pop()
        if self.data:
            self.data[0] = last
            self.heapify_down(0)
        return top

    def heapify_down(self, i: int):
        n = len(self.data)
        while True:
            l, r = 2 * i + 1, 2 * i + 2
            best = i
            if l < n and self.compare(self.data[l], self.data[best]):
                best = l
            if r < n and self.compare(self.data[r], self.data[best]):
                best = r
            if best == i:
                break
            self.data[i], self.data[best] = self.data[best], self.data[i]
            i = best

    def change_priority(self, task_index: int, new_priority: int):
        if task_index < 0 or task_index >= len(self.data):
            raise IndexError("task_index out of range")
        old_priority = self.data[task_index].priority
        self.data[task_index].priority = new_priority
        if (self.is_max_heap and new_priority > old_priority) or (not self.is_max_heap and new_priority < old_priority):
            i = task_index
            while i > 0 and self.compare(self.data[i], self.data[self.parent(i)]):
                p = self.parent(i)
                self.data[i], self.data[p] = self.data[p], self.data[i]
                i = p
        else:
            self.heapify_down(task_index)
