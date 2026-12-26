# Dataset-2

- **Test:** 1C charge and 1C discharge, no rest period
- - **Dates:** 1/19/2026 – 3/6/2026 (estimated, since the files carry no timestamps). The start is when the repo first noted acquisition in progress. The end is counted back from the data push on 3/13/2026, since the raw logs end with about 7 days of temperature-only logging. The raw logs hold 36 days of continuous cycling within this window, and post-test impedance was taken on 3/23/2026
- **Cells:** Samsung INR18650-30Q (3.0 Ah nominal), `cell_1` – `cell_3`
- **Charge:** CC at 3 A (1C) to 4.2 V, then CV at 4.2 V until the current falls to about 0.07 A
- **Discharge:** CC at 3 A (1C) to 2.5 V, then CV at 2.5 V until the current falls to about 0.14 A
- **Cycles:** 387, 361, and 355 for cells 1, 2, and 3
- **Channels:** time (s), current (A), voltage (V), cell surface temperature (°C), and hoop strain (ε), logged at 1 Hz
- **Environment:** IncuFridge Pro temperature chamber. Cell surface temperature ran about 22 – 27 °C during a cycle
- **Equipment:** NH Research 9200 battery test system, with logging on an NI cRIO instead of LabVIEW on a laptop
- **Capacity:** about 2.88 – 2.93 Ah at the start, 2.7 Ah (90%) between cycles 97 and 145, 2.4 Ah (80%) between cycles 267 and 316, and about 2.24 Ah (cells 2 and 3) and 1.86 Ah (cell 1) at the end
- **Impedance:** post-test EIS taken 3/23/2026, in `data/spectroscopy/post_test`. No pre-test EIS
- **Files:** one `.lvm` file per charge and per discharge, in `data/cycling/cell_N/charge` and `data/cycling/cell_N/discharge`, named `charge_N_<cycle>.lvm`. The files have no header, and the time column is elapsed time from the start of logging. The raw logs are in `data/cycling/source_data_items`
- **Notes:** the raw logs show 36 days of continuous cycling, with no break longer than about 1.5 hours. After cycling ended, the logger recorded temperature for about 7 more days. The measured voltage includes about 55 mΩ of extra cable and contact resistance: the voltage step when current switches on corresponds to 85 – 89 mΩ, versus 28 – 35 mΩ in datasets 1, 3, and 4. Charge voltage reads up to about 4.23 V. Cell 3's strain signal is erratic, with large offsets and dropouts
- **Key publication:** Adebajo, K.O., Downey, A.R.J., Zhang, J., Cooper, N., Flemming, M., Stanzione, K., and Queenan, C., 2026. Fast charging effect on battery degradation, replacement cost, and operating profit in electric light utility aircraft using a multiphysics modeling approach. 

<p align="center">
<img src="data/cycling/images/capacity_vs_cycle.png" title="Dataset 2 capacity" alt="dataset-2 discharge capacity vs cycle" width="600"/>
</p>
<p align="center">
Discharge capacity for each cycle.
</p>

<p align="center">
<img src="data/cycling/images/cycle_overview_09.png" title="Dataset 2 cycle 320" alt="dataset-2 cycle 320 profiles" width="600"/>
</p>
<p align="center">
Current, voltage, temperature, and strain for cycle 320. The discharge ends with a constant-voltage hold at 2.5 V.
</p>

<p align="center">
<img src="media/testSetup.png" title="Dataset 2 test setup" alt="dataset-2 battery cycler, cRIO, and temperature chamber" width="500"/>
</p>
<p align="center">
The battery test setup around the time of this test: NH Research 9200 battery test system (right), with the NI cRIO and the IncuFridge Pro temperature chamber in the rack (left). Shown for reference; the photo may not be from the exact time of this test.
</p>

<p align="center">
<img src="media/cells.jpg" title="Dataset 2 cell testing board" alt="dataset-2 cell testing board" width="500"/>
</p>
<p align="center">
The cell testing board developed around this time, with a strain gauge and thermocouple on each cell and leads routed through terminal blocks. Shown as a representative example; these may not be the exact cells from this test.
</p>
