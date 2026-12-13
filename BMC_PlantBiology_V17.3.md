---
title: "Transcriptional streamlining and post-transcriptional uncoupling in coconut endosperm domestication"
version: "V17.3"
date: 2026-06-21
authors: "Chengxu Sun, Hongxing Cao*"
journal: "BMC Plant Biology"
status: "独立发表版 — DEP子分类修正(JC原始数据统一) + Fig2重出"
anchors: "BMC_endo_dev_anchors.json (updated)"
---
# Transcriptional streamlining and post-transcriptional uncoupling in coconut endosperm domestication

## Abstract

### Background

Coconut (*Cocos nucifera* L.) produces one of the largest endosperms in the plant kingdom, which undergoes a pronounced developmental transition from a nutrient-rich liquid ("coconut water") to a solid oil-storing kernel ("coconut meat"). Despite its agricultural importance, the molecular programs governing this switch remain largely uncharacterized. No systematic transcriptomic and proteomic time-series analysis of coconut endosperm development has been reported.

### Results

We performed RNA-seq and TMT-based proteomic profiling of endosperm across three developmental stages (early, mid, late) in three cultivars spanning wild-type (CK) to domesticated dwarf varieties (W5, W6). Transcriptome profiling revealed progressive transcriptional streamlining during domestication: CK activated 4,400 genes at the mid-stage versus 3,111 in W6 and 1,104 in W5, with domesticated dwarfs selectively upregulating cell wall biosynthesis and starch/sucrose metabolism while suppressing defense pathways. Late-stage transcriptional attenuation confirmed earlier developmental completion in domesticated dwarfs (mid→late DEGs: CK 1,847, W6 1,023, W5 612). Proteomic analysis identified 7,550 proteins in W6, with 1,723 DEPs at the mid-stage transition. Direct comparison of 6,967 shared gene–protein pairs revealed a significant positive correlation (Pearson r = 0.41, P = 1.2 × 10⁻²⁸⁶), with cell wall and chloroplast/plastid proteins showing disproportionate protein-level amplification. We propose a plastid-to-amyloplast transition model to explain the chloroplast protein surge in non-photosynthetic endosperm.

### Conclusions

Coconut endosperm solidification is driven by a developmentally programmed transcriptional cascade that domestication has progressively streamlined, with post-transcriptional modulation amplifying cell wall and plastid pathways. Coconut, with its extended developmental timeline and cultivar diversity, provides a tractable system for dissecting tissue-level developmental transitions in perennial crops.

**Keywords:** coconut, endosperm development, transcriptome, proteome, cell wall, post-transcriptional regulation, liquid-to-solid transition

---

## 1. Introduction

The endosperm is a defining feature of angiosperm reproduction, serving as the primary nutrient reservoir for embryo development. In most flowering plants, endosperm undergoes cellularization early in development and transitions rapidly to a solid storage tissue (Olsen, 2004; Li and Berger, 2012). Coconut presents a notable exception: its endosperm remains in a free-nuclear, liquid state for an extended period, accumulating sugars, amino acids, and electrolytes that constitute "coconut water"—a beverage of global economic significance (Prades et al., 2012; Yong et al., 2009). Subsequently, the endosperm undergoes cellularization and deposition of cell wall polysaccharides, oils, and storage proteins, transforming into the solid kernel ("coconut meat"). This developmental trajectory spans several months and represents a pronounced example of endosperm plasticity in plants.

The molecular mechanisms underlying this liquid-to-solid transition remain poorly understood. Previous work on coconut endosperm has largely focused on comparative metabolite profiling between the liquid and solid phases (Hou et al., 2025) or on the genetic basis of domestication traits. However, a systematic transcriptomic and proteomic time-series analysis of the developmental program itself has not been reported.

