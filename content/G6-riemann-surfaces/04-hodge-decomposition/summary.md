---
title: Summary
---

- A harmonic differential is a closed $1$-form $\omega$ with $\star \omega$ closed. Locally it is $du$ with $u$ harmonic, and it is $\alpha + \bar\beta$ with $\alpha$ and $\beta$ holomorphic. On a torus the harmonic differentials are the $a \, dx + b \, dy$ (@def:hodg-harmonic-differential, @prop:hodg-harmonic-local, @prop:hodg-harmonic-split, @prop:hodg-torus).
- $L^2(X)$ is the completion of the smooth $1$-forms with compact support. In a complete inner product space each closed subspace has an orthogonal complement (@def:hodg-square-integrable, @lem:hodg-embed, @thm:hodg-projection).
- Weyl's lemma: an element of $L^2(X)$ that is orthogonal to all $df$ and $\star df$ is a smooth harmonic differential. The proof averages over small discs (@thm:hodg-weyl, @prop:hodg-smooth-parts).
- On any Riemann surface a smooth form of finite norm is $h + df + \star dg$ with orthogonal parts. On a compact surface each closed form is a unique harmonic differential plus an exact form, and this differential has the least norm in its class (@thm:hodg-decomposition, @prop:hodg-closed-split).
- On a compact surface of genus $g$, $\dim \mathcal{H}(X) = 2g$ and $\dim \Omega(X) = g$. A form $\eta$ of type $(0, 1)$ is $\bar\partial f$ if and only if $\int_X \eta \wedge \omega = 0$ for all $\omega \in \Omega(X)$ (@thm:hodg-dimension, @cor:hodg-dbar, @alg:hodg-discrete-hodge).
- For each point $p$ and $n \ge 1$ there is a differential of the second kind with the principal part $dz/z^{n+1}$ at $p$ and no other pole. For $p \ne q$ there is a differential of the third kind with simple poles at $p$ and $q$ only, with the residues $1$ and $-1$ (@thm:hodg-singularities, @def:hodg-second-kind, @def:hodg-third-kind).
- On a compact surface of genus $g$ the functions with poles of order at most $n_i$ at $p_i$ have at least the dimension $\sum n_i + 1 - g$. So there is a function whose only pole is $p$, of order at most $g + 1$. Meromorphic functions separate points and give charts (@thm:hodg-functions-exist, @prop:hodg-separate).
- Dirichlet's principle: a harmonic function on the disc that is smooth up to the boundary has the least energy among the smooth functions with its boundary values (@prop:hodg-dirichlet-principle, @alg:hodg-relax).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $H^1(X; \mathbb{C})$ | the closed complex $1$-forms modulo the exact ones | @sec:hodg-harmonic |
| $A^1_c(X)$ | the smooth complex $1$-forms with compact support | @sec:hodg-l2 |
| $L^2(X)$ | the completion of $A^1_c(X)$, the square integrable $1$-forms | @sec:hodg-l2 |
| $C^\infty_c(X)$ | the smooth complex functions with compact support | @sec:hodg-l2 |
| $E$ | the closure of the forms $df$ with $f \in C^\infty_c(X)$ | @sec:hodg-l2 |
| $E^\star$ | the closure of the forms $\star df$ with $f \in C^\infty_c(X)$ | @sec:hodg-l2 |
| $\mathcal{H}(X)$ | the space of the harmonic differentials of finite norm | @sec:hodg-l2 |
| $\rho_\varepsilon$ | a radial weight on the disc of radius $\varepsilon$ with integral $1$ | @sec:hodg-weyl |
| $E(u)$ | the Dirichlet energy of $u$ | @sec:hodg-functions |
