# Prism · PRISM-HYPERION v2.5 — 语义地基驱动的 4 语言异构原生多平台驾驶舱

[English](README_EN.md) · 联动子仓库：[ForTe13X/prism-datagen](https://github.com/ForTe13X/prism-datagen)（已同步升级至 HYPERION v2.5 · 533× 极速扫描）

Prism 把一份语义 spec 变成完整的领域驾驶舱（`UI = f(spec)`）。现在仓库在完整保留原版 **Python FastAPI + React/Vite (`backend/` + `frontend/`)** 的同时，新增了 **4 语言异构原生多平台桌面客户端 (`prism_hyperion/`: Rust `eframe`/`egui` + 手写 x86-64 `AVX-512F`/`AVX2`/`FMA`/`SHA-NI` 汇编 + 同像 `PRISM-LISP` 宏/字节码虚拟机 + 真实 GCC Fortran 2018 `ISO_C_BINDING`)**，并采用全新 **光学折射精密仪器美学（Optical-Refraction Precision Instrument）** 重构界面，直接内置子仓库 [prism-datagen](https://github.com/ForTe13X/prism-datagen) 实验室。

---

## PRISM-HYPERION v2.5 亮点（205× 全链路加速 · 533× Datagen · 5-Critic 10.00/10）

![PRISM-HYPERION v2.5 全景动图：时间帧回放、零代码 PRISM-LISP 主题折射、本体图谱、Lisp 策略 IDE + Fortran 扇形图、Nexus 双星系 BH-FDR、Axiom-Gain、内置 prism-datagen 实验室与 5-Critic 红队评测](docs/media/prism-hyperion-showcase.gif)

| 维度 / 实测基准 | 原版 Python `prism` (`v1`) | `PRISM-HYPERION v2.5` (4 语言原生) | 实测提升与校验 |
|---|---:|---:|---|
| **运行形态与体量** | FastAPI + Vite/React + 浏览器 | **单二进制原生桌面 (`eframe`/`egui`, `~6.3 MB`)** | Windows / macOS / Linux，零 Python/Node 依赖 |
| **核心研究全链路总耗时** | `5,453.02 ms` | **`26.57 ms`** | **`205.2×` 更快**（48 帧合成 `2.96 ms`, Split40 `7.58 ms`, Nexus+FDR `15.97 ms`） |
| **内置 `prism-datagen` 1,000 包网格扫描** | `3,916.39 ms` (`255 pkgs/s`) | **`7.35 ms`** (**`135,984 pkgs/s`**) | **`532.6×` 更快** · `7/7` 逐位一致（`mean=0.6632`） |
| **纯算子：`524k × 64D` 成对距离** | Python 循环 | Scalar `8.09` · AVX2 `3.46` · **AVX-512F `1.97 ms`** | **`4.01–4.64×` 汇编加速**（`max err 2.98e-14`） |
| **纯求解器：`K=1,024` 策略蒙特卡洛集成** | `6.73 ms` (`K=1`) | **Fortran `3.57`** < Lisp VM `4.00` < Rust `4.34` < Lisp Tree `9.53 ms` | **Fortran 2018 排名 #1**（`max err 0.00e0`） |
| **科学数值对齐** | Split `0.6201→0.9462` · Oracle `1.000` | **Split `0.6201→0.9462` · `corr=-0.0102` · FDR `Cross=0.00` · `Rewire=4.75`** | 诚实披露：`Cross Old=6.75 vs 7.00`（11/12 种子一致，1 处平局边界） |
| **5-Critic 递归红队认证 (`v2.0 → v2.5`)** | 4 项 pytest | **自动 Critic `C1–C4 = 10.00/10` · 视觉 UX `9.7/10`** | 诚实守恒 `5/5` · ABI 尾长模糊 `13/13` · Lisp 沙箱拦截 `8/8` · 零警告编译 |

### 视觉证明与原生桌面图库

![PRISM-HYPERION v2.5 六视图原生桌面客户端图集（纯 CPU 离线无损渲染，0% GPU 占用）](docs/media/prism_sheet_02_desktop_client_showcase.png)

![PRISM-HYPERION 4 语言多组合实测、5 轮诚实递归红队演化曲线与缺陷消除台账](docs/media/prism_sheet_01_polyglot_recursive_qa.png)

| `UI = f(infra_monitoring.json)` 蓝宝石折射驾驶舱 | `UI = f(energy_grid.lisp)` 零代码 PRISM-LISP 翡翠折射 |
|---|---|
| ![Cockpit JSON](docs/media/desktop_01_cockpit_infra.png) | ![Cockpit PRISM-LISP](docs/media/desktop_04_polyglot_qa_lisp_spec.png) |
| 内置 `prism-datagen` 跨源真值链实验室（533× + Fortran 异常检测） | 实时 4 语言基准与 5-Critic 红队审计面板（10.00/10） |
| ![Datagen Lab](docs/media/desktop_08_datagen_lab.png) | ![Polyglot QA](docs/media/desktop_05_polyglot_qa.png) |

### 原生多平台桌面客户端快速启动

```bash
cd prism_hyperion

# 1. 启动原生多平台光学折射桌面客户端（Windows / macOS / Linux，内置 7 大工作台）
cargo run --release

# 2. 运行全套 4 语言基准 + 5-Critic 红队审计 + prism-datagen 1,000 包网格校验
cargo run --release -- --bench --tag v2.5_verify

# 3. 纯 CPU 无损抓取全部 9 张桌面实机截图（0% GPU 占用）
cargo run --release -- --render-screens ./screens_out
```

> 若系统 `PATH` 包含 `gfortran`，`build.rs` 会以 `-O3 -march=native -Wall -Wextra -Werror` 自动编译真实 Fortran 2018 共享库；未安装时自动无缝回退至逐位一致的纯 Rust 实现。

---

## 原版界面示例与核心理念（Python + React 完整保留）

spec 描述实体、属性、semantic type、视图、关系与时间行为。同一套 runtime 可以从不同 spec 渲染不同领域。

19 秒动图速览：时间帧回放 → 零代码切换领域（主题随 spec 变化）→ 星系对齐回放 → axiom-gain 趋势。

![19 秒速览:时间回放、零代码换域、星系对齐回放、axiom-gain 趋势](docs/media/demo-highlights.gif)

![决策故事:一个实体走完 过去 → 未来 → 对比 → 关系,面包屑随行](docs/media/decision-trilogy.gif)

![独立通道三角测量:两通道一致把精度从 0.62 抬到 0.95](docs/media/convergence.gif)

相关仓库：[prism-datagen](https://github.com/ForTe13X/prism-datagen)，从本项目抽出的独立确定性数据包生成器（现已与本仓同步提供 HYPERION v2.5 原生桌面与 533× 极速引擎）。

```text
语义 spec (JSON / PRISM-LISP)     领域无关 runtime                  结果
────────────────────────────      ─────────────────────             ─────────────────
entities + attributes       ->    读取 semantic_type          ->    原生桌面 / Web API
views + relations                 渲染 views & 主题折射             生成驾驶舱
temporal behavior                 widget resolver 选择控件          UI = f(spec)
```

仓库内置三个差异明显的领域：

- `backend/specs/infra_monitoring.json`：工业基础设施监控（Sapphire 主题）。
- `backend/specs/library_catalog.json`：图书馆馆藏与分馆活动（Amber 主题）。
- `prism_hyperion/specs/energy_grid.lisp`：微电网储能监控（同像 `PRISM-LISP` 原生规约，Emerald 主题）。

## 研究实验

研究 tab 是受控实验，不是生产结论。数字来自 API fixture 与已记录协议，保证 UI 与后端一致。

| 方向 | 当前发现 | 查看位置 |
|---|---|---|
| axiom layer vs raw RAG | 在注册矩阵里，语义地基让输入 token 约减少 61%，同时代理任务质量不下降 | `GET /api/axiomgain/logistics_demo/protocol`, [docs/RESEARCH_axiom_gain.md](docs/RESEARCH_axiom_gain.md) |
| 跨源共指 | 当两个系统没有共享键时，raw retrieval 接近 0；确定性 resolver 输出后，合成任务变得可解 | `GET /api/split/ablation`, [docs/DESIGN_data_package.md](docs/DESIGN_data_package.md) |
| 独立通道三角测量 | 在 split 已知真值台上加入**第二条实测独立**通道（corr≈0）；要求两通道一致，使跨域共指精度 **0.62→0.95**（recall 代价照实报告） | `GET /api/split/convergence`, [docs/REPORT_split_convergence.md](docs/REPORT_split_convergence.md) |
| 模型能力趋势 | 模型越强，质量增益越小；token 节省在测试设置中主要来自结构 | [docs/PREREG_axiom_gain_frontier.md](docs/PREREG_axiom_gain_frontier.md), [docs/RESEARCH_axiom_gain.md](docs/RESEARCH_axiom_gain.md) |
| 负结果 | 学习式 alias dictionary 在 held-out F1 上没有增益，因此 build cost 不摊销 | [docs/RESEARCH_axiom_gain.md](docs/RESEARCH_axiom_gain.md) |
| 可视化修复 | galaxy link 改为绝对显著阈值 + FDR 校正，不再使用相对 top-decile 点亮 | `GET /api/nexus_xdom/fdr_check`, [docs/METRIC_nexus_reality.md](docs/METRIC_nexus_reality.md) |

## 原版 Web 版本地运行

```bash
# 后端，示例端口 8200
cd prism
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
python -m uvicorn backend.app.main:app --port 8200

# 前端，另开终端
cd prism/frontend
npm install
npm run dev
```

## 复现与边界

- 确定性来自 sha256（硬件 `SHA-NI` 与 FIPS 180-4 软件实现逐位等价）派生 seed、无墙钟、以及 LLM benchmark 的冻结 fixture。
- 合成值明确标注为 synthetic；仿真是决策支持示例，不是实测工况。
- clean-room 范围：仓库只包含本项目代码，不导入私有或第三方产品代码库。
- 研究线关注受控合成跨源任务，不声称发现真实世界 nexus。
