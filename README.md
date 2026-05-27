# COMSOL Optoelectronic Simulation Skill / COMSOL 光电仿真技能包

> Standalone Codex/OpenAI-style skill package for COMSOL-based optoelectronic
> detector simulation.
>
> 面向 COMSOL 光电探测器仿真的独立 Codex/OpenAI 风格技能包。

This repository packages **one skill only**:

本仓库只打包 **一个技能**：

```text
skills/comsol-opto-simulation/
```

It is not a full Agent workspace. It does not include Agent identity files,
long-term memory, private project variables, measured datasets, COMSOL license
files, generated `.mph` models, or skill-local `vendor/` dependencies.

它不是完整 Agent 工作区，不包含身份配置、长期记忆、私有课题变量、实测数据、
COMSOL 许可证文件、生成的 `.mph` 模型，或技能本地 `vendor/` 依赖目录。

## What This Skill Does / 技能作用

The skill helps an AI coding/science assistant prepare, run, diagnose, and
post-process COMSOL Multiphysics workflows for thin-film optoelectronic
heterojunction devices. It focuses on reusable simulation workflow logic rather
than one fixed project identity.

该技能帮助 AI 编程/科研助手准备、运行、诊断和后处理 COMSOL Multiphysics 中的
薄膜光电异质结器件仿真流程。它强调可复用的仿真工作流，而不是某个固定课题身份。

Core capabilities:

核心能力：

- optical absorption and photogeneration configuration
- semiconductor I-V and photocurrent simulation setup
- thermal-electrical coupled simulation scaffolds
- parameter sweep configuration, resume logic, and summary extraction
- detector metrics extraction: EQE, responsivity, detectivity, rectification ratio, photocurrent, and related I-V metrics
- COMSOL environment discovery, product/license probing, and convergence diagnostics

- 光吸收与光生载流子配置
- 半导体 I-V 与光电流仿真设置
- 热-电耦合仿真模板
- 参数扫描配置、断点续算逻辑与汇总提取
- 探测器指标提取：EQE、响应度、探测率、整流比、光电流及相关 I-V 指标
- COMSOL 环境发现、产品/许可证探测与收敛诊断

## Repository Layout / 仓库结构

```text
comsol-opto-simulation-skill/
├── skills/
│   └── comsol-opto-simulation/
│       ├── SKILL.md
│       ├── agents/openai.yaml
│       ├── references/
│       ├── scripts/
│       └── templates/
├── scripts/
│   ├── install_skill.py
│   ├── verify_package.py
│   ├── install.ps1
│   └── install.sh
├── manifest.json
├── NOTICE.md
├── LICENSE
└── README.md
```

## Included Skill Files / 技能文件内容

The skill folder includes:

技能目录包含：

- `SKILL.md`: agent-facing operating instructions and trigger scope.
- `agents/openai.yaml`: display metadata for OpenAI/Codex-style skill systems.
- `references/`: input schemas, COMSOL API patterns, convergence diagnostics, material database notes, thermal coupling notes, parameter sweep guidance, and official-learning roadmap.
- `scripts/`: deterministic helper scripts for environment discovery, dependency installation, model construction, simulation runs, diagnostics, sweeps, and metric extraction.
- `templates/`: reusable JSON templates and presets for stack setup, sweeps, thermal coupling, and official-style photogeneration coupling.

- `SKILL.md`：面向 Agent 的操作说明与触发范围。
- `agents/openai.yaml`：用于 OpenAI/Codex 风格技能系统的展示元数据。
- `references/`：输入 schema、COMSOL API 模式、收敛诊断、材料数据库说明、热耦合说明、参数扫描指南与官方学习路线。
- `scripts/`：用于环境发现、依赖安装、模型构建、仿真运行、诊断、扫描和指标提取的确定性脚本。
- `templates/`：器件堆栈、扫描、热耦合与官方风格光生耦合的 JSON 模板和预设。

## Requirements / 环境要求

Required for real COMSOL runs:

真实 COMSOL 仿真需要：

- COMSOL Multiphysics 6.x or compatible local installation.
- Valid COMSOL license and required modules for the requested physics.
- Semiconductor Module for semiconductor transport workflows.
- RF Module, Wave Optics Module, or equivalent setup for optical electromagnetic workflows.
- Heat Transfer Module for thermal-coupled workflows.
- Python 3.10+.
- Java runtime compatible with the local COMSOL/mph bridge.

