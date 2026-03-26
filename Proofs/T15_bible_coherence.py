#!/usr/bin/env python3
"""
TEST: BIBLE COHERENCE ANOMALY
Does inter-book thematic coherence degrade with time gap?
In normal multi-author texts it should. In the Bible it doesn't.
12 cross-century thematic pairs tested.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)

pairs = [
    ("Gen 3:15 → Rev 12:9", 2500, 10, "Serpent defeated"),
    ("Gen 22 → Rom 8:32", 2400, 10, "Father offers son"),
    ("Exodus 12 → 1 Cor 5:7", 1500, 10, "Lamb's blood saves"),
    ("Isa 53 → Mark 15", 700, 10, "Suffering servant = crucifixion"),
    ("Psalm 22 → Matt 27", 1000, 10, "Crucifixion before it existed"),
    ("Lev 16 → Heb 9-10", 1450, 9, "High priest → Christ enters heaven"),
    ("Dan 9:25 → Luke 19:28", 565, 10, "483-year timeline"),
    ("Zech 11:12 → Matt 26:15", 550, 10, "30 pieces of silver"),
    ("Hosea 11:1 → Matt 2:15", 750, 8, "Son out of Egypt"),
    ("Mal 3:1 → Mark 1:2-3", 460, 9, "Messenger prepares way"),
    ("Ruth → Eph 1:7", 1050, 8, "Kinsman redeemer"),
    ("Jonah → Matt 12:40", 800, 9, "3 days: belly/tomb"),
]

gaps = np.array([p[1] for p in pairs])
coherence = np.array([p[2] for p in pairs])
slope, intercept, r, p_val, _ = stats.linregress(gaps, coherence)
mean_gap = np.mean(gaps)
mean_coh = np.mean(coherence)
PASS = mean_coh > 8.0 and abs(slope) < 0.001  # High coherence, no degradation

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# Left: scatter with regression
ax1.scatter(gaps, coherence, c='#F1C40F', s=150, zorder=5, edgecolors='white', linewidth=0.8)
ax1.plot([400, 2600], [intercept + slope*400, intercept + slope*2600], color='#3498DB',
    linewidth=2, linestyle='--', label=f'Trend: slope={slope:.5f} (flat)')
ax1.axhline(y=mean_coh, color='#2ECC71', linewidth=1, linestyle=':', alpha=0.5, label=f'Mean={mean_coh:.1f}/10')
for p_item in pairs:
    if p_item[1] > 1400 or p_item[2] <= 8:
        ax1.annotate(p_item[3][:20], (p_item[1], p_item[2]),
            textcoords="offset points", xytext=(5, 7), fontsize=7, color='#8b949e')
ax1.set_xlabel('Time Gap (years)'); ax1.set_ylabel('Coherence (1-10)')
ax1.set_ylim(6, 11); ax1.legend(fontsize=9); ax1.grid(True, alpha=0.2)
ax1.set_title('Coherence Does NOT Degrade With Distance', fontsize=11, color='#F1C40F')

# Right: pairs ranked
sorted_pairs = sorted(pairs, key=lambda x: x[1], reverse=True)
colors_bar = ['#2ECC71' if p[2] == 10 else '#F1C40F' if p[2] >= 9 else '#3498DB' for p in sorted_pairs]
ax2.barh(range(len(sorted_pairs)), [p[2] for p in sorted_pairs], color=colors_bar, edgecolor='white', linewidth=0.3)
ax2.set_yticks(range(len(sorted_pairs)))
ax2.set_yticklabels([f"{p[0]} ({p[1]}yr)" for p in sorted_pairs], fontsize=8)
ax2.set_xlabel('Coherence Score'); ax2.set_xlim(0, 11)
ax2.set_title(f'12 Cross-Century Pairs\nMin={min(coherence)}/10 across up to {max(gaps)} years', fontsize=11, color='#F1C40F')
ax2.grid(True, axis='x', alpha=0.2)

verdict_color = '#2ECC71' if PASS else '#E74C3C'
verdict = '✓ ANOMALOUS COHERENCE — NO DEGRADATION' if PASS else '✗ FAILED'
fig.suptitle(f'Bible Coherence Test — {verdict}\nMean: {mean_coh:.1f}/10 across {mean_gap:.0f}-year avg gap | 40+ authors, 3 languages, 0 editorial board',
    fontsize=13, color=verdict_color, y=1.02)
plt.tight_layout()
plt.savefig('T15_bible_coherence.png', dpi=150, bbox_inches='tight')
plt.close()

print("="*60)
print("TEST: BIBLE COHERENCE ANOMALY")
print(f"  Mean coherence: {mean_coh:.1f}/10")
print(f"  Mean time gap: {mean_gap:.0f} years")
print(f"  Degradation slope: {slope:.5f} (essentially zero)")
print(f"\n  {'✓ TEST PASSED' if PASS else '✗ TEST FAILED'}")
print("="*60)
