"""
AHC006 - Kyocera Programming Contest
解法思路：贪心 TSP 选单 + 最近邻路径规划
  - 从 1000 个候选订单中选出 50 个（选距离餐厅最近的订单）
  - 对选出的 50 个订单用最近邻启发式规划配送顺序
"""

import sys
import math

input = sys.stdin.readline


def dist(ax, ay, bx, by):
    return math.sqrt((ax - bx) ** 2 + (ay - by) ** 2)


def solve():
    # 输入：餐厅坐标
    sx, sy = map(int, input().split())

    # 订单数量（固定 1000）
    N = int(input())
    orders = []
    for i in range(N):
        ax, ay, bx, by = map(int, input().split())
        orders.append((ax, ay, bx, by, i))

    # 策略：选取到餐厅距离（取餐点距离）最近的 50 个订单
    orders_sorted = sorted(
        orders,
        key=lambda o: dist(sx, sy, o[0], o[1])
    )
    selected = orders_sorted[:50]

    # 最近邻 TSP：从餐厅出发，每次选最近的未访问取餐点
    # 访问顺序：餐厅 -> pick_i -> deliver_i -> ... -> 餐厅
    visited = [False] * 50
    route = []
    cx, cy = sx, sy

    for _ in range(50):
        best_idx = -1
        best_d = float('inf')
        for j in range(50):
            if not visited[j]:
                ax, ay = selected[j][0], selected[j][1]
                d = dist(cx, cy, ax, ay)
                if d < best_d:
                    best_d = d
                    best_idx = j
        visited[best_idx] = True
        route.append(best_idx)
        # 移动到取餐点，再移动到配送点
        cx, cy = selected[best_idx][2], selected[best_idx][3]

    # 输出：50 行，每行是 orders 的原始编号（1-indexed）
    for idx in route:
        print(selected[idx][4] + 1)


solve()
