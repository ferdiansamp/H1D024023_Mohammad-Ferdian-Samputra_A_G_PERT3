import numpy as np
import skfuzzy as fuzz
import matplotlib.pyplot as plt
from skfuzzy import control as ctrl

kejelasanInformasi = ctrl.Antecedent(np.arange(0, 100), 'kejelasanInformasi')
kejelasanPersyaratan = ctrl.Antecedent(np.arange(0, 100), 'kejelasanPersyaratan')
kemampuanPetugas = ctrl.Antecedent(np.arange(0, 100), 'kemampuanPetugas')
ketersediaanSarpras = ctrl.Antecedent(np.arange(0, 100), 'ketersediaanSarpras')
kepuasanPelayanan = ctrl.Consequent(np.arange(0, 400), 'kepuasanPelayanan')

kejelasanInformasi['TidakMemuaskan'] = fuzz.trapmf(kejelasanInformasi.universe, [0, 0, 60, 75])
kejelasanInformasi['CukupMemuaskan'] = fuzz.trimf(kejelasanInformasi.universe, [60, 75, 90])
kejelasanInformasi['Memuaskan'] = fuzz.trapmf(kejelasanInformasi.universe, [75, 90, 100, 100])

kejelasanPersyaratan['TidakMemuaskan'] = fuzz.trapmf(kejelasanPersyaratan.universe, [0, 0, 60, 75])
kejelasanPersyaratan['CukupMemuaskan'] = fuzz.trimf(kejelasanPersyaratan.universe, [60, 75, 90])
kejelasanPersyaratan['Memuaskan'] = fuzz.trapmf(kejelasanPersyaratan.universe, [75, 90, 100, 100])

kemampuanPetugas['TidakMemuaskan'] = fuzz.trapmf(kemampuanPetugas.universe, [0, 0, 60, 75])
kemampuanPetugas['CukupMemuaskan'] = fuzz.trimf(kemampuanPetugas.universe, [60, 75, 90])
kemampuanPetugas['Memuaskan'] = fuzz.trapmf(kemampuanPetugas.universe, [75, 90, 100, 100])

ketersediaanSarpras['TidakMemuaskan'] = fuzz.trapmf(ketersediaanSarpras.universe, [0, 0, 60, 75])
ketersediaanSarpras['CukupMemuaskan'] = fuzz.trimf(ketersediaanSarpras.universe, [60, 75, 90])
ketersediaanSarpras['Memuaskan'] = fuzz.trapmf(ketersediaanSarpras.universe, [75, 90, 100, 100])

kepuasanPelayanan['TidakMemuaskan'] = fuzz.trapmf(kepuasanPelayanan.universe, [0, 0, 50, 75])
kepuasanPelayanan['KurangMemuaskan'] = fuzz.trapmf(kepuasanPelayanan.universe, [50, 75, 100, 150])
kepuasanPelayanan['CukupMemuaskan'] = fuzz.trapmf(kepuasanPelayanan.universe, [100, 150, 250, 275])
kepuasanPelayanan['Memuaskan'] = fuzz.trapmf(kepuasanPelayanan.universe, [250, 275, 325, 350])
kepuasanPelayanan['SangatMemuaskan'] = fuzz.trapmf(kepuasanPelayanan.universe, [325, 350, 400, 400])

# kejelasanInformasi.view()
# kejelasanPersyaratan.view()
# kemampuanPetugas.view()
# ketersediaanSarpras.view()
# kepuasanPelayanan.view()

aturan1 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & ketersediaanSarpras['TidakMemuaskan'], kepuasanPelayanan['TidakMemuaskan'])
aturan2 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & ketersediaanSarpras['CukupMemuaskan'], kepuasanPelayanan['TidakMemuaskan'])
aturan3 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['TidakMemuaskan'])
aturan4 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & ketersediaanSarpras['TidakMemuaskan'], kepuasanPelayanan['TidakMemuaskan'])
aturan5 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & ketersediaanSarpras['CukupMemuaskan'], kepuasanPelayanan['TidakMemuaskan'])
aturan6 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['CukupMemuaskan'])
aturan7 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['Memuaskan'] & ketersediaanSarpras['TidakMemuaskan'], kepuasanPelayanan['TidakMemuaskan'])
aturan8 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['Memuaskan'] & ketersediaanSarpras['CukupMemuaskan'], kepuasanPelayanan['CukupMemuaskan'])
aturan9 = ctrl.Rule(kejelasanInformasi['TidakMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['Memuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['CukupMemuaskan'])
aturan10 = ctrl.Rule(kejelasanInformasi['CukupMemuaskan'] & kejelasanPersyaratan['CukupMemuaskan'] & kemampuanPetugas['CukupMemuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['Memuaskan'])
aturan11 = ctrl.Rule(kejelasanInformasi['CukupMemuaskan'] & kejelasanPersyaratan['CukupMemuaskan'] & kemampuanPetugas['Memuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['Memuaskan'])
aturan12 = ctrl.Rule(kejelasanInformasi['CukupMemuaskan'] & kejelasanPersyaratan['Memuaskan'] & kemampuanPetugas['Memuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['SangatMemuaskan'])
aturan13 = ctrl.Rule(kejelasanInformasi['Memuaskan'] & kejelasanPersyaratan['Memuaskan'] & kemampuanPetugas['Memuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['SangatMemuaskan'])

#Aturan Tambahan
aturan14 = ctrl.Rule(kejelasanInformasi['CukupMemuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['CukupMemuaskan'])
aturan15 = ctrl.Rule(kejelasanInformasi['Memuaskan'] & kejelasanPersyaratan['TidakMemuaskan'] & kemampuanPetugas['TidakMemuaskan'] & ketersediaanSarpras['Memuaskan'], kepuasanPelayanan['CukupMemuaskan'])

engine = ctrl.ControlSystem([aturan1, aturan2, aturan3, aturan4, aturan5, aturan6, aturan7, aturan8, aturan9, aturan10, aturan11, aturan12, aturan13, aturan14, aturan15])
system = ctrl.ControlSystemSimulation(engine)

system.input['kejelasanInformasi'] = 80
system.input['kejelasanPersyaratan'] = 60
system.input['kemampuanPetugas'] = 50
system.input['ketersediaanSarpras'] = 90

system.compute()
print(system.output['kepuasanPelayanan'])
kepuasanPelayanan.view(sim=system)

input("tekan enter")