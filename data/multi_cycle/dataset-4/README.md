# Dataset-4

- **Test:** 2C charge and 2C discharge, no rest period
- **Dates:** 11/12/2026 – 12/18/2026
- **Cells:** Samsung INR18650-30Q (3.0 Ah nominal), 30Q_7 – 30Q_9 (`cell_1` – `cell_3`)
- **Charge:** CC at 6 A (2C) to 4.2 V, then CV at 4.2 V until the current falls to about 0.07 A
- **Discharge:** CC at 6 A (2C) to 2.5 V
- **Cycles:** 688, 703, and 750 for cells 1, 2, and 3
- **Channels:** time (s), current (A), voltage (V), cell surface temperature (°C), and hoop strain (µε), logged at 1 Hz
- **Environment:** temperature chamber. Cell surface temperature stayed about 26 – 28 °C
- **Equipment:** NH Research 9200 battery test system, with LabVIEW logging on an NI cRIO
- **Capacity:** about 3.0 Ah at the start, 2.7 Ah (90%) between cycles 146 and 170, 2.4 Ah (80%) between cycles 394 and 434, then a sharp knee to 2.1 Ah (70%) near cycles 470 – 520. The cells were cycled until capacity fell to about 0.2 Ah, ending on 12/12 (cell 1), 12/15 (cell 2), and 12/18/2026 (cell 3)
- **Impedance:** pre-test EIS taken 6/26/2026 – 7/9/2026, in `data/spectroscopy/pre-test`
- **Files:** one LabVIEW `.lvm` file per charge and per discharge, in `data/cycling/cell_N/Charge` and `data/cycling/cell_N/Discharge`
- **Notes:** cleaned-up wiring, with shorter cables (under 2 m) running straight from cell to cycler and no intermediate connectors. The test ran as one uninterrupted program from start to finish. Cell temperature moves only about 0.5 – 1.5 °C during a cycle, much less than in datasets 2 and 3, so treat the temperature channel with care

<p align="center">
<img src="data/cycling/images/capacity_vs_cycle.png" title="Dataset 4 capacity" alt="dataset-4 discharge capacity vs cycle" width="600"/>
</p>
<p align="center">
Discharge capacity for each cycle. The plot axis stops at 1.4 Ah; the cells continued to about 0.2 Ah.
</p>

<p align="center">
<img src="data/cycling/images/cycle_overview_02.png" title="Dataset 4 cycle 139" alt="dataset-4 cycle 139 profiles" width="600"/>
</p>
<p align="center">
Current, voltage, temperature, and strain for cycle 139.
</p>

<p align="center">
<img src="media/dataset4_batteries.jpg" title="Dataset 4 batteries" alt="dataset-4 batteries" width="400"/>
</p>
<p align="center">
Cells 30Q_7 – 30Q_9.
</p>