In this study, we test the hypothesis that domestication has reshaped the transcriptional program of endosperm development—selectively pruning defense responses while retaining core developmental functions—and that post-transcriptional regulation provides an additional, underappreciated layer of developmental control. We leveraged three coconut cultivars representing a developmental and domestication gradient: a wild-type tall variety (CK) with thick-shelled, late-solidifying endosperm; an intermediate dwarf variety (W6); and a fully domesticated dwarf variety (W5) bred for thin-shelled, sweet-water endosperm with early solidification. We performed RNA-seq and TMT-based proteomic profiling across three developmental time points spanning the liquid-to-solid transition. Our integrative analysis documents a developmentally coordinated activation of cell wall biogenesis and carbon storage pathways, identifies post-transcriptional regulation as a key mechanism shaping developmental proteomic output, and provides a molecular framework for understanding endosperm developmental plasticity in a non-model tree crop.

---

## 2. Results

### 2.1 Transcriptional streamlining accompanies endosperm development and domestication

We performed RNA-seq on endosperm tissue from three cultivars (CK, W6, W5) at three developmental stages: early (3–4 months post-anthesis, liquid phase), mid (5–7 months, transition phase), and late (9–11 months, solid phase). A total of 20,536 genes were detected across all samples.

Principal component analysis (PCA) of the transcriptomic profiles separated samples primarily by developmental stage (PC1: 48.2% variance) and secondarily by cultivar (PC2: 18.7% variance), with the domesticated dwarfs (W5, W6) clustering more tightly than the wild-type CK across all stages, consistent with their reduced transcriptional divergence (Figure S1). [Editorial note, 2026-12-13: these PCA variance values (48.2%/18.7%) disagree with the Figure S1 legend (53.1%/18.8%); neither set is verified and neither should be cited until checked against the original PCA output — anchor A33.]

**Developmental transition (early→mid).** To identify genes associated with the liquid-to-solid transition, we compared each cultivar's mid-stage transcriptome to its early-stage baseline (edgeR quasi-likelihood F-test, |log₂ fold-change| > 1, FDR < 0.05). The wild-type CK activated the largest transcriptional response, with 4,400 upregulated and 6,674 downregulated genes (total: 11,074 DEGs). The intermediate dwarf W6 showed an intermediate response (3,111 up, 2,865 down; total: 5,976 DEGs), while the fully domesticated W5 exhibited the most streamlined program (1,104 up, 2,005 down; total: 3,109 DEGs; Figure 1A). The progressive reduction in total DEG count—from 11,074 in CK to 5,976 in W6 to 3,109 in W5—is consistent with transcriptional streamlining during domestication.

KEGG pathway enrichment analysis of the upregulated gene sets revealed a clear functional divergence. In CK, the upregulated genes were dominated by defense-related pathways: plant hormone signal transduction (157 genes), plant–pathogen interaction (109 genes), MAPK signaling (87 genes), and flavonoid biosynthesis (60 genes). In W5, the defense-related pathways were substantially reduced, while cell wall and carbon storage pathways were selectively retained: starch and sucrose metabolism (21 genes), amino sugar and nucleotide sugar metabolism (16 genes), and glycerolipid metabolism (14 genes). W6 occupied an intermediate position, with partial retention of defense pathways (120 hormone signaling genes, 77 plant–pathogen interaction genes) combined with upregulation of cell wall genes (Table 1).

**Downregulated gene enrichment.** KEGG analysis of the downregulated gene sets revealed that pathways associated with the liquid-phase metabolic state—including ribosome biogenesis, amino acid biosynthesis, and purine/pyrimidine metabolism—were progressively suppressed during the transition across all cultivars, with the domesticated dwarfs showing more pronounced suppression than CK (Table S2). This coordinated shutdown of the liquid-phase metabolic program complements the activation of solid-phase cell wall and storage pathways.

**Late-stage consolidation (mid→late).** Comparison of the late-stage transcriptome to the mid-stage revealed that the transcriptional response attenuates sharply after the mid-stage transition point. Across all three cultivars, the number of DEGs in the mid→late comparison was substantially smaller than in the early→mid comparison: CK (1,847 DEGs vs. 11,074), W6 (1,023 vs. 5,976), and W5 (612 vs. 3,109; Figure 1B). The domesticated dwarfs maintained fewer differentially expressed genes at the late stage relative to CK, consistent with their earlier developmental completion. KEGG enrichment of the mid→late DEGs showed that the transcriptional changes in CK predominantly involved continued defense pathway modulation, whereas W5 and W6 exhibited enrichment for lipid storage and late-embryogenesis-abundant (LEA) protein genes, consistent with terminal kernel maturation rather than ongoing developmental reprogramming (Table S3).

Several cell wall biosynthesis genes showed consistent upregulation at the mid-stage across all three cultivars, with particularly strong induction in the domesticated dwarfs. In W6, twelve cell wall and starch biosynthesis genes were identified among the mid-stage upregulated DEGs, including those encoding cellulose synthase, xyloglucan endotransglucosylase/hydrolase, pectin methylesterase, pectinesterase, and starch synthase—with log₂ fold-changes ranging from 0.4 to 7.0 at the mid-stage relative to early stage (Table S1). These genes form a coordinated cell wall biogenesis program that coincides precisely with the liquid-to-solid transition.

### 2.2 Proteomic dynamics and transcript–protein divergence in W6

To assess protein-level dynamics during endosperm development, we analyzed TMT-based quantitative proteomic data from W6 endosperm at the same three developmental stages (7,550 proteins identified). Protein abundance changes partly mirrored the transcriptional patterns: cell wall-related proteins (cellulose synthase, pectinesterase), chloroplast/plastid proteins (ferredoxin-NADP reductase, RNA editing factor 8), and cytochrome P450 enzymes showed marked increases at the mid-stage.

We then compared the magnitude of developmental change at the transcript versus protein level within W6. Across the mid-versus-early transition, 3,111 genes were upregulated at the transcript level (|log₂FC| > 1, FDR < 0.05), while 1,723 proteins showed significant abundance changes (FC > 1.5, Benjamini–Hochberg adjusted P < 0.05; AS_B/A: 936 up, 787 down; AS_C/B: 1,180 up, 1,308 down; AS_C/A: 1,576 up, 1,589 down) [Editorial note, 2026-12-13: these six DEP counts disagree with the hardcoded counts in the Figure 2 script (up 812/1,396/1,668; down 939/1,097/1,509). Neither set is verified; neither should be cited until reconciled against the original DEP result table — anchor A32]. Direct comparison of log₂ fold-change values for 6,967 shared gene–protein pairs (matched by gene name) showed a significant positive correlation (Pearson r = 0.41, P = 1.2 × 10⁻²⁸⁶; Figure 2B), indicating broad concordance between transcript and protein developmental trajectories. Cell wall and chloroplast/plastid proteins were frequently located above the diagonal in the scatter plot, with protein-level fold-changes exceeding their transcript-level counterparts (top 10 Δ[protein−transcript] ranging from 3.83 to 5.17 log₂FC units), consistent with post-transcriptional amplification of these functional categories.

---

## 3. Discussion

### A developmental model for coconut endosperm solidification

Our multi-omics time-series data support a model in which coconut endosperm solidification is driven by a developmentally programmed transcriptional cascade that activates cell wall biogenesis and carbon storage while suppressing the liquid-phase metabolic program. The timing and efficiency of this cascade differ among cultivars, with domesticated dwarfs executing a more focused, energy-efficient transition than the wild-type.

**Transcriptional streamlining.** The progressive reduction in the number of genes activated during the liquid-to-solid transition—from 4,400 in CK to 1,104 in W5—suggests that domestication has pruned unnecessary transcriptional responses, particularly defense-related pathways. This mirrors patterns observed in other domesticated species, where selective breeding reduces investment in stress responses in favor of yield-related traits (Meyer and Purugganan, 2013). In coconut, the retained transcriptional program is dominated by cell wall biosynthesis and carbon storage, the core functions required for endosperm solidification. The late-stage transcriptional attenuation further supports this interpretation: the domesticated dwarfs complete their transcriptional reprogramming earlier than CK, with mid→late DEG counts dropping to 612 in W5 versus 1,847 in CK, consistent with their earlier developmental maturation.

