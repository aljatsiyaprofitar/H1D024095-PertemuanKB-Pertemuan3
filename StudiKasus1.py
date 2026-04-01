import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

terjual = ctrl.Antecedent(np.arange(0, 101, 1), 'terjual')
permintaan = ctrl.Antecedent(np.arange(0, 301, 1), 'permintaan')
harga = ctrl.Antecedent(np.arange(0, 100001, 1000), 'harga')
profit = ctrl.Antecedent(np.arange(0, 4000001, 10000), 'profit')

stok = ctrl.Consequent(np.arange(0, 1001, 1), 'stok')

terjual['rendah'] = fuzz.trimf(terjual.universe, [0, 0, 50])
terjual['sedang'] = fuzz.trimf(terjual.universe, [25, 50, 75])
terjual['tinggi'] = fuzz.trimf(terjual.universe, [50, 100, 100])

permintaan['rendah'] = fuzz.trimf(permintaan.universe, [0, 0, 150])
permintaan['sedang'] = fuzz.trimf(permintaan.universe, [75, 150, 225])
permintaan['tinggi'] = fuzz.trimf(permintaan.universe, [150, 300, 300])

harga['murah'] = fuzz.trimf(harga.universe, [0, 0, 50000])
harga['sedang'] = fuzz.trimf(harga.universe, [25000, 50000, 75000])
harga['mahal'] = fuzz.trimf(harga.universe, [50000, 100000, 100000])

profit['rendah'] = fuzz.trimf(profit.universe, [0, 0, 2000000])
profit['sedang'] = fuzz.trimf(profit.universe, [1000000, 2000000, 3000000])
profit['tinggi'] = fuzz.trimf(profit.universe, [2000000, 4000000, 4000000])

stok['sedang'] = fuzz.trimf(stok.universe, [0, 500, 1000])
stok['banyak'] = fuzz.trimf(stok.universe, [500, 1000, 1000])

rule1 = ctrl.Rule(terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule2 = ctrl.Rule(terjual['tinggi'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule3 = ctrl.Rule(terjual['tinggi'] & permintaan['sedang'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule4 = ctrl.Rule(terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['sedang'], stok['sedang'])
rule5 = ctrl.Rule(terjual['sedang'] & permintaan['tinggi'] & harga['murah'] & profit['tinggi'], stok['banyak'])
rule6 = ctrl.Rule(terjual['rendah'] & permintaan['rendah'] & harga['sedang'] & profit['sedang'], stok['sedang'])

stok_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
stok_sim = ctrl.ControlSystemSimulation(stok_ctrl)

stok_sim.input['terjual'] = 80
stok_sim.input['permintaan'] = 255
stok_sim.input['harga'] = 25000
stok_sim.input['profit'] = 3500000

stok_sim.compute()

print("Stok optimal:", stok_sim.output['stok'])

stok.view(sim=stok_sim)
input("Tekan Enter untuk keluar...")