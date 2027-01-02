# Last updated: 1/2/2027, 6:03:06 PM
1class LRUCache:
2
3    def __init__(self, capacity: int):
4        self.n = capacity
5        self.cache = {}
6        self.count = {}
7        self.queue = []
8        self.head = 0
9
10    def use(self, key):
11        self.queue.append(key)
12        if key in self.count:
13            self.count[key] += 1
14        else:
15            self.count[key] = 1
16
17    def get(self, key):
18        if key not in self.cache:
19            return -1
20        self.use(key)
21        return self.cache[key]
22    def put(self, key: int, value: int) -> None:
23        self.cache[key] = value
24        self.use(key)
25        if len(self.cache) > self.n:
26            while True:
27                old = self.queue[self.head]
28                self.head += 1
29                self.count[old] -= 1
30
31                if self.count[old] == 0:
32                    del self.cache[old]
33                    del self.count[old]
34                    break
35
36
37# Your LRUCache object will be instantiated and called as such:
38# obj = LRUCache(capacity)
39# param_1 = obj.get(key)
40# obj.put(key,value)