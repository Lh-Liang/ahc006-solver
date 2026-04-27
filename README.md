# AHC006 - Food Delivery Solver

AtCoder Heuristic Contest 006「Food Delivery」的 Python 解法与评测脚本。

## 题目概述

- 800×800 的平面，AtCoder 办公室在 (400, 400)
- 今日共有 1000 个外卖订单，第 i 个订单为从餐厅 (a_i, b_i) 配送到目的地 (c_i, d_i)
- 外卖员 Takahashi 今日配额为处理恰好 **50 个订单**
- 可自由选择任意 50 个订单，并规划路径（从办公室出发，最终返回办公室）
- 对每个选中的订单，必须先访问取餐点再访问配送点
- 移动时间 = 曼哈顿距离，目标：**最小化总行程时间 T**
- 得分 = round(10^8 / (1000 + T))

## 输入格式

```
a_1 b_1 c_1 d_1
...
a_1000 b_1000 c_1000 d_1000
```

- 每行为一个订单的取餐坐标和配送坐标
- 坐标范围 [0, 800]，且曼哈顿距离 |a_i-c_i|+|b_i-d_i| ≥ 100

## 输出格式

```
m r_1 ... r_m
n x_1 y_1 ... x_n y_n
```

- 第一行：选中的订单数 m=50，以及订单编号（1-indexed）
- 第二行：路径经过的坐标点数 n，以及各点坐标
- 路径需满足：从 (400,400) 出发，回到 (400,400)，且每个订单先访问取餐点再访问配送点

## 环境要求

- Python 3.10 ~ 3.14
- ale_bench（ALE-Bench 工具包）
- Docker（运行评测容器）
- WSL2（Windows 用户需要）

## 安装

### Linux / WSL

**1. 安装 Docker**

按照 [docker.com 官方文档](https://docs.docker.com/engine/install/) 安装 Docker。

**2. 安装 CairoSVG 系统依赖**

```bash
sudo apt install libcairo2-dev libffi-dev
```

**3. 安装 ALE-Bench Toolkit**

```bash
git clone https://github.com/SakanaAI/ALE-Bench.git ~/ALE-Bench
cd ~/ALE-Bench
python3 -m venv ~/ale-bench-env
source ~/ale-bench-env/bin/activate
pip install ".[eval]"
```

**4. 构建 Docker 镜像**

```bash
cd ~/ALE-Bench
bash ./scripts/docker_build_all.sh $(id -u) $(id -g)
```

## 使用方法

### Linux / WSL

```bash
source ~/ale-bench-env/bin/activate
cd /path/to/ahc006-solver
python3 eval.py
```

### Windows（PowerShell 调用 WSL）

```powershell
wsl -e bash -lc "source ~/ale-bench-env/bin/activate && cd /path/to/ahc006-solver && python3 eval.py"
```

## 解法说明

贪心选单 + 最近邻 TSP：

1. **订单筛选**：将 1000 个订单按取餐点到办公室的曼哈顿距离排序，选最近的 50 个
2. **路径规划**：最近邻启发式，从当前位置每次选最近的未访问取餐点，取餐后立即送达

## 文件结构

```
ahc006-solver/
├── solution.py   # 解法主程序（由 ale_bench 调用）
├── eval.py       # 评测脚本
└── README.md     # 说明文档
```
