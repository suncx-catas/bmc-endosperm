#!/usr/bin/env python3
"""BMC Fig2 v5: Subplots layout — automatic spacing, no manual axes"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

plt.rcParams.update({
    'font.family': 'sans-serif', 'font.size': 8,
    'axes.titlesize': 9, 'axes.labelsize': 8,
    'xtick.labelsize': 7, 'ytick.labelsize': 7,
    'legend.fontsize': 7, 'figure.dpi': 300, 'savefig.dpi': 300,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.05
})

# Input paths are parameterized (env vars); the source tables are NOT in this
# repository, so point these at local copies before running:
#   BMC_ANNOT_XLSX  - Differentially_annot.xlsx (protein annotation/DEP table)
#   BMC_FPKM_TXT    - 1_genes_fpkm_expression.txt (transcript FPKM table)
#   BMC_A_COLS / BMC_B_COLS - comma-separated FPKM column NAMES for the W6
#       early (A) and mid (B) replicates, 3 each. Columns are selected by
#       name with assertions; positional selection was removed because a
#       column-order change would silently swap cultivar/stage (anchor A34).
import os, sys
annot_path = os.environ.get('BMC_ANNOT_XLSX')
fpkm_path = os.environ.get('BMC_FPKM_TXT')
a_cols = [c.strip() for c in os.environ.get('BMC_A_COLS', '').split(',') if c.strip()]
b_cols = [c.strip() for c in os.environ.get('BMC_B_COLS', '').split(',') if c.strip()]
if not annot_path or not fpkm_path or len(a_cols) != 3 or len(b_cols) != 3:
    sys.exit('Set BMC_ANNOT_XLSX, BMC_FPKM_TXT, BMC_A_COLS and BMC_B_COLS '
             '(3 named FPKM columns each for W6 early/mid) before running.')
annot = pd.read_excel(annot_path)
fpkm = pd.read_csv(fpkm_path, sep='\t')
for cols, label in [(a_cols, 'BMC_A_COLS'), (b_cols, 'BMC_B_COLS')]:
    missing = [c for c in cols if c not in fpkm.columns]
    assert not missing, f'{label} columns not found in FPKM table: {missing}'
assert not set(a_cols) & set(b_cols), 'A and B replicate columns overlap'
fpkm['A_m'] = fpkm[a_cols].mean(axis=1)
fpkm['B_m'] = fpkm[b_cols].mean(axis=1)
fpkm['tx'] = np.log2((fpkm['B_m']+0.1)/(fpkm['A_m']+0.1))
fpkm_e = fpkm[fpkm[['A_m','B_m']].max(axis=1) > 1].copy()
an = annot[annot['Gene name'].notna() & (annot['Gene name']!='')].copy()
# Deduplicate before merging: duplicate gene names on either side would
# cartesian-expand the pair count and inflate the correlation P value (A34).
n_an0, n_fp0 = len(an), len(fpkm_e)
an = an.drop_duplicates(subset='Gene name', keep='first')
fpkm_e = fpkm_e.drop_duplicates(subset='gene_name', keep='first')
print(f'dedup: annot {n_an0}->{len(an)}, fpkm {n_fp0}->{len(fpkm_e)}')
mg = an.merge(fpkm_e[['gene_name','tx']], left_on='Gene name', right_on='gene_name',
              how='inner', validate='one_to_one')
mg['pr'] = np.log2(mg['AS_B/AS_A Ratio'].astype(float))
v = mg[(mg['pr'].abs()<5)&(mg['tx'].abs()<5)].copy()
x=v['tx'].values; y=v['pr'].values
r,p = stats.pearsonr(x,y)
kw = v['Protein description'].fillna('').str.contains('chloroplast|cellulose|pectin|starch|plastid|cell wall|P450|cytochrome', case=False, na=False)

fig, (ax_a, ax_b, ax_c) = plt.subplots(1, 3, figsize=(7.2, 3.2),
    gridspec_kw={'width_ratios': [1.1, 1.0, 0.7]})

# ── Panel a: DEP bars ──
comp = ['AS_B/A', 'AS_C/B', 'AS_C/A']
# NOTE (anchor A32, 2026-12-13): these hardcoded DEP counts disagree with the
# manuscript text (AS_B/A 936/787, AS_C/B 1,180/1,308, AS_C/A 1,576/1,589).
# Neither set is verified; do not cite either until reconciled against the
# original DEP result table. Values left unchanged pending that reconciliation.
up=[812,1396,1668]; dn=[939,1097,1509]
xb=np.arange(3); w=0.32
ax_a.bar(xb-w/2, up, w, color='#E74C3C', label='Up')
ax_a.bar(xb+w/2, dn, w, color='#3498DB', label='Down')
for i in range(3):
    ax_a.text(i-w/2, up[i]+30, str(up[i]), ha='center', fontsize=7, fontweight='bold')
    ax_a.text(i+w/2, dn[i]+30, str(dn[i]), ha='center', fontsize=7)
ax_a.set_xticks(xb); ax_a.set_xticklabels(comp, fontsize=7)
ax_a.set_ylabel('DEP count'); ax_a.set_ylim(0,1900)
ax_a.legend(frameon=False); ax_a.spines[['top','right']].set_visible(False)
ax_a.set_title('W6 proteome', pad=10)

# ── Panel b: scatter ──
ax_b.scatter(x[~kw], y[~kw], s=1, c='#CCC', alpha=0.2, edgecolors='none', rasterized=True)
ax_b.scatter(x[kw], y[kw], s=6, c='#27AE60', alpha=0.4, edgecolors='none', rasterized=True, label='CW/CP')
ax_b.axhline(0,color='black',lw=0.4); ax_b.axvline(0,color='black',lw=0.4)
ax_b.plot([-5,5],[-5,5],'--',color='gray',lw=0.5,alpha=0.3)
ax_b.set_xlabel('Transcript log2FC'); ax_b.set_ylabel('Protein log2FC')
ax_b.set_xlim(-4,4.5); ax_b.set_ylim(-4,4)
ax_b.legend(fontsize=6.5, frameon=False, loc='lower right', markerscale=1.2)
ax_b.spines[['top','right']].set_visible(False)
p_str = 'P<1e-300' if p == 0 else f'P={p:.2e}'  # computed P, not hardcoded (A34)
ax_b.text(4.3, 3.7, f'r={r:.2f}\n{p_str}\nn={len(v):,}', fontsize=7,
          ha='right', va='top', bbox=dict(boxstyle='round', fc='white', alpha=0.85, edgecolor='#999'))
ax_b.set_title('Tx\u2013Pr correlation', pad=10)

# ── Panel c: delta ──
dc=y[kw]-x[kw]; db=y[~kw]-x[~kw]
ax_c.hist(db, bins=30, color='#CCC', alpha=0.5, density=True, label='All')
ax_c.hist(dc, bins=15, color='#27AE60', alpha=0.55, density=True, label='CW/CP')
ax_c.axvline(0,color='black',lw=0.4,ls='--')
ax_c.axvline(dc.mean(),color='#27AE60',lw=1.2)
ax_c.set_xlabel('\u0394(Pr\u2212Tx) log2FC')
ax_c.legend(fontsize=6, frameon=False, loc='upper right', bbox_to_anchor=(0.58, 0.98))
ax_c.spines[['top','right']].set_visible(False)
ax_c.set_title('Amplification', pad=10)

# Labels
for ax_i, lbl in zip([ax_a,ax_b,ax_c], ['a','b','c']):
    ax_i.text(-0.18, 1.08, lbl, transform=ax_i.transAxes, fontsize=12, fontweight='bold')

plt.tight_layout(pad=1.5)
outdir = os.environ.get('BMC_FIG_OUTDIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures'))
os.makedirs(outdir, exist_ok=True)
fig.savefig(f'{outdir}/Fig2.png', dpi=300)
fig.savefig(f'{outdir}/Fig2.tiff', dpi=600, pil_kwargs={'compression': 'lzw'})
plt.close()
print("Fig2 v5: subplots+tight_layout, 7pt fonts, annotation inside plot area")
