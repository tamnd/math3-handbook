---
title: Summary
---

- A lattice $\Lambda$ gives the curve $Y^2 = 4X^3 - g_2X - g_3$ through $z \mapsto (\wp(z), \wp'(z))$, and addition on $\mathbb{C}/\Lambda$ is the chord rule (@eq:ctor-collinear).
- A Weierstrass equation has the lattice with $g_2 = c_4/12$ and $g_3 = c_6/216$, and the two $j$-invariants agree. Two curves over $\mathbb{C}$ are isomorphic exactly when their lattices are homothetic (@thm:ctor-j-agree, @def:ctor-homothetic, @prop:ctor-homothetic-iso).
- Over $\mathbb{C}$, $E[n] = \tfrac1n\Lambda/\Lambda \cong (\mathbb{Z}/n\mathbb{Z})^2$, the half periods give the roots $e_i$, and for a curve over $\mathbb{Q}$ the Galois group acts on $E[n]$ through $\mathrm{GL}_2(\mathbb{Z}/n\mathbb{Z})$ (@thm:ctor-torsion, @prop:ctor-half-periods, @prop:ctor-galois-torsion).
- The periods are the integrals of the invariant differential over closed loops, and they form $\Lambda$. The real period $\Omega_E$ is an elliptic integral, computed by the AGM; for $y^2 + y = x^3 - x$ it is $5.98691729\ldots$ (@def:ctor-periods, @def:ctor-real-period, @prop:ctor-agm-period, @alg:ctor-periods).
- A real curve has a lattice fixed by conjugation. It is rectangular when $\Delta > 0$, with two real circles, and rhombic when $\Delta < 0$, with one. The piece through $O$ is a circle group (@lem:ctor-real-lattice, @thm:ctor-real-components). The elliptic logarithm inverts $\psi$ on $E(\mathbb{R})$ (@alg:ctor-wp-map).
- Holomorphic maps of tori fixing 0 are $z \mapsto \alpha z$ with $\alpha\Lambda \subseteq \Lambda'$. Multiplication by $n$ is rational of degree $n^2$ in $\wp$, and $\alpha \notin \mathbb{Z}$ with $\alpha\Lambda \subseteq \Lambda$ is an imaginary quadratic integer (@thm:ctor-maps, @prop:ctor-multiplication-n).
- $\mathbb{C}/\Lambda$ is a surface of genus one, and a curve of genus one with a $K$-point is an elliptic curve over $K$ (@def:ctor-genus-one).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\omega$ | the invariant differential dx/(2y + a_1 x + a_3) of a Weierstrass equation | @sec:ctor-periods |
| $\Lambda_E$ | the lattice of periods of an elliptic curve E over C, the integrals of the invariant differential over closed loops | @sec:ctor-periods |
| $\Omega_E$ | the real period of an elliptic curve E over R, the integral of \|omega\| over E(R) | @sec:ctor-periods |
