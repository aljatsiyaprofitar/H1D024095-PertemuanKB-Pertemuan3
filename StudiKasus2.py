import numpy as np
import skfuzzy as fuzz
from skfuzzy import control as ctrl
import pandas as pd

info = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_informasi')
syarat = ctrl.Antecedent(np.arange(0, 101, 1), 'kejelasan_persyaratan')
petugas = ctrl.Antecedent(np.arange(0, 101, 1), 'kemampuan_petugas')
sarpras = ctrl.Antecedent(np.arange(0, 101, 1), 'ketersediaan_sarpras')
kepuasan = ctrl.Consequent(np.arange(0, 401, 1), 'kepuasan_pelayanan')

for var in [info, syarat, petugas, sarpras]:
    var['tidak_memuaskan'] = fuzz.trapmf(var.universe, [0, 0, 60, 75])
    var['cukup_memuaskan'] = fuzz.trimf(var.universe, [60, 75, 90])
    var['memuaskan'] = fuzz.trapmf(var.universe, [75, 90, 100, 100])

kepuasan['tidak_memuaskan'] = fuzz.trimf(kepuasan.universe, [0, 50, 100])
kepuasan['kurang_memuaskan'] = fuzz.trimf(kepuasan.universe, [75, 125, 175])
kepuasan['cukup_memuaskan'] = fuzz.trimf(kepuasan.universe, [150, 200, 250])
kepuasan['memuaskan'] = fuzz.trimf(kepuasan.universe, [225, 275, 325])
kepuasan['sangat_memuaskan'] = fuzz.trapmf(kepuasan.universe, [300, 350, 400, 400])

def create_rules(file_path):
    df = pd.read_excel(file_path)
    rules = []
    
    for index, row in df.iterrows():
        r_info = str(row['Kejelasan Informasi']).lower().strip().replace(' ', '_')
        r_syarat = str(row['Kejelasan Persyaratan']).lower().strip().replace(' ', '_')
        r_petugas = str(row['Kemampuan Petugas']).lower().strip().replace(' ', '_')
        r_sarpras = str(row['Ketersediaan Sarpras']).lower().strip().replace(' ', '_')
        r_output = str(row['Kepuasan Pelayanan']).lower().strip().replace(' ', '_')
        
        rule = ctrl.Rule(
            info[r_info] & syarat[r_syarat] & petugas[r_petugas] & sarpras[r_sarpras],
            kepuasan[r_output]
        )
        rules.append(rule)
    return rules

nama_file = '81_fuzzy_rules.xlsx'

try:
    print(f"Sedang membaca file {nama_file}...")
    rules_list = create_rules(nama_file)
    kepuasan_ctrl = ctrl.ControlSystem(rules_list)
    simulasi = ctrl.ControlSystemSimulation(kepuasan_ctrl)

    simulasi.input['kejelasan_informasi'] = 80
    simulasi.input['kejelasan_persyaratan'] = 60
    simulasi.input['kemampuan_petugas'] = 50
    simulasi.input['ketersediaan_sarpras'] = 90

    simulasi.compute()

    skor = simulasi.output['kepuasan_pelayanan']
    print("\n" + "="*40)
    print("=== HASIL TINGKAT KEPUASAN PELAYANAN ===")
    print("="*40)
    print(f"Skor Kepuasan Akhir : {skor:.2f}")
    
    if skor <= 100: kat = "Tidak Memuaskan"
    elif skor <= 175: kat = "Kurang Memuaskan"
    elif skor <= 250: kat = "Cukup Memuaskan"
    elif skor <= 325: kat = "Memuaskan"
    else: kat = "Sangat Memuaskan"
    
    print(f"Kategori Pelayanan  : {kat}")
    print("="*40)

    info.view(sim=simulasi)
    syarat.view(sim=simulasi)
    petugas.view(sim=simulasi)
    sarpras.view(sim=simulasi)
    kepuasan.view(sim=simulasi)
    input("Tekan Enter untuk menutup grafik...")

except FileNotFoundError:
    print(f"\nERROR: File '{nama_file}' tidak ditemukan!")
except Exception as e:
    print(f"\nTERJADI KESALAHAN: {e}")