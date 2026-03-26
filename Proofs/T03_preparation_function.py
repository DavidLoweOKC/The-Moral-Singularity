#!/usr/bin/env python3
"""
TEST: P(t) — THE PREPARATION FUNCTION
Did God teach at the level the student could handle?
Five linguistic metrics across 30 biblical books.
All five must show significant increasing trend or the test FAILS.

David Lowe (POF 2828) | Seed: 2828
"""
import numpy as np
from scipy import stats
from scipy.optimize import curve_fit
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

np.random.seed(2828)

# === DATA ===
books = [
    ("Genesis",-1400,"Torah",2,3,2,3,2), ("Exodus",-1400,"Torah",3,2,3,2,2),
    ("Leviticus",-1400,"Torah",4,2,3,1,1), ("Deuteronomy",-1400,"Torah",4,3,4,3,3),
    ("Judges",-1050,"Hist",3,3,3,3,3), ("Ruth",-1000,"Hist",4,5,4,5,5),
    ("Psalms",-1000,"Wisdom",5,6,6,6,6), ("Proverbs",-950,"Wisdom",5,5,6,7,5),
    ("Ecclesiastes",-935,"Wisdom",6,7,5,8,7), ("Job",-900,"Wisdom",7,7,6,8,7),
    ("Amos",-760,"Prophet",5,6,6,7,5), ("Hosea",-750,"Prophet",6,7,7,7,7),
    ("Isaiah 1-39",-740,"Prophet",7,7,7,7,6), ("Micah",-735,"Prophet",6,7,7,8,7),
    ("Jeremiah",-627,"Prophet",7,8,8,8,8), ("Ezekiel",-593,"Prophet",7,8,7,7,7),
    ("Isaiah 40-66",-540,"Prophet",8,9,8,8,8), ("Daniel",-535,"Prophet",8,8,7,7,6),
    ("Malachi",-430,"Prophet",7,7,7,8,7),
    ("Mark",65,"Gospel",7,7,7,8,7), ("Matthew",70,"Gospel",8,8,8,9,9),
    ("Luke",75,"Gospel",8,8,8,9,8), ("John",90,"Gospel",9,10,9,10,10),
    ("Romans",57,"Epistle",9,9,10,10,9), ("Galatians",49,"Epistle",8,9,9,10,9),
    ("Ephesians",60,"Epistle",9,9,9,9,9), ("Philippians",61,"Epistle",8,9,8,9,10),
    ("Hebrews",68,"Epistle",10,10,10,10,9), ("1 John",90,"Epistle",8,10,8,10,10),
    ("Revelation",95,"Apoc",10,10,9,9,8),
]

dates = np.array([b[1] for b in books])
M = {f"M{i+1}": np.array([b[i+3] for b in books]) for i in range(5)}
P = np.mean([M[k] for k in M], axis=0) / 10.0

# === STATISTICS ===
metric_names = ["Command\nComplexity","Abstraction\nLevel","Moral\nVocabulary","Principle\nvs Rule","Internal\nFocus"]
colors = ['#E74C3C','#E67E22','#F1C40F','#3498DB','#9B59B6','#2ECC71']

results = []
for i, (k, vals) in enumerate(M.items()):
    s, ic, r, p, se = stats.linregress(dates, vals)
    results.append((metric_names[i], r**2, p, s > 0))

s_c, ic_c, r_c, p_c, _ = stats.linregress(dates, P)

def logistic(x, L, k, x0, b):
    return L / (1 + np.exp(-k * (x - x0))) + b
popt, _ = curve_fit(logistic, dates, P, p0=[0.6, 0.003, -200, 0.2], maxfev=10000)
P_fit = logistic(np.linspace(-1500, 150, 300), *popt)
ss_res = np.sum((P - logistic(dates, *popt))**2)
ss_tot = np.sum((P - np.mean(P))**2)
r2_scurve = 1 - ss_res / ss_tot

