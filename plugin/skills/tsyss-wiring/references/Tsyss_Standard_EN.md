# Tsyss Standard
**Standard for Vector Drawings of Physical Wiring in Electronic Circuits · Edition 2.7**

Author: Sergey Tsyss (Сергей Цысс). 18 December 2026.

© 2026 Sergey Tsyss. CC BY 4.0 International — https://creativecommons.org/licenses/by/4.0/

An open specification developed by the author. It is not a certified standards document. The technical text of the approved edition has been retained. Earlier names and project examples below reflect the development history. Where wording conflicts, later clarifications take precedence.

## 0. Standards and methodological basis

The 2GIS standard draws on the principles of the following documents:

### Primary documents
- GOST 2.701-2008 — Unified System for Design Documentation (ESKD). Diagrams. Categories and types. General requirements for preparation.
- GOST 2.702-2011 — ESKD. Rules for preparing electrical diagrams. Particular attention is given to connection and location diagrams (Sections 5.4 and 5.7).
- IEC 61082-1:2014 — Preparation of documents used in electrotechnology — Part 1: Rules.
- GOST IEC 61082-1-2014 — Preparation of documents used in electrotechnology — Part 1: Rules.

### Supplementary documents
- GOST 2.709-89 — ESKD. Conventional designations of conductors and contact connections of electrical elements, equipment and circuit sections in electrical diagrams.
- GOST 2.721-74 — ESKD. Graphical symbols for diagrams. General-purpose symbols.
- GOST 2.304-81 — ESKD. Lettering for technical drawings.
- IEC 60617 — Graphical symbols for diagrams.

### Rules for application
1. The approved schematic, netlist and component manufacturers’ documentation establish electrical accuracy.
2. General principles for drawing presentation, contact identification, connection notation and component placement are drawn from the standards listed above.
3. All previously approved 2GIS requirements for vector graphics, spacing, white backgrounds, routing optimization, realistic component representations and self-contained drawings remain in force as additional internal requirements.
4. If requirements conflict, explicitly identify the conflict and agree on a resolution without making arbitrary changes to the electrical topology.
5. Before issuing each revision, check electrical accuracy and graphical quality against the current 2GIS standard. If formal compliance with ESKD or IEC is required, separately verify the applicability of the standards, whether the editions are current and the specific provisions that apply.

The 2GIS standard is an internal engineering standard for clear vector wiring drawings. References to GOST and IEC indicate the methodological basis and do not establish full compliance or certification. Unless expressly stated otherwise, the numerical spacing rules and SVG requirements are specific to 2GIS. A full clause-by-clause compliance audit has yet to be conducted.

## 1. Scope
The instruction “Draw in the Tugis vector style” (2GIS, TwoGIS) invokes all requirements of this standard. The standard applies by default to the electronics of the project. It is an internal technical drawing standard and makes no claim of ESKD certification.

## 2. Drawing method
- Use only technical vector graphics in SVG format constructed from precise coordinates. Do not use artistic image generators for electronics.
- Use actual components, photographs of them, approved vector representations and manufacturers’ documentation.
- Draw connections according to the approved schematic and electrical netlist.

## 3. Electrical accuracy
- Verify all pinouts against datasheets and check package orientation and physical contacts against photographs and manufacturers’ drawings.
- Check every pin, including power, ground and unused pins, and check the decoupling capacitors.
- After every change, even a cosmetic one, verify connectivity and check for open circuits, incorrect branches and unintended short circuits.
- Visual inspection shall not replace electrical verification. Do not declare a drawing ready for assembly while checks remain incomplete.

## 4. Layout
- Provide ample space, uniform spacing, aligned components and dedicated routing channels for conductors.
- Do not restrict drawing dimensions at the expense of legibility. If space is tight, move elements farther apart instead of simply scaling the entire drawing.
- The drawn proportions of modules and packages may be changed provided that contact order, orientation and assignment are preserved.
- Leave clear space around integrated circuits (ICs), terminals, resistors and capacitors. Keep conductors clear of resistor bodies and show the leads distinctly.

## 5. Conductors
- Each conductor shall be traceable from contact to contact. Maintain the approved color coding, adequate line weight and contrast.
- Keep runs as straight as possible and use predominantly right-angle bends. Minimize crossings. Avoid all unnecessary bends, overlaps and dangling ends.
- A crossing without a dot indicates no connection. Mark an electrical branch with a junction dot. Do not use distracting crossover arcs.
- Do not replace approved physical signal connections with text labels alone. Power supply symbols may be used at a stage when full power routing has been deferred.

## 6. Typography
- Use large, clear, uniform lettering, preferably horizontal.
- Each label shall unambiguously identify its component or pin.
- Text, values and designations shall not touch conductors, leads, component bodies or other text. The minimum clear gap for external labels is half the font height (internal project rule).
- If space is insufficient, expand the layout rather than reduce the font size. Text inside a component outline is permitted in a designated area.
- Use white backgrounds with small, symmetrical margins where necessary for legibility.

## 7. Arduino, shield and IC contacts
- Place the contact name directly opposite the corresponding physical pin, never between rows of contacts.
- For a labeled contact, the visible conductor starts exactly at the outer edge of the label’s white background, along the contact centerline. For an unlabeled contact, the conductor extends to the outer edge of the contact pad. See mandatory clarification 2.5.
- The white background unambiguously associates the contact with its conductor. Draw no conductor between the pad and the background. The visible line starts exactly at the outer edge of the background. Electrical connectivity is maintained.
- The background shall not obscure adjacent conductors, branches or bends. Where necessary, lengthen horizontal runs and move vertical routing channels farther away without shifting the label relative to the contact.
- This is an agreed exception to the general prohibition on text overlapping conductors.

## 8. Quality control and revision retention
- After each change, check the entire drawing for electrical connectivity, correct pin assignments, unintended connections, text extents, clearances, overlaps and legibility.
- Use software to check geometry and connectivity, then visually inspect the entire drawing and magnified views of problem areas.
- Take account of applicable technical drawing and ESKD rules (GOST 2.701, 2.702, 2.304). Claim formal compliance only after separate verification.
- When making a local edit, preserve all other approved design decisions. Do not change components, values, pinouts or electrical topology without agreement.
- Retain the previous approved revision and identify the new revision separately. Report changes made, areas left unchecked and limitations.

## 9. Presentation of results
- A preview of the entire diagram directly in the chat is mandatory. Include enlarged details as necessary.
- Provide the original SVG vector file and a high-resolution PNG.
- Do not present a promise to redraw as a finished drawing. Do not present an unverified revision as ready for assembly.

## Pre-issue checklist
- [ ] Pinouts and orientation verified.
- [ ] Connections match the schematic.
- [ ] Checks for open circuits and unintended short circuits completed.
- [ ] No extraneous conductors or overlaps.
- [ ] Labeled supply rails start with a short segment before the first branch and a dot at the T-junction. Free ends of labeled rails have open circles. Solid dots appear only at electrical junctions.
- [ ] Labels are legible, clearances are maintained and backgrounds do not obscure adjacent nets.
- [ ] The layout provides ample space throughout.
- [ ] Approved design decisions preserved.
- [ ] Entire drawing and enlarged details visually inspected.
- [ ] Preview, SVG and PNG prepared and limitations stated.

---
Basis: rules for the 2GIS_BUSYBOARD project agreed on in the discussion. The standard is supplemented as new requirements are agreed upon.


## Addendum 16.12.2026 — minimizing routing length and complexity
A direct route is preferred. Every bend shall be justified by an obstacle or a required clearance. Unnecessary jogs, loops, overlaps and unjustified crossings are prohibited. After a change, check connectivity, endpoints and junction dots and verify that there are no short circuits. Show a preview of each revision directly in the chat.


## Addendum — three comments on revision 0.5
1. Stagger bends near resistors. When routing to the left, the right-hand conductor turns below the left-hand conductor. Mirror this arrangement when routing to the right. Do not route through component bodies or labels.
2. Maintain a clear edge-to-edge gap of at least four line widths between parallel conductors (at least five line widths center to center for equal widths). Expand the layout if space is insufficient.
3. Use a straight route between horizontally or vertically aligned contacts if it avoids components and creates no unnecessary crossings. Unjustified U-shaped detours are prohibited. Do not connect separate nets of the same color. Check all similar areas.

## Addendum — revision 0.7
Move power and ground rails away from the immediate vicinity of component bodies, leaving a clear wiring channel and keeping leads visible. Show all IC pin numbers and functional designations in contrasting dark lettering on individual white backgrounds directly opposite the corresponding pins. Backgrounds shall not cover contact pads or adjacent designations. Preserve the approved layout and electrical topology when making cosmetic changes.


### Conductor junctions
A dot is mandatory at every electrical branch (T-junction) and every connected crossing. Dots are prohibited at simple bends, rail ends and unconnected crossings. Check all junctions after each revision.

### Start of a labeled supply rail
If the first branch to a component coincides with the start of a labeled supply rail (e.g., +5 V), extend the rail a short distance in a straight line past the first branch toward the supply label. Place a junction dot at the branch to form an unambiguous T-junction. Place the voltage label near the free end of the short segment, observing the specified graphical clearances. Use an open supply circle at the free end, never a solid junction dot. This rule applies to all similarly labeled supply rails regardless of voltage or orientation. Legibility and the current spacing requirements of the standard determine the segment length. The electrical topology remains unchanged.

## Addendum — unrestricted scaling of component spacing in wiring drawings (revision 0.14)
Preserve the relative positions, sequence and orientation of the parts, modules and functional blocks in the actual device. The distances shown between them may be increased or decreased, even nonproportionally, to improve legibility, keep wiring channels clear, minimize bends and crossings and optimize routing. Observe the minimum clearances specified in the standard. Do not change the electrical topology, pinouts or agreed relative orientation. The wiring drawing need not be a scale replica of the device. Altered distances on the drawing do not represent physical mounting dimensions. Before issue, verify that changes in spacing have preserved the layout and connectivity.


### Clearance from components
Where possible, maintain a clear gap of at least 5–6 conductor widths (preferably 6) between the edge of a component or module body and a conductor passing nearby. Exceptions are the direct approach to a contact and agreed local connections over the body. Move branch junctions out of the confined area near the body. Increase mounting clearances as needed while preserving relative positions and electrical topology.

## Addendum — self-contained wiring drawings (revision 0.17)
Wherever possible, place all information needed to connect components directly on the drawing instead of in separate accompanying text. Opposite each applicable pin, indicate its number, function and required connection, e.g., VCC +5 V, /CLR +5 V, CA +12 V, GND, INH → GND, SER → GND. Maintain legibility with white backgrounds, appropriate spacing and an unambiguous association with each contact. Use local designations for common nets if full rail routing is unnecessary. Use separate notes only for information that cannot be conveyed clearly on the drawing. Before issue, check that designations are complete, consistent with the pinouts and unambiguous. This rule is mandatory for all subsequent 2GIS drawings.


### Prohibition on labels obscuring adjacent conductors
Neither text nor its white background shall overlap an adjacent conductor. A background may overlap only its own conductor. If a conflict occurs, move the label or optimize the route while preserving electrical connections and required clearances. Check the entire drawing before issue.

- Background fills are permitted only within the actual outlines of parts and modules. Decorative group backgrounds are excluded. Edit electrical drawings directly in SVG without using an image generator.

## Mandatory reservation of Arduino Nano pins

Do not assign D0 (RX), D1 (TX) or D13 (SCK, onboard LED L) to external circuits without explicit agreement from the user. Reserve D0/D1 for UART communication and firmware uploads and D13 for diagnostics. Before releasing the diagram and code, verify that these pins have no external connections or assignments. For 2GIS_BUSYBOARD: CLOCK_IN = D7, CLOCK_OUT = D6.


## Mandatory notation for positive supply rails (revision 1.4)

Show each local connection to a positive power or logic supply rail (+5 V, +12 V and other voltages) as a short straight red conductor ending in a circle with a red outline and white interior. Indicate the voltage next to the circle. Apply this convention at all applicable pins of ICs, displays and modules and at the free ends of labeled rails. The circle shall be closed. The conductor shall meet its outline without crossing the white interior. A solid dot is reserved exclusively for an electrical branch or a connected crossing. Represent GND by a short black conductor ending in a single transverse bar perpendicular to the conductor. Do not use three bars of decreasing length. Retain the GND label. Identical voltage designations refer to the same net only within the same defined rail. Distinguish independent sources by net name. Observe the approved clearances and avoid overlapping adjacent conductors and labels. This is an internal Tugis drawing rule and makes no claim that GOST or IEC mandates a particular symbol.

