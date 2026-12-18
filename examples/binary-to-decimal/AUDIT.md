# Tsyss Standard 2.7 — binary encoder example
Author: Sergey Tsyss. CC BY 4.0.

Draft example based on mounting revision 048 and reconstructed netlist from archive 046. No hardware test.

- TI SN74HC165N pin mapping checked against datasheet: https://www.ti.com/lit/ds/symlink/sn74hc165.pdf
- TI TPIC6B595N pin mapping checked against figure 4-1: https://www.ti.com/lit/ds/symlink/tpic6b595.pdf . Table 4-1 has apparent SRCK typo (15 vs 13 in figure).
- Kingbright SA40-18SRWA common anode and voltage checked: https://www.kingbrightusa.com/images/catalog/SPEC/SA40-18SRWA.pdf . Pin diagram could not be retrieved visually; physical rear orientation and exact pin mapping remain unverified.
- 330 ohm segment resistor: approximately 14 mA at nominal 12 V and typical 7.2 V LED drop; verify measured current and temperature. DP unused.
- Mounting SVG reused from revision 048 with updated subtitle; no independent exhaustive geometric or connectivity audit. Nano shield terminal positions and switch contacts not independently verified. Bypass capacitors represented in schematic; confirm physical placement and wiring.
- Schematic reconstructed using named nets. Not a certified or assembly-approved drawing.