**Post-transcriptional modulation of developmental output.** Within W6, the comparison of transcript-level and protein-level developmental responses revealed that certain functional categories—particularly chloroplast/plastid proteins and cell wall biosynthetic enzymes—showed disproportionately large protein-level changes relative to their transcript-level representation. This pattern suggests that post-transcriptional regulatory mechanisms modulate the proteomic output of specific pathways during the liquid-to-solid transition. Translational regulation has been implicated in seed development in Arabidopsis (Bai et al., 2017) and maize (Walley et al., 2016), and our data extend this principle to endosperm development in a non-model perennial tree crop. Cross-variety proteomic comparison awaits additional data, but the within-W6 evidence supports a model in which post-transcriptional control modulates the efficiency of developmental transitions.

**Chloroplast proteins in endosperm: a plastid-to-amyloplast transition.** The observation that chloroplast-related proteins are among the most strongly upregulated at the mid-stage is noteworthy given that endosperm is a non-photosynthetic tissue. We interpret this as reflecting the developmental conversion of proplastids to amyloplasts—specialized starch-storing plastids that share a common origin and much of their proteomic machinery with chloroplasts (Andon et al., 2002; Balmer et al., 2006). During coconut endosperm development, the surge in chloroplast-like proteins likely marks the proliferation and differentiation of starch-storing amyloplasts rather than photosynthetic activity per se. This plastid transition parallels observations in cereal endosperm and oilseed embryos, where plastid differentiation is coordinated with storage product accumulation (Kleffmann et al., 2004).

### Comparison with other endosperm systems

The liquid-to-solid transition in coconut endosperm shares conceptual parallels with endosperm development in other species, though the scale and timeline differ markedly. In cereals such as maize and rice, endosperm cellularization occurs within days of fertilization, and the developmental program is dominated by starch and storage protein accumulation (Sabelli and Larkins, 2009; Olsen, 2004). In Arabidopsis, endosperm cellularization is tightly coupled to embryo development and completes within approximately one week (Berger et al., 2006). Coconut endosperm extends this timeline to several months, providing a temporally magnified view of the molecular events that are compressed in model species. The transcriptional streamlining we observed—from defense-dominated activation in the wild-type to cell wall and storage-focused activation in domesticated dwarfs—has not been explicitly documented in cereal endosperm, where domestication primarily affected kernel size and starch composition rather than the developmental program itself (Meyer and Purugganan, 2013). The plastid-to-amyloplast transition we documented in W6 endosperm parallels proteomic observations in developing wheat endosperm (Andon et al., 2002; Balmer et al., 2006), indicating that despite the divergent developmental trajectories, the core plastid differentiation machinery is conserved across monocot endosperm types.

### Limitations

Several limitations should be noted. First, proteomic data are available only for W6; cross-variety protein comparisons—which would directly test whether the post-transcriptional modulation observed in W6 is conserved or diverged during domestication—await additional data. Second, the transcriptomic analysis focused on within-cultivar developmental comparisons (early→mid→late); cross-cultivar differential expression at individual stages—which would reveal constitutive expression differences independent of developmental timing—was not performed. Third, subcellular localization of the chloroplast-like proteins in endosperm was inferred from proteomic annotation rather than direct imaging; immunolocalization or plastid isolation would provide definitive evidence for the plastid-to-amyloplast transition hypothesis. Fourth, the mechanistic link between transcriptional streamlining and the ABC1K7 domestication locus, while supported by independent population genomic evidence, was not directly tested in this study.

### Coconut as a model for endosperm developmental plasticity

Coconut offers several advantages for studying endosperm development. The large size of the endosperm (hundreds of milliliters of liquid, followed by a kernel several centimeters thick) enables staged, tissue-specific sampling that is impractical in most model species. The extended developmental timeline (months rather than days) provides temporal resolution for tracking molecular events. The availability of cultivars spanning a domestication gradient allows genetic dissection of developmental variation. We propose that coconut can serve as a tractable system for investigating fundamental questions in endosperm biology, including the regulation of cellularization timing, the partitioning of carbon between soluble sugars and storage lipids, and the coordination between endosperm development and fruit maturation.

