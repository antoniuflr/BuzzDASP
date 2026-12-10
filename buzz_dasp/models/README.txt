BC549C model source: https://diotec.com/request/spice/bc549c.zip
Manufacturer: Diotec Semiconductor AG; model date 2017-12-04.
The original archive is retained in the preparation folder.
Adaptation: use a numeric pi constant; omit unsupported LTspice breakdown/rating metadata (Bvcbo, Bvbe, Vceo, Icrating, mfg, type).
All conduction, gain and capacitive parameter values are preserved.
This nominal model is intended for 9 V circuit development; it does not characterize breakdown or predict every physical transistor.

OPA1678 / OPA1679
Source https://www.ti.com/lit/zip/sbomac3, SBOMAC3E, model version 1.7.
OPA167x.LIB is the unmodified manufacturer file.
opa167x_packages.lib maps the two physical packages to two/four cores.
The electrical equations are unchanged. Local .nodeset guesses have been
added to the core to improve ngspice-45.2 DC convergence near a 9 V supply.
They provide initial Newton guesses and allow the operating point to move.
The model still has transient convergence failures in some overload cases.

D1-D5
Hardware selection ST(Semtech) 1N4148W, JLCPCB C81598, SOD-123, Basic.
Representative I-V model in 1n4148w.lib is published by Diodes Incorporated.
Source https://www.diodes.com/spice/download/1589/1N4148W.spice.txt
Manufacturer differences and production variation require margin checks.

D6-D7
led_red_ngspice.lib is an illustrative generic model. Its forward voltage
depends on current and temperature. A production LED part and worst-case
clamp verification are still needed before treating VOUT as protected.

Simulation starting positions
RV1=0.1 RV2=0.5 RV3=0.1 RV4=0.5 RV5=0.5 RV6=0.25
RV7=0.5 RV8=0.5 RV9=0.5 RV10=0.5, SW1=2.
RV2 model pin order was reversed to make pos=0 minimum and pos=1 maximum.

Q1 hardware update
BC549C (TO-92) was unavailable at JLCPCB. Q1 is now Nexperia BC849C,215,
C334244, SOT-23, with physical pin mapping 1=B, 2=E, 3=C.
bc849c_ngspice.lib uses a representative BC849C model marked Siemens,
from https://github.com/kicad-spice-library/KiCad-Spice-Library/blob/master/Models/Transistor/BJT/BJT.lib
Only unsupported rating metadata was removed and BF was parameterized.
It is a family model for bias/gain checks. Production noise and lot
variation of the selected Nexperia part still require measurement.
