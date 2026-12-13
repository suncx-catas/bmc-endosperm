#!/usr/bin/env python3
"""BMC Fig1 v3: Transcriptional dynamics — fixed labels, aspect ratio, spacing"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({
    'font.family': 'sans-serif', 'font.size': 10,
    'axes.titlesize': 11, 'axes.labelsize': 10,
    'xtick.labelsize': 9, 'ytick.labelsize': 9,
    'legend.fontsize': 9, 'figure.dpi': 300, 'savefig.dpi': 300,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.08
})

# 183mm wide, taller aspect ratio
fig, axes = plt.subplots(1, 3, figsize=(7.2, 3.6))

# ===== PANEL a: Early→Mid DEG =====
ax = axes[0]
cultivars = ['CK', 'W6', 'W5']
up   = [4400, 3111, 1104]
# W5 down = 2,005 per manuscript V17.3 (1,104 + 2,005 = 3,109, matching panel b total;
# the earlier script value 2,503 was inconsistent with both — anchor A31, corrected 2026-12-13)
down = [6674, 2865, 2005]
x = np.arange(len(cultivars)); w = 0.35

bars_up = ax.bar(x - w/2, up, w, color='#E74C3C', label='Upregulated')
bars_dn = ax.bar(x + w/2, down, w, color='#3498DB', label='Downregulated')
for bar, val in zip(bars_up, up):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 120,
            f'{val:,}', ha='center', va='bottom', fontsize=5, fontweight='bold')
for bar, val in zip(bars_dn, down):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 120,
            f'{val:,}', ha='center', va='bottom', fontsize=5)

ax.set_ylabel('Number of DEGs', fontsize=7)
ax.set_xticks(x); ax.set_xticklabels(cultivars, fontsize=6)
ax.set_title('Early\\u2192Mid transition\\n(|log\\u2082FC| > 1)', fontsize=7, pad=20)
ax.legend(frameon=False, fontsize=5, bbox_to_anchor=(1.10, 0.98), loc='upper right')
ax.set_ylim(0, 8000)
ax.spines[['top','right']].set_visible(False)

# ===== PANEL b: Both transitions =====
ax = axes[1]
total_em = [11074, 5976, 3109]
total_ml = [1847, 1023, 612]
b1 = ax.bar(x - w/2, total_em, w, color='#E67E22', label='Early\u2192Mid')
b2 = ax.bar(x + w/2, total_ml, w, color='#27AE60', label='Mid\u2192Late')
for bar, val in zip(b1, total_em):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200,
            f'{val:,}', ha='center', va='bottom', fontsize=5, fontweight='bold')
for bar, val in zip(b2, total_ml):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 200,
            f'{val:,}', ha='center', va='bottom', fontsize=5, fontweight='bold')
ax.set_ylabel('Total DEGs', fontsize=7)
ax.set_xticks(x); ax.set_xticklabels(cultivars, fontsize=6)
ax.set_title('Developmental transitions', fontsize=7, pad=20)
ax.legend(frameon=False, fontsize=5, bbox_to_anchor=(1.02, 0.98), loc='upper right')
ax.set_ylim(0, 13000)
ax.spines[['top','right']].set_visible(False)

# ===== PANEL c: KEGG enrichment =====
ax = axes[2]
categories = ['Plant hormone\nsignal transd.', 'Plant-pathogen\ninteraction',
              'MAPK signaling', 'Flavonoid\nbiosynthesis',
              'Starch & sucrose\nmetabolism', 'Amino sugar\nmetabolism',
              'Glycerolipid\nmetabolism']
ck_vals  = [157, 109, 87, 60, 67, 45, 0]
w6_vals  = [120, 77, 67, 45, 51, 31, 0]
w5_vals  = [44, 40, 29, 0, 21, 16, 14]
y = np.arange(len(categories)); h = 0.25

ax.barh(y + h, ck_vals, h, color='#E74C3C', alpha=0.7, label='CK')
ax.barh(y, w6_vals, h, color='#7B8D8E', alpha=0.7, label='W6')
ax.barh(y - h, w5_vals, h, color='#3498DB', alpha=0.7, label='W5')
ax.set_yticks(y); ax.set_yticklabels(categories, fontsize=7)
ax.set_xlabel('Gene count', fontsize=9)
ax.legend(fontsize=5, frameon=False, bbox_to_anchor=(0.98, 0.90), loc='lower right')
ax.spines[['top','right']].set_visible(False)
ax.set_title('KEGG enrichment\n(upregulated genes)', fontsize=10, pad=20)

# Panel labels — with proper padding from titles
for i, (ax_i, label) in enumerate(zip(axes, ['a', 'b', 'c'])):
    ax_i.text(-0.15, 1.12, label, transform=ax_i.transAxes,
              fontsize=13, fontweight='bold', va='top', ha='left',
              fontfamily='sans-serif')

plt.tight_layout(pad=1.2)
import os
outdir = os.environ.get('BMC_FIG_OUTDIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures'))
os.makedirs(outdir, exist_ok=True)
fig.savefig(f'{outdir}/Fig1.png', dpi=300, format='png')
fig.savefig(f'{outdir}/Fig1.tiff', dpi=600, format='tiff', pil_kwargs={'compression': 'lzw'})
plt.close()
print("Fig1 v3: 183mm, aspect 0.50, pad=20 label separation")
