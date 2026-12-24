"""Place this script beside the data folder containing the three cell folders and run it."""

import IPython as IP
if IP.get_ipython() is not None:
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

folder = Path(__file__).resolve().parent
data = folder / 'data'
images = folder / 'images'
images.mkdir(exist_ok=True)


#%% Index the charge and discharge records
def index_cell(cell):
    """Pair each discharge with the charge that immediately preceded it."""
    records = []
    for path in cell.glob('*/*'):
        match = re.fullmatch(r'(?:\d+_)?(charge|discharge)(?:cycle|_\d+_)(\d+)\.(?:txt|lvm)',
                             path.name, re.IGNORECASE)
        if not match or path.stat().st_size == 0:
            continue
        phase, number = match.groups()
        with path.open(encoding='utf-8-sig', errors='replace') as stream:
            first = stream.readline()
            skip = 0
            if first.startswith('LabVIEW'):
                # The last Date/Time pair in the header is the start of this record.
                skip = 1
                for line in stream:
                    skip += 1
                    fields = line.rstrip().split('\t')
                    if fields[0] == 'Date':
                        date = fields[1]
                    if fields[0] == 'Time':
                        clock = fields[1]
                    if fields[0] == 'X_Value':
                        break
                start = pd.Timestamp(f'{date} {clock[:15]}').timestamp()
                first = stream.readline()
            else:
                # Headerless files already use seconds from a shared test clock.
                if not first.strip():
                    continue
                start = float(first.split()[0])
        if first.strip():
            records.append((start, phase.lower(), int(number), path, skip))

    records.sort()
    pairs = {}
    for previous, current in zip(records, records[1:]):
        if previous[1] == 'charge' and current[1] == 'discharge':
            pairs[current[2]] = (previous, current)
    return pairs


def read_phase(record):
    start, phase, number, path, skip = record
    raw = pd.read_csv(path, sep='\t', skiprows=skip, header=None)
    # Dataset 1 has an additional power column between voltage and temperature.
    temp = 4 if raw.shape[1] >= 7 else 3
    frame = raw.iloc[:, [0, 1, 2, temp, temp + 1]].copy()
    frame.columns = ['time', 'current', 'voltage', 'temperature', 'strain']
    frame['time'] = frame['time'] - frame['time'].iloc[0] + start
    frame['strain'] *= 1e6  # strain (m/m) to microstrain
    return frame


cells = [index_cell(data / 'cell_1'), index_cell(data / 'cell_2'), index_cell(data / 'cell_3')]
cycles = sorted(cells[0].keys() & cells[1].keys() & cells[2].keys())
if not cycles:
    raise ValueError('No shared charge/discharge cycles in data/cell_1, cell_2, and cell_3.')
print(f'Paired cycles per cell: {[len(cell) for cell in cells]}. Shared cycles: {len(cycles)}.')

#%% Plot ten cycles at equal intervals through the shared records
# Use the end of each tenth: cycles 10, 20, ..., 100 for a complete 100-cycle test.
n = min(10, len(cycles))
targets = np.ceil(np.arange(1, n + 1) * len(cycles) / n).astype(int) - 1
remaining = set(range(len(cycles)))
for figure_number, target in enumerate(targets, start=1):
    # If a selected file has a missing channel, use the nearest usable cycle.
    for index in sorted(remaining, key=lambda i: (abs(i - target), i)):
        remaining.remove(index)
        cycle = cycles[index]
        traces = [(read_phase(cell[cycle][0]), read_phase(cell[cycle][1])) for cell in cells]
        if all(frame.notna().any().all() for pair in traces for frame in pair):
            break
    else:
        break

    fig, axes = plt.subplots(3, 1, figsize=(12, 9))
    fig.subplots_adjust(left=.16, right=.84, top=.88, bottom=.07, hspace=.60)
    for cell_number, (ax, (charge, discharge)) in enumerate(zip(axes, traces), start=1):
        t0 = charge.time.iloc[0]
        tc = charge.time - t0
        td = discharge.time - t0
        voltage_ax = ax.twinx()
        voltage_ax.spines['right'].set_visible(False)
        voltage_ax.spines['left'].set_position(('outward', 56))
        voltage_ax.yaxis.set_label_position('left')
        voltage_ax.yaxis.tick_left()
        temp_ax = ax.twinx()
        strain_ax = ax.twinx()
        strain_ax.spines['right'].set_position(('outward', 64))

        ax.plot(tc, charge.current, color='tab:blue', label='Charge current')
        ax.plot(td, discharge.current, '--', color='tab:blue', label='Discharge current')
        voltage_ax.plot(tc, charge.voltage, color='tab:purple', label='Charge voltage')
        voltage_ax.plot(td, discharge.voltage, '--', color='tab:purple', label='Discharge voltage')
        temp_ax.plot(tc, charge.temperature, color='tab:orange', label='Charge temperature')
        temp_ax.plot(td, discharge.temperature, '--', color='tab:orange', label='Discharge temperature')
        strain_ax.plot(tc, charge.strain, color='tab:green', label='Charge strain')
        strain_ax.plot(td, discharge.strain, '--', color='tab:green', label='Discharge strain')

        ax.set_title(f'Cell {cell_number}', loc='left')
        ax.set_ylabel('Current (A)', color='tab:blue')
        voltage_ax.set_ylabel('Voltage (V)', color='tab:purple')
        voltage_ax.tick_params(axis='y', colors='tab:purple')
        temp_ax.set_ylabel('Temperature (°C)', color='tab:orange')
        strain_ax.set_ylabel('Strain (µε)', color='tab:green')
        ax.grid(alpha=.25)
        if cell_number == 1:
            fig.legend(handles=ax.lines + voltage_ax.lines + temp_ax.lines + strain_ax.lines, ncol=4,
                       loc='upper center', bbox_to_anchor=(.5, .957), frameon=False)

    fig.suptitle(f'Charge and discharge · Cycle {cycle}', y=.992)
    axes[-1].set_xlabel('Time since charge start (s)')
    output = images / f'cycle_overview_{figure_number:02d}.png'
    fig.savefig(output, dpi=180)
    plt.close(fig)
    print(f'Cycle {cycle}: saved images/{output.name}')
