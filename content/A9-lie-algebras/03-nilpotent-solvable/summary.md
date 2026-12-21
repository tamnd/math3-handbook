---
title: Summary
---

- The derived series $L^{(i)}$ of a Lie algebra $L$ starts at $L$, and each term is the span of the brackets of the term before (@def:nsol-derived-series). The algebra $L$ is solvable when the series reaches $0$ (@def:nsol-solvable). The algebra $\mathfrak{b}_n$ is solvable, and $\mathfrak{sl}_2$ is not.
- Subalgebras, quotients and extensions of solvable algebras are solvable, and so is the sum of two solvable ideals (@prop:nsol-solvable-closed). So every algebra of finite dimension has a largest solvable ideal, the radical $\operatorname{Rad} L$ (@prop:nsol-radical).
- The lower central series $L^i$ brackets with $L$ at each step (@def:nsol-lower-central), and $L$ is nilpotent when it reaches $0$ (@def:nsol-nilpotent). Nilpotent algebras are solvable (@prop:nsol-nilpotent-solvable), and $\mathfrak{b}_2$ is solvable but not nilpotent. A nilpotent algebra $L \ne 0$ has $Z(L) \ne 0$, and $L$ is nilpotent when $L/Z(L)$ is (@prop:nsol-center).
- If $x$ is a nilpotent matrix, then $\operatorname{ad} x$ is nilpotent (@lem:nsol-ad-of-nilpotent).
- A Lie algebra of nilpotent maps of $V \ne 0$ kills a common nonzero vector (@thm:nsol-engel-common), so it lies in $\mathfrak{n}_n$ for a suitable basis (@cor:nsol-strict-triangular). Engel's theorem: $L$ is nilpotent exactly when every element is ad-nilpotent (@thm:nsol-engel). This holds over every field.
- Over $\mathbb{C}$, a solvable algebra of maps of $V \ne 0$ has a common eigenvector (@thm:nsol-lie), by the invariance lemma (@lem:nsol-invariance). So it lies in $\mathfrak{b}_n$ for a suitable basis (@cor:nsol-triangular), $[L, L]$ is nilpotent (@cor:nsol-derived-nilpotent), and its irreducible modules of finite dimension have dimension $1$ (@cor:nsol-irreducible-one).
- In characteristic $p$, the shift and the diagonal map of $k^p$ span a solvable algebra with no common eigenvector (@prop:nsol-char-p). Over $\mathbb{R}$ the rotations have no eigenvector. The algebra $\mathfrak{sl}_2$ has a basis of nilpotent matrices and is not nilpotent.
- Over $\mathbb{C}$, every Lie algebra of dimension $3$ is abelian, the Heisenberg algebra, the sum of the algebra with $[x, y] = y$ and a line, one of the algebras with $\dim [L, L] = 2$, or $\mathfrak{sl}_2$ (@prop:nsol-dim-three).
- A semisimple Lie algebra is one with $L \ne 0$ and $\operatorname{Rad} L = 0$ (@def:nsol-semisimple). The quotient $L/\operatorname{Rad} L$ is semisimple when $L$ is not solvable (@prop:nsol-quotient-semisimple), and $L$ is semisimple exactly when it has no nonzero abelian ideal (@prop:nsol-no-abelian). Levi's theorem splits $L$ into $\operatorname{Rad} L$ and a semisimple subalgebra.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L^{(i)}$ | the i-th term of the derived series of a Lie algebra L, with L^(0) = L and L^(i+1) = [L^(i), L^(i)] | @sec:nsol-solvable |
| $L^{i}$ | the i-th term of the lower central series of a Lie algebra L, with L^0 = L and L^{i+1} = [L, L^i] | @sec:nsol-nilpotent |
| $\operatorname{Rad} L$ | the radical of a Lie algebra L of finite dimension, its largest solvable ideal | @sec:nsol-solvable |
