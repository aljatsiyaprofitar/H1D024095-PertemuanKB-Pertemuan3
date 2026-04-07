import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

barang_terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'barang_terjual')   
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')           
harga = ctrl.Antecedent(np.arange(0, 100001, 1000), 'harga')               
profit = ctrl.Antecedent(np.arange(0, 4000001, 10000), 'profit')           

stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')                     

barang_terjual['rendah'] = fuzz.trapmf(barang_terjual.universe, [0, 0, 20, 40])
barang_terjual['sedang'] = fuzz.trimf(barang_terjual.universe, [30, 50, 70])
barang_terjual['tinggi'] = fuzz.trapmf(barang_terjual.universe, [70, 90, 100, 100])

permintaan['rendah'] = fuzz.trapmf(permintaan.universe, [0, 0, 50, 100])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [50, 150, 250])
permintaan['tinggi'] = fuzz.trapmf(permintaan.universe, [200, 250, 300, 300])

harga['murah'] = fuzz.trapmf(harga.universe, [0, 0, 20000, 30000])
harga['sedang'] = fuzz.trimf(harga.universe, [20000, 60000, 80000])
harga['mahal'] = fuzz.trapmf(harga.universe, [70000, 100000, 100000, 100000])

profit['rendah'] = fuzz.trapmf(profit.universe, [0, 0, 500000, 1500000])
profit['sedang'] = fuzz.trimf(profit.universe, [500000, 2000000, 3000000])
profit['tinggi'] = fuzz.trapmf(profit.universe, [2500000, 3500000, 4000000, 4000000])

stok['sedang'] = fuzz.trapmf(stok.universe, [0, 0, 400, 600])
stok['banyak'] = fuzz.trapmf(stok.universe, [500, 900, 1000, 1000])

rule1 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(barang_terjual['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(barang_terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(barang_terjual['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
prediksi_stok = ctrl.ControlSystemSimulation(stok_ctrl)

prediksi_stok.input['barang_terjual'] = 80
prediksi_stok.input['permintaan'] = 255
prediksi_stok.input['harga'] = 25000
prediksi_stok.input['profit'] = 3500000

prediksi_stok.compute()

print("=== HASIL PREDIKSI STOK MAKANAN ===")
print(f"Input Barang Terjual : 80")
print(f"Input Permintaan     : 255")
print(f"Input Harga per Item : Rp 25.000")
print(f"Input Profit         : Rp 3.500.000")
print(f"-----------------------------------")
print(f"Jumlah Stok Makanan Optimal : {prediksi_stok.output['stok']:.2f} unit")

barang_terjual.view()
permintaan.view()
harga.view()
profit.view()
stok.view(sim=prediksi_stok)
input("Tekan Enter untuk menutup grafik...")