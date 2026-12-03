from collections import deque

class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # 1. Assign each ungrouped (-1) item its own unique group ID
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1

        # 2. Build dependency graphs for items and groups
        item_graph = [[] for _ in range(n)]
        item_indegree = [0] * n
        group_graph = [[] for _ in range(group_id)]
        group_indegree = [0] * group_id

        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1

        # Helper: Kahn's Algorithm (BFS Topological Sort)
        def topo_sort(graph: list[list[int]], indegree: list[int]) -> list[int]:
            q = deque(i for i, deg in enumerate(indegree) if deg == 0)
            order = []
            while q:
                node = q.popleft()
                order.append(node)
                for nxt in graph[node]:
                    indegree[nxt] -= 1
                    if indegree[nxt] == 0:
                        q.append(nxt)
            return order if len(order) == len(graph) else []

        # 3. Sort both items and groups
        item_order = topo_sort(item_graph, item_indegree)
        group_order = topo_sort(group_graph, group_indegree)
        if not item_order or not group_order:
            return []

        # 4. Bucket sorted items by group, then combine in group_order
        buckets = [[] for _ in range(group_id)]
        for item in item_order:
            buckets[group[item]].append(item)

        ans = []
        for g in group_order:
            ans.extend(buckets[g])
        return ans