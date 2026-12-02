class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        n=len(isConnected)
        visted=set()
        province=0
        def dfs(node):
            visted.add(node)
            for neighbor in range(n):
                if isConnected[node][neighbor] == 1 and neighbor not in visted:
                    dfs(neighbor)
        for city in range(n):
            if city not in visted:
                province+=1
                dfs(city)
        return province