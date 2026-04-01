import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl

info = ctrl.Antecedent(np.arange(0, 101, 1), 'info')
syarat = ctrl.Antecedent(np.arange(0, 101, 1), 'syarat')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'sarpras')

kepuasan = ctrl.Consequent(np.arange(0, 101, 1), 'kepuasan')

for var in [info, syarat, petugas, sarpras]:
    var['tidak'] = fuzz.trimf(var.universe, [0, 0, 50])
    var['cukup'] = fuzz.trimf(var.universe, [25, 50, 75])
    var['memuaskan'] = fuzz.trimf(var.universe, [50, 100, 100])

kepuasan['tidak'] = fuzz.trimf(kepuasan.universe, [0, 0, 20])
kepuasan['kurang'] = fuzz.trimf(kepuasan.universe, [10, 30, 50])
kepuasan['cukup'] = fuzz.trimf(kepuasan.universe, [30, 50, 70])
kepuasan['memuaskan'] = fuzz.trimf(kepuasan.universe, [50, 70, 90])
kepuasan['sangat'] = fuzz.trimf(kepuasan.universe, [70, 100, 100])

rule1 = ctrl.Rule(info['tidak'] & syarat['tidak'] & petugas['tidak'] & sarpras['tidak'], kepuasan['tidak'])
rule2 = ctrl.Rule(info['cukup'] & syarat['cukup'] & petugas['cukup'] & sarpras['memuaskan'], kepuasan['memuaskan'])
rule3 = ctrl.Rule(info['cukup'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat'])
rule4 = ctrl.Rule(info['memuaskan'] & syarat['memuaskan'] & petugas['memuaskan'] & sarpras['memuaskan'], kepuasan['sangat'])
rule5 = ctrl.Rule(info['memuaskan'] & syarat['cukup'] & petugas['cukup'] & sarpras['memuaskan'], kepuasan['memuaskan'])
rule6 = ctrl.Rule(info['memuaskan'] | syarat['memuaskan'] | petugas['memuaskan'] | sarpras['memuaskan'], kepuasan['cukup'])

kepuasan_ctrl = ctrl.ControlSystem([rule1, rule2, rule3, rule4, rule5, rule6])
kepuasan_sim = ctrl.ControlSystemSimulation(kepuasan_ctrl)

kepuasan_sim.input['info'] = 80
kepuasan_sim.input['syarat'] = 60
kepuasan_sim.input['petugas'] = 50
kepuasan_sim.input['sarpras'] = 90

kepuasan_sim.compute()

print("Nilai Kepuasan:", kepuasan_sim.output['kepuasan'])

kepuasan.view(sim=kepuasan_sim)
input("Tekan Enter untuk keluar...")