- [ ] All local positive supply rail symbols checked for a short conductor, a white circle with a red outline and a voltage label. Solid dots appear only at electrical junctions.

- [ ] All GND symbols have one transverse bar. Positive supply rails have an open red circle.


## Addendum — conductor length for the GND symbol (revision 1.6)

For all local GND symbols, the unobstructed straight conductor segment before the single transverse bar shall be at least as long as the width of the GND label measured in the actual font used. The rule applies in every symbol orientation. Count only the visible, unobstructed segment, excluding any portion hidden by text or a background. Maintain previously approved graphical clearances. If space is insufficient, lengthen the conductor and clear the wiring channel without changing the electrical topology.

- [ ] Unobstructed conductor length checked for all GND symbols and found to be at least the width of the GND label. Clearances to text and adjacent elements maintained.


## Mandatory prohibition on overlapping text (revision 1.7)

**Any intersection or contact between the visible boundaries of two separate text items is strictly prohibited**, including component names, pin numbers, values, notes, headings and net designations. Do not superimpose text items, partially obscure letters, digits or symbols, or cover text with the white background of another label.

The clear gap between the actual visible boundaries of adjacent text items shall be **at least half the height of the smaller of the two fonts**. This is the minimum spacing. Allow a larger margin for headings, notes and densely packed blocks. Check actual text extents, taking into account the font, size, style, alignment and SVG transformations, rather than relying solely on anchor coordinates.

If space is insufficient, **move text blocks, increase the spacing between components or clear an area of the drawing**. Do not automatically reduce the font size or conceal a conflict by masking, adding a background or clipping. Maintain an unambiguous association between the text and the corresponding element and preserve the electrical topology.

**Checks before releasing each revision:**
- [ ] All pairs of text items checked for overlap and contact using their actual extents and transformations.
- [ ] Separate text items have a minimum clear gap of half the height of the smaller font.
- [ ] No text background obscures another text item.
- [ ] Dense blocks of notes, IC names, capacitor labels and resistor values checked separately.
- [ ] Enlarged details **and** the complete SVG/PNG visually inspected after automated checks.

If the check has not been performed or violations have been found, **the drawing shall not be declared fully compliant with the standard**.


## Contact points and conductor starting points — mandatory clarification (revision 1.8)

**A component contact pad and an electrical junction dot are distinct graphical objects.** Represent a component contact by its own circle (outline and fill). Place a solid dot only at an actual junction or branch of conductors. Do not superimpose a separate solid dot, a short colored stroke or any other decorative marker on a contact pad.

1. **Conductor starting point:** The conductor shall meet the outer edge of the component contact circle precisely and start or end on its outline. It shall not pass through the pad interior, change its color or overlap the pin number. Contact with the outline is permitted only at the electrical connection point.
2. **Reading order:** Moving outward from the IC package, the contact and pin number, the functional pin label and then the outgoing conductor shall be clearly visible in sequence. The conductor shall not cross the label text. If the label has a white background, its own conductor may be hidden beneath it but shall neither obscure letters nor appear as isolated colored fragments at the contact. Preferably route the conductor from the outer edge of the label area without overlaps.
3. **Junction dots:** Solid colored dots are permitted only at electrically connected T-junctions and connected crossings. They are prohibited at bends, at individual conductor ends and on top of contact circles. Retain the open circle at the end of a local positive supply rail symbol (+5 V, +12 V) in accordance with rule 1.4. It does not indicate a branch.
4. **Text and adjacent routes:** Labels for values (including “10 kΩ”), contacts and rails, together with their backgrounds, shall maintain the approved clearances from all adjacent conductors and text. Neither text nor its background may obscure another route. If a conflict occurs, move the label or reroute the conductor without changing electrical connectivity.
5. **Scope of application:** This rule is mandatory for the Arduino Nano, all ICs, displays, connectors, toggle switches and other components, at every contact and every similar location on the drawing.

