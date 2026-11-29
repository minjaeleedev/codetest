from collections import deque


class Solution:
    def friendRequests(
        self, n: int, restrictions: list[list[int]], requests: list[list[int]]
    ) -> list[bool]:
        graph = {n: set() for n in range(n)}
        res = []
        for u, v in requests:
            # let connect first
            graph[u].add(v)
            graph[v].add(u)

            # bfs - visit all nodes
            q = deque([])
            q.append(u)
            vis = [False] * n
            vis[u] = True
            while q:
                cur = q.popleft()
                for nx in graph[cur]:
                    if not vis[nx]:
                        vis[nx] = True
                        q.append(nx)

            nodes = set([i for i, _ in enumerate(vis) if vis[i]])
            restricted = False
            for x, y in restrictions:
                if len(nodes & set([x, y])) == 2:
                    restricted = True
                    break

            if restricted:
                graph[u].remove(v)
                graph[v].remove(u)
                res.append(False)
            else:
                res.append(True)

        return res