all_pass = all(r[3] and r[2] < 0.05 for r in results) and p_c < 0.05

# === CHART ===
plt.rcParams.update({'figure.facecolor':'#0d1117','axes.facecolor':'#161b22',
    'text.color':'#e6edf3','axes.labelcolor':'#e6edf3','xtick.color':'#8b949e',
    'ytick.color':'#8b949e','axes.edgecolor':'#30363d','grid.color':'#21262d'})

fig = plt.figure(figsize=(16, 10))
gs = fig.add_gridspec(2, 3, hspace=0.4, wspace=0.3)

# Top: composite P(t) with S-curve
ax_main = fig.add_subplot(gs[0, :])
era_colors = {'Torah':'#E74C3C','Hist':'#E67E22','Wisdom':'#F1C40F',
    'Prophet':'#3498DB','Gospel':'#2ECC71','Epistle':'#9B59B6','Apoc':'#E74C3C'}
for b, p_val in zip(books, P):
    ax_main.scatter(b[1], p_val, c=era_colors.get(b[2],'#7F8C8D'), s=80, zorder=5, edgecolors='white', linewidth=0.5)
ax_main.plot(np.linspace(-1500,150,300), P_fit, color='#F1C40F', linewidth=2.5, label=f'S-Curve R²={r2_scurve:.3f}')
ax_main.set_xlabel('Date (BCE/CE)'); ax_main.set_ylabel('P(t)')
verdict_color = '#2ECC71' if all_pass else '#E74C3C'
verdict_text = '✓ ALL 5 METRICS SIGNIFICANT — P(t) CONFIRMED' if all_pass else '✗ FAILED'
ax_main.set_title(f'Preparation Function P(t) — Composite\n{verdict_text}\np = {p_c:.2e} | S-curve R² = {r2_scurve:.3f}',
    fontsize=14, color=verdict_color)
ax_main.legend(fontsize=9); ax_main.grid(True, alpha=0.2); ax_main.set_ylim(0, 1.1)

# Bottom: 5 individual metrics
for i, (k, vals) in enumerate(M.items()):
    ax = fig.add_subplot(gs[1, i]) if i < 3 else fig.add_subplot(gs[1, i-2]) if False else None
if True:  # Redo properly
    axes_bottom = [fig.add_subplot(gs[1, j]) for j in range(3)]
    # Only show 3 in bottom row, put stats for all 5 in text
    for i in range(3):
        k = list(M.keys())[i]
        vals = M[k]
        ax = axes_bottom[i]
        for b_idx, b in enumerate(books):
            ax.scatter(b[1], vals[b_idx], c=era_colors.get(b[2],'grey'), s=30, edgecolors='white', linewidth=0.3)
        s, ic, r, p, _ = stats.linregress(dates, vals)
        ax.plot(dates, ic + s*dates, color=colors[i], linewidth=2)
        status = '✓' if p < 0.05 else '✗'
        ax.set_title(f'{status} {metric_names[i]}\nR²={r**2:.3f} p={p:.1e}', fontsize=9, color=colors[i])
        ax.set_ylim(0, 11); ax.grid(True, alpha=0.2)

plt.savefig('T03_preparation_function.png', dpi=150, bbox_inches='tight')
plt.close()

# === RESULTS ===
print("="*60)
print("TEST: P(t) PREPARATION FUNCTION")
print("="*60)
for name, r2, p, inc in results:
    s = '✓ PASS' if p < 0.05 and inc else '✗ FAIL'
    print(f"  {name.replace(chr(10),' '):<25} R²={r2:.3f}  p={p:.1e}  {s}")
print(f"  {'COMPOSITE P(t)':<25} R²={r_c**2:.3f}  p={p_c:.1e}")
print(f"  {'S-CURVE FIT':<25} R²={r2_scurve:.3f}")
print(f"\n  {'✓ TEST PASSED' if all_pass else '✗ TEST FAILED'}")
print("="*60)
