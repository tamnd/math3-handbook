---
title: Summary
---

- The Lefschetz number $L(f) = \sum_k (-1)^k \operatorname{tr} f_*$ is the alternating sum of the traces of $f_*$ on rational homology. It is an integer and a homotopy invariant, $L(\mathrm{id}) = \chi$, and a map of $S^n$ has $L(f) = 1 + (-1)^n \deg f$ (@def:lef-number, @prop:lef-homotopy-invariance, @eq:lef-sphere).
- By the Hopf trace formula, the traces of a cellular chain map give the same alternating sum as the traces on homology. So $L(f)$ is computable from cells (@thm:lef-hopf-trace, @alg:lef-number).
- A simplicial approximation $g$ to $f$ satisfies $f(\operatorname{St} v) \subseteq \operatorname{St} g(v)$ for each vertex $v$. It is homotopic to $f$ and close to it, and it exists after enough barycentric subdivisions of the domain (@def:lef-simplicial-approximation, @lem:lef-approximation-close, @thm:lef-simplicial-approximation).
- If $X$ is a retract of a finite simplicial complex and $L(f) \neq 0$, then $f$ has a fixed point. Contractible such spaces and the spaces $\mathbb{R}P^{2n}$ and $\mathbb{C}P^{2n}$ have the fixed point property, and a map of $S^n$ with $\deg f \neq (-1)^{n+1}$ has a fixed point (@thm:lef-lefschetz, @prop:lef-brouwer, @prop:lef-even-projective, @prop:lef-sphere-degree).
- A linear map $f_A$ of the torus $T^n$ has $L(f_A) = \det(I - A)$, and it has exactly $|\det(I - A)|$ fixed points when this is not $0$. The cat map has one fixed point, and $f_{A^2}$ has five (@thm:lef-torus, @prop:lef-cat-map, @alg:lef-torus).
- A map homotopic to the identity of a space with $\chi \neq 0$ has a fixed point, and each flow on such a space has a stationary point. A free action of a finite group has $L(g) = 0$ for $g \neq 1$, so only groups of order at most $2$ act freely on $S^{2n}$ (@thm:lef-euler, @cor:lef-flow, @prop:lef-free-action).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $L(f)$ | the Lefschetz number of a map $f \colon X \to X$ | @sec:lef-number |
| $\operatorname{St}$ | the open star $\operatorname{St} v$ of a vertex $v$ | @sec:lef-simplicial-approximation |
| $N(f)$ | the Nielsen number of $f$ | @sec:lef-tori |
