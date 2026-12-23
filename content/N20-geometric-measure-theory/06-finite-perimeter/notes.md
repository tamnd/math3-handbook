---
title: Notes
---

## History

Caccioppoli proposed in 1952 to define the area of the boundary of a general set by approximation [@caccioppoli1952]. De Giorgi gave a definition with the mollified function of the set and developed the theory in 1954 [@degiorgi1954]. He proved the structure of the reduced boundary in 1955. Because of this work a set of locally finite perimeter is also called a *Caccioppoli set*.

Federer proved the coarea formula for Lipschitz maps in 1959 [@federer1959]. Fleming and Rishel proved it for functions of bounded variation in 1960 [@flemingrishel1960]. The theorem of @sec:fper-gauss-green on the essential boundary is due to Federer, and his book has a complete account [@federer1969].

In 1992 Rudin, Osher and Fatemi used the total variation to remove noise from images [@rudinosherfatemi1992]. A function that jumps along an edge has a finite variation, so the method can keep edges. @exr:fper-rof is the simplest case. Boykov and Kolmogorov used minimum cuts with many neighbors for curves and surfaces of least area in 2003 [@boykovkolmogorov2003].

## Where it goes

Chapter 7 finds the best constant in @eq:fper-isoperimetric, and it is the constant of the ball. In Section 8.5 a set of finite perimeter becomes a current of dimension $n$, and $D1_E$ becomes its boundary. Later chapters ask how smooth a set of least perimeter is.

N33 uses sets of finite perimeter for free boundaries. The maximum flows of @alg:fper-min-cut are a topic of D12, and C6 treats images.

## Other books

[@maggi2012] is a course on sets of finite perimeter with many variational problems. [@ambrosiofuscopallara2000] treats all functions of bounded variation, also those with vector values. [@evansgariepy2015] has a short account next to the area and coarea formulas. [@giusti1984] goes from the definition to the regularity of minimal surfaces.

The library Mathlib [@mathlib2026] has the variation of a function on the line as `eVariationOn`, vector measures, and the divergence theorem on boxes. We did not find sets of finite perimeter or a reduced boundary there.
