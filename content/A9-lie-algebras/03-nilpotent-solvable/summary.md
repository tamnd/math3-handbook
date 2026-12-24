---
title: Summary
---

- The derived series $L^{(i)}$ brackets each term with itself (@def:nsol-derived-series), and $L$ is solvable when it reaches $0$ (@def:nsol-solvable). Subalgebras, quotients and extensions of solvable algebras are solvable, and so is a sum of solvable ideals (@prop:nsol-solvable-closed). So $L$ has a largest solvable ideal $\operatorname{Rad} L$ (@prop:nsol-radical).
- The lower central series $L^i$ brackets with $L$ at each step (@def:nsol-lower-central), and $L$ is nilpotent when it reaches $0$ (@def:nsol-nilpotent). Nilpotent algebras are solvable (@prop:nsol-nilpotent-solvable), but $\mathfrak{b}_2$ is not nilpotent. A nilpotent $L \ne 0$ has $Z(L) \ne 0$ (@prop:nsol-center).
- If $x$ is a nilpotent matrix, then $\operatorname{ad} x$ is nilpotent (@lem:nsol-ad-of-nilpotent). A Lie algebra of nilpotent maps lies in $\mathfrak{n}_n$ for a suitable basis (@thm:nsol-engel-common, @cor:nsol-strict-triangular). Engel's theorem: $L$ is nilpotent exactly when every element is ad-nilpotent (@thm:nsol-engel), over every field.
- Over $\mathbb{C}$, a solvable algebra of maps has a common eigenvector (@lem:nsol-invariance, @thm:nsol-lie). So it lies in $\mathfrak{b}_n$ for a suitable basis (@cor:nsol-triangular), and $[L, L]$ is nilpotent (@cor:nsol-derived-nilpotent). Its irreducible modules of finite dimension have dimension $1$ (@cor:nsol-irreducible-one).
- Lie's theorem fails in characteristic $p$ (@prop:nsol-char-p) and over $\mathbb{R}$. The algebra $\mathfrak{sl}_2$ has a basis of nilpotent matrices and is not nilpotent.
- Over $\mathbb{C}$, the dimension of $[L, L]$ sorts the Lie algebras of dimension $3$ (@prop:nsol-dim-three).
- $L$ is semisimple when $L \ne 0$ and $\operatorname{Rad} L = 0$ (@def:nsol-semisimple). If $L$ is not solvable, then $L/\operatorname{Rad} L$ is semisimple (@prop:nsol-quotient-semisimple). Also $L$ is semisimple exactly when it has no nonzero abelian ideal (@prop:nsol-no-abelian). Levi's theorem splits off $\operatorname{Rad} L$ with a semisimple subalgebra.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L^{(i)}$ | the $i$-th term of the derived series of a Lie algebra $L$, with $L^{(0)} = L$ and $L^{(i + 1)} = [L^{(i)}, L^{(i)}]$ | @sec:nsol-solvable |
| $L^{i}$ | the $i$-th term of the lower central series of a Lie algebra $L$, with $L^0 = L$ and $L^{i+1} = [L, L^i]$ | @sec:nsol-nilpotent |
| $\operatorname{Rad} L$ | the radical of a Lie algebra $L$ of finite dimension, its largest solvable ideal | @sec:nsol-solvable |
