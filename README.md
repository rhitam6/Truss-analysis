# Truss Analysis Tool

A Python tool to find member forces in a simple symmetric truss using joint equilibrium and NumPy.

![Truss member forces](truss_forces.png)

## Problem

A symmetric truss has bottom joints A, B, C and top joint D. A downward load acts at the centre joint B. The tool calculates the force in each of the five members — AD, DC, AB, BC and BD — and shows whether each member is in tension or compression.

## Method

- The angle of the slanted members is found from `tan(theta) = height / (span / 2)`.
- Forces at each joint are resolved using sin/cos components.
- Joint equilibrium equations (`sum Fx = 0`, `sum Fy = 0`) are written as a matrix.
- The system is solved with `np.linalg.solve`.
- Sign convention: positive force = tension, negative force = compression.
- The truss is drawn with Matplotlib: red members are in compression, blue members are in tension, with the force value written on each member.

## Example run

Inputs: span = 4 m, height = 1.5 m, load = 1000 N

```
Theta = 36.87 degrees

Member forces:
AD = -833.33 N (COMPRESSION)
DC = -833.33 N (COMPRESSION)
AB = 666.67 N (TENSION)
BC = 666.67 N (TENSION)
BD = 1000.00 N (TENSION)
```

These values were verified by hand calculation using sin/cos resolving before coding: sin(theta) = 0.6 and cos(theta) = 0.8 for this geometry.

## Observations

- The slanted members carry compression, pushing the load outwards to the supports.
- The bottom chord members carry tension, holding the truss together.
- The vertical member BD carries the full centre load in tension, hanging joint B from the top joint D.
- Doubling the load doubles every member force, since the equilibrium equations are linear.

## How to run

```bash
python truss.py
```

Enter the truss span, height and centre load when asked. The diagram is saved as `truss_forces.png`.

## What I learned

- Resolving member forces into sin/cos components at a joint
- Writing joint equilibrium equations as a matrix
- Solving linear systems with `np.linalg.solve`
- Tension-positive sign convention
- Drawing a structure diagram with Matplotlib, coloured by tension/compression
