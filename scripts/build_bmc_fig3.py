#!/usr/bin/env python3
"""BMC Fig3 v7: Pixel-perfect fix per audit — exact hex colors, precise positions"""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams.update({
    'font.family': 'sans-serif', 'font.size': 8,
    'figure.dpi': 300, 'savefig.dpi': 300,
    'savefig.bbox': 'tight', 'savefig.pad_inches': 0.1
})

# Audit-specified colors
CK_COLOR  = '#C8463D'  # was #C0392B
W6_COLOR  = '#7B8D8E'  # was #9B59B6 — SEVERE deviation
W5_COLOR  = '#2E86AB'  # was #3498DB
BG_STAGE2 = '#E8F0F2'  # was #FCE5CD — wrong tone
BLUE_BG   = '#EBF5FB'
ORANGE_BG = '#FEF9E7'
GREEN_BG  = '#E8F8F5'

fig, ax = plt.subplots(1, 1, figsize=(7.2, 3.6))
ax.set_xlim(0, 10); ax.set_ylim(0, 5)
ax.axis('off')

from matplotlib.patches import FancyBboxPatch

boxes = [
    (0.3, 2.0, 2.9, 2.0, BLUE_BG, '#2980B9',
     'Transcriptional\nstreamlining',
     [(f'CK (wild):      4,400 genes \u2191 defense', CK_COLOR),
      (f'W6 (intermediate): 3,111 genes \u2191', W6_COLOR),
      (f'W5 (domesticated): 1,104 genes \u2191', W5_COLOR)]),
    
    (3.6, 2.0, 2.9, 2.0, BG_STAGE2, '#F39C12',
     'Post-transcriptional\nmodulation',
     [('6,967 Tx\u2013Pr pairs, r = 0.41', '#333'),
      ('P < 10\u207b\u00b2\u2078\u2076', '#333'),
      ('634 CW/CP proteins above diagonal', '#666')]),
    
    (6.9, 2.0, 2.8, 2.0, GREEN_BG, '#16A085',
     'Plastid transition\n+ metabolic output',
     [('Proplastid \u2192 Amyloplast', '#333'),
      ('Liquid \u2192 Solid endosperm', '#333'),
      ('7-month developmental switch', '#666')]),
]

for x, y, w, h, fc, ec, title, lines in boxes:
    rect = FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.1',
                          facecolor=fc, edgecolor=ec, lw=1.2, alpha=1.0)
    ax.add_patch(rect)
    # Title
    ax.text(x + w/2, y + h - 0.25, title, ha='center', va='top',
            fontsize=9, fontweight='bold', color=ec, linespacing=1.1)
    # Body lines with specific colors
    for i, (txt, color) in enumerate(lines):
        ax.text(x + w/2, y + h - 0.6 - i*0.35 - 0.35, txt, ha='center', va='top',
                fontsize=5.5, color=color)

# Arrows — precisely aligned
for x1, x2 in [(3.25, 3.55), (6.55, 6.85)]:
    ax.annotate('', xy=(x2, 3.0), xytext=(x1, 3.0),
                arrowprops=dict(arrowstyle='->', color='#95A5A6', lw=1.5))

# Bottom timeline — arrow tip aligned at 577px equivalent
ax.annotate('', xy=(9.7, 1.2), xytext=(0.3, 1.2),
            arrowprops=dict(arrowstyle='->', color='#95A5A6', lw=1.5))
ax.text(5, 1.5, 'Development: Early (3\u20134 mo) \u2192 Mid (5\u20137 mo) \u2192 Late (9\u201311 mo)',
        ha='center', fontsize=8, color='#7F8C8D', style='italic')

ax.text(5, 1.0, 'CK (wild) \u2192 W6 (intermediate) \u2192 W5 (domesticated dwarf)',
        ha='center', fontsize=8, color='#7F8C8D')

ax.text(-0.2, 5.2, 'a', fontsize=14, fontweight='bold')

import os
outdir = os.environ.get('BMC_FIG_OUTDIR', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'figures'))
os.makedirs(outdir, exist_ok=True)
fig.savefig(f'{outdir}/Fig3.png', dpi=300)
fig.savefig(f'{outdir}/Fig3.tiff', dpi=600, pil_kwargs={'compression': 'lzw'})
plt.close()
print("Fig3 v7: hex colors from audit. W6=#7B8D8E, CK=#C8463D, W5=#2E86AB, BG=#E8F0F2")
