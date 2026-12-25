# Shared by the four methods

**Who:** to decide  
**Deadline:** to decide  
**Status:** not started

## What goes here

What B1, B2, B3 and MedFuzz must all use, so the comparison is fair:

- the five CT changes: dose, slice thickness, kernel, HU shift, pose
- the validity check
- the failure rule: the lesion splits or vanishes, compared with the clean prediction
- the call counter: 300 model calls per scan

## Done when

The four methods import from this folder and nobody has a private copy.
