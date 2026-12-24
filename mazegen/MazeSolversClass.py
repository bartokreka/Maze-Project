# -*- coding: utf-8 -*-
"""
Created on Wed Apr 29 13:24:09 2026

@author: Vagrant
"""

# # BFS to find shortest path; also collect visited order for animation
# def bfs_solve(m, start, end):
#     H, W = m.shape[:2]
#     q = deque([start])
#     prev = {start: None}
#     visit_order = [start]
#     while q:
#         current = q.popleft()
#         if current == end:
#             break
#         for nb in neighbors(current[0], current[1], m):
#             if nb not in prev:
#                 prev[nb] = current
#                 q.append(nb)
#                 visit_order.append(nb)
#     # reconstruct path
#     if end not in prev:
#         return None, visit_order
#     path = []
#     current = end
#     while current is not None:
#         path.append(current)
#         current = prev[current]
#     path.reverse()
#     return path, visit_order

# path, visit_order = bfs_solve(maze_closed, entry, exit)