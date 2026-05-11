import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

# ================================================
# SOZLAMALAR
# ================================================
plt.rcParams['figure.dpi']       = 150
plt.rcParams['font.size']        = 11
plt.rcParams['axes.spines.top']  = False
plt.rcParams['axes.spines.right']= False

# Ranglar palitasi
RANGLAR = ['#2E86AB','#A23B72','#F18F01','#C73E1D','#3B1F2B','#44BBA4']

df = pd.read_csv('data/ecommerce_clean.csv')
df['sana'] = pd.to_datetime(df['sana'])

print("✅ Ma'lumot yuklandi!")
print("📊 Grafiklar yaratilmoqda...\n")

# ================================================
# GRAFIK 1: OYLIK SAVDO TRENDI
# ================================================
oylik = df.groupby(['yil','oy'])['yakuniy_summa'].sum().reset_index()
oylik_2023 = oylik[oylik['yil']==2023]['yakuniy_summa'].values / 1e9
oylik_2024 = oylik[oylik['yil']==2024]['yakuniy_summa'].values / 1e9
oylar = ['Yan','Fev','Mar','Apr','May','Iyn','Iyl','Avg','Sen','Okt','Noy','Dek']

fig, ax = plt.subplots(figsize=(13, 6))
ax.plot(oylar, oylik_2023, color='#2E86AB', linewidth=2.5,
        marker='o', markersize=7, label='2023', linestyle='--', alpha=0.8)
ax.plot(oylar, oylik_2024, color='#C73E1D', linewidth=2.5,
        marker='o', markersize=7, label='2024')
ax.fill_between(oylar, oylik_2023, oylik_2024,
                where=(oylik_2024 > oylik_2023),
                alpha=0.1, color='green', label="2024 yuqori")
ax.fill_between(oylar, oylik_2023, oylik_2024,
                where=(oylik_2024 <= oylik_2023),
                alpha=0.1, color='red', label="2023 yuqori")
ax.set_title("Oylik Savdo Trendi: 2023 vs 2024\n2024-yilda yilning ikkinchi yarmida kuchli o'sish",
             fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel("Oy", fontsize=11)
ax.set_ylabel("Savdo (mlrd so'm)", fontsize=11)
ax.yaxis.set_major_formatter(mticker.FormatStrFormatter('%.2f'))
ax.legend(fontsize=10)
ax.grid(True, alpha=0.3)
plt.tight_layout()
plt.savefig('graphs/01_oylik_trend.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 1: Oylik trend saqlandi")

# ================================================
# GRAFIK 2: KATEGORIYA BO'YICHA SAVDO
# ================================================
kat = df.groupby('kategoriya')['yakuniy_summa'].sum().sort_values() / 1e9

fig, ax = plt.subplots(figsize=(11, 6))
bars = ax.barh(kat.index, kat.values, color=RANGLAR[:len(kat)],
               edgecolor='white', height=0.6)
for bar, val in zip(bars, kat.values):
    ax.text(val + 0.05, bar.get_y() + bar.get_height()/2,
            f'{val:.2f} mlrd', va='center', fontsize=10, fontweight='bold')
ax.set_title("Kategoriya bo'yicha Umumiy Savdo\nElektronika savdoning 54% ini tashkil etadi",
             fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel("Savdo (mlrd so'm)", fontsize=11)
ax.grid(True, alpha=0.3, axis='x')
plt.tight_layout()
plt.savefig('graphs/02_kategoriya_savdo.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 2: Kategoriya savdosi saqlandi")

# ================================================
# GRAFIK 3: SHAHAR BO'YICHA SAVDO
# ================================================
shahar = df.groupby('shahar')['yakuniy_summa'].sum().sort_values(ascending=False) / 1e9

fig, ax = plt.subplots(figsize=(12, 6))
colors = ['#C73E1D' if s == shahar.index[0] else '#2E86AB' for s in shahar.index]
bars = ax.bar(shahar.index, shahar.values, color=colors,
              edgecolor='white', width=0.6)
for bar, val in zip(bars, shahar.values):
    ax.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.05,
            f'{val:.2f}', ha='center', fontsize=9, fontweight='bold')
ax.set_title("Shahar bo'yicha Savdo\nToshkent savdoning 45% ini beradi",
             fontsize=13, fontweight='bold', pad=15)
ax.set_xlabel("Shahar", fontsize=11)
ax.set_ylabel("Savdo (mlrd so'm)", fontsize=11)
ax.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig('graphs/03_shahar_savdo.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 3: Shahar savdosi saqlandi")

# ================================================
# GRAFIK 4: TO'LOV USULI (PIE)
# ================================================
tolov = df['tolov_usuli'].value_counts()

fig, ax = plt.subplots(figsize=(9, 7))
wedges, texts, autotexts = ax.pie(
    tolov.values, labels=tolov.index,
    autopct='%1.1f%%', colors=RANGLAR,
    startangle=90, pctdistance=0.82,
    wedgeprops={'edgecolor': 'white', 'linewidth': 2})
for text in autotexts:
    text.set_fontsize(10)
    text.set_fontweight('bold')
ax.set_title("To'lov Usuli Taqsimoti\nKarta eng mashhur to'lov usuli (35.5%)",
             fontsize=13, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('graphs/04_tolov_usuli.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 4: To'lov usuli saqlandi")

# ================================================
# GRAFIK 5: BUYURTMA HOLATI (DONUT)
# ================================================
holat = df['holat'].value_counts()
holat_ranglar = ['#44BBA4', '#C73E1D', '#F18F01']

fig, ax = plt.subplots(figsize=(8, 7))
wedges, texts, autotexts = ax.pie(
    holat.values, labels=holat.index,
    autopct='%1.1f%%', colors=holat_ranglar,
    startangle=90, pctdistance=0.75,
    wedgeprops={'edgecolor': 'white', 'linewidth': 3, 'width': 0.55})
for text in autotexts:
    text.set_fontsize(11)
    text.set_fontweight('bold')
ax.text(0, 0, f"{holat.values[0]:,}\nYetkazildi",
        ha='center', va='center', fontsize=11, fontweight='bold', color='#44BBA4')
ax.set_title("Buyurtma Holati Taqsimoti\nBuyurtmalarning 85% muvaffaqiyatli yetkazildi",
             fontsize=13, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('graphs/05_buyurtma_holat.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 5: Buyurtma holati saqlandi")

# ================================================
# GRAFIK 6: NARX TAQSIMOTI (HISTOGRAM)
# ================================================
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Barcha narxlar
axes[0].hist(df['narx']/1e6, bins=40, color='#2E86AB',
             edgecolor='white', alpha=0.8)
axes[0].set_title("Mahsulot Narxi Taqsimoti", fontsize=12, fontweight='bold')
axes[0].set_xlabel("Narx (mln so'm)", fontsize=10)
axes[0].set_ylabel("Buyurtmalar soni", fontsize=10)
axes[0].axvline(df['narx'].mean()/1e6, color='red',
                linestyle='--', linewidth=2, label=f"O'rtacha: {df['narx'].mean()/1e6:.1f}M")
axes[0].axvline(df['narx'].median()/1e6, color='green',
                linestyle='--', linewidth=2, label=f"Mediana: {df['narx'].median()/1e6:.1f}M")
axes[0].legend(fontsize=9)
axes[0].grid(True, alpha=0.3)

# Yakuniy summa
axes[1].hist(df['yakuniy_summa']/1e6, bins=40, color='#A23B72',
             edgecolor='white', alpha=0.8)
axes[1].set_title("Yakuniy Summa Taqsimoti", fontsize=12, fontweight='bold')
axes[1].set_xlabel("Summa (mln so'm)", fontsize=10)
axes[1].set_ylabel("Buyurtmalar soni", fontsize=10)
axes[1].grid(True, alpha=0.3)

plt.suptitle("Narx va Summa Taqsimoti Tahlili",
             fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('graphs/06_narx_taqsimot.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 6: Narx taqsimoti saqlandi")

# ================================================
# GRAFIK 7: KORRELYATSIYA HEATMAP
# ================================================
sonli = df[['narx','soni','chegirma_foiz','yakuniy_summa','reyting']].corr()
sonli.index   = ['Narx','Soni','Chegirma','Savdo','Reyting']
sonli.columns = ['Narx','Soni','Chegirma','Savdo','Reyting']

fig, ax = plt.subplots(figsize=(8, 6))
sns.heatmap(sonli, annot=True, fmt='.2f', cmap='RdYlGn',
            vmin=-1, vmax=1, square=True, linewidths=0.5,
            ax=ax, annot_kws={'size': 12, 'weight': 'bold'})
ax.set_title("Korrelyatsiya Matritsasi\nNarx va Savdo orasida kuchli bog'liqlik (0.82)",
             fontsize=13, fontweight='bold', pad=15)
plt.tight_layout()
plt.savefig('graphs/07_korrelyatsiya.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 7: Korrelyatsiya saqlandi")

# ================================================
# GRAFIK 8: REYTING TAQSIMOTI
# ================================================
fig, axes = plt.subplots(1, 2, figsize=(13, 5))

# Umumiy reyting
reyting_df = df.dropna(subset=['reyting'])
sns.countplot(data=reyting_df, x='reyting',
              palette=['#C73E1D','#F18F01','#F4D03F','#82E0AA','#2E86AB'],
              ax=axes[0], edgecolor='white')
axes[0].set_title("Reyting Taqsimoti\nMijozlarning 82% 4-5 yulduz bergan",
                  fontsize=11, fontweight='bold')
axes[0].set_xlabel("Reyting (yulduz)", fontsize=10)
axes[0].set_ylabel("Buyurtmalar soni", fontsize=10)
for bar in axes[0].patches:
    axes[0].text(bar.get_x() + bar.get_width()/2,
                 bar.get_height() + 10,
                 f'{int(bar.get_height())}',
                 ha='center', fontsize=9, fontweight='bold')
axes[0].grid(True, alpha=0.3, axis='y')

# Kategoriya bo'yicha o'rtacha reyting
kat_reyting = df.groupby('kategoriya')['reyting'].mean().sort_values(ascending=False)
colors = ['#2E86AB' if v == kat_reyting.max() else '#95A5A6' for v in kat_reyting.values]
bars = axes[1].barh(kat_reyting.index, kat_reyting.values,
                    color=colors, edgecolor='white', height=0.5)
for bar, val in zip(bars, kat_reyting.values):
    axes[1].text(val + 0.005, bar.get_y() + bar.get_height()/2,
                 f'{val:.2f} ⭐', va='center', fontsize=10)
axes[1].set_xlim(4.0, 4.4)
axes[1].set_title("Kategoriya bo'yicha O'rtacha Reyting",
                  fontsize=11, fontweight='bold')
axes[1].set_xlabel("O'rtacha reyting", fontsize=10)
axes[1].grid(True, alpha=0.3, axis='x')

plt.suptitle("Mijoz Reytingi Tahlili", fontsize=13, fontweight='bold', y=1.02)
plt.tight_layout()
plt.savefig('graphs/08_reyting.png', dpi=150, bbox_inches='tight')
plt.close()
print("✅ Grafik 8: Reyting saqlandi")

# ================================================
# YAKUNIY
# ================================================
print("\n" + "=" * 45)
print("🎉 BARCHA GRAFIKLAR SAQLANDI!")
print("=" * 45)
print("\nGraphs papkasida:")
import os
for f in sorted(os.listdir('graphs')):
    size = os.path.getsize(f'graphs/{f}') // 1024
    print(f"  📊 {f} ({size} KB)")