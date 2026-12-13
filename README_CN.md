[English](README.md) | 中文

# BMC Endosperm — 椰子胚乳驯化过程中的转录精简与转录后解偶联

**作者：** 孙程旭（Chengxu Sun），曹红星*（Hongxing Cao*）  
**单位：** 中国热带农业科学院椰子研究所（CRI-CATAS）  
**目标期刊：** *BMC Plant Biology*  
**版本：** V17.3（2026-06-21）

## 核心亮点

- **驯化梯度下的转录精简**：在胚乳发育中期，显著上调基因数量沿野生高种到驯化矮种呈单调递减——野生型 CK 激活 4,400 个基因，中间型矮种 W6 为 3,111 个，高度驯化矮种 W5 仅 1,104 个。
- **定量蛋白组解析**：在 W6 胚乳中共鉴定到 7,550 个蛋白，其中发育中期转换阶段存在 1,723 个差异丰度蛋白（DEPs）。
- **转录–蛋白解偶联特征**：6,967 对共有基因–蛋白对整体呈显著正相关（Pearson *r* = 0.41，*P* = 1.2 × 10⁻²⁸⁶），但细胞壁与叶绿体/质体相关蛋白表现出显著高于转录水平的蛋白放大效应。

## 摘要

本研究对覆盖野生高种（CK）至驯化矮种（W5、W6）的三个椰子品种在三个发育时期（早期、中期、晚期）的胚乳开展了 RNA-seq 转录组与 TMT 定量蛋白组分析。转录组结果显示驯化伴随明显的“转录精简”现象：中期上调基因数由 CK 的 4,400 个降至 W6 的 3,111 个与 W5 的 1,104 个。蛋白组在 W6 中共鉴定到 7,550 个蛋白，中期转换阶段包含 1,723 个差异蛋白（DEPs）。对 6,967 对共有基因–蛋白对的直接比对表明二者整体显著正相关（Pearson *r* = 0.41，*P* = 1.2 × 10⁻²⁸⁶），且细胞壁与质体/叶绿体蛋白呈现显著的蛋白水平不成比例放大。

## 仓库目录

| 路径 | 说明 |
|:-----|:-----|
| `BMC_PlantBiology_V17.3.md` | 论文完整手稿（V17.3） |
| `scripts/build_bmc_fig1.py` | Figure 1 绘图脚本（转录精简） |
| `scripts/build_bmc_fig2.py` | Figure 2 绘图脚本（转录–蛋白解偶联） |
| `scripts/build_bmc_fig3.py` | Figure 3 绘图脚本（代谢逆转模型） |
| `figures/Fig1.tiff` | 出版级 Figure 1 |
| `figures/Fig2.tiff` | 出版级 Figure 2 |
| `figures/Fig3.tiff` | 出版级 Figure 3 |
| `figures/FigS1_PCA_transcriptome.pdf` | 补充图 S1（转录组 PCA） |

## 数据获取

- 原始 RNA-seq 数据此前称存于 NCBI SRA BioProject `PRJNA1477953`。2026-12-13 经 NCBI 核查，登录号 PRJNA1477953 在 NCBI BioProject 与 SRA 数据库均无记录（E-utilities esearch 两库 count 均为 0，esummary 返回错误），截至该日该登录号在 NCBI 不可公开检索（可能处于 embargo/私有状态或登录号有误）；其数据类型归属未核实，在确认公开 NCBI 记录前不得引用。
- TMT 定量蛋白组数据此前称见补充表 Supplementary Table S4；该表不在本仓库内，尚待存入。
- 本仓库仅含手稿、图文件与三个作图脚本；分析脚本与数据矩阵不在本仓库内。

## 相关研究仓库（中国热科院椰子研究所研究平台）

- [`jxb-endo-dev`](https://github.com/suncx-catas/jxb-endo-dev) — 椰子胚乳液态向固态发育转变的多组学解析
- [`fc05-endosperm-atlas`](https://github.com/suncx-catas/fc05-endosperm-atlas) — 椰子液/固胚乳多组织发育代谢图谱
- [`pbj-abc1k7`](https://github.com/suncx-catas/pbj-abc1k7) — *ABC1K7* 调控椰子驯化防御释放与碳重分配的多组学证据
- [`icp-24snp`](https://github.com/suncx-catas/icp-24snp) — 椰子品种工业原料鉴定的 24-SNP 芯片面板
- [`hr01-breeding`](https://github.com/suncx-catas/hr01-breeding) — 椰子育种经验指标简化的正向–反向多组学验证框架
- [`ptm-align`](https://github.com/suncx-catas/ptm-align) — 椰子初生加厚分生组织跨物种功能对齐框架

## 许可协议

MIT License
