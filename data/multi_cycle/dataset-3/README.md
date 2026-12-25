# Dataset-3

- **Test:** 3C charge and 3C discharge, no rest period
- **Dates:** 8/26/2026 – 9/23/2026
- **Cells:** Samsung INR18650-30Q (3.0 Ah nominal), 30Q_4 – 30Q_6 (`cell_1` – `cell_3`)
- **Charge:** CC at 9 A (3C) to 4.2 V, then CV at 4.2 V until the current falls to about 0.07 A
- **Discharge:** CC at 9 A (3C) to 2.5 V
- **Cycles:** 624 – 649 per cell
- **Channels:** time (s), current (A), voltage (V), cell surface temperature (°C), and hoop strain (µε), logged at 1 Hz
- **Environment:** temperature chamber set to 25 °C. Cell surface temperature ran about 28 – 48 °C during a cycle
- **Equipment:** NH Research 9200 battery test system, with LabVIEW logging on an NI cRIO
- **Capacity:** about 3.0 Ah at the start, 2.7 Ah (90%) near cycle 145, 2.4 Ah (80%) near cycle 450, and about 2.25 Ah (75%) at the end
- **Impedance:** pre-test EIS taken 6/25/2026, in `data/spectroscopy/pre_test`
- **Files:** one LabVIEW `.lvm` file per charge and per discharge, in `data/cycling/cell_N/Charge` and `data/cycling/cell_N/Discharge`
- **Notes:** new cycling cables. The cycler sometimes stopped the test on voltage spikes, because these tests run near its low-voltage limit. The logs show four program restarts, each losing only a few minutes

<p align="center">
<img src="data/cycling/images/capacity_vs_cycle.png" title="Dataset 3 capacity" alt="dataset-3 discharge capacity vs cycle" width="600"/>
</p>
<p align="center">
Discharge capacity for each cycle.
</p>

<p align="center">
<img src="data/cycling/images/cycle_overview_05.png" title="Dataset 3 cycle 311" alt="dataset-3 cycle 311 profiles" width="600"/>
</p>
<p align="center">
Current, voltage, temperature, and strain for cycle 311.
</p>

<p align="center">
<img src="media/dataset-3_testsetup1.jpg" title="Dataset 3 test setup" alt="dataset-3 battery cycler and temperature chamber" width="400"/>
</p>
<p align="center">
NH Research 9200 battery test system (right) and temperature chamber (left).
</p>

<p align="center">
<img src="media/dataset-3_testsetup2.jpg" title="Dataset 3 cells in chamber" alt="dataset-3 cells inside the temperature chamber" width="400"/>
</p>
<p align="center">
Cells with strain gauges and thermocouples inside the temperature chamber.
</p>

<p align="center">
<img src="media/dataset3_batteries.jpg" title="Dataset 3 batteries" alt="dataset-3 batteries" width="400"/>
</p>
<p align="center">
Cells 30Q_4 – 30Q_6.
</p>