- 本地安装 COMSOL Multiphysics 6.x 或兼容版本。
- 拥有所需物理场对应的有效 COMSOL 许可证。
- 半导体输运流程需要 Semiconductor Module。
- 光学电磁流程需要 RF Module、Wave Optics Module 或等效配置。
- 热耦合流程需要 Heat Transfer Module。
- Python 3.10+。
- 与本地 COMSOL/mph 桥接兼容的 Java 运行环境。

Optional Python dependencies for COMSOL automation:

COMSOL 自动化可选 Python 依赖：

```text
mph
JPype1
numpy
scipy
matplotlib
```

The skill provides `skills/comsol-opto-simulation/scripts/install_mph.py` to
install these into a skill-local `vendor/site-packages` directory. That
generated `vendor/` directory is intentionally not committed.

技能提供 `skills/comsol-opto-simulation/scripts/install_mph.py`，可将这些依赖安装到
技能本地的 `vendor/site-packages` 目录。生成的 `vendor/` 目录不会提交到仓库。

## Install The Skill / 安装技能

Clone the repository:

克隆仓库：

```bash
git clone https://github.com/leima-max/comsol-opto-simulation-skill.git
cd comsol-opto-simulation-skill
```

Verify the package before installation:

安装前验证包结构：

```bash
python scripts/verify_package.py
```

Install into a Codex/OpenAI-style project:

安装到某个 Codex/OpenAI 风格项目：

```bash
python scripts/install_skill.py --target /path/to/codex-project
```

On Windows PowerShell:

Windows PowerShell：

```powershell
.\scripts\install.ps1 -Target C:\path\to\codex-project
```

On macOS/Linux shell:

macOS/Linux shell：

```bash
sh scripts/install.sh /path/to/codex-project
```

To replace an existing installed copy:

如需覆盖已有安装：

```bash
python scripts/install_skill.py --target /path/to/codex-project --force
```

The installed skill will be copied to:

安装结果会写入：

```text
<codex-project>/skills/comsol-opto-simulation/
```

## Install Automation Dependencies / 安装自动化依赖

After installing the skill, enter the installed skill directory:

安装技能后，进入已安装的技能目录：

```bash
cd /path/to/codex-project/skills/comsol-opto-simulation
```

Install Python automation dependencies:

安装 Python 自动化依赖：

```bash
python scripts/install_mph.py
```

This command uses `pip` and may require network access. It does not install
COMSOL itself and does not provide any COMSOL license.

该命令使用 `pip`，可能需要网络访问。它不会安装 COMSOL 本体，也不会提供任何
COMSOL 许可证。

## Basic Usage / 基本使用

Start with environment discovery:

先进行环境发现：

```bash
python scripts/discover_comsol_environment.py --pretty
```

Probe available COMSOL examples and products:

探测 COMSOL 示例与产品模块：

```bash
python scripts/probe_application_library_examples.py --pretty
python scripts/check_comsol_products.py --skip-start --pretty
```

When a license can be consumed and module availability must be verified, run
`check_comsol_products.py` without `--skip-start`.

当可以占用许可证并需要确认模块可用性时，去掉 `--skip-start` 运行
`check_comsol_products.py`。

Run the offline sweep smoke test first. This does not require COMSOL:

先运行离线扫描 smoke test。它不需要 COMSOL：

```bash
python scripts/test_sweep_offline.py
```

Use templates as starting points:

使用模板作为起点：

```text
templates/device_stack.json
templates/config_sweep.json
templates/config_thermal.json
templates/config_extract.json
templates/official_photogeneration_coupling.json
templates/presets/*.json
```

Example simulation commands:

示例仿真命令：

```bash
# Optical workflow / 光学流程
python scripts/run_optical_simulation.py --config templates/presets/standard_optical.json

# Optoelectronic I-V workflow / 光电 I-V 流程
python scripts/run_optoelectronic_sim.py --config templates/official_photogeneration_coupling.json

# Thermal-coupled workflow / 热耦合流程
python scripts/run_thermal_coupled_sim.py --config templates/config_thermal.json

# Parameter sweep workflow / 参数扫描流程
python scripts/run_parameter_sweep.py --config templates/config_sweep.json

# Detector metric extraction / 探测器指标提取
python scripts/extract_detector_metrics.py --model output/thermal/thermal_result.mph --config templates/config_extract.json
```

## Recommended Workflow / 推荐工作流

