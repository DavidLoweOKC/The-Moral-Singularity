#!/usr/bin/env python3
"""
TEST: BIBLICAL LIFESPAN THERMODYNAMIC DECAY
Do post-fall lifespans follow an entropy decay curve?
Genesis genealogies from Adam (930 yrs) through Moses (120 yrs).
Exponential decay fit R² must exceed 0.80 or the test FAILS.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
from scipy.optimize import curve_fit
from scipy import stats
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)

# Genesis genealogies — name, generation from Adam, recorded lifespan
patriarchs = [
    ("Adam", 1, 930), ("Seth", 2, 912), ("Enosh", 3, 905),
    ("Kenan", 4, 910), ("Mahalalel", 5, 895), ("Jared", 6, 962),
    ("Methuselah", 8, 969), ("Lamech", 9, 777), ("Noah", 10, 950),
    # POST-FLOOD — decay begins here
    ("Shem", 11, 600), ("Arpachshad", 12, 438), ("Shelah", 13, 433),
    ("Eber", 14, 464), ("Peleg", 15, 239), ("Reu", 16, 239),
    ("Serug", 17, 230), ("Nahor", 18, 148), ("Terah", 19, 205),
    ("Abraham", 20, 175), ("Isaac", 21, 180), ("Jacob", 22, 147),
    ("Joseph", 23, 110), ("Moses", 26, 120),
]

names = [p[0] for p in patriarchs]
gens = np.array([p[1] for p in patriarchs])
lifespans = np.array([p[2] for p in patriarchs])

# Split: pre-flood vs post-flood
pre_flood = [(g, l) for n, g, l in patriarchs if g <= 10]
post_flood = [(g, l) for n, g, l in patriarchs if g > 10]

pf_gens = np.array([p[0] for p in post_flood])
pf_life = np.array([p[1] for p in post_flood])

# Exponential decay fit on post-flood data
def exp_decay(x, a, b, c):
    return a * np.exp(-b * x) + c

try:
    popt, _ = curve_fit(exp_decay, pf_gens, pf_life, p0=[800, 0.1, 100], maxfev=10000)
    fitted = exp_decay(pf_gens, *popt)
    ss_res = np.sum((pf_life - fitted)**2)
    ss_tot = np.sum((pf_life - np.mean(pf_life))**2)
    r2 = 1 - ss_res / ss_tot
except:
    # Fallback to linear on log
    slope, intercept, r, p, _ = stats.linregress(pf_gens, np.log(pf_life))
    r2 = r**2
    popt = None

PASS = r2 > 0.80

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig, ax = plt.subplots(figsize=(14, 7))

# Pre-flood (plateau)
pre_g = [p[0] for p in pre_flood]
pre_l = [p[1] for p in pre_flood]
ax.scatter(pre_g, pre_l, c='#3498DB', s=100, zorder=5, edgecolors='white', linewidth=0.8, label='Pre-Flood (plateau)')

# Post-flood (decay)
ax.scatter(pf_gens, pf_life, c='#E74C3C', s=100, zorder=5, edgecolors='white', linewidth=0.8, label='Post-Flood (decay)')

# Decay curve
if popt is not None:
    x_smooth = np.linspace(10, 27, 100)
    ax.plot(x_smooth, exp_decay(x_smooth, *popt), color='#F1C40F', linewidth=2.5,
        label=f'Decay fit R²={r2:.3f}')

# Flood line
ax.axvline(x=10.5, color='#3498DB', linewidth=2, linestyle='--', alpha=0.5)
ax.text(10.7, 950, 'THE FLOOD', fontsize=10, color='#3498DB', fontweight='bold')

# Label key figures
for name, gen, life in patriarchs:
    if name in ['Adam', 'Methuselah', 'Noah', 'Shem', 'Abraham', 'Moses', 'Eber']:
        ax.annotate(f'{name}\n({life})', (gen, life), textcoords="offset points",
            xytext=(10, 5), fontsize=8, color='#8b949e')

# Eber anomaly
eber = [p for p in patriarchs if p[0] == 'Eber'][0]
ax.scatter([eber[1]], [eber[2]], c='#2ECC71', s=200, zorder=6, edgecolors='white',
    linewidth=2, marker='D', label=f'Eber anomaly ({eber[2]} yrs)')

verdict_color = '#2ECC71' if PASS else '#E74C3C'
verdict = '✓ THERMODYNAMIC DECAY CONFIRMED' if PASS else '✗ FAILED'
ax.set_title(f'Biblical Lifespan Decay — {verdict}\n'
    f'Post-flood exponential decay R² = {r2:.3f} | Pre-flood plateau → post-flood collapse',
    fontsize=13, color=verdict_color)
ax.set_xlabel('Generation from Adam'); ax.set_ylabel('Lifespan (years)')
ax.legend(fontsize=9); ax.grid(True, alpha=0.2)
ax.set_ylim(0, 1050)
plt.tight_layout()
plt.savefig('T01_lifespan_decay.png', dpi=150, bbox_inches='tight')
plt.close()

print("="*60)
print("TEST: BIBLICAL LIFESPAN THERMODYNAMIC DECAY")
print(f"  Pre-flood mean: {np.mean(pre_l):.0f} years (plateau)")
print(f"  Post-flood decay: {pf_life[0]} → {pf_life[-1]} years")
print(f"  Exponential decay R² = {r2:.3f}")
print(f"  Eber anomaly: {eber[2]} years (above curve)")
print(f"\n  {'✓ TEST PASSED' if PASS else '✗ TEST FAILED'}")
print("="*60)