**Addition to the mandatory checklist:**
- [ ] At all contacts, conductors meet the outer edge of the pad. No colored segments, extra dots or overlaps appear inside the circles.
- [ ] The number, functional label and conductor starting point are distinguishable at each contact. Conductors do not pass through letters or numbers.
- [ ] Solid dots appear only at actual electrical junctions and are clearly distinguished from open supply circles.
- [ ] All resistor labels, particularly “10 kΩ”, checked for intersections with adjacent conductors and other text.
- [ ] Automated geometry checks and visual inspection of enlarged details performed after all edits. Electrical topology preserved.


## Revision 1.9 addendum — centering electronic components and GND symbol line weight

1. **Centering on a straight run.** Center each resistor, capacitor and other graphical symbol inserted in series along a conductor on the available straight run **between the outer edge of the pin label background (or the boundary of an unlabeled contact or preceding element) and the nearest bend**. For symmetrical components, align the component axis with the conductor centerline and maintain equal distances from the two ends of the component to the respective ends of the straight run, provided that minimum clearances and circuit requirements are met. If space is insufficient, lengthen the run or move the bend. Do not allow the component to touch the bend. The rule applies in any orientation. For parallel and transverse elements, use the geometrically corresponding axis.
2. **GND symbol transverse bar.** The thickness of the single transverse bar of the ground symbol shall be **1.5 times the width of the incoming conductor**. The unobstructed length of the incoming conductor shall be at least the width of the GND label, in accordance with revision 1.6. This is an internal Tugis convention and makes no claim that GOST/IEC specifies this dimension.
3. **Pre-release checks.** Check the centering of each graphical symbol on its straight run and the thickness of every GND transverse bar. Retain the prohibitions established in earlier revisions on intersections with text, other conductors and contact pads.


## Revision 2.0 addendum — compact capacitors and pin labels

1. **Capacitor:** The two parallel plates of a single capacitor symbol shall have a clear gap of **two line widths** between their nearest edges. For example, with a stroke width of 3 SVG units, the clear gap is 6 units and the center-to-center distance between the plates is 9 units. The plates shall be parallel and of equal length and thickness. Together they represent one capacitor, not two ground symbols.
2. **Contact and label:** Moving outward from the body, the sequence is **contact circle**, small clear gap, **functional pin label on a white background**, then outgoing conductor. **Drawing a short colored segment between the contact circle and the label is prohibited**, as is superimposing a colored line on the circle. The label unambiguously identifies the nearest contact.
3. **Preserving the circuit:** These graphical changes leave the electrical connections unchanged. When checking circuit continuity, account for the logical association “contact — label — conductor”. The break in the drawing between the circle and the label is intentional.
4. **Checks:** Check all ICs and the Arduino for colored stubs before the label background. Measure the gap between the plates of every capacitor. If overlaps are found, reroute the wiring without using a background to conceal another wire.


## Clarification 2.1 — prohibition on component symbols intersecting pin numbers

- A capacitor inside the drawn IC outline shall occupy a clear area without crossing or touching any pin number, white background or functional label. If space is insufficient, the plates may be shortened while retaining the specified gap, or the entire symbol may be moved.
- The strict order outward from the contact is contact circle — clear gap — label on a white background — outgoing conductor. A short colored stub between the circle and the label is prohibited. A white background does not justify a hidden colored stub.
- Check all contact groups on U1–U4 and the Arduino separately, as well as all four capacitors.


## Clarification 2.2 — universal contact geometry and verification

- **For all** contacts without exception (ICs, Arduino, displays, switches, connectors, rails), the sequence is contact circle → visible clear gap → label on a white background → only then the outgoing conductor. Any short colored or black connecting stroke between the circle and the label background is prohibited.
- The rule applies equally to signal, power, control and ground nets. For unlabeled contacts, draw the connection directly from the contact in accordance with the circuit diagram.
- Nonpolarized capacitor plates shall have a clear gap of **exactly twice** the main line width. Vertical connecting lines shall meet the plates without crossing pin numbers or text.
- The audit shall explicitly distinguish geometry checks, electrical verification against the netlist and verification against datasheets. Route orthogonality alone is insufficient grounds for declaring a full audit complete.


