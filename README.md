# AHC006 - Kyocera Solver

Kyocera Programming Contest（AtCoder Heuristic Contest 006）的 Python 解法与评测脚本。

## 题目概述

- 在一个坐标平面上有一家餐厅和 1000 个候选订单
- 每个订单包含一个取餐点和一个配送点
- 从中选出 50 个订单，规划最优配送路线
- 目标：最小化总行驶距离（类 TSP 问题）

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
# Linux / WSL
sudo apt install libcairo2-dev libffi-dev
```

**3. 安装 ALE-Bench Toolkit**

```bash
# 克隆 ALE-Bench 仓库并安装
git clone https://github.com/SakanaAI/ALE-Bench.git ~/ALE-Bench
cd ~/ALE-Bench

# 创建虚拟环境
python3 -m venv ~/ale-bench-env
source ~/ale-bench-env/bin/activate

# 安装（含评测依赖）
pip install ".[eval]"
```

**4. 构建 Docker 镜像**

```bash
cd ~/ALE-Bench

# 构建所有评测镜像
bash ./scripts/docker_build_all.sh $(id -u) $(id -g)

# 或仅构建指定版本
bash ./scripts/docker_build_202301.sh $(id -u) $(id -g)
```

## 使用方法

### Linux / WSL（在终端内）

```bash
# 激活环境
source ~/ale-bench-env/bin/activate

cd /path/to/ahc006-solver

# 完整评测（full 版，50 个 case，8 workers）默认
python3 eval.py
```

### Windows（通过 CMD 或 PowerShell 直接调用 WSL）

无需打开 WSL 终端，在 Windows 的 CMD / PowerShell / Terminal 中直接运行：

```powershell
# 完整评测（full 版，50 个 case，8 workers）默认
wsl -e bash -lc "source ~/ale-bench-env/bin/activate && cd /path/to/ahc006-solver && python3 eval.py"
```

> **说明：**
> - `wsl -e bash -lc` 会启动一个 WSL login shell 并执行引号内的命令
> - 将 `/path/to/ahc006-solver` 替换为项目在 WSL 中的实际路径（例如 `/mnt/d/86134/Documents/GitHub/ahc006-solver`）
> - 确保 WSL 中已安装 ale_bench 虚拟环境（见上方安装步骤）

## 解法说明

贪心策略分两步：

1. **订单筛选**：从 1000 个候选订单中，按取餐点到餐厅的距离排序，选取最近的 50 个
2. **路径规划**：对选出的 50 个订单用最近邻启发式（Nearest Neighbor Heuristic）规划配送顺序，从餐厅出发，每次选取距当前位置最近的未访问取餐点

## 文件结构

```
ahc006-solver/
├── solution.py   # 解法主程序（由 ale_bench 调用）
├── eval.py       # 评测脚本
└── README.md     # 说明文档
```
