from collections import defaultdict
import heapq
class TaskManager:

    def __init__(self, tasks: List[List[int]]):
        self.tasks = defaultdict(tuple)
        self.heap = []
        for task in tasks:
            self.add(*task)

    def add(self, userId: int, taskId: int, priority: int) -> None:
        self.tasks[taskId] = (priority, userId)
        heapq.heappush(self.heap, (-priority, -taskId, userId))

    def edit(self, taskId: int, newPriority: int) -> None:
        self.tasks[taskId] = (newPriority, self.tasks[taskId][1])
        heapq.heappush(self.heap, (-newPriority, -taskId, self.tasks[taskId][1]))

    def rmv(self, taskId: int) -> None:
        del self.tasks[taskId]

    def execTop(self) -> int:
        if not self.tasks:
            return -1
        while self.heap:
            top = heapq.heappop(self.heap)
            if -top[1] in self.tasks and self.tasks[-top[1]] == (-top[0], top[2]):
                del self.tasks[-top[1]]
                return top[2]


# Your TaskManager object will be instantiated and called as such:
# obj = TaskManager(tasks)
# obj.add(userId,taskId,priority)
# obj.edit(taskId,newPriority)
# obj.rmv(taskId)
# param_4 = obj.execTop()
