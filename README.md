# 用 CHGNet 预测 LiFePO₄ 脱锂过程中的结构与磁矩变化

## 一、研究背景与科学问题

LiFePO₄（LFP）是典型的橄榄石型锂离子电池正极材料。充放电过程中 Li⁺ 的嵌入/脱出在结构中形成 Li 空位缺陷，伴随 Fe 的价态变化和骨架弛豫。本项目使用预训练机器学习势 **CHGNet**，在不做 DFT 计算的情况下，考察不同脱锂程度下 LFP 骨架的体积、晶格参数、受力与 Fe 磁矩的变化趋势。

**科学问题：**

1. 随着 Li 脱出（LiₓFePO₄，x = 1.00 → 0.00），橄榄石骨架的体积和晶格参数如何变化？
2. Fe 位点的局域磁矩随脱锂如何演化？
3. 脱锂后骨架能否保持稳定？

## 二、方法

- **模型**：CHGNet v0.3.0 预训练模型（`CHGNet.load()`），预测能量、力、应力、磁矩。
- **结构处理**：pymatgen 读取 CIF、构造脱锂结构；`StructOptimizer` 做结构弛豫。
- **脱锂档位**：在 28 原子惯用胞中删除 0 / 1 / 2 / 3 / 4 个 Li，对应 x = 1.00 / 0.75 / 0.50 / 0.25 / 0.00。
- **对照结构**：Materials Project 下载的橄榄石型 FePO₄（Pnma, No.62），用于结构对照。

## 三、目录结构

```
chgnet-lfp-delithiation/
├── README.md                  # 本说明
├── requirements.txt           # Python 依赖
├── .gitignore
├── structures/                # 晶体结构文件
│   ├── LiFePO4.cif
│   └── FePO4.cif
├── scripts/                   # 可复现脚本
│   ├── inspect_structure.py       # 读取并检查结构信息
│   ├── inspect_both.py            # 对照 LFP 与 FePO4 结构
│   ├── relax_delithiation.py      # 构造脱锂系列、弛豫、输出对照表
│   └── plot_results.py            # 由结果表生成三张图
└── results/                   # 结果表与图
    ├── delithiation_results.csv
    ├── volume_vs_x.png
    ├── fe_magmom_vs_x.png
    └── lattice_vs_x.png
```

## 四、复现步骤

### 1. 环境

- Windows / Linux，Python 3.10–3.12
- 建议先安装依赖：

```bash
pip install -r requirements.txt
```

### 2. 运行顺序

```bash
# 检查结构
python scripts/inspect_structure.py

# 脱锂系列弛豫，结果写入 results/delithiation_results.csv
python scripts/relax_delithiation.py

# 生成三张图
python scripts/plot_results.py
```

## 五、结果

### 脱锂系列弛豫结果（CHGNet 预测）

| Li 含量 x | 原子数 | 体积 (Å³) | a (Å) | b (Å) | c (Å) | 能量 (eV/atom) | 最大力 (eV/Å) | Fe 平均磁矩 (μ_B) |
|---|---|---|---|---|---|---|---|---|
| 1.00 | 28 | 296.463 | 4.723 | 6.052 | 10.373 | −7.5294 | 0.069 | 3.912 |
| 0.75 | 27 | 298.151 | 4.753 | 6.061 | 10.350 | −7.6261 | 0.078 | 4.039 |
| 0.50 | 26 | 293.199 | 4.761 | 6.002 | 10.260 | −7.7224 | 0.054 | 4.190 |
| 0.25 | 25 | 288.300 | 4.759 | 5.955 | 10.173 | −7.8097 | 0.029 | 4.318 |
| 0.00 | 24 | 285.779 | 4.786 | 5.910 | 10.104 | −7.9005 | 0.075 | 4.405 |

### 图表

体积随脱锂变化：

![Volume vs delithiation](results/volume_vs_x.png)

Fe 平均磁矩随脱锂变化：

![Fe magnetic moment vs delithiation](results/fe_magmom_vs_x.png)

晶格参数随脱锂变化：

![Lattice parameters vs delithiation](results/lattice_vs_x.png)

## 六、结论

1. 脱锂过程中橄榄石骨架保持稳定，晶胞参数变化在约 1–3% 以内，体积整体随脱锂小幅收缩；
2. b、c 轴随嵌锂变长，呈现各向异性的骨架响应；
3. Fe 平均磁矩随脱锂程度增加而上升，对应 Fe²⁺ → Fe³⁺ 的氧化趋势；中间档位 Fe 磁矩出现位点分化，反映部分脱锂后局域环境不均。

## 七、局限与说明

- CHGNet 为机器学习势，结果为预测值，需与 DFT / 实验结果对照；
- 跨成分的 per-atom 能量不可直接用于稳定性比较，脱锂倾向需结合参考态计算形成能/电压；
- 中间脱锂结构为人为删除 Li 构造，真实 LFP 为 LiFePO₄ / FePO₄ 两相反应，中间相以两相共存形式存在；
- 本项目未计算带隙、离子扩散能垒与电化学窗口。

## 八、引用

- Deng, B. et al. *CHGNet as a pretrained universal neural network potential for charge-informed atomistic modelling*. Nature Machine Intelligence (2023). DOI: 10.1038/s42256-023-00716-3
- CHGNet repository: https://github.com/CederGroupHub/chgnet
- 结构数据来源：Materials Project (https://next-gen.materialsproject.org)
