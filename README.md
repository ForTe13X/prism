<div align="center">

# Prism · PRISM-HYPERION v2.5

**语义地基驱动的 4 语言原生驾驶舱与受控研究平台（`UI = f(spec)`）**  
<sub>单份声明式规约（JSON / 同像 PRISM-LISP）直接折射出完整领域驾驶舱；内置 Rust · x86-64 AVX-512/SHA-NI · PRISM-LISP VM · Fortran 2018 引擎及 Python/React Web 基线。</sub>

<p>
  <a href="#多语言引擎性能基准">性能基准</a> ·
  <a href="#受控研究与-5-轮红队硬化">研究与红队</a> ·
  <a href="#4-语言杠杆矩阵与折射架构">架构与矩阵</a> ·
  <a href="#原生桌面图库">桌面图库</a> ·
  <a href="#快速开始">快速开始</a> ·
  <a href="https://github.com/ForTe13X/prism-datagen">子仓库 prism-datagen</a> ·
  <strong><a href="README_EN.md">English</a></strong>
</p>

</div>

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/charts/kpi-strip-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="docs/charts/kpi-strip-light.svg" />
    <img src="docs/charts/kpi-strip-dark.svg" alt="核心实测指标：205.2× 核心全链路加速、532.6× Datagen 1K 扫描、10.0/10 4-Critic 自动红队满分、~61% Axiom 输入 Token 节省" width="960" />
  </picture>
</p>

<p align="center">
  <img src="docs/media/prism-hyperion-showcase.gif" alt="PRISM-HYPERION v2.5 全景演示：时间帧回放、PRISM-LISP 零代码主题折射、本体图谱、Lisp 策略 + Fortran 扇形图、Nexus BH-FDR 双星系与 5-Critic 审计" width="900" />
  <br />
  <sub>单二进制原生桌面（<code>~6.3 MB</code>，<code>eframe/egui</code> 光学折射界面，内置 7 大工作台）· 同步集成 <a href="https://github.com/ForTe13X/prism-datagen">prism-datagen</a></sub>
</p>

---

## 多语言引擎性能基准

`prism_hyperion/` 在完整保留原版 **Python FastAPI + React/Vite（`backend/` + `frontend/`）** 栈的前提下，以 4 语言异构架构将核心研究全链路从 `5,453.0 ms` 压至 **`26.57 ms`（`205.2×`）**、内置 `prism-datagen` 1,000 包网格扫描压至 **`7.35 ms`（`532.6×`）**；手写 `AVX-512F` 汇编在 `524k × 64D` 距离算子上达 `4.11×` 提速，真实 `Fortran 2018` 在 `K=1,024` 蒙特卡洛策略集成上拔得头筹（`3.57 ms`, `err = 0.00e0`）。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/charts/polyglot-perf-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="docs/charts/polyglot-perf-light.svg" />
    <img src="docs/charts/polyglot-perf-dark.svg" alt="Python v1 至 HYPERION v2.5 全链路加速与纯算子/策略求解器实测对决" width="960" />
  </picture>
</p>

---

## 受控研究与 5 轮红队硬化

所有研究标签页均为可复现受控合成实验（含明确负结果披露，绝非生产夸大）：独立双通道三角测量将跨域共指精度由 `0.6201` 抬升至 **`0.9462`**（`corr = -0.0102`），语义地基相对裸 RAG 结构性节省 **`~61%`** 输入 Token，BH-FDR 门控将假阳性跨域连边从 `6.75` 归零至 **`0.00`**；引擎历经 5 轮零粉饰红队递归硬化（`v2.0 → v2.5`），实现自动 Critic **`10.00 / 10`** 与视觉 UX **`9.7 / 10`**。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/charts/research-critic-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="docs/charts/research-critic-light.svg" />
    <img src="docs/charts/research-critic-dark.svg" alt="受控研究指标、数值对齐与 5 轮递归红队硬化曲线" width="960" />
  </picture>
</p>

---

## 4 语言杠杆矩阵与折射架构

每种语言均按实测胜出领域分工（并自动守卫 `d ≥ 8` 规避小维度 `AVX-512 vzeroupper` 陷阱）；单份声明式规约直接折射出 7 大原生工作台与对应视觉主题，无需修改一行引擎代码。

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/charts/leverage-arch-dark.svg" />
    <source media="(prefers-color-scheme: light)" srcset="docs/charts/leverage-arch-light.svg" />
    <img src="docs/charts/leverage-arch-dark.svg" alt="4 语言异构杠杆矩阵与 UI=f(spec) 语义折射架构" width="960" />
  </picture>
</p>

---

## 原生桌面图库