## Rule 2.3 — all electronic components without exception
For EVERY component with a body and contact pads (IC, Arduino, display, module, etc.), the sequence is contact circle — clear gap — white background bearing the label — conductor starting only beyond the outer edge of the background. Even short colored strokes between the contact circle and the label are prohibited. The rule applies to both sides and all pins, including power and GND.


## Rule 2.4 — placement of value labels and rules for display pins

1. Place the value of **each resistor** immediately beside its body, **parallel to the longitudinal axis of the body and conductor**. Use horizontal text for a horizontal resistor and vertical text for a vertical resistor (rotate the text by 90°). The label shall not intersect the resistor, wire, contact, other text or a background. Maintain a clear gap sufficient for legibility. Remote labels placed off to one side are prohibited.
2. The same rules apply to seven-segment displays as to ICs: **contact pad circle → small clear gap → pin label on a white background → outgoing conductor from the outer edge of the label**. Short colored segments between the contact pad and the label are prohibited, including at pins A–G, DP, CA and the supply pins.
3. Verification is mandatory for **each** instance of U2, U3 and U4, both rows of display contacts, all segment resistors, pull-up and pull-down resistors and input resistors. Rotating or moving text does not change the electrical topology.
4. When issuing a new revision, visually inspect enlarged views of all three displays and the Arduino separately and check for any new overlaps involving text and conductors.


## Rule 2.5 — starting point of the visible conductor and resistor centering

1. For every labeled contact without exception (Arduino, ICs, displays, modules, toggle switches, connectors, including signal, power and GND contacts), the outward sequence is contact circle → clear gap → label on a white background → visible conductor starting exactly at the outer edge of the background. No colored, black or other strokes are permitted between the contact and the background. Do not draw a hidden conductor in this gap or mask it with a white rectangle. No gap is permitted between the outer edge of the background and the start of the outgoing conductor either. Where display contacts share a white strip, the conductor starts at the outer edge of the strip opposite the corresponding contact. Numbers and functions remain unambiguously associated with their contacts.
2. For unlabeled contacts, the conductor meets the outer outline of the contact pad directly without changing its color. Do not add extraneous conductors to unused contacts. Retain only the specified +12 V connection at each common anode CA. Remove free stubs on the opposite side.
3. Center the resistor on the actual visible straight run of the conductor. If the run starts at a labeled contact, starting coordinate A is the point where the conductor centerline meets the outer edge of the white background, and endpoint B is the nearest bend. The center of the body is C = (A + B) / 2. The distances from the respective ends of the body to A and B are equal. Exclude the center of the contact circle, the clear gap and the background width from the calculation. For a straight run without a bend between two junctions or elements, use their actual boundaries (e.g., a T-junction and a supply or ground symbol).
4. The rule applies to horizontal and vertical resistors of all values, including segment resistors, pull-up and pull-down resistors and resistors in input circuits. The value label moves with the body, remains parallel to its axis and does not cross adjacent routes. If space is insufficient, lengthen the run or move the bend or branch within the same net while preserving the topology.
5. In the SVG, check the start and end coordinates of each labeled conductor and verify that the clear runs on either side of each resistor are equal in length. Visually inspect all contact groups, including power and GND contacts on both sides. The intentional absence of a visible line between a contact and its label does not constitute an open circuit.

**Precedence:** This clarification refines and, with respect to geometry, supersedes earlier wording on starting a conductor at the contact and centering relative to the pin (Sections 7, 1.8, 1.9 and subsequent sections). All other requirements remain in force.


## Addendum 2.6 — GND notation
Place the GND label of a ground symbol parallel to its bar, horizontally for a horizontal bar and vertically for a vertical bar. Retain the physical GND pin name at the contact. It does not serve as the ground symbol label. This rule applies to all ground symbols.


## Clarification for revision 2.7
Local conductors from pin labels to GND symbols shall have a uniform length sufficient for legibility and the required clearances without unnecessary extension. The symbol label is parallel to its bar. The existing prohibition on overlaps remains in force.
