---
title: Summary
---

- The intersection number $i_p(F, G)$ is the dimension of the local ring of the plane at $p$ modulo $F$ and $G$ (@def:bzt-number). It is finite exactly when no common component passes through $p$ (@prop:bzt-finite).
- Seven rules determine it, and they are an algorithm (@thm:bzt-rules, @alg:bzt-number).
- At a smooth point of $F$ it is the order of $G$ (@prop:bzt-order). In general $i_p(F, G) \ge m_p(F)\,m_p(G)$, with equality exactly when there is no common tangent (@prop:bzt-multiplicities).
- Two curves of degrees $d$ and $e$ without a common component have $\sum_p i_p(F, G) = de$ (@thm:bzt-bezout). The resultant collects the numbers on the lines through one point (@prop:bzt-resultant).
- Smooth curves are irreducible (@cor:bzt-smooth-irreducible). An irreducible curve of degree $d$ has $\sum_p \frac{1}{2}m_p(m_p - 1) \le \frac{1}{2}(d - 1)(d - 2)$ (@prop:bzt-singular-bound).
- In characteristic $0$ a smooth curve of degree $d \ge 2$ has $3d(d - 2)$ flexes, counted with multiplicity (@cor:bzt-flexes).
- A form $H$ is $AF + BG$ exactly when it lies in the ideal of $F$ and $G$ at each common point (@thm:bzt-noether). For smooth points of $F$ this is an inequality of numbers (@cor:bzt-noether-smooth).
- If two cubics meet in nine different points, each cubic through eight of them passes through the ninth (@thm:bzt-cayley-bacharach).
- The Hilbert polynomial $P_X$ has the degree $\dim X$ and the leading coefficient $\deg X/(\dim X)!$ (@prop:bzt-hilbert-dimension, @def:bzt-degree).
- A form of degree $e$ that is not $0$ on an irreducible $X$ cuts it in components whose degrees, with multiplicity, add up to $e \cdot \deg X$ (@thm:bzt-hypersurface). A general linear section of dimension $0$ has $\deg X$ points (@prop:bzt-linear-section).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $(F, G)_p$ | the ideal of $F$ and $G$ in the local ring $\mathcal{O}_p$ of the plane | @sec:bzt-number |
| $i_p(F, G)$, $i_p(f, g)$ | the intersection number at $p$ | @sec:bzt-number |
| $S_m$, $A_m$ | the parts of degree $m$ of $S$ and of $S/(F, G)$ | @sec:bzt-theorem |
| $\operatorname{Res}_y(F, G)$ | the resultant with respect to $y$ | @sec:bzt-theorem |
| $P_X$ | the Hilbert polynomial of $X$ | @sec:bzt-degree |
| $\deg X$ | the degree of $X$ | @sec:bzt-degree |
| $M(-a)$ | the graded module $M$ with the degrees moved by $a$ | @sec:bzt-degree |
| $i_Z(X, F)$ | the multiplicity of the component $Z$ of $X \cap V(F)$ | @sec:bzt-degree |