<table>
  <tr>
    <td width="50%" align="center">
      <a href="docs/media/desktop_01_cockpit_infra.png"><img src="docs/media/desktop_01_cockpit_infra.png" alt="infra_monitoring.json 蓝宝石折射驾驶舱" width="100%" /></a><br />
      <sub><strong><code>UI = f(infra_monitoring.json)</code></strong> · 蓝宝石折射工业管网驾驶舱</sub>
    </td>
    <td width="50%" align="center">
      <a href="docs/media/desktop_04_polyglot_qa_lisp_spec.png"><img src="docs/media/desktop_04_polyglot_qa_lisp_spec.png" alt="energy_grid.lisp 零代码 PRISM-LISP 翡翠折射驾驶舱" width="100%" /></a><br />
      <sub><strong><code>UI = f(energy_grid.lisp)</code></strong> · 同像 PRISM-LISP 零代码翡翠折射</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" align="center">
      <a href="docs/media/desktop_08_datagen_lab.png"><img src="docs/media/desktop_08_datagen_lab.png" alt="内置 prism-datagen 实验室" width="100%" /></a><br />
      <sub><strong>内置 <code>prism-datagen</code> 实验室</strong> · 533× 扫描 + Fortran 异常检测</sub>
    </td>
    <td width="50%" align="center">
      <a href="docs/media/desktop_05_polyglot_qa.png"><img src="docs/media/desktop_05_polyglot_qa.png" alt="实时 4 语言基准与 5-Critic 红队审计面板" width="100%" /></a><br />
      <sub><strong>Polyglot &amp; 5-Critic QA</strong> · 205.2× 实测基准与 10.00/10 红队认证</sub>
    </td>
  </tr>
</table>

---

## 快速开始

### 4 语言原生桌面客户端（`prism_hyperion/`）

```bash
cd prism_hyperion
cargo run --release                                    # 启动多平台光学折射桌面客户端（7 大工作台）
cargo run --release -- --bench --tag v2.5_verify       # 运行全套 4 语言基准 + 5-Critic 红队 + 1K Datagen 校验
cargo run --release -- --render-screens ./screens_out  # 纯 CPU 无损抓取全部 9 张实机截图（0% GPU）
```

> 若系统 `PATH` 存在 `gfortran`，`build.rs` 自动以 `-O3 -march=native -Werror` 编译真实 Fortran 2018 共享库；未安装时自动回退至逐位一致纯 Rust 路径。

### 原版 Web 栈（FastAPI + React/Vite）

```bash
python -m venv .venv && .\.venv\Scripts\activate       # macOS/Linux: source .venv/bin/activate
pip install -r backend/requirements.txt
python -m uvicorn backend.app.main:app --port 8200     # 另开终端: cd frontend && npm install && npm run dev
```

---

<details>
<summary><strong>研究文档索引、原版 Web 演示与边界声明</strong></summary>

<br />

| 方向 / 文档 | 说明与入口 |
| :--- | :--- |
| **Axiom Layer vs Bare RAG** | 结构性节省 `~61%` 输入 Token（模型越强质量增益越收敛；学习式别名词典 `N* = ∞` 负结果如实报告）· [RESEARCH_axiom_gain.md](docs/RESEARCH_axiom_gain.md) · [PREREG_axiom_gain_frontier.md](docs/PREREG_axiom_gain_frontier.md) |
| **独立双通道三角测量** | `corr ≈ 0` 独立第二通道将跨域共指精度从 `0.6201 → 0.9462`（附 recall 代价）· [REPORT_split_convergence.md](docs/REPORT_split_convergence.md) |
| **BH-FDR 跨领域星系门控** | 绝对显著阈值 + BH-FDR 替代相对 top-decile，假阳性连边 `6.75 → 0.00` · [METRIC_nexus_reality.md](docs/METRIC_nexus_reality.md) |
| **设计、规约与路线图** | [SPEC_FORMAT.md](docs/SPEC_FORMAT.md) · [DESIGN_data_package.md](docs/DESIGN_data_package.md) · [REPORT_decision_trilogy.md](docs/REPORT_decision_trilogy.md) · [ROADMAP.md](docs/ROADMAP.md) |
| **原版 Web 录屏与图表脚本** | [19s 总览 GIF](docs/media/demo-highlights.gif) · [决策三部曲 GIF](docs/media/decision-trilogy.gif) · [双通道收敛 GIF](docs/media/convergence.gif) · [图表生成脚本](scripts/generate_readme_charts.py) |

- **复现与边界**：确定性来自 `SHA-256`（硬件 `SHA-NI` 与软件 FIPS 180-4 逐位等价）、零墙钟依赖与冻结 LLM fixture；合成数据均显式标注 `synthetic`；clean-room 代码库不导入外部私有项目；研究线仅面向受控合成基准。

</details>

---

<sub>MIT License © 2026 ForTe13X · <a href="LICENSE">LICENSE</a></sub>
