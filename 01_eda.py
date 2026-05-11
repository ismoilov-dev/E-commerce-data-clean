import numpy as np
import pandas as pd 


df = pd.read_csv("data/ecommerce_data.csv")

print("=" * 50)
print("1. Dastlabki kurinish")
print("=" * 50)

print(f"Jami buyurtmalar: {df.shape[0]:,}")
print(f"Jami ustunlar: {df.shape[1]}")
print(f"\nBirinchi 3 qator:")
print(df.head(3).to_string())

print("\n" + "=" * 50)
print("2. USTUN TURLARI VA BO'SH QIYMATLAR")
print("=" * 50)

print("\n--- df.info() ---")
print(df.info())


print("\n--- Bo'sh qiymatlar ---")
nulls = df.isnull().sum()
nulls_foiz = (nulls / len(df) * 100).round(2)
null_df = pd.DataFrame({
    "Bo'sh soni": nulls,
    "Foiz (%)": nulls_foiz
})
print(null_df[null_df["Bo'sh soni"] > 0])

print("\n--- DUBLIKATLAR ---")
print(f"Dublikat qatorlar: {df.duplicated().sum()}")

print("\n--- STATISTIKA ---")
print(df.describe().round(0).to_string())

# ================================================
# 3-QISM: MA'LUMOT TOZALASH VA YANGI USTUNLAR
# ================================================

df['sana'] = pd.to_datetime(df['sana'])

df['yil'] = df['sana'].dt.year
df['oy']  = df['sana'].dt.month

# O'zbekcha oy nomlari
oy_nomlari = {
    1:'Yanvar', 2:'Fevral',  3:'Mart',
    4:'Aprel',  5:'May',     6:'Iyun',
    7:'Iyul',   8:'Avgust',  9:'Sentabr',
    10:'Oktabr',11:'Noyabr', 12:'Dekabr'
}

# O'zbekcha hafta kunlari
hafta_kunlari = {
    'Monday':'Dushanba', 'Tuesday':'Seshanba',
    'Wednesday':'Chorshanba', 'Thursday':'Payshanba',
    'Friday':'Juma', 'Saturday':'Shanba', 'Sunday':'Yakshanba'
}

df['oy_nomi']    = df['oy'].map(oy_nomlari)
df['hafta_kuni'] = df['sana'].dt.day_name().map(hafta_kunlari)

# Kvartal — bu alohida, o'chirilmaydi!
df['kvartal'] = df['sana'].dt.quarter.map({
    1: 'Q1 (Yan-Mar)',
    2: 'Q2 (Apr-Iyun)',
    3: 'Q3 (Iyul-Sen)',
    4: 'Q4 (Okt-Dek)'
})

# Faqat yetkazilgan buyurtmalar
df_yetkazildi = df[df['holat'] == 'Yetkazildi'].copy()

print(f"Jami buyurtmalar:  {len(df):,}")
print(f"Yetkazildi:        {len(df_yetkazildi):,} ({len(df_yetkazildi)/len(df)*100:.1f}%)")
print(f"Qaytarildi:        {len(df[df['holat']=='Qaytarildi']):,}")
print(f"Bekor qilindi:     {len(df[df['holat']=='Bekor qilindi']):,}")

print(f"\nYangi ustunlar:")
print(df[['sana','yil','oy','oy_nomi','hafta_kuni','kvartal']].head(4).to_string())

df.to_csv('data/ecommerce_clean.csv', index=False)
print(f"\n✅ ecommerce_clean.csv saqlandi!")

# ================================================
# 4-QISM: ASOSIY STATISTIKA
# ================================================
print("\n" + "=" * 50)
print("4. ASOSIY STATISTIKA")
print("=" * 50)

# Umumiy ko'rsatkichlar
umumiy_savdo = df['yakuniy_summa'].sum()
ort_buyurtma = df['yakuniy_summa'].mean()
qaytarish    = len(df[df['holat']=='Qaytarildi']) / len(df) * 100

print(f"\n💰 Umumiy savdo:          {umumiy_savdo:>20,.0f} so'm")
print(f"📦 Jami buyurtmalar:      {len(df):>20,}")
print(f"🧾 O'rtacha buyurtma:     {ort_buyurtma:>20,.0f} so'm")
print(f"↩️  Qaytarish foizi:       {qaytarish:>19.1f}%")

# Kategoriya bo'yicha
print("\n--- KATEGORIYA BO'YICHA SAVDO ---")
kat = df.groupby('kategoriya').agg(
    jami_savdo   = ('yakuniy_summa', 'sum'),
    buyurtma_soni= ('buyurtma_id',   'count'),
    ort_narx     = ('narx',          'mean')
).sort_values('jami_savdo', ascending=False)
kat['ulush_%'] = (kat['jami_savdo'] / umumiy_savdo * 100).round(1)
print(kat.to_string())

# Shahar bo'yicha
print("\n--- SHAHAR BO'YICHA SAVDO (TOP 5) ---")
shahar = df.groupby('shahar')['yakuniy_summa'].sum()\
           .sort_values(ascending=False).head(5)
for sh, summa in shahar.items():
    print(f"  {sh:<15} {summa:>15,.0f} so'm")

# TOP-5 mahsulot
print("\n--- TOP-5 MAHSULOT ---")
top5 = df.groupby('mahsulot')['yakuniy_summa'].sum()\
         .sort_values(ascending=False).head(5)
for i, (mah, summa) in enumerate(top5.items(), 1):
    print(f"  {i}. {mah:<35} {summa:>12,.0f} so'm")

# To'lov usuli
print("\n--- TO'LOV USULI ---")
tolov = df['tolov_usuli'].value_counts()
for usul, son in tolov.items():
    foiz = son / len(df) * 100
    print(f"  {usul:<15} {son:>5} ta  ({foiz:.1f}%)")