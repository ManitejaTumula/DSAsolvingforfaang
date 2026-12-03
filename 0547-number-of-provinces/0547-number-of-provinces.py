from collections import deque
class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
       n =len(isConnected)
       visted=set()
       provinces=0
       for city in range(n):
        if city not in visted:
            provinces+=1
            
            queue=deque([city])
            visted.add(city)
            while queue:
                node=queue.popleft()
                for neighbour in range(n):
                    if isConnected[node][neighbour]==1 and neighbour not in visted:
                        visted.add(neighbour)
                        queue.append(neighbour)
       return provinces

