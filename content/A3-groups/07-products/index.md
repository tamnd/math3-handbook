---
title: Direct and semidirect products
---

Draw a triangle of arrows for a rotation $r$ of order 3, and a second triangle beside it. Join each corner of the first triangle to a corner of the second by a spoke, for an element $s$ of order 2. If the arrows of both triangles turn the same way, as on the left of @fig:sdp-opening, then $s$ commutes with $r$, and the graph is the Cayley graph of $\mathbb{Z}/3 \times \mathbb{Z}/2 \cong \mathbb{Z}/6$. If the arrows of the second triangle turn the other way, as on the right, then crossing a spoke reverses the rotation: $s r s^{-1} = r^{-1}$. The graph is the Cayley graph of $S_3$. Both groups are built from the same two pieces, $\mathbb{Z}/3$ and $\mathbb{Z}/2$, and they differ only in how the second piece acts on the first.

::: figure fig:sdp-opening {fig=a3-sdp-opening width=0.85}
Two Cayley graphs with the generators $r$, solid, and $s$, dashed. Left: $\mathbb{Z}/3 \times \mathbb{Z}/2$, in which both triangles turn the same way. Right: $S_3 \cong \mathbb{Z}/3 \rtimes \mathbb{Z}/2$, in which the outer triangle turns the other way, because $s r s^{-1} = r^{-1}$.
:::

This chapter makes the picture precise. The direct product puts two groups side by side with no interaction. The semidirect product lets one group act on the other by automorphisms, as $s$ acts on $\langle r \rangle$ by inversion. We recognise both inside a given group, by a normal subgroup and a complement. We then ask which actions give the same group, and classify the groups of order $pq$ for primes $p < q$. Not every group is built in this way: $\mathbb{Z}/4$ and the quaternion group $Q_8$ are not products of smaller subgroups, and they lead to the extension problem. The chapter ends with wreath products, which describe the symmetries of a cube in every dimension and the positions of Rubik's cube.

## Goals

After this chapter you can:

- compute in a direct product, find the order of an element, and decide whether $\mathbb{Z}/m \times \mathbb{Z}/n$ is cyclic;
- recognise a group as an internal direct product of two normal subgroups;
- multiply in a semidirect product $N \rtimes_\varphi H$, and recognise one from a normal subgroup and a complement;
- write $D_n$, $S_n$, the affine group of $\mathbb{Z}/p$ and the isometries of the plane as semidirect products;
- decide when two actions give isomorphic products, and list the groups of order $pq$;
- decide whether an extension splits, and state the Schur-Zassenhaus theorem;
- compute in a wreath product, and use it to describe the symmetries of the cube and the positions of Rubik's cube.

## Prerequisites

From F1 you need the Chinese remainder theorem (@thm:chinese-remainder) and Euler's function (@def:euler-phi). From A1 you need [[orthogonal-matrix|orthogonal matrices]] (@def:orthogonal-matrix). From Chapters 1 to 6 you need [[dihedral-group|dihedral groups]], the groups $U(n)$, [[normal-subgroup|normal subgroups]] and [[quotient-group|quotient groups]], [[automorphism|automorphisms]] and the first isomorphism theorem, Cauchy's theorem, the Sylow theorems, and the sign of a permutation.