1. Define the scientific objective, device stack, material parameters, bias
   range, illumination condition, and target metrics.
2. Verify COMSOL installation, module availability, and Python bridge readiness.
3. Start from the closest JSON template or preset.
4. Run the offline smoke test for sweep logic before consuming a COMSOL license.
5. Run the smallest physically meaningful single case before launching a sweep.
6. Check convergence logs, material units, boundary selections, and current
   continuity before trusting results.
7. Export raw data, plots, JSON summaries, and a short reproducibility note.

1. 明确科学目标、器件堆栈、材料参数、偏压范围、光照条件与目标指标。
2. 确认 COMSOL 安装、模块可用性与 Python 桥接状态。
3. 从最接近的 JSON 模板或预设开始。
4. 在占用 COMSOL 许可证前先运行离线 smoke test 验证扫描逻辑。
5. 大规模扫描前先运行最小但物理上有意义的单点算例。
6. 在相信结果前检查收敛日志、材料单位、边界选择与电流连续性。
7. 导出原始数据、图像、JSON 汇总和简短可复现说明。

## Scientific Usage Rules / 科研使用规范

- Do not invent missing band gaps, electron affinities, mobilities, lifetimes,
  trap densities, optical constants, boundary conditions, or measured results.
- Treat all bundled material values as examples unless the reference file
  states otherwise.
- Record COMSOL version, module list, solver settings, mesh settings, parameter
  file, script commit, and output directory for every production run.
- Separate dark and illuminated simulations and report bias polarity clearly.
- For photodetectors, report responsivity, EQE, dark current, photocurrent,
  noise assumption, detectivity, active area, illumination power density, and
  wavelength range together.
- When simulation diverges, diagnose in this order: geometry and selections,
  units, material parameters, boundary conditions, mesh, initial values, voltage
  stepping, solver damping, then physics assumptions.

- 不要编造缺失的带隙、电子亲和能、迁移率、寿命、陷阱密度、光学常数、边界条件或实测结果。
- 除非参考文件明确说明，否则内置材料值都应视为示例值。
- 每次正式仿真都应记录 COMSOL 版本、模块列表、求解器设置、网格设置、参数文件、脚本提交和输出目录。
- 暗态与光照仿真要分开，偏压极性必须清楚报告。
- 对光电探测器，应同时报告响应度、EQE、暗电流、光电流、噪声假设、探测率、有效面积、光功率密度和波长范围。
- 仿真发散时，按以下顺序诊断：几何与选择、单位、材料参数、边界条件、网格、初值、电压步进、求解器阻尼、物理假设。

## Safety And Repository Policy / 安全与仓库规范

- Do not commit COMSOL license files, private project files, unpublished data,
  generated `.mph` models, logs, or local dependency folders.
- Keep project-specific device defaults outside this skill package.
- Keep `SKILL.md` concise and put long operational references under
  `references/`.
- Use structured JSON configuration files instead of ad hoc command-line
  fragments for production runs.
- Validate any model generated by automation inside the COMSOL UI before using
  it for publication-quality claims.

- 不要提交 COMSOL 许可证文件、私有课题文件、未公开数据、生成的 `.mph` 模型、日志或本地依赖目录。
- 课题专用器件默认值应放在用户自己的项目中，而不是写死在该技能包里。
- `SKILL.md` 保持简洁，长说明放入 `references/`。
- 正式运行优先使用结构化 JSON 配置文件，不依赖零散命令行片段。
- 自动化生成的模型用于论文级结论前，应先在 COMSOL UI 中人工核验。

## Verification / 验证

Package verification:

包结构验证：

```bash
python scripts/verify_package.py
```

Installation verification:

安装验证：

```bash
python scripts/install_skill.py --target C:\tmp\comsol-skill-install-test --force
python C:\tmp\comsol-skill-install-test\skills\comsol-opto-simulation\scripts\test_sweep_offline.py
```

The first command checks packaging; the second installs the skill; the third
checks sweep logic without requiring COMSOL.

第一条命令检查打包结构；第二条命令安装技能；第三条命令在不需要 COMSOL 的情况下
检查扫描逻辑。

## License / 许可证

Packaging scripts and repository documentation are released under the MIT
License. Third-party packages and COMSOL-related components retain their own
licenses. COMSOL software and licenses are not included.

本仓库新增的打包脚本与文档采用 MIT License。第三方包与 COMSOL 相关组件保留各自
许可证。本仓库不包含 COMSOL 软件或许可证。
