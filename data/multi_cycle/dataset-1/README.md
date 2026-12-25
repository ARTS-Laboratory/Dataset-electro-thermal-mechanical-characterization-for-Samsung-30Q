# Dataset-1

- **Test:** 1C charge and 1C discharge, with a 60 minute rest after each charge and each discharge
- **Dates:** 5/20/2024 – 9/20/2024
- **Cells:** Samsung INR18650-30Q (3.0 Ah nominal) from the same order batch, 30Q003 – 30Q005 (`cell_1` – `cell_3`, formerly Cell A – Cell C)
- **Charge:** CC at 3 A (1C) to 4.2 V, then CV at 4.2 V until the current falls to about 0.12 A
- **Discharge:** CC at 3 A (1C) to 2.5 V
- **Cycles:** 642 – 664 full discharges per cell
- **Channels:** time (s), current (A), voltage (V), power (W), cell surface temperature (°C), hoop strain (ε), and chamber temperature (°C), logged at 1 Hz
- **Environment:** temperature control enclosure at about 21 °C. Cell surface temperature ran about 21 – 29 °C during a cycle
- **Cycler:** NH Research NHR 9200 battery test system with 12 kW bidirectional NHR 4912 modules
- **Sensors:** 350 Ω foil strain gauge (Micro-Measurements MMF404146) bonded with M-Bond 200 at the middle of each cell to measure hoop strain, plus a K-type thermocouple on the cell surface
- **Data acquisition:** NI cDAQ-9189 with an NI-9236 strain module and an NI-9212 thermocouple module, logged in LabVIEW on a laptop
- **Capacity:** about 2.88 – 2.95 Ah at the start, 2.7 Ah (90%) between cycles 80 and 149, 2.4 Ah (80%) between cycles 439 and 513, and 1.96 – 2.32 Ah at the end
- **Files:** one LabVIEW file per charge (`.lvm`) and per discharge (`.txt`), in `data/cycling/cell_N/Charging Data` and `data/cycling/cell_N/Discharge Data`
- **Notes:** this was the first long-term test, with basic welded cables and logging run from laptops. Windows restarts and power outages interrupted cycling: 7 – 12 program restarts per cell and six pauses longer than 6 hours, the longest about 3.5 days (7/21 – 7/25/2024). Two overcharge events, near cycles 150 and 315 (6/12/2024 and 7/11/2024), happened when a laptop restart left the cycler charging. No cells vented. The charge files for cells 1 and 2 stop in mid-August 2024, while their discharge files continue to 9/20/2024
- **Key publication:** Flemming II, M., Anthony, G., Limbaugh, R.L., and Downey, A.R.J., 2026. Cycle-wise detrending method for strain-based aging characterization and feature development of batteries: Case study of 18650 NMC Li-ion cells. *Journal of Energy Storage*, 178, 123341. [doi:10.1016/j.est.2026.123341](https://doi.org/10.1016/j.est.2026.123341)

<p align="center">
<img src="data/cycling/images/capacity_vs_cycle.png" title="Dataset 1 capacity" alt="dataset-1 discharge capacity vs cycle" width="600"/>
</p>
<p align="center">
Discharge capacity for each cycle. The scattered low points are interrupted cycles.
</p>

<p align="center">
<img src="data/cycling/images/cycle_overview_02.png" title="Dataset 1 cycle 88" alt="dataset-1 cycle 88 profiles" width="600"/>
</p>
<p align="center">
Current, voltage, temperature, and strain for cycle 88, with the 60 minute rest between charge and discharge.
</p>

<p align="center">
<img src="media/labSetup.jpg" title="Dataset 1 lab setup" alt="dataset-1 battery lab setup" width="500"/>
</p>
<p align="center">
The battery lab around the time of this test, with the NH Research 9200 battery test systems on the left. This is a reference photo of the lab, not of this test's exact setup. The lab layout changed often, and the setup used for this test is shown in Fig. 3 of Flemming et al. (2026).
</p>

<p align="center">
<img src="media/cells.jpeg" title="Dataset 1 cells" alt="dataset-1 cells in the temperature control enclosure" width="500"/>
</p>
<p align="center">
Cells in the temperature control enclosure, with strain gauges, thermocouples, and cycler leads.
</p>
