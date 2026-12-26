"""Place this script beside the three cell folders and run it."""

import IPython as IP
IP.get_ipython().run_line_magic('reset', '-sf')
#%% import modules and set default fonts and colors
   	
"""
Default plot formatting code for Austin Downey's series of open source notes/
books. This common header is used to set the fonts and format.
   	
Header file last updated May 16, 2024
"""
   	
import numpy as np
import scipy as sp
import matplotlib.pyplot as plt
import matplotlib as mpl
   	
from pathlib import Path
import re

import pandas as pd
plt.close('all')

def discharge_capacity(path):
    """Integrate measured discharge current over time and return amp-hours."""
    if path.stat().st_size == 0:
        return float("nan")
    # The first two columns are seconds and amps. LabVIEW header text becomes NaN.
    data = pd.read_csv(path, sep="\t", header=None, usecols=[0, 1], low_memory=False)
    time = pd.to_numeric(data[0], errors="coerce")
    amps = -pd.to_numeric(data[1], errors="coerce").clip(upper=0)

    seconds = time.diff()
    # Samples are about 1 s apart. Skip clock resets and gaps longer than 10 s.
    seconds = seconds.where((seconds > 0) & (seconds <= 10))
    average_amps = (amps + amps.shift()) / 2
    return (average_amps * seconds).sum(min_count=1) / 3600


folder = Path(__file__).resolve().parent
data_folder = folder

cells = {
    "cell1": folder / "cell_1",
    "cell2": folder / "cell_2",
    "cell3": folder / "cell_3",
}


def read_cell(number):
    """Return discharge capacity in Ah, indexed by recorded cycle number."""
    cell = cells.get(f"cell{number}")
    if cell is None:
        raise FileNotFoundError(f"Could not find Cell {number} in {data_folder}")

    capacities = {}
    for path in cell.glob("[Dd]ischarg*/*"):
        # The final number in each discharge filename is its recorded cycle number.
        match = re.search(r"(\d+)\.(?:lvm|txt)$", path.name, re.IGNORECASE)
        if match:
            capacities[int(match[1])] = discharge_capacity(path)

    values = pd.Series(capacities, dtype=float).sort_index()
    if values.dropna().empty:
        raise ValueError(f"No usable discharge cycles found in {cell}")
    return values

#%% Plot the figure

cell1 = read_cell(1)
cell2 = read_cell(2)
cell3 = read_cell(3)

plt.figure(figsize=(8, 5))
plt.axhline(3.0, color="black", linestyle="--", label="30Q nominal capacity (3.0 Ah)")
plt.axhline(0.90 * 3.0, color="slategray", linestyle=":", label="90% capacity (2.7 Ah)")
plt.axhline(0.80 * 3.0, color="darkgoldenrod", linestyle=":", label="80% capacity (2.4 Ah)")
plt.axhline(0.70 * 3.0, color="firebrick", linestyle=":", label="70% capacity (2.1 Ah)")
plt.axhline(0.60 * 3.0, color="darkmagenta", linestyle=":", label="60% capacity (1.8 Ah)")
plt.axhline(0.50 * 3.0, color="saddlebrown", linestyle=":", label="50% capacity (1.5 Ah)")
plt.plot(cell1.index, cell1.values, ".", markersize=3, label="Cell 1")
plt.plot(cell2.index, cell2.values, ".", markersize=3, label="Cell 2")
plt.plot(cell3.index, cell3.values, ".", markersize=3, label="Cell 3")
plt.ylim([1.4,3.1])
plt.xlim([0.0,800])
plt.xlabel("Recorded cycle number")
plt.ylabel("Discharge capacity (Ah)")
plt.legend(framealpha=1)
plt.grid(alpha=0.25)
plt.tight_layout()
plt.savefig("images/capacity_vs_cycle.png", dpi=200)
plt.show()
