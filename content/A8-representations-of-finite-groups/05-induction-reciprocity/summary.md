---
title: Summary
---

- Restriction keeps the space and forgets the elements outside $H$, and $\langle \operatorname{Res}\chi, \operatorname{Res}\chi \rangle_H \le [G : H]$ for irreducible $\chi$ (@def:indr-restriction, Section 5.1).
- The induced representation has block monomial matrices, and its character is $\operatorname{Ind}\psi(g) = \frac{1}{|H|}\sum_x \psi^{\circ}(x^{-1}gx)$, or $\frac{|G|}{|H||C|}\sum_{h \in C \cap H}\psi(h)$ on a class $C$ (@thm:indr-induced-character).
- Frobenius reciprocity: $\langle \operatorname{Ind}\psi, \varphi \rangle_G = \langle \psi, \operatorname{Res}\varphi \rangle_H$ (@thm:indr-frobenius-reciprocity). So $\operatorname{Ind}(\psi \cdot \operatorname{Res}\varphi) = \operatorname{Ind}\psi \cdot \varphi$, and each irreducible $\chi$ lies in some $\operatorname{Ind}\psi$ (@prop:indr-push-pull, @cor:indr-constituent).
- A permutation character is $\operatorname{Ind}_H^G 1$, its norm is the rank, and $\pi - 1$ is irreducible exactly for doubly transitive actions (@prop:indr-rank, @thm:indr-doubly-transitive).
- Induction from abelian subgroups bounds degrees by the index and gives the tables of $A_4$, $S_4$, $D_n$ and $F_{20}$ (@prop:indr-abelian-subgroup).
- Each character is a rational combination of characters induced from cyclic subgroups (@thm:indr-artin), and an integer combination of characters induced from elementary subgroups (@thm:indr-brauer).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{Res}^G_H$ | restriction from $G$ to a subgroup $H$, of a representation or of a class function | @sec:indr-opening |
| $\operatorname{Ind}_H^G$ | induction from a subgroup $H$ to $G$, of a representation or of a class function | @sec:indr-induced |
| $\psi^{\circ}$ | the function $\psi$ on $H$ extended to $G$ by 0 outside $H$ | @sec:indr-induced |
| $\pi$ | the permutation character of an action of $G$ on a finite set, $\pi(g)$ the number of points that $g$ fixes | @sec:indr-permutation |
