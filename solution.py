"""
AHC006 - Food Delivery
解法思路：贪心选单 + 最近邻 TSP 路径规划

题目：
  - 800×800 平面，办公室在 (400,400)
  - 1000 个订单，每个订单 (a,b) -> (c,d)（曼哈顿距离 >= 100）
  - 从 1000 个中选 50 个订单，规划路径使总曼哈顿距离最短
  - 路径从 (400,400) 出发，最终回到 (400,400)
  - 每个订单必须先经过取餐点 (a,b)，再经过配送点 (c,d)
  - 得分 = round(10^8 / (1000 + T))，T 为总行程

策略：
  1. 用贪心选离办公室最近的 50 个订单（以取餐点距离为准）
  2. 对选出的订单用最近邻启发式规划路径：
     从当前点出发，每次选最近的未访问取餐点，取餐后立即送餐

输入格式：
  1000 行，每行 a_i b_i c_i d_i

输出格式：
  m r_1 ... r_m         （m=50，选出的订单编号，1-indexed）
  n x_1 y_1 ... x_n y_n （路径经过的所有坐标点）
"""

import sys

input = sys.stdin.readline


def manhattan(ax, ay, bx, by):
    return abs(ax - bx) + abs(ay - by)


def solve():
    orders = []
    for i in range(1000):
        a, b, c, d = map(int, input().split())
        orders.append((a, b, c, d, i + 1))  # 1-indexed

    OX, OY = 400, 400

    # 按取餐点到办公室的曼哈顿距离排序，选最近的 50 个
    orders_sorted = sorted(orders, key=lambda o: manhattan(OX, OY, o[0], o[1]))
    selected = orders_sorted[:50]

    # 最近邻 TSP：从办公室出发
    # 状态：已取餐但未送餐的订单 in_hand，未访问的订单 unvisited
    visited = [False] * 50
    route = [(OX, OY)]  # 路径坐标列表
    cx, cy = OX, OY
    order_indices = []  # 选出订单的访问顺序

    for _ in range(50):
        # 选最近的未访问取餐点
        best_idx = -1
        best_d = float('inf')
        for j in range(50):
            if not visited[j]:
                d = manhattan(cx, cy, selected[j][0], selected[j][1])
                if d < best_d:
                    best_d = d
                    best_idx = j
        visited[best_idx] = True
        order_indices.append(best_idx)
        # 去取餐
        ax, ay = selected[best_idx][0], selected[best_idx][1]
        route.append((ax, ay))
        # 立即送餐
        cx_d, cy_d = selected[best_idx][2], selected[best_idx][3]
        route.append((cx_d, cy_d))
        cx, cy = cx_d, cy_d

    # 回到办公室
    route.append((OX, OY))

    # 输出
    order_ids = [selected[i][4] for i in order_indices]
    print(f"50 {' '.join(map(str, order_ids))}")

    coords = []
    for x, y in route:
        coords.append(str(x))
        coords.append(str(y))
    print(f"{len(route)} {' '.join(coords)}")


solve()
