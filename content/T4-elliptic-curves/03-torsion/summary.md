---
title: Summary
---

- A torsion point is a point of finite order. The points of order 2 have $y = 0$ (@prop:tors-order-two), and the points of order 3 are the flexes, the roots of $\psi_3$ (@prop:tors-order-three-flex).
- The division polynomials $\psi_n$ are built by a recursion (@def:tors-division-polynomial, @alg:tors-division). In characteristic 0 they vanish exactly on $E[n] \setminus \{O\}$, and $x(nP) = \phi_n/\psi_n^2$ (@prop:tors-division-recursion). Over $\mathbb{C}$, $E[n] \cong (\mathbb{Z}/n\mathbb{Z})^2$.
- On $y^2 = x^3 + ax + b$ with integer coefficients, a point of finite order has integer coordinates, and $y = 0$ or $y^2 \mid 4a^3 + 27b^2$ (@thm:tors-nagell-lutz). This gives a finite list of candidates (@alg:tors-nagell-lutz), and the torsion of $y^2 = x^3 + 1$ is $\mathbb{Z}/6\mathbb{Z}$ (@prop:tors-x3-plus-1).
- The proof uses the subgroups $E(p^k)$ of points whose $x$ has $v_p(x) \leq -2k$. In the coordinate $t = x/y$ addition is addition modulo $p^{5k}$, and $E(p)$ has no torsion, for every prime $p$, 2 included (@thm:tors-filtration).
- Reduction modulo a prime $p \nmid 2(4a^3 + 27b^2)$ is a homomorphism with kernel $E(p)$, injective on the torsion, so the torsion order divides each $\#\tilde{E}(\mathbb{F}_p)$ (@thm:tors-reduction-injective, @alg:tors-reduce). A curve has good reduction at $p$ when some equation with integer coefficients has $p \nmid \Delta$ (@def:tors-good-reduction).
- Integral points need not have finite order: $y^2 = x^3 + 17$ has sixteen integer points and trivial torsion. Siegel's theorem says that there are only finitely many integer points (@thm:tors-siegel).
- Mazur's theorem lists the fifteen possible torsion groups over $\mathbb{Q}$ (@thm:tors-mazur). The Tate normal form gives a curve for each (@prop:tors-tate-normal-form).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E(\mathbb{Q})_{\mathrm{tors}}$ | the torsion subgroup of $E(\mathbb{Q})$, its points of finite order | @sec:tors-points |
| $E[n]$ | the $n$-torsion subgroup of an elliptic curve, the points $P$ with $nP = O$ | @sec:tors-points |
| $\psi_n$ | the division polynomial $\psi_n$, zero at the points of $E[n]$ other than $O$ | @sec:tors-division |
| $\phi_n$ | the polynomial $x\psi_n^2 - \psi_{n+1}\psi_{n-1}$, the numerator of $x(nP)$ | @sec:tors-division |
| $\tilde{E}$ | the reduction modulo $p$ of a curve with integer coefficients, a curve over $\mathbb{F}_p$ | @sec:tors-reduction |
| $\tilde{P}$ | the reduction modulo $p$ of a point of $E(\mathbb{Q})$, a point of the reduced curve | @sec:tors-reduction |
