---
title: Summary
---

- The complements of the bases of a matroid $M$ are the bases of the dual matroid $M^{*}$, with the rank $r^{*}(A) = \lvert A \rvert - r(E) + r(E \setminus A)$, and $M^{**} = M$ (@thm:mdm-dual).
- The cocircuits, the circuits of $M^{*}$, are the minimal sets that meet every base and the complements of the hyperplanes (@prop:mdm-cocircuits). In a graph they are the bonds (@prop:mdm-bonds), and a connected plane graph has $M(G^{*}) = M(G)^{*}$ (@prop:mdm-plane-dual).
- Deletion $M \setminus T$ and contraction $M / T$ are swapped by duality, they commute, and each minor is $M / C \setminus D$ (@prop:mdm-minors). The flats of $M / e$ form the interval of the flats above $\operatorname{cl}(\{e\})$ (@prop:mdm-contraction-flats).
- A graph is planar exactly when the dual of its cycle matroid is graphic (@thm:mdm-planar).
- Each representable matroid has a matrix $(I_r \mid D)$ (@prop:mdm-standard-form), and $(-D^{\mathsf{T}} \mid I_{n-r})$ represents the dual; minors stay representable (@prop:mdm-representable-dual). $U_{2,k}$ is representable over a field with $q$ elements exactly when $k \le q + 1$ (@prop:mdm-line).
- A matroid is binary exactly when each circuit meets each cocircuit in an even number of elements, and exactly when it has no minor isomorphic to $U_{2,4}$ (@thm:mdm-binary). Graphic and cographic matroids are regular.
- $F_7$ is representable over a field exactly when $1 + 1 = 0$ in it, and $F_7^-$ exactly when $1 + 1 \neq 0$ (@prop:mdm-fano). Representable matroids obey Ingleton's inequality (@lem:mdm-ingleton), and $V_8$ breaks it with 16 against 15, so it is representable over no field (@thm:mdm-vamos).
- The components of a matroid are the classes of the relation "in a common circuit". $M$ and $M^{*}$ have the same components (@prop:mdm-components). A connected matroid keeps $M \setminus e$ or $M / e$ connected (@thm:mdm-connected), and for a graph with at least 3 vertices, without loops and without isolated vertices, $M(G)$ is connected exactly when $G$ is 2-connected (@prop:mdm-graph-connected).
- The excluded minors are known for the binary, ternary, regular and graphic matroids and over $\mathbb{F}_4$. Rota's conjecture says that each finite field has a finite list; a proof was announced in 2014 (@sec:mdm-frontier).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $G^{*}$, $e^{*}$ | the dual graph of a plane graph $G$ (from D3), and the edge of $G^{*}$ that crosses the edge $e$ | @sec:mdm-opening |
| $M^{*}$ | the dual of the matroid $M$; not the dual poset $P^{*}$ of Chapters 2, 3 and 5 or the dual lattice $L^{*}$ of Chapter 6 | @sec:mdm-dual |
| $r^{*}$ | the rank function of $M^{*}$ | @sec:mdm-dual |
| $c(A)$ | the number of components of the graph $(V, A)$ | @sec:mdm-dual |
| $M \setminus T$ | the deletion of $T$ from $M$, the restriction of $M$ to $E \setminus T$ | @sec:mdm-minors |
| $M / T$ | the contraction of $T$ in $M$, with the rank $r(A \cup T) - r(T)$ | @sec:mdm-minors |
| $G \setminus e$, $G / e$ | the graph without the edge $e$, and the graph with $e$ shrunk to a point | @sec:mdm-minors |
| $\delta(v)$ | the set of the edges at the vertex $v$ | @exr:mdm-whitney |
| $L(M)$ | the lattice of flats of $M$ | @sec:mdm-minors |
| $(I_r \mid D)$ | a matrix whose first $r$ columns form the identity matrix | @sec:mdm-representations |
| $A^{*}$ | a matrix whose rows form a basis of the null space of $A$; it represents $M[A]^{*}$ | @sec:mdm-representations |
| $C^{*}(b, B)$ | the fundamental cocircuit of $b \in B$ for a base $B$ | @sec:mdm-binary |
| $N_B$ | the matrix over $\mathbb{F}_2$ of the fundamental circuits of a base $B$ | @sec:mdm-binary |
| $U_X$ | the span of the vectors of the elements of a set $X$ | @sec:mdm-fano-vamos |
| $x \sim y$ | $x = y$, or some circuit contains $x$ and $y$ | @sec:mdm-connected |
| $M_1 \oplus M_2$ | the direct sum of $M_1$ and $M_2$ | @sec:mdm-connected |
| $\lambda(P)$ | $r(P) + r(E \setminus P) - r(E)$, which is $0$ exactly when $P$ is a union of components | @sec:mdm-connected |
| $F_7^{*}$ | the dual of the Fano matroid | @sec:mdm-frontier |
| $o(n)$ | a quantity $f(n)$ with $f(n)/n \to 0$ as $n \to \infty$ | @sec:mdm-frontier |
