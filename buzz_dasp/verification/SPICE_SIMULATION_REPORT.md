# Simulări SPICE ale celor patru etaje analogice buzz_dasp

## Verificarea schemei și discrepanțe

- **Overdrive.** D1 și D2 sunt diodele de clipping în serie de la intrarea inversoare spre ieșirea amplificatorului U1B. D1 are anodul la intrarea inversoare și catodul la anodul lui D2. D2 are catodul la ieșire. D3 este dioda de clipping din ramura opusă, cu anodul la ieșire și catodul la intrarea inversoare. Polaritatea lui D1 corespunde topologiei asimetrice.
- **Valori confirmate în netlist.** C9 și C18, condensatoarele de cuplaj, sunt ambele de 4,7 µF. R42 și R43, rezistențele filtrului de alimentare, sunt ambele de 4,7 Ω. R101/R102, rezistențele de reacție ale amplificatorului de recuperare U2D, sunt 4,7 kΩ / 18 kΩ. Potențiometrul de ieșire RV11 este de 10 kΩ, taper A, cu pinul 1 la masă, cursorul la DIST_OUT și pinul 3 la C18.
- **Exportul SPICE direct din KiCad.** Exportul lasă RV11, potențiometrul de ieșire, și SW1, selectorul de medii, ca instanțe incomplete (__RV11, __SW1). Bancurile folosesc pinii fizici din XML, cu rezistențe pentru potențiometru și contacte comutate pentru selector. Modelul DP3T arhivat folosește o topologie anterioară.
- **Foaia de protecție a convertorului.** Simbolurile BAV99, perechi de diode în serie, numesc pinul 1 «K» și pinul 2 «A». Capsula Nexperia are pinul 1 anod, pinul 2 catod și pinul 3 punct median. Netlistul fizic pune diodele de limitare la masă D7/D9 în antiparalel și pune dioda de protecție D6 cu pinul 1 la masă, pinul 2 la 3,3 V și pinul 3 la semnal. [Fișa Nexperia BAV99](https://assets.nexperia.com/documents/data-sheet/BAV99.pdf#page=2)

## Metodă

- **Conectivitate.** KiCad 10.0.8, export XML de pe cele opt foi plate. Cele patru etaje au fost testate individual, fiecare cu sarcină externă de **1,1 MΩ** și rezistențele interne din schemă. Generatorul are impedanță de ieșire ideală, iar amplitudinea este definită la intrarea fiecărui etaj.
- **Alimentare.** Calculul DC separat a folosit adaptorul de 9 V, feritele de filtraj Murata din ramurile de intrare și Daisy, dioda Schottky SS34 de polaritate din modelele proiectului, filtrul RC extras din alimentare și bufferul de referință U5B. Pentru ramurile echivalente am ales 36 mA analogic în afara bufferului de referință, 250 mA Daisy și 50 mA control. Rezultatul este 8,692 V pe magistrală, **8,331 V** pe șina analogică, **4,166 V** pe VREF și 8,420 V pe intrarea modulului digital. În bancurile audio, sursa de șină este fixată la 8,330 V.
- **Modele.** AC în ngspice 47 cu macromodelul TI OPA167x v1.7 al amplificatoarelor audio, modelul Diodes Inc. al diodelor de clipping 1N4148W și modelul reprezentativ Siemens al tranzistorului BC849C care generează fuzz. BOM-ul folosește diode Semtech și tranzistor Nexperia. Tranzitoriile rulează în ngspice 45.2 sau 47, după caz, la 27 °C. Codurile din tabel indică modelul tranzitoriu. La Gain 95% pe Distortion, macromodelul complet s-a oprit cu eroare de pas prea mic în zona de saturație. Modelul redus ajustat folosește un pol dominant, câștig DC tipic 114 dB și bandă de câștig unitar 16 MHz, plus limitare la 50 mV de șine. THD obținut în saturație este o estimare dependentă de model. [Fișa amplificatoarelor TI OPA167x](https://www.ti.com/lit/ds/symlink/opa1679.pdf) [Proveniența modelelor locale](../models/README.txt) · [TI OPA167x](https://www.ti.com/lit/zip/sbomac3)
- **Potențiometre.** Pin 1 la capătul CCW, pin 2 cursor, pin 3 la CW. Pentru rotația mecanică normalizată x, taper B folosește R12/Rtotal = x. Taper A folosește o aproximare continuă 0,20 × (2x)² până la jumătate, apoi 0,20 + 0,80 × (2x−1)². Valorile 10%, 25%, ora 12, 95% și 100% de rotație dau 0,8%, 5,0%, 20,0%, 84,8% și 100% electric pe segmentul 1–2. La capete am folosit 1 mΩ numeric. Rezistența de gain folosește segmentul 1–2, cu cursorul legat la pinul 3.
- **Selector de medii.** SW1 este un comutator DPDT Type 1. Perechile închise sunt DN 1–2 / 4–5, CTR 2–3 / 4–5, UP 2–3 / 5–6. În DN sunt cuplate ambele condensatoare suplimentare, în CTR doar condensatorul C38 al ramurii de 100 nF, iar în UP rămân cele două condensatoare de bază. [Fișa de contacte Dailywell, p. 4](https://www.taydaelectronics.com/datasheets/files/1M_series.pdf#page=4)
- **Analize.** 29 analize AC la 10 mV, 20 Hz–20 kHz, 100 puncte/decadă, și 15 tranzitorii cu sinus de 1 kHz, 200 mV vârf, și pas maxim de 2 µs. AC este liniarizarea SPICE în jurul punctului DC. Banda de −3 dB se raportează la maximul măsurat în intervalul audio, cu interpolare logaritmică. ≤20 și ≥20.000 marchează margini dincolo de domeniul măsurat.
- **FFT.** Ultimele 64 de perioade, eșantionate uniform la 500 kS/s din grila adaptivă, după 736 ms de stabilizare. Fereastră Hann periodică, rezoluție 15,625 Hz și corecție pentru câștigul ferestrei. THD însumează H2–H20 față de H1. dBV este referit la 1 V RMS, dBc la H1. La cuplajele cu constantă RC lungă am prepolarizat numeric condensatorul de ieșire, unde a fost nevoie, folosind media unui tranzitoriu preliminar. Deriva este diferența maximă între două ferestre succesive de 64 de perioade. THD sub 0,001% se raportează ca prag de cuantificare pentru simulare. Raportul H2/H3 este omis când una dintre armonici cade sub −120 dBc.

## Rezultate la ora 12

| Etaj | AC la 1 kHz (dB) | Bandă la −3 dB (Hz) | Vpeak+ (V) | Vpeak− (V) | Medie DC (mV) | THD (%) | H2/H3 (dB) |
|---|---:|---|---:|---:|---:|---:|---:|
| Overdrive | +5,85 | 567–6145 | +0,1480 | -0,1658 | -0,0036 | 17,702 | -5,31 |
| Distortion | +8,91 | 1502–7052 | +0,2212 | -0,2212 | +0,0000 | 52,637 | -59,13 |
| Fuzz | -1,30 | ≤20–≥20.000 | +0,1685 | -0,1729 | +0,0001 | 1,242 | +14,39 |
| Preamp și EQ | -4,09 | ≤20–≥20.000 | +0,1249 | -0,1249 | +0,0022 | <0,001 | — |

## Observații pe etaje

- **Overdrive.** Ramura cu o diodă conduce pe alternanța pozitivă, iar seria cu două diode pe cea negativă. La ora 12, asimetria se vede în vârfurile de +0,1480 V și -0,1658 V și în armonicile pare. Sweep-ul de Gain arată evoluția compresiei și a THD. Level modifică amplitudinea după clipping.
- **Distortion.** Diodele D4/D5 taie în antiparalel și dau vârfuri aproape simetrice la ora 12. Filtrul Big Muff izolat are la ora 12 un minim de −14,88 dB la 647 Hz, adică 8,83 dB sub platourile de circa −6 dB. U2D, amplificatorul de recuperare, are câștig nominal 1 + 18/4,7 = 4,83×. Potențiometrul RV11 la ora 12 dă 4,83×0,20 ≈ 0,966× (−0,30 dB în gol, fără pierderile de cuplaj), deci aproape unitate pentru secțiunea de recuperare și Level. Întregul efect are câștig AC de +8,91 dB la 1 kHz. La Level 100%, cu Gain și Tone la ora 12, ieșirea ajunge la +1,124 V / -1,124 V.
- **Fuzz.** Tranzistorul bipolar BC849C lucrează în emitor comun. Potențiometrul RV5 reduce degenerarea AC spre capătul CW. La ora 12, vârfurile sunt +0,1685 V și -0,1729 V. Sweep-ul arată cum modificarea reacției de emitor schimbă nivelul și armonicile.
- **Preamp.** Cu EQ la centru, variația câștigului pe 20 Hz–20 kHz este de **0,028 dB**. Reglajul Lows produce -5,95 / +5,95 dB, iar Highs -6,18 / +6,18 dB față de centru. La Master 100%, U5A, amplificatorul de ieșire, a oscilat între 3,540 V și 4,790 V pe șinele de 0 și 8,330 V, cu +0,625 V / -0,625 V după condensatorul de cuplaj. THD rămâne sub 0,001% în simulare. Verificarea izolată a etajului U5A cu modelul TI și cu 199,8 mV vârf la intrarea Master a dat 3,543–4,793 V la ieșirea amplificatorului.
- **Limită de intrare Daisy Seed 3.** Cel mai mare vârf din sweep-urile tranzitorii individuale este **1,124 V**, cu **0,676 V** sub limita de ±1,8 V a modulului audio digital. Vârful este măsurat înaintea limitatorului. Verificarea suplimentară de pe foaia limitatorului a dat +1,002 V / -1,002 V la pinul 16 pentru forma de undă a Distortion la Level maxim. Bancul a folosit modelul TI TLV9062, amplificatorul buffer, modelul de diodă BAV99 ajustat după curba nominală Nexperia și o sarcină AC de 5 kΩ pentru convertor. Forma excitatoare a fost sintetizată din primele 20 de armonici ale cazului cu macromodelul TI. Rezultatul este nominal, la 27 °C. Cazurile cu mai multe efecte în cascadă, schimbări simultane ale controalelor sau excitații mai puternice sunt în afara acestui set. [Fișa Daisy Seed 3](https://daisy.nyc3.cdn.digitaloceanspaces.com/products/seed3/Daisy_Seed3_datasheet.pdf#page=4)

| Selector Mids | Frecvența maximului | Boost/Cut relativ la ora 12 |
|---|---:|---:|
| DN | 340 Hz | -5,49 / +5,49 dB |
| CTR | 796 Hz | -6,21 / +6,21 dB |
| UP | 1867 Hz | -5,86 / +5,86 dB |

## Sweep-uri și armonici

| Etaj | Reglaj individual | AC la 1 kHz (dB) | H1/intrare la 200 mV (dB) | Vpeak+ / Vpeak− (V) | DC (mV) | THD (%) | Derivă (µV) | Model tranzitoriu |
|---|---|---:|---:|---|---:|---:|---:|---|
| Overdrive | Toate la ora 12 | +5,85 | -1,24 | +0,1480 / -0,1658 | -0,0036 | 17,702 | 0,66 | TI |
| Distortion | Toate la ora 12 | +8,91 | -3,06 | +0,2212 / -0,2212 | +0,0000 | 52,637 | 0,03 | TI |
| Fuzz | Toate la ora 12 | -1,30 | -1,36 | +0,1685 / -0,1729 | +0,0001 | 1,242 | 10,21 | TI |
| Preamp și EQ | Toate la ora 12 | -4,09 | -4,09 | +0,1249 / -0,1249 | +0,0022 | <0,001 | 0,27 | TI |
| Overdrive | Gain 10% | -8,02 | -8,05 | +0,0789 / -0,0792 | +0,0000 | 0,277 | 0,04 | TI |
| Overdrive | Gain 95% | +16,87 | -0,70 | +0,1584 / -0,1679 | -0,0052 | 21,743 | 1,34 | TI |
| Overdrive | Level 25% | -6,20 | -13,29 | +0,0370 / -0,0414 | -0,0009 | 17,702 | 0,17 | TI |
| Overdrive | Level 100% | +19,83 | +12,73 | +0,7401 / -0,8289 | -0,0180 | 17,701 | 3,30 | TI |
| Distortion | Gain 10% | -6,26 | -7,50 | +0,0885 / -0,0886 | +0,0000 | 10,521 | 0,08 | TI |
| Distortion | Gain 95% | +20,56 | -2,19 | +0,3281 / -0,3281 | -0,0003 | 79,886 | 23,65 | OPA redus ajustat |
| Distortion | Tone 0% | +9,50 | — | — | — | — | — | — |
| Distortion | Tone 100% | +16,00 | — | — | — | — | — | — |
| Distortion | Level 25% | -3,02 | -15,00 | +0,0560 / -0,0560 | +0,0000 | 52,637 | 0,01 | TI |
| Distortion | Level 100% | +23,03 | +11,06 | +1,1241 / -1,1243 | +0,0000 | 52,637 | 0,17 | TI |
| Fuzz | Fuzz 5% | -6,49 | -6,50 | +0,0943 / -0,0949 | +0,0000 | 0,329 | 2,92 | TI |
| Fuzz | Fuzz 95% | +13,51 | +6,74 | +0,3001 / -0,4414 | -0,0110 | 34,775 | 144,58 | TI |
| Preamp și EQ | Lows 0% | -3,98 | — | — | — | — | — | — |
| Preamp și EQ | Lows 100% | -4,19 | — | — | — | — | — | — |
| Preamp și EQ | Highs 0% | -3,83 | — | — | — | — | — | — |
| Preamp și EQ | Highs 100% | -4,34 | — | — | — | — | — | — |
| Preamp și EQ | Master 100% | +9,89 | +9,89 | +0,6247 / -0,6247 | +0,0111 | <0,001 | 1,36 | OPA redus ajustat |
| Preamp și EQ | Mids DN, 0% | -4,55 | — | — | — | — | — | — |
| Preamp și EQ | Mids DN, ora 12 | -4,09 | — | — | — | — | — | — |
| Preamp și EQ | Mids DN, 100% | -3,62 | — | — | — | — | — | — |
| Preamp și EQ | Mids CTR, 0% | -9,60 | — | — | — | — | — | — |
| Preamp și EQ | Mids CTR, 100% | +1,42 | — | — | — | — | — | — |
| Preamp și EQ | Mids UP, 0% | -5,07 | — | — | — | — | — | — |
| Preamp și EQ | Mids UP, ora 12 | -4,09 | — | — | — | — | — | — |
| Preamp și EQ | Mids UP, 100% | -3,10 | — | — | — | — | — | — |

Fiecare celulă arată nivelul armonicii în **dBc / dBV RMS**. «Sub prag» indică valori sub −120 dBc sau sub −120 dBV în unitatea respectivă.

| Configurație | H1 | H2 | H3 | H4 | H5 | H6 | H7 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Overdrive · Toate la ora 12 | 0,00 / -18,23 | -22,03 / -40,27 | -16,72 / -34,95 | -29,41 / -47,64 | -26,84 / -45,08 | -36,65 / -54,88 | -35,80 / -54,03 |
| Distortion · Toate la ora 12 | 0,00 / -20,05 | -65,90 / -85,95 | -6,77 / -26,82 | -66,65 / -86,70 | -13,16 / -33,21 | -69,13 / -89,18 | -18,96 / -39,01 |
| Fuzz · Toate la ora 12 | 0,00 / -18,35 | -38,28 / -56,62 | -52,66 / -71,01 | -66,83 / -85,17 | -80,63 / -98,97 | -94,34 / -112,69 | -108,07 / sub prag |
| Preamp și EQ · Toate la ora 12 | 0,00 / -21,08 | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag |
| Overdrive · Gain 10% | 0,00 / -25,04 | -52,55 / -77,60 | -57,34 / -82,38 | -66,50 / -91,54 | -76,15 / -101,20 | -88,74 / -113,78 | -103,92 / sub prag |
| Overdrive · Gain 95% | 0,00 / -17,69 | -27,50 / -45,20 | -14,50 / -32,19 | -33,57 / -51,26 | -21,87 / -39,56 | -38,03 / -55,72 | -27,55 / -45,24 |
| Overdrive · Level 25% | 0,00 / -30,28 | -22,03 / -52,31 | -16,72 / -46,99 | -29,41 / -59,68 | -26,84 / -57,12 | -36,65 / -66,92 | -35,80 / -66,07 |
| Overdrive · Level 100% | 0,00 / -4,25 | -22,03 / -26,29 | -16,72 / -20,97 | -29,41 / -33,66 | -26,84 / -31,10 | -36,65 / -40,90 | -35,80 / -40,05 |
| Distortion · Gain 10% | 0,00 / -24,49 | -57,54 / -82,03 | -19,65 / -44,13 | -73,40 / -97,89 | -37,11 / -61,59 | -77,23 / -101,72 | -46,95 / -71,44 |
| Distortion · Gain 95% | 0,00 / -19,18 | -94,18 / -113,36 | -4,34 / -23,52 | -93,03 / -112,21 | -8,57 / -27,75 | -93,23 / -112,41 | -12,02 / -31,20 |
| Distortion · Level 25% | 0,00 / -31,98 | -65,90 / -97,89 | -6,77 / -38,75 | -66,65 / -98,63 | -13,16 / -45,14 | -69,13 / -101,12 | -18,96 / -50,94 |
| Distortion · Level 100% | 0,00 / -5,93 | -65,90 / -71,83 | -6,77 / -12,69 | -66,65 / -72,58 | -13,16 / -19,09 | -69,13 / -75,06 | -18,96 / -24,89 |
| Fuzz · Fuzz 5% | 0,00 / -23,49 | -49,72 / -73,21 | -69,04 / -92,53 | -88,10 / -111,59 | -106,62 / sub prag | sub prag / sub prag | sub prag / sub prag |
| Fuzz · Fuzz 95% | 0,00 / -10,25 | -11,36 / -21,62 | -16,38 / -26,63 | -16,61 / -26,86 | -35,79 / -46,04 | -28,34 / -38,59 | -31,00 / -41,25 |
| Preamp și EQ · Master 100% | 0,00 / -7,10 | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag | sub prag / sub prag |

## Figuri PNG la 300 DPI

- [Overdrive, ora 12](spice_plots/01_overdrive_ora12_ac_tran_fft.png)
- [Overdrive, Gain](spice_plots/02_overdrive_gain_sweep.png)
- [Overdrive, Level](spice_plots/03_overdrive_level_sweep.png)
- [Distortion, ora 12](spice_plots/04_distortion_ora12_ac_tran_fft.png)
- [Distortion, Tone și răspunsul izolat Big Muff](spice_plots/05_distortion_tone_sweep.png)
- [Distortion, Gain](spice_plots/06_distortion_gain_sweep.png)
- [Distortion, Level](spice_plots/07_distortion_level_sweep.png)
- [Fuzz, ora 12](spice_plots/08_fuzz_ora12_ac_tran_fft.png)
- [Fuzz, Fuzz](spice_plots/09_fuzz_fuzz_sweep.png)
- [Preamp, ora 12](spice_plots/10_preamp_ora12_ac_tran_fft.png)
- [Preamp, Lows](spice_plots/11_preamp_lows_sweep.png)
- [Preamp, Highs](spice_plots/12_preamp_highs_sweep.png)
- [Preamp, Mids și SW1](spice_plots/13_preamp_eq_3band_sw1.png)
- [Preamp, Master](spice_plots/14_preamp_master_sweep.png)

## Integritatea fișierelor

Cele opt scheme și fișierele de proiect au aceleași amprente SHA-256 înainte și după export. Placa, deschisă în sesiunea de lucru, a avut o schimbare de amprentă în timpul simulărilor. Simulările au citit schemele, iar comenzile acestei analize au scris numai în directorul temporar și în fișierele de raport și grafice.
