---
title: Summary
---

- The blow-up of a point replaces the point by the set of the directions at it. For the plane it has two charts, $(x, y_1) \mapsto (x, xy_1)$ and $(x_1, y) \mapsto (x_1y, y)$ (@def:blw-plane, @def:blw-variety).
- At a smooth point of a surface the blow-up is again smooth, and $E$ is isomorphic to $\mathbb{P}^1$ (@prop:blw-local).
- The strict transform of $f$ is $f_1 = f(x, xy_1)/x^m$. It meets $E$ in the directions of the tangent lines (@prop:blw-strict).
- For $X \subseteq \mathbb{A}^n$ the exceptional set consists of the lines of the tangent cone. The cone uses the lowest parts of all elements of $I(X)$ (@thm:blw-tangent-cone).
- Finitely many blow-ups make a plane curve without repeated factors smooth, in every characteristic. Each step lowers $\delta$ by $m(m - 1)/2$ (@thm:blw-resolution). If $\operatorname{char} k \ne 2$, the type $A_n$ becomes $A_{n - 2}$ (@prop:blw-double).
- If $F$ and $G$ have no common component through $p$, then $i_p(F, G) = \sum_q m_q(F)m_q(G)$ over $p$ and its infinitely near points (@thm:blw-noether).
- In characteristic $0$ an irreducible curve of degree $d$ has the geometric genus $(d - 1)(d - 2)/2 - \sum_q m_q(m_q - 1)/2$ (@thm:blw-genus).
- The quadratic Cremona transformation is three blow-ups followed by three contractions (@prop:blw-cremona). A quadric blown up at one point is a plane blown up at two points (@prop:blw-quadric).
- A morphism of surfaces that looks like a chart of the blow-up near the fibre, and is bijective onto the directions, is a blow-up (@prop:blw-recognise).
- On a plane blown up at $r$ points two curves without common components have $dd' - \sum_i m_im_i'$ common points, counted with multiplicity (@thm:blw-classes).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\widetilde{X}$, $\sigma$ | the blow-up of a variety $X$ at a point, and its map onto $X$ | @sec:blw-point |
| $E$, $E_i$ | the exceptional curve of a blow-up, and the one over $p_i$ | @sec:blw-point |
| $\widetilde{C}$ | the strict transform of a curve $C$ | @sec:blw-strict |
| $C_0X$ | the tangent cone of $X$ at $0$ | @sec:blw-strict |
| $f_*$ | the lowest part of $f$ at the origin | @sec:blw-strict |
| $\delta(p)$ | the dimension of $\mathcal{O}'/\mathcal{O}$ for the local ring $\mathcal{O}$ of a curve at $p$ and its integral closure $\mathcal{O}'$ | @sec:blw-resolution |
| $m_q(F)$ | the multiplicity of $F$ at an infinitely near point $q$ | @sec:blw-noether |
| $(d; m_1, \dots, m_r)$ | the class of a curve on the plane blown up at $r$ points | @sec:blw-classes |
