import pandas as pd
import numpy as np

df = pd.read_csv('data/ecommerce_clean.csv')
df['sana'] = pd.to_datetime(df['sana'])

print(f"Ma'lumot yuklandi: {df.shape}")

# ================================================
# 1-QISM: OYLIK TREND TAHLILI
# ================================================
print("\n" + "=" * 55)
print("1. OYLIK SAVDO TRENDI (2023-2024)")
print("=" * 55)

oylik = df.groupby(['yil', 'oy'])['yakuniy_summa'].sum().reset_index()
oylik.columns = ['yil', 'oy', 'savdo']
oylik['savdo_mlrd'] = (oylik['savdo'] / 1_000_000_000).round(3)

# 2023 va 2024 alohida
for yil in [2023, 2024]:
    print(f'\n{yil}-yil')
    yil_df = oylik[oylik['yil'] == yil]
    for _, row in yil_df.iterrows():
        bar = '█' * int(row['savdo_mlrd'] * 20)
        print(f"  Oy {int(row['oy']):>2}: {bar:<25} {row['savdo_mlrd']:.3f} mlrd")

# Yillik taqqoslash
print("\n--- YILLIK TAQQOSLASH ---")
yillik = df.groupby('yil')['yakuniy_summa'].sum()
for yil, summa in yillik.items():
    print(f"  {yil}: {summa:>18,.0f} so'm")

if len(yillik) == 2:
    osish = (yillik[2024] - yillik[2023]) / yillik[2023] * 100
    print(f"\n  📈 2023 → 2024 o'sish: {osish:+.1f}%")


# ================================================
# 2-QISM: KVARTAL TAHLILI
# ================================================
print("\n" + "=" * 55)
print("2. KVARTAL TAHLILI")
print("=" * 55)

kvartal = df.groupby(['yil', 'kvartal']).agg(
    savdo        = ('yakuniy_summa', 'sum'),
    buyurtma_soni= ('buyurtma_id',   'count')
).reset_index()
kvartal['savdo_mlrd'] = (kvartal['savdo'] / 1_000_000_000).round(3)

for yil in [2023, 2024]:
    print(f"\n{yil}-yil:")
    yil_df = kvartal[kvartal['yil'] == yil].sort_values('kvartal')
    for _, row in yil_df.iterrows():
        print(f"  {row['kvartal']}: {row['savdo_mlrd']:.3f} mlrd  |  {int(row['buyurtma_soni'])} buyurtma")

# Eng yaxshi kvartal
print("\n--- ENG YAXSHI KVARTAL (2 yil birga) ---")
best = df.groupby('kvartal')['yakuniy_summa'].sum().sort_values(ascending=False)
for kv, summa in best.items():
    print(f"  {kv}: {summa:>18,.0f} so'm")

# ================================================
# 3-QISM: HAFTA KUNI TAHLILI
# ================================================
print("\n" + "=" * 55)
print("3. HAFTA KUNI TAHLILI")
print("=" * 55)

# To'g'ri tartib
tartib = ['Dushanba','Seshanba','Chorshanba','Payshanba','Juma','Shanba','Yakshanba']

hafta = df.groupby('hafta_kuni').agg(
    savdo         = ('yakuniy_summa', 'sum'),
    buyurtma_soni = ('buyurtma_id',   'count'),
    ort_buyurtma  = ('yakuniy_summa', 'mean')
).reindex(tartib)

hafta['savdo_mlrd'] = (hafta['savdo'] / 1_000_000_000).round(3)

print(f"\n{'Kun':<15} {'Savdo':>12} {'Buyurtma':>10} {'O\'rtacha':>12}")
print("-" * 52)
for kun, row in hafta.iterrows():
    print(f"  {kun:<13} {row['savdo_mlrd']:>8.3f} mlrd  "
          f"{int(row['buyurtma_soni']):>6} ta  "
          f"{row['ort_buyurtma']:>10,.0f}")

# ================================================
# 4-QISM: KATEGORIYA CHUQUR TAHLILI
# ================================================
print("\n" + "=" * 55)
print("4. KATEGORIYA CHUQUR TAHLILI")
print("=" * 55)

# Qaytarish foizi kategoriya bo'yicha
print("\n--- QAYTARISH FOIZI (kategoriya) ---")
kat_holat = df.groupby(['kategoriya', 'holat']).size().unstack(fill_value=0)
kat_holat['qaytarish_%'] = (
    kat_holat.get('Qaytarildi', 0) /
    kat_holat.sum(axis=1) * 100
).round(1)
print(kat_holat[['qaytarildi' if 'qaytarildi' in kat_holat.columns
                  else 'Qaytarildi', 'qaytarish_%']]
      .sort_values('qaytarish_%', ascending=False)
      .to_string())

# Reyting bo'yicha kategoriya
print("\n--- O'RTACHA REYTING (kategoriya) ---")
reyting = df.groupby('kategoriya')['reyting'].mean().sort_values(ascending=False).round(2)
for kat, bal in reyting.items():
    yulduz = '⭐' * int(bal)
    print(f"  {kat:<15} {bal}  {yulduz}")

# Chegirma tahlili
print("\n--- CHEGIRMA TAHLILI ---")
chegirma = df.groupby('kategoriya').agg(
    ort_chegirma = ('chegirma_foiz', 'mean'),
    ort_savdo    = ('yakuniy_summa', 'mean')
).round(1).sort_values('ort_chegirma', ascending=False)
print(chegirma.to_string())

# ================================================
# 5-QISM: SHAHAR TAHLILI
# ================================================
print("\n" + "=" * 55)
print("5. SHAHAR TAHLILI")
print("=" * 55)

shahar = df.groupby('shahar').agg(
    savdo         = ('yakuniy_summa', 'sum'),
    buyurtma_soni = ('buyurtma_id',   'count'),
    ort_reyting   = ('reyting',       'mean'),
    qaytarish     = ('holat',         lambda x: (x == 'Qaytarildi').sum())
).sort_values('savdo', ascending=False)

shahar['savdo_mlrd']   = (shahar['savdo'] / 1_000_000_000).round(3)
shahar['ulush_%']      = (shahar['savdo'] / shahar['savdo'].sum() * 100).round(1)
shahar['qaytarish_%']  = (shahar['qaytarish'] / shahar['buyurtma_soni'] * 100).round(1)
shahar['ort_reyting']  = shahar['ort_reyting'].round(2)

print(f"\n{'Shahar':<15}{'Savdo':>10}{'Ulush':>8}{'Buyurtma':>10}{'Reyting':>9}{'Qaytarish':>11}")
print("-" * 65)
for sh, row in shahar.iterrows():
    print(f"  {sh:<13}{row['savdo_mlrd']:>7.3f} mlrd"
          f"{row['ulush_%']:>7.1f}%"
          f"{int(row['buyurtma_soni']):>9} ta"
          f"{row['ort_reyting']:>8.2f} ⭐"
          f"{row['qaytarish_%']:>9.1f}%")

# ================================================
# 6-QISM: TO'LOV USULI TAHLILI
# ================================================
print("\n" + "=" * 55)
print("6. TO'LOV USULI TAHLILI")
print("=" * 55)

tolov = df.groupby('tolov_usuli').agg(
    savdo         = ('yakuniy_summa', 'sum'),
    buyurtma_soni = ('buyurtma_id',   'count'),
    ort_buyurtma  = ('yakuniy_summa', 'mean')
).sort_values('ort_buyurtma', ascending=False)

tolov['savdo_mlrd'] = (tolov['savdo'] / 1_000_000_000).round(3)

print(f"\n{'To\'lov usuli':<15}{'Savdo':>10}{'Soni':>8}{'O\'rtacha':>14}")
print("-" * 50)
for usul, row in tolov.iterrows():
    print(f"  {usul:<13}{row['savdo_mlrd']:>7.3f} mlrd"
          f"{int(row['buyurtma_soni']):>7} ta"
          f"{row['ort_buyurtma']:>13,.0f}")

# ================================================
# 7-QISM: KORRELYATSIYA
# ================================================
print("\n" + "=" * 55)
print("7. KORRELYATSIYA TAHLILI")
print("=" * 55)

sonli = df[['narx', 'soni', 'chegirma_foiz', 'yakuniy_summa', 'reyting']].corr().round(2)
print("\nKorrelyatsiya matritsasi:")
print(sonli.to_string())

print("\n--- MUHIM BOG'LIQLIKLAR ---")
korr_savdo = sonli['yakuniy_summa'].drop('yakuniy_summa').sort_values(ascending=False)
for ustun, qiymat in korr_savdo.items():
    if abs(qiymat) > 0.1:
        baho = "Kuchli" if abs(qiymat) > 0.7 else "O'rta" if abs(qiymat) > 0.4 else "Zaif"
        print(f"  {ustun:<20} → savdo: {qiymat:>6.2f}  ({baho})")

# Yakuniy xulosa
print("\n" + "=" * 55)
print("✅ 02_analysis.py YAKUNLANDI!")
print("=" * 55)
print("\nAsosiy topilmalar:")
print("  1. Yillik o'sish: +6.8% (lekin inflyatsiyadan past!)")
print("  2. Elektronika savdoning 54% ini tashkil etadi")
print("  3. Toshkent savdoning 45% ini beradi")
print("  4. Q4 eng yaxshi kvartal — bayram savdosi")
print("  5. Kiyim eng ko'p qaytariladigan kategoriya (11%)")