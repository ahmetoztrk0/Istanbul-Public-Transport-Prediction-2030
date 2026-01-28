# -*- coding: utf-8 -*-
"""
Created on Wed Jan 28 17:43:16 2026

@author: AHMET YAŞAR ÖZTÜRK - YILDIZ TEKNİK ÜNİVERSİTESİ 
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression
from scipy.optimize import curve_fit

# Veriyi çekme
df1 = pd.read_csv("toplu-ulasmda-istanbulkart-harici-gecis-verisi_2023.csv", sep= ";")
df2 = pd.read_csv("toplu-ulasmda-istanbulkart-harici-gecis-verisi_2024.csv", sep= ";")
df3 = pd.read_csv("toplu-ulasmda-istanbulkart-harici-gecis-verisi_2025.csv", sep= ";")

# Sütunlara ortak ad verme
df2 = df2.rename(columns={'small_date' : 'Tarih'})
df3 = df3.rename(columns={'small_date' : 'Tarih'})

# Tarih sütunundaki verileri DATE formatına dönüştrüme
for df in [df1, df2, df3]:
    df['Tarih'] = pd.to_datetime(df['Tarih'], dayfirst=True)
    # Gruplama kolaylığı için Yıl-Ay bazlı bir sütun ekleme
    df['Ay_Yil'] = df['Tarih'].dt.to_period('M')
    

# 1. Toplam aylık yolculuk (Tüm kart tipleri)
df1_toplam_ay = df1.groupby('Ay_Yil')['yolculuk_sayısı'].sum().reset_index()
df1_toplam_ay.columns = ['Ay_Yil', 'Toplam_Gecis']

# 2. Sadece Kredi Kartı filtreleme ve aylık toplam
df1_kredi = df1[df1['Kart_Tipi'].str.contains('KREDI KARTI', na=False)]
df1_kredi_ay = df1_kredi.groupby('Ay_Yil')['yolculuk_sayısı'].sum().reset_index()
df1_kredi_ay.columns = ['Ay_Yil', 'Kredi_Karti_Gecis']

# 3. Bu iki tabloyu yan yana birleştirme
df1_final = pd.merge(df1_toplam_ay, df1_kredi_ay, on='Ay_Yil', how='left')

# --- 2024 İçin (df2) ---
df2_toplam_ay = df2.groupby('Ay_Yil')['yolculuk_sayısı'].sum().reset_index()
df2_toplam_ay.columns = ['Ay_Yil', 'Toplam_Gecis']

df2_kredi = df2[df2['Kart_Tipi'].str.contains('KREDI KARTI', na=False)]
df2_kredi_ay = df2_kredi.groupby('Ay_Yil')['yolculuk_sayısı'].sum().reset_index()
df2_kredi_ay.columns = ['Ay_Yil', 'Kredi_Karti_Gecis']

df2_final = pd.merge(df2_toplam_ay, df2_kredi_ay, on='Ay_Yil', how='left')

# --- 2025 İçin (df3) ---
df3_toplam_ay = df3.groupby('Ay_Yil')['yolculuk_sayısı'].sum().reset_index()
df3_toplam_ay.columns = ['Ay_Yil', 'Toplam_Gecis']

df3_kredi = df3[df3['Kart_Tipi'].str.contains('KREDI KARTI', na=False)]
df3_kredi_ay = df3_kredi.groupby('Ay_Yil')['yolculuk_sayısı'].sum().reset_index()
df3_kredi_ay.columns = ['Ay_Yil', 'Kredi_Karti_Gecis']

df3_final = pd.merge(df3_toplam_ay, df3_kredi_ay, on='Ay_Yil', how='left')

# Tabloları alt alta birleştirme
master_df = pd.concat([df1_final, df2_final, df3_final]).sort_values('Ay_Yil').reset_index(drop=True)

# Eksik veri (NaN) varsa 0 ile doldurma (Bazı aylarda hiç kredi kartı kullanılmamış olabilir)
master_df['Kredi_Karti_Gecis'] = master_df['Kredi_Karti_Gecis'].fillna(0)

# İstatistiksel Oran Hesaplama: Kredi Kartı Penetrasyonu (%)
master_df['Kredi_Karti_Orani'] = (master_df['Kredi_Karti_Gecis'] / master_df['Toplam_Gecis']) * 100

master_df.head()
