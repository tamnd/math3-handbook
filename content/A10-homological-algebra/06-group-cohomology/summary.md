---
title: Summary
---

- $H^n(G, A)$ and $H_n(G, A)$ are the derived functors of the invariants $A^G$ and of the coinvariants $A_G$ (@def:grco-cohomology, @def:grco-homology). They are $\operatorname{Ext}^n_{\mathbb{Z}[G]}(\mathbb{Z}, A)$ and $\operatorname{Tor}_n^{\mathbb{Z}[G]}(\mathbb{Z}, A)$. One projective resolution of $\mathbb{Z}$ computes them for all $A$.
- The bar resolution works for every group (@thm:grco-bar). It gives the cochains $G^n \to A$ with the differential @eq:grco-cochain.
- A cyclic group has cohomology of period $2$, with $A^G/NA$ in the even degrees (@thm:grco-cyclic). A free group has none above degree $1$ (@thm:grco-free).
- $H^1(G, A)$ counts the conjugacy classes of complements of $A$ in $A \rtimes G$ (@thm:grco-complements). $H^2(G, A)$ counts the extensions of $A$ by $G$ with the given action (@thm:grco-extensions).
- For a finite $G$ the order $\lvert G \rvert$ kills $H^n(G, A)$ for $n \geq 1$ (@cor:grco-annihilate). So a finite group splits over an abelian normal subgroup of coprime order and index, and the complements are conjugate (@thm:grco-schur-zassenhaus).
- $H^n(G, \operatorname{Coind}_H^GB) \cong H^n(H, B)$ (@thm:grco-shapiro). For a subgroup of finite index, $\operatorname{cor} \circ \operatorname{res} = [G : H]$ (@thm:grco-cor-res). So a class is $0$ when it is $0$ on one Sylow subgroup for each prime (@cor:grco-sylow).
- The cup product makes $H^\ast(G, R)$ a graded ring (@prop:grco-cup-rules), and $H^\ast(C_n, \mathbb{Z}) = \mathbb{Z}[t]/(nt)$ (@prop:grco-cyclic-ring).
- The cohomology of a profinite group is the colimit over its finite quotients (@thm:grco-profinite).
- For a finite Galois extension $H^1(G, L^\times) = 0$ (@thm:grco-hilbert-90), $H^n(G, L) = 0$ for $n \geq 1$ (@thm:grco-additive), and $H^2(G, L^\times) \cong \operatorname{Br}(L/k)$ (@thm:grco-brauer).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I_G$ | the augmentation ideal of the group ring of $G$ | @sec:grco-definition |
| $A^G$ | the invariants of a $G$-module $A$, the elements that $G$ fixes | @sec:grco-definition |
| $A_G$ | the coinvariants of a $G$-module $A$, its largest quotient on which $G$ fixes every element | @sec:grco-definition |
| $H^n(G, A)$ | the cohomology of a group with values in a module | @sec:grco-definition |
| $H_n(G, A)$ | the homology of a group with values in a module | @sec:grco-definition |
| $C^n(G, A)$ | the group of the cochains of degree $n$, the functions from $G^n$ to $A$ | @sec:grco-definition |
| $N$ | the norm element of a finite group, the sum of its elements | @sec:grco-cyclic |
| $\operatorname{res}$ | the restriction of a class of a group to a subgroup | @sec:grco-subgroups |
| $\operatorname{Coind}_H^G B$ | the module that is coinduced from a module $B$ over a subgroup $H$ of $G$ | @sec:grco-subgroups |
| $\operatorname{cor}$ | the corestriction from a subgroup of finite index to the group | @sec:grco-subgroups |
| $x \cup y$ | the cup product of two cochains or classes | @sec:grco-cup |
| $\operatorname{Br}(L/k)$ | the group of the Brauer classes of $k$ that $L$ splits | @sec:grco-brauer |
