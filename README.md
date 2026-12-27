# Chopper-Stabilised Zero-Drift Op-Amp in SkyWater 130 nm

A 1.8 V **chopper op-amp** with full-custom layout, packaged as a **Tiny Tapeout 1x2 analog tile**
(161.00 x 225.76 µm). The architecture follows Texas Instruments' OPA333 family (Burt and Zhang, IEEE JSSC, Dec. 2006):
chopping moves the amplifier's offset and 1/f noise up in frequency, and a switched-capacitor notch removes the ripple.

![Layout](docs/layout.png)

## Results

All results are **simulations of the schematic**. The chip has not been measured.

| | |
|---|---|
| **Input offset, chopping off** | σ = 4.7 mV (20 Monte Carlo runs) |
| **Input offset, chopping and notch on** | σ = 0.64 mV, worst run 1.14 mV |
| **DC gain** | 109.2 dB nominal; 94.9 to 112.0 dB over 45 process, voltage and temperature corners |
| **Unity-gain frequency** | 46 kHz nominal |
| **Bias current** | 18 to 20 µA |
| **Layout checks** | Magic and KLayout DRC 0, Netgen LVS "Circuits match uniquely", antenna 0 |

## How it works

![Op-amp core](docs/chopamp.png)

- **Stage 1:** folded cascode with three choppers: at the inputs, the folding nodes and the current mirror.
- **Stage 2:** PMOS common source with a 4.7 pF Miller capacitor.
- **Ripple notch:** two hold capacitors take turns sampling where the chopping ripple crosses its average.
- **Clock generator:** divides an 8 MHz clock by 16 for 500 kHz chopping, with a selectable sample phase.

Digital inputs switch chopping and the notch on and off, so the effect of each can be measured on one chip.
Pins, test steps and external parts are in [docs/info.md](docs/info.md).

## Folders

| Folder | Contents |
|---|---|
| `gds/`, `lef/`, `src/`, `info.yaml` | Tiny Tapeout files: layout, pin abstract, Verilog stub and project information |
| `docs/` | Datasheet page and pictures |
| `source/xschem/` | Schematics and the Python scripts that generate them |
| `source/magic/` | Layout cells and layout generator scripts |
| `source/sim/` | ngspice decks, Monte Carlo and corner results |
| `source/checks/` | DRC and LVS reports, extracted netlists |

The layout scripts are included for reference; some helper modules they import are not in this repository.

## Check it yourself

Needs Magic, Netgen, xschem, ngspice and the sky130A PDK.

```
cd source/checks
netgen -batch lvs "tt_um_fabx_chopamp_extracted.spice tt_um_fabx_chopamp" "tt_lvs.spice tt_um_fabx_chopamp" \
  $PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl lvs.out
```

The simulation decks use `/usr/local/share/pdk/sky130A`; change it to your PDK path.

## Limitations

- The remaining offset (0.64 mV) is well above a commercial zero-drift part, and its main cause is still unknown.
- Parasitic extraction covers capacitance only, not wire resistance.
- The output stage is weak (5 µA), so loads should be at least 100 kΩ.

## Team

Team chipverse, RV College of Engineering, Bengaluru: Sree Harsha M S and Vaishnavi B.

Standard cells are from the open-source SkyWater sky130 PDK (Apache 2.0). Not affiliated with Texas Instruments.
