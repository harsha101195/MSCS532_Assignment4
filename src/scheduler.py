
from priority_queue import BinaryHeapPQ, Task
import random

def simulate_scheduler(num_tasks=20, is_max_heap=True, seed=42):
    random.seed(seed)
    pq = BinaryHeapPQ(is_max_heap=is_max_heap)
    current_time = 0.0
    order = []
    for tid in range(num_tasks):
        pr = random.randint(1, 100)
        arrival = current_time + random.random()
        deadline = arrival + random.uniform(1, 20)
        pq.insert(Task(priority=pr, task_id=tid, arrival_time=arrival, deadline=deadline))
        current_time = arrival
    while not pq.is_empty():
        t = pq.extract_top()
        order.append((t.task_id, t.priority))
    return order

if __name__ == "__main__":
    order = simulate_scheduler()
    print(order[:10])
