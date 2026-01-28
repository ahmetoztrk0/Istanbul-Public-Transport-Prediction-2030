# -*- coding: utf-8 -*-
"""
Created on Wed Jan 28 17:43:16 2026

@author: AHMET YAŞAR ÖZTÜRK - YILDIZ TEKNİK ÜNİVERSİTESİ 
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

# İşlenmiş veriyi oku
data = pd.read_csv('islenmis_veri.csv', sep=';')

# Modeli Tanımla (Lojistik Büyüme)
def lojistik_fonksiyon(t, L, k, t0):
    return L / (1 + np.exp(-k * (t - t0)))

X = np.arange(len(data))
y = data['Kredi_Karti_Orani'].values

# Eğitme
popt, _ = curve_fit(lojistik_fonksiyon, X, y, p0=[65, 0.2, 15])

# 2030 Projeksiyonu (Gelecek 60 ay)
gelecek = np.arange(0, len(data) + 60)
tahmin = lojistik_fonksiyon(gelecek, *popt)

# Görselleştirme ve Kaydetme
plt.figure(figsize=(12, 6))
plt.scatter(X, y, color='black', label='Mevcut Veri')
plt.plot(gelecek, tahmin, color='green', linewidth=3, label='Lojistik Tahmin')
plt.title('İstanbul Toplu Taşıma 2030 Kredi Kartı Geçiş Tahmini')
plt.show()

print(f"2030 Sonu Tahmini: %{tahmin[-1]:.2f}")

