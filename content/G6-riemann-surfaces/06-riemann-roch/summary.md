---
title: Summary
---

- For an effective divisor $D$, the differentials with zero residues and poles of order at most $D(p) + 1$ form a space of dimension $\deg D + g$. The $2g$ period conditions give Riemann's inequality $l(D) \geq \deg D + 1 - g$ (@lem:rroc-second-kind, @thm:rroc-riemann-inequality).
- $H^1(D)$ is the space of the families of Laurent tails modulo the tails of meromorphic functions. When a point is added to $D$, either $l$ grows by $1$ or $h^1$ falls by $1$ (@def:rroc-laurent-tail, @def:rroc-h1, @lem:rroc-add-point).
- $h^1(0) = g$. A function with given principal parts exists exactly when the sum of the residues of $r_p \, \omega$ is $0$ for each holomorphic differential $\omega$ (@prop:rroc-h1-zero, @cor:rroc-mittag-leffler).
- Riemann-Roch, first form: $h^1(D)$ is finite, and $l(D) - h^1(D) = \deg D + 1 - g$ (@thm:rroc-first-form).
- Serre duality: by residues, the space $\Omega(D)$ of the differentials with $\operatorname{div} \omega \geq D$ is the dual of $H^1(D)$. So $h^1(D) = l(K - D)$ (@def:rroc-residue-pairing, @thm:rroc-serre-duality).
- The Riemann-Roch theorem: $l(D) - l(K - D) = \deg D + 1 - g$ for every divisor $D$ (@thm:rroc-riemann-roch).
- $l(K) = g$. If $\deg D > 2g - 2$, then $l(D) = \deg D + 1 - g$ (@prop:rroc-canonical, @prop:rroc-large-degree).
- Each compact surface of genus $0$ is biholomorphic to $\mathbb{P}^1$. Each one of genus $1$ is biholomorphic to a smooth plane cubic $y^2 = x^3 + Ax + B$ (@thm:rroc-genus-zero, @prop:rroc-genus-one-cubic).
- On a smooth plane curve of degree $d \geq 3$ all holomorphic differentials are $P \, dx/f_y$ with $\deg P \leq d - 3$. No such curve is $\mathbb{P}^1$ (@prop:rroc-plane-differentials, @prop:rroc-cubic-genus).
- Clifford's theorem: if $l(D) > 0$ and $l(K - D) > 0$, then $2(l(D) - 1) \leq \deg D$ (@prop:rroc-clifford).
- At each point there are $g$ gaps, and $n$ is a gap exactly when a holomorphic differential has the order $n - 1$ there. The weights of the Weierstrass points add up to $g^3 - g$ (@def:rroc-gap, @prop:rroc-gaps, @def:rroc-weierstrass-point, @thm:rroc-weierstrass-weight, @alg:rroc-semigroup).
- On a hyperelliptic surface the Weierstrass points are the $2g + 2$ ramification points of the map to $\mathbb{P}^1$, each of weight $g(g - 1)/2$. The Fermat quartic has $12$ Weierstrass points of weight $2$, and the Klein quartic $24$ of weight $1$ (@prop:rroc-hyperelliptic-weierstrass, @ex:rroc-fermat, @ex:rroc-klein).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $W(D)$ | for $D \geq 0$, the differentials with zero residues and poles of order at most $D(p) + 1$ at the points of $D$ | @sec:rroc-inequality |
| $r(D)$ | the rank of the periods of the differentials in $W(D)$ | @sec:rroc-inequality |
| $\mathcal{M}(X)$ | the field of the meromorphic functions on $X$ | @sec:rroc-laurent-tails |
| $\mathcal{R}$, $\mathcal{R}(D)$ | the families of germs of meromorphic functions, and those with $\operatorname{ord}_p r_p \geq -D(p)$ | @sec:rroc-laurent-tails |
| $\mathcal{T}(D)$ | the space of the Laurent tail divisors for $D$ | @sec:rroc-laurent-tails |
| $H^1(D)$, $h^1(D)$ | the first cohomology of $D$, and its dimension | @sec:rroc-laurent-tails |
| $\Omega(D)$ | the differentials with $\operatorname{div} \omega \geq D$, and $0$ | @sec:rroc-serre-duality |
| $\langle r, \omega \rangle$ | the sum of the residues of $r_p \, \omega$ | @sec:rroc-serre-duality |
| $w(p)$ | the weight of the point $p$ | @sec:rroc-weierstrass |
| $W_z$ | the Wronskian of a basis of $\Omega(X)$ in the chart $z$ | @sec:rroc-weierstrass |
