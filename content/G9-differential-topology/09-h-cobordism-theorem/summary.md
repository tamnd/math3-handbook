---
title: Summary
---

- An h-cobordism is a compact manifold $W$ with $\partial W = V \sqcup V'$ such that both inclusions are homotopy equivalences (@def:hcob-h-cobordism). For simply connected $W$, $V$ and $V'$ the condition $H_*(W, V) = 0$ is enough (@prop:hcob-homology-form).
- The h-cobordism theorem: if in addition $\dim W \geq 6$, then $W$ is diffeomorphic to $V \times [0, 1]$ (@thm:hcob-h-cobordism).
- A $\lambda$-handle and a $(\lambda+1)$-handle cancel if the attaching sphere of the second meets the belt sphere of the first in one point, transversally. The framing does not matter (@thm:hcob-first-cancellation, @cor:hcob-remove-pair).
- Two intersection points with opposite signs disappear if there is a Whitney disc between them. The disc exists for dimension at least $5$ if a loop is contractible, and the signs give the frame on it (@lem:hcob-disc-exists, @lem:hcob-frame, @thm:hcob-whitney-trick).
- So an intersection number $\pm 1$ is enough for a cancellation if $2 \leq \lambda \leq n - 4$, $n \geq 6$ and $V$ is simply connected (@thm:hcob-second-cancellation).
- In a simply connected $W$ of dimension at least $5$ we can trade each 1-handle for a 3-handle (@prop:hcob-index-0-1). The reason is that homotopic circles are isotopic in dimension at least $4$ (@lem:hcob-circles).
- Slides and changes of orientation realize each integral matrix with determinant $\pm 1$ as a change of basis (@lem:hcob-elementary, @thm:hcob-basis).
- A compact manifold of dimension $n \geq 6$ with the homology of a point is a disc if it and its boundary are simply connected (@thm:hcob-disc).
- A homotopy sphere of dimension $n \geq 6$ consists of two discs with a gluing map, a diffeomorphism of $S^{n-1}$. So it is homeomorphic to $S^n$, but not always diffeomorphic to it (@thm:hcob-poincare).
- Closed simply connected manifolds of dimension at least $5$ are h-cobordant exactly if they are diffeomorphic (@cor:hcob-diffeomorphic).
- With other fundamental groups the torsion in $\operatorname{Wh}(\pi)$ is the obstruction (@thm:hcob-s-cobordism). For $\dim W = 5$ the theorem holds for homeomorphisms and fails for diffeomorphisms (@thm:hcob-freedman-donaldson).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $V \sqcup V'$ | the lower and the upper boundary of a cobordism $W$ | @sec:hcob-statement |
| $C$, $C'$ | the two arcs from $p$ to $q$ that bound a Whitney disc | @sec:hcob-whitney |
| $D^n \cup_\varphi D^n$ | two discs that are glued by a diffeomorphism of their boundary | @sec:hcob-spheres |
| $\mathbb{Z}[\pi]$ | the group ring of the fundamental group | @sec:hcob-limits |
| $\operatorname{Wh}(\pi)$ | the Whitehead group of the fundamental group | @sec:hcob-limits |
| $\tau(W, V)$ | the torsion of an h-cobordism | @sec:hcob-limits |
