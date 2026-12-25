---
title: Summary
---

- The character table is the square matrix of the values $\chi_i(g_j)$, with the irreducible characters as rows and the classes as columns (@def:ctab-table).
- The columns are orthogonal too: $\sum_\chi \chi(g)\overline{\chi(h)}$ is $|C_G(g)|$ when $g$ and $h$ are conjugate and $0$ otherwise. So the table gives the class sizes, and one missing row follows from the others (@thm:ctab-column-orthogonality).
- The kernel $\ker\chi = \{g : \chi(g) = \chi(1)\}$ is read from the row, and the normal subgroups are the intersections of kernels. The table shows whether $G$ is simple (@prop:ctab-kernel, @thm:ctab-normal-subgroups, @cor:ctab-simple).
- The center is where $|\chi(g)| = \chi(1)$ for all $\chi$, and $G'$ is the intersection of the kernels of the linear characters (@prop:ctab-centre, @prop:ctab-derived).
- The characters of $G$ with $N$ in the kernel are the lifts of the characters of $G/N$ (@prop:ctab-lift).
- The tables of $G \times H$ are the products of the tables, and $D_4$ and $Q_8$ have the same table (@prop:ctab-direct-product, @prop:ctab-d4-q8).
- The table of $A_5$ has the entries $\varphi = (1 + \sqrt{5})/2$ and $1 - \varphi$, and it shows again that $A_5$ is simple (@thm:ctab-a5).
- The class constants $a_{ijk}$ count the solutions of $xy = g_k$ in two classes, and the table gives them. There are $k|G|$ commuting pairs (@thm:ctab-class-constants, @prop:ctab-commuting-pairs).
- The class matrices commute, and their common eigenvectors give the rows. Dixon's method works modulo a prime $p \equiv 1 \pmod e$ and recovers the exact values (@alg:ctab-dixon, @alg:ctab-check).
- The table does not give the orders of the elements or the power maps, and $D_4$ and $Q_8$ show it (@sec:ctab-limits).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $U_{\chi C}$ | the weighted table, $\chi(g_C)$ times the square root of the size of $C$ over the order of $G$, a unitary matrix | @sec:ctab-columns |
| $\ker\chi$ | the kernel of a character $\chi$, the elements $g$ with $\chi(g) = \chi(1)$ | @sec:ctab-kernels |
| $\tilde{\chi}$ | the lift $\psi$ composed with $G \to G/N$ of a character $\psi$ of $G/N$ | @sec:ctab-kernels |
| $\varphi$ | the golden ratio $(1 + \sqrt{5})/2$ | @sec:ctab-small |
| $a_{ijk}$ | the class constant, the coefficient of $z_k$ in $z_i z_j$ | @sec:ctab-class-algebra |