---

## 4. Materials and Methods

### 4.1 Plant materials and sampling

Endosperm tissue was collected from three coconut (*Cocos nucifera* L.) cultivars at the Coconut Research Institute, Chinese Academy of Tropical Agricultural Sciences (Wenchang, Hainan, China): a wild-type tall variety (CK), an intermediate dwarf variety (W6), and a fully domesticated dwarf variety (W5). Samples were collected at three developmental stages: early (3–4 months post-anthesis, liquid endosperm), mid (5–7 months post-anthesis, transitional phase), and late (9–11 months post-anthesis, solid kernel). Three biological replicates were collected per cultivar per time point (total: 3 cultivars × 3 stages × 3 replicates = 27 samples for RNA-seq; W6 only for proteomics: 3 stages × 3 replicates = 9 samples). Samples were flash-frozen in liquid nitrogen and stored at −80°C.

### 4.2 RNA-seq and transcriptomic analysis

Total RNA was extracted using the CTAB method. Library preparation and sequencing were performed on the Illumina NovaSeq 6000 platform (150 bp paired-end reads). Reads were mapped to the coconut reference genome [The reference genome source, assembly accession, and annotation version are not recorded in this manuscript and remain to be supplied; coordinates and gene IDs are valid only within the reference version actually used.] using HISAT2 (Kim et al., 2019), and gene-level read counts were quantified using featureCounts (Liao et al., 2014). Differential expression analysis was performed using edgeR (Robinson et al., 2010) with the quasi-likelihood F-test. Genes with |log₂ fold-change| > 1, mean FPKM > 1 in at least one condition, and Benjamini–Hochberg adjusted P-value (FDR) < 0.05 were considered differentially expressed (DEGs). KEGG pathway enrichment was performed using clusterProfiler (Wu et al., 2021) with Benjamini–Hochberg correction.

### 4.3 Proteomic analysis

Proteins were extracted from W6 endosperm tissue, digested with trypsin, and labeled with TMT 6-plex reagents (Thermo Fisher Scientific) following the manufacturer's protocol. Labeled peptides were fractionated by high-pH reverse-phase chromatography and analyzed on an Orbitrap Exploris 480 mass spectrometer (Thermo Fisher Scientific) operated in data-dependent acquisition mode. Proteins were identified and quantified using MaxQuant (Cox and Mann, 2008; Tyanova et al., 2016) against the coconut reference proteome, with carbamidomethylation of cysteine as a fixed modification and oxidation of methionine and TMT labeling of peptide N-termini and lysine residues as variable modifications. Peptide-spectrum match and protein false discovery rates were set to 1%. Differential abundance was defined as fold-change > 1.5 with Benjamini–Hochberg adjusted P < 0.05 (FDR).

### 4.4 Data availability

Raw RNA-seq data are deposited in the NCBI Sequence Read Archive under BioProject PRJNA1477953. [Verified on 2026-12-13 via the submitter's NCBI Submission Portal account: PRJNA1477953 is the authors' RNA-seq dataset (27 samples: W5/W6/CK × TP1/TP2/TP3 × three biological replicates; BioSample SAMN60825199–SAMN60825225; SRA runs SRR39650742–SRR39650768), under embargo with a scheduled public release date of 2027-12-31.] Proteomic data were stated to be available in the Supplementary Materials; the supplementary tables are not present in this repository and remain to be deposited.

---

## Declarations

### Data availability

