English | [中文](README_CN.md)

# BMC Endosperm — Transcriptional Streamlining and Post-Transcriptional Uncoupling in Coconut Endosperm Domestication

**Authors:** Chengxu Sun, Hongxing Cao*  
**Affiliation:** Coconut Research Institute, Chinese Academy of Tropical Agricultural Sciences (CRI-CATAS)  
**Target Journal:** *BMC Plant Biology*  
**Version:** V17.3 (2026-06-21)

## Highlights

- **Progressive Transcriptional Streamlining:** Mid-stage upregulated genes decline monotonically along the domestication gradient from wild-type tall CK (4,400 genes) to intermediate dwarf W6 (3,111) and fully domesticated dwarf W5 (1,104).
- **Proteomic Profiling:** TMT quantitative proteomics identified 7,550 proteins in W6 endosperm, including 1,723 differentially abundant proteins (DEPs) at the mid-stage transition.
- **Transcript–Protein Uncoupling:** Direct comparison across 6,967 shared gene–protein pairs shows moderate global correlation (Pearson *r* = 0.41, *P* = 1.2 × 10⁻²⁸⁶), with cell wall and chloroplast/plastid proteins exhibiting disproportionate protein-level amplification.

## Abstract

We performed RNA-seq and TMT-based proteomic profiling of endosperm across three developmental stages (early, mid, late) in three coconut cultivars spanning wild-type (CK) to domesticated dwarf varieties (W5, W6). Transcriptome profiling revealed progressive transcriptional streamlining during domestication: CK activated 4,400 genes at the mid-stage versus 3,111 in W6 and 1,104 in W5. Proteomic analysis identified 7,550 proteins in W6, with 1,723 DEPs at the mid-stage transition. Direct comparison of 6,967 shared gene–protein pairs revealed a significant positive correlation (Pearson *r* = 0.41, *P* = 1.2 × 10⁻²⁸⁶), with cell wall and chloroplast/plastid proteins showing disproportionate protein-level amplification.

## Contents

| Path | Description |
|:-----|:------------|
| `BMC_PlantBiology_V17.3.md` | Full manuscript (V17.3) |
| `scripts/build_bmc_fig1.py` | Figure 1 generation script (transcriptional streamlining) |
| `scripts/build_bmc_fig2.py` | Figure 2 generation script (transcript–protein decoupling) |
| `scripts/build_bmc_fig3.py` | Figure 3 generation script (metabolic reversal model) |
| `figures/Fig1.tiff` | Publication-quality Figure 1 |
| `figures/Fig2.tiff` | Publication-quality Figure 2 |
| `figures/Fig3.tiff` | Publication-quality Figure 3 |
| `figures/FigS1_PCA_transcriptome.pdf` | Supplementary Figure S1 (transcriptome PCA) |

## Data Availability

- Raw RNA-seq data are deposited in the NCBI SRA under BioProject `PRJNA1477953`. Verified on 2026-12-13 via the submitter's NCBI Submission Portal account: BioProject PRJNA1477953 ("Transcriptomic profiling of coconut endosperm development across three cultivars reveals decanalization of flavonoid pathway during dwarf cultivar domestication") is the authors' RNA-seq dataset — 27 samples (W5/W6/CK × TP1/TP2/TP3 × three biological replicates; NovaSeq 6000, paired-end 150 bp, ~6 Gb per sample; BioSample SAMN60825199–SAMN60825225; SRA runs SRR39650742–SRR39650768) — currently under embargo (status: to be released) with a scheduled public release date of 2027-12-31, so its absence from public NCBI search until that date is expected.
- TMT proteomic data were stated to be in Supplementary Table S4; that table is not in this repository and remains to be deposited.
- This repository contains the manuscript, figure files, and three figure-generation scripts only; analysis scripts and data matrices are not in this repository.

## Related Repositories (CRI-CATAS Coconut Research Platform)

- [`jxb-endo-dev`](https://github.com/suncx-catas/jxb-endo-dev) — Multi-omics dissection of the liquid-to-solid endosperm transition
- [`fc05-endosperm-atlas`](https://github.com/suncx-catas/fc05-endosperm-atlas) — Multi-tissue metabolome atlas of coconut endosperm
- [`pbj-abc1k7`](https://github.com/suncx-catas/pbj-abc1k7) — Multi-omics evidence linking *ABC1K7* to defense release and carbon reallocation
- [`icp-24snp`](https://github.com/suncx-catas/icp-24snp) — 24-SNP panel for industrial variety authentication
- [`hr01-breeding`](https://github.com/suncx-catas/hr01-breeding) — Forward–reverse framework for empirical breeding indicator simplification
- [`ptm-align`](https://github.com/suncx-catas/ptm-align) — Cross-species meristem functional alignment framework

## License

MIT License
