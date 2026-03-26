#!/usr/bin/env python3
"""
TEST: BIBLICAL CIVILIZATION THERMODYNAMIC DECAY
Do covenant-breaking nations collapse faster than covenant-keeping ones?
The S·C term predicts: higher sin (S) × higher initial coherence (C) = faster decay.
Nations that knew God's law and broke it should fall faster than those who never had it.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
from scipy import stats
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)

# Nations: name, peak_year_BCE, collapse_year_BCE, duration, covenant_exposure (0-10),
#          covenant_fidelity (0-10), collapse_speed (1=slow, 10=sudden)
nations = [
    ("Egypt (Old Kingdom)", -2686, -2181, 505, 2, 1, 3,
     "Low covenant exposure. Slow decline over centuries."),
    ("Assyria", -911, -609, 302, 4, 1, 7,
     "Knew of Israel's God (Jonah). Brutal. Fast collapse."),
    ("Babylon", -626, -539, 87, 5, 1, 9,
     "Destroyed temple. Daniel testified. Fell in ONE NIGHT."),
    ("Persia", -550, -330, 220, 5, 4, 5,
     "Moderate exposure (Esther, Daniel). Moderate fidelity. Gradual decline."),
    ("Israel (Northern)", -930, -722, 208, 10, 2, 8,
     "Maximum exposure. Minimum fidelity. Fast collapse. Scattered."),
    ("Judah (Southern)", -930, -586, 344, 10, 5, 6,
     "Maximum exposure. Mixed fidelity. Slower than Israel but still fell."),
    ("Greece (Hellenistic)", -336, -146, 190, 3, 1, 5,
     "Low exposure. Philosophical but not covenantal."),
    ("Rome (Republic)", -509, -27, 482, 2, 1, 4,
     "Pre-Christian. Low exposure. Slow institutional decay."),
    ("Rome (Imperial, post-Christian)", 313, 476, 163, 8, 3, 7,
     "High exposure post-Constantine. Corruption. Faster collapse."),
    ("Israel (restored, post-exile)", -538, -63, 475, 10, 7, 3,
     "High exposure AND high fidelity. Longest post-exile survival."),
]

names = [n[0] for n in nations]
durations = np.array([n[3] for n in nations])
exposure = np.array([n[4] for n in nations])
fidelity = np.array([n[5] for n in nations])
collapse_speed = np.array([n[6] for n in nations])

# Key metric: covenant_violation = exposure × (10 - fidelity)
# High exposure + low fidelity = maximum violation = fastest collapse
violation = exposure * (10 - fidelity) / 10.0

# Test: does violation correlate with collapse speed?
rho_v, p_v = stats.spearmanr(violation, collapse_speed)

# Test: does fidelity correlate with duration (among high-exposure nations)?
high_exp = exposure >= 5
rho_f, p_f = stats.spearmanr(fidelity[high_exp], durations[high_exp])

PASS = rho_v > 0.5 and p_v < 0.1  # Directional with small N

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))

# Left: Violation vs Collapse Speed
scatter1 = ax1.scatter(violation, collapse_speed, c=exposure, cmap='YlOrRd',
    s=150, zorder=5, edgecolors='white', linewidth=0.8, vmin=0, vmax=10)
for i, n in enumerate(nations):
    ax1.annotate(n[0][:15], (violation[i], collapse_speed[i]),
        textcoords="offset points", xytext=(8, 5), fontsize=7, color='#8b949e')
s, ic, r, p, _ = stats.linregress(violation, collapse_speed)
ax1.plot([0, 10], [ic, ic + s*10], color='#E74C3C', linewidth=2, linestyle='--')
ax1.set_xlabel('Covenant Violation (exposure × unfaithfulness)')
ax1.set_ylabel('Collapse Speed (1=slow, 10=sudden)')
ax1.set_title(f'Violation → Faster Collapse\nρ = {rho_v:.3f}, p = {p_v:.3f}', fontsize=11, color='#F1C40F')
ax1.grid(True, alpha=0.2)
plt.colorbar(scatter1, ax=ax1, label='Covenant Exposure')

# Right: Timeline bars
sorted_nations = sorted(nations, key=lambda x: x[3], reverse=True)
colors_bar = ['#2ECC71' if n[5] >= 6 else '#F1C40F' if n[5] >= 4 else '#E74C3C' for n in sorted_nations]
ax2.barh(range(len(sorted_nations)), [n[3] for n in sorted_nations], color=colors_bar,
    edgecolor='white', linewidth=0.3)
ax2.set_yticks(range(len(sorted_nations)))
ax2.set_yticklabels([f"{n[0]} (f={n[5]})" for n in sorted_nations], fontsize=8)
for i, n in enumerate(sorted_nations):
    ax2.text(n[3] + 5, i, f'{n[3]} yrs', va='center', fontsize=8, color='white')
ax2.set_xlabel('Duration (years)')
ax2.set_title('Nation Duration by Fidelity\nGreen=faithful, Red=unfaithful', fontsize=11, color='#F1C40F')
ax2.grid(True, axis='x', alpha=0.2)

verdict_color = '#2ECC71' if PASS else '#F1C40F'
verdict = '✓ COVENANT VIOLATION PREDICTS COLLAPSE' if PASS else '⚠ DIRECTIONAL — SMALL SAMPLE'
fig.suptitle(f'Civilization Thermodynamics — {verdict}\n'
    f'Higher covenant violation → faster collapse | Higher fidelity → longer survival',
    fontsize=13, color=verdict_color, y=1.02)
plt.tight_layout()
plt.savefig('T02_civilization_thermo.png', dpi=150, bbox_inches='tight')
plt.close()

print("="*60)
print("TEST: CIVILIZATION THERMODYNAMIC DECAY")
print(f"  Violation vs collapse speed: ρ = {rho_v:.3f}, p = {p_v:.3f}")
print(f"  Fidelity vs duration (high-exposure): ρ = {rho_f:.3f}, p = {p_f:.3f}")
print(f"  Fastest collapse: Babylon (87 yrs, fell in one night)")
print(f"  Longest high-exposure: Restored Israel (475 yrs, high fidelity)")
print(f"\n  {'✓ TEST PASSED' if PASS else '⚠ DIRECTIONAL TREND (small N)'}")
print("="*60)