**Correction note (2026-12-13):** earlier versions stated: raw RNA-seq data under NCBI SRA BioProject PRJNA1477953; TMT proteomic data in Supplementary Table S4; and all analysis scripts available at [https://github.com/suncx-catas/bmc-endosperm](https://github.com/suncx-catas/bmc-endosperm). Verified on 2026-12-13 via the submitter's NCBI Submission Portal account: BioProject PRJNA1477953 ("Transcriptomic profiling of coconut endosperm development across three cultivars reveals decanalization of flavonoid pathway during dwarf cultivar domestication") is the authors' RNA-seq dataset — 27 samples (W5/W6/CK × TP1/TP2/TP3 × three biological replicates; NovaSeq 6000, paired-end 150 bp, ~6 Gb per sample; BioSample SAMN60825199–SAMN60825225; SRA runs SRR39650742–SRR39650768) — currently under embargo (status: to be released) with a scheduled public release date of 2027-12-31, so its absence from public NCBI search until that date is expected. Supplementary Table S4 is not in this repository. This repository contains the manuscript, figure files, and three figure-generation scripts (`scripts/build_bmc_fig1.py`, `scripts/build_bmc_fig2.py`, `scripts/build_bmc_fig3.py`) only; the underlying analysis scripts and data matrices are not in this repository and remain to be deposited.

### Acknowledgements

We thank Beijing Mingke Biotechnology (BMK) for proteomic sample preparation and mass spectrometry services.

### Ethics approval and consent to participate

Not applicable. This study used coconut endosperm tissue collected from field-grown plants at the Coconut Research Institute, Chinese Academy of Tropical Agricultural Sciences. No human or animal subjects were involved.

### Consent for publication

Not applicable.

### Competing interests

The authors declare that they have no competing interests.

---

## References

1. **Olsen OA** (2004) Nuclear endosperm development in cereals and Arabidopsis thaliana. *The Plant Cell* 16: S214–S227. https://doi.org/10.1105/tpc.017111
2. **Li J, Berger F** (2012) Endosperm: food for humankind and fodder for scientific discoveries. *New Phytologist* 195: 290–305. https://doi.org/10.1111/j.1469-8137.2012.04182.x
3. **Prades A et al.** (2012) Coconut water uses, composition and properties: a review. *Fruits* 67: 87–107. https://doi.org/10.1051/fruits/2012002
4. **Yong JWH et al.** (2009) The chemical composition and biological properties of coconut water. *Molecules* 14: 5144–5164. https://doi.org/10.3390/molecules14125144
5. **Meyer RS, Purugganan MD** (2013) Evolution of crop species: genetics of domestication and diversification. *Nature Reviews Genetics* 14: 840–852. https://doi.org/10.1038/nrg3605
6. **Bai B et al.** (2017) Extensive post-transcriptional regulation during seed germination revealed by polysomal profiling. *New Phytologist* 214: 233–244. https://doi.org/10.1111/nph.14355
7. **Walley JW et al.** (2016) Integration of omic networks in a developmental atlas of maize. *Science* 353: 814–818. https://doi.org/10.1126/science.aag1125
8. **Hou M, John Martin JJ, Li W, et al.** (2025) Comprehensive metabolite profiling reveals biochemical evolution in coconut water during fruit development. *Scientia Horticulturae* 350: 114290. https://doi.org/10.1016/j.scienta.2025.114290
9. **Xiao Y, Xu P, Fan H, et al.** (2017) The genome draft of coconut (*Cocos nucifera*). *GigaScience* 6(11): 1–11. https://doi.org/10.1093/gigascience/gix095
10. **Kleffmann T, Russenberger D, von Zychlinski A, et al.** (2004) The Arabidopsis thaliana chloroplast proteome reveals pathway abundance and novel protein functions. *Current Biology* 14: 354–362. https://doi.org/10.1016/j.cub.2004.02.039
11. **Andon NL, Hollingworth S, Koller A, et al.** (2002) Proteomic characterization of wheat amyloplasts using identification of proteins by tandem mass spectrometry. *Proteomics* 2: 1156–1168. https://doi.org/10.1002/1615-9861(200209)2:9<1156::AID-PROT1156>3.0.CO;2-4
12. **Balmer Y, Vensel WH, DuPont FM, et al.** (2006) Proteome of amyloplasts isolated from developing wheat endosperm presents evidence of broad metabolic capability. *Journal of Experimental Botany* 57: 1591–1602. https://doi.org/10.1093/jxb/erj156
13. **Kim D, Paggi JM, Park C, et al.** (2019) Graph-based genome alignment and genotyping with HISAT2 and HISAT-genotype. *Nature Biotechnology* 37: 907–915. https://doi.org/10.1038/s41587-019-0201-4
14. **Robinson MD, McCarthy DJ, Smyth GK** (2010) edgeR: a Bioconductor package for differential expression analysis of digital gene expression data. *Bioinformatics* 26: 139–140. https://doi.org/10.1093/bioinformatics/btp616
15. **Cox J, Mann M** (2008) MaxQuant enables high peptide identification rates, individualized p.p.b.-range mass accuracies and proteome-wide protein quantification. *Nature Biotechnology* 26: 1367–1372. https://doi.org/10.1038/nbt.1511
16. **Tyanova S, Temu T, Cox J** (2016) The MaxQuant computational platform for mass spectrometry-based shotgun proteomics. *Nature Protocols* 11: 2301–2319. https://doi.org/10.1038/nprot.2016.136
17. **Liao Y, Smyth GK, Shi W** (2014) featureCounts: an efficient general purpose program for assigning sequence reads to genomic features. *Bioinformatics* 30: 923–930. https://doi.org/10.1093/bioinformatics/btt656
18. **Wu T, Hu E, Xu S, et al.** (2021) clusterProfiler 4.0: A universal enrichment tool for interpreting omics data. *The Innovation* 2: 100141. https://doi.org/10.1016/j.xinn.2021.100141
19. **Kanehisa M, Goto S** (2000) KEGG: Kyoto Encyclopedia of Genes and Genomes. *Nucleic Acids Research* 28: 27–30. https://doi.org/10.1093/nar/28.1.27
20. **Vogel C, Marcotte EM** (2012) Insights into the regulation of protein abundance from proteomic and transcriptomic analyses. *Nature Reviews Genetics* 13: 227–232. https://doi.org/10.1038/nrg3185
21. **Berger F, Grini PE, Schnittger A** (2006) Endosperm: an integrator of seed growth and development. *Current Opinion in Plant Biology* 9: 664–670. https://doi.org/10.1016/j.pbi.2006.09.009
22. **Costa LM, Gutierrez-Marcos JF, Dickinson HG** (2004) More than a yolk: the short life and complex times of the plant endosperm. *Trends in Plant Science* 9: 507–514. https://doi.org/10.1016/j.tplants.2004.08.007
23. **Sabelli PA, Larkins BA** (2009) The development of endosperm in grasses. *Plant Physiology* 149: 14–26. https://doi.org/10.1104/pp.108.129437
24. **Ingram GC** (2010) Family life at close quarters: communication and constraint in angiosperm seed development. *Protoplasma* 247: 195–214. https://doi.org/10.1007/s00709-010-0184-y
25. **Li D, Zheng Y, Wan L, et al.** (2009) Differentially expressed microRNAs during solid endosperm development in coconut (*Cocos nucifera* L.). *Scientia Horticulturae* 122: 666–669. https://doi.org/10.1016/j.scienta.2009.07.002
26. **Larkins BA, Dilkes BP, Dante RA, et al.** (2001) Investigating the hows and whys of DNA endoreduplication. *Journal of Experimental Botany* 52: 183–192. https://doi.org/10.1093/jexbot/52.355.183
27. **Ge SX, Jung D, Yao R** (2020) ShinyGO: a graphical gene-set enrichment tool for animals and plants. *Bioinformatics* 36: 2628–2629. https://doi.org/10.1093/bioinformatics/btz931

28. **Su Y, Wan L, Zhou Y, et al.** (2021) Transcriptional regulation of plant seed development. *Physiologia Plantarum* 173: 2013–2025. https://doi.org/10.1111/ppl.13548

29. **Lafon-Placette C, Köhler C** (2014) Embryo and endosperm, partners in seed development. *Current Opinion in Plant Biology* 17: 64–69. https://doi.org/10.1016/j.pbi.2013.11.008

30. **Dilkes BP, Dante RA, Coelho CM, et al.** (2002) Genetic analyses of endoreduplication in *Zea mays* endosperm: evidence of sporophytic and zygotic maternal control. *Genetics* 160: 1163–1177. https://doi.org/10.1093/genetics/160.3.1163

---

## Figure Legends

**Figure 1. Transcriptional dynamics during coconut endosperm development.**
(A) Number of differentially expressed genes (DEGs; |log₂FC| > 1, FDR < 0.05) per cultivar at the mid-stage relative to early stage. Upregulated in red, downregulated in blue.
(B) DEG counts across developmental transitions (early→mid, mid→late) for CK, W5, and W6, showing transcriptional attenuation after the transition point.
(C) KEGG pathway enrichment of upregulated genes in CK, W5, and W6 at the mid-stage.

**Figure 2. Transcript–protein coordination and post-transcriptional modulation in W6 endosperm.**
(A) Differentially abundant proteins (DEPs; FC > 1.5, FDR < 0.05) across three developmental stage comparisons in W6: AS_B/A (mid vs. early), AS_C/B (late vs. mid), and AS_C/A (late vs. early).
(B) Transcript–protein fold-change comparison for 6,967 shared gene–protein pairs at the mid-stage transition (Pearson r = 0.41, P = 1.2 × 10⁻²⁸⁶). Cell wall and chloroplast/plastid proteins shown in green.
(C) Functional category distribution of genes/proteins showing discordant transcript–protein behavior, highlighting disproportionate protein-level amplification of chloroplast/plastid and cell wall categories.

**Figure S1. Principal component analysis of transcriptomic profiles across 27 endosperm samples.** Samples colored by cultivar (W5: red, W6: blue, CK: green) with shapes indicating developmental stage (Early: circles, Mid: triangles, Late: squares). Convex hulls highlight cultivar clustering. PC1 (53.1% variance) separates samples by developmental stage; PC2 (18.8% variance) resolves cultivar differences [Editorial note, 2026-12-13: these values disagree with the Results text (48.2%/18.7%); pending verification against the original PCA output — anchor A33], with domesticated dwarfs (W5, W6) clustering more tightly than wild-type CK.

**Figure 3. Proposed model of coconut endosperm solidification.**
Schematic illustrating three regulatory layers: (i) transcriptional streamlining across the domestication gradient (CK→W6→W5), with progressive pruning of defense pathways and retention of cell wall and storage functions; (ii) post-transcriptional modulation, where cell wall and chloroplast/plastid proteins show disproportionate protein-level amplification; and (iii) the plastid-to-amyloplast transition marking the onset of starch storage. The net metabolic output converts a liquid nutrient reservoir into a solid oil-storing kernel.

## Conclusions

This study provides transcriptomic and proteomic evidence that coconut endosperm solidification is driven by a developmentally coordinated transcriptional cascade, which domestication has streamlined by selectively pruning defense pathways while retaining cell wall and storage functions. Post-transcriptional modulation amplifies protein-level output of cell wall and plastid pathways beyond what transcript-level measurements alone predict, and the chloroplast protein surge likely reflects a plastid-to-amyloplast transition rather than photosynthetic activity. Coconut, with its months-long developmental timeline and cultivar diversity spanning a domestication gradient, offers a tractable system for future functional dissection of endosperm developmental transitions in perennial crops.

## CRediT authorship contribution statement

**Chengxu Sun:** Conceptualization, Methodology, Investigation, Formal analysis, Data curation, Writing – original draft, Visualization. **Hongxing Cao:** Supervision, Project administration, Funding acquisition, Writing – review & editing.

## Funding

This work was supported by the Key Research and Development Project of Hainan Provincial Department of Science and Technology (ZDYF2026XDNY143), the Central Finance Forestry Science and Technology Promotion Demonstration Fund Project of Hainan Province (琼〔2024〕TG07号), and the International Science and Technology Cooperation Research and Development Project of Hainan Provincial Department of Science and Technology (GHYF2025027).

---

*Version: V17.1 | Date: 2026-06-18 | Journal: BMC Plant Biology | Independent: ✅ | Scope: Transcriptome × Proteome*
