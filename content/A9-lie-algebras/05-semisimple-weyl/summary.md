---
title: Summary
---

- The two parts of a derivation are derivations (@lem:ssla-derivation-parts). So in a semisimple $L$ over $\mathbb{C}$ every $x$ is $x_s + x_n$ with $\operatorname{ad} x_s$ diagonalizable, $\operatorname{ad} x_n$ nilpotent and $[x_s, x_n] = 0$ (@thm:ssla-abstract-jordan).
- The trace form $\beta_V$ of a faithful module of a semisimple algebra over $\mathbb{C}$ is nondegenerate (@prop:ssla-trace-nondegenerate). So a basis $x_i$ has a dual basis $y_i$.
- The Casimir element $\sum_i x_iy_i$ commutes with $L$ (@prop:ssla-casimir-commutes). For a faithful irreducible $V$ over $\mathbb{C}$, $c_V = \dim L/\dim V$ (@prop:ssla-casimir-scalar).
- For $\mathfrak{sl}_2$ with $\operatorname{tr}(xy)$ on $\mathbb{C}^2$, $c = ef + \tfrac12h^2 + fe$ is $\tfrac12m(m + 2)$ on $V(m)$. For $\mathfrak{sl}_3$ with $\operatorname{tr}(xy)$ on $\mathbb{C}^3$, it is $\tfrac83$ on $\mathbb{C}^3$ and $6$ on the adjoint module.
- Weyl's theorem: over $\mathbb{C}$, every submodule of a module of finite dimension of a semisimple algebra has a complement (@thm:ssla-weyl). The case of codimension $1$ uses the kernel of the Casimir element (@lem:ssla-codim-one). The general case uses $\operatorname{Hom}(V, W)$.
- If $L \subseteq \mathfrak{gl}(V)$ is semisimple over $\mathbb{C}$, it contains the parts of its elements (@prop:ssla-parts-in-l). Every representation keeps $x_s$ and $x_n$ (@thm:ssla-preserve-jordan).
- In every module of finite dimension over $\mathbb{C}$, the element $h$ of a triple $e, h, f$ has integer eigenvalues (@cor:ssla-integer-eigenvalues).
- Every derivation from a semisimple $L$ to a module of finite dimension over $\mathbb{C}$ is $x \mapsto xv$ for a vector $v$ (@prop:ssla-whitehead).
- Weyl's theorem fails for algebras that are not semisimple, in characteristic $p$, and in infinite dimension (@ex:ssla-no-complement, @ex:ssla-char-p, @ex:ssla-infinite).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $x_s$ | the semisimple part of an element $x$ of a semisimple Lie algebra | @sec:ssla-jordan |
| $x_n$ | the nilpotent part of an element $x$ of a semisimple Lie algebra | @sec:ssla-jordan |
| $c_\beta$ | the Casimir element of a nondegenerate symmetric invariant form $\beta$ on a Lie algebra, the sum of $x_i y_i$ over dual bases | @sec:ssla-casimir |
| $c_V$ | the Casimir element of the trace form of a faithful module $V$ | @sec:ssla-casimir |
