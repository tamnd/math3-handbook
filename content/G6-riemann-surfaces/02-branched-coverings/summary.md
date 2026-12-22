---
title: Summary
---

- Near each point a nonconstant holomorphic map is $z \mapsto z^{e_p}$. The multiplicities over each point of a compact target add to the degree, which multiplies under composition. A rational function in lowest terms has degree $\max(\deg p, \deg q)$, and a function with one simple pole makes the surface $\mathbb{P}^1$ (@def:brc-multiplicity, @thm:brc-degree, @prop:brc-rational-degree, @cor:brc-simple-pole).
- A branched covering is a covering map off its finite set of branch points. Its monodromy permutes a fibre, and the cycle type round a branch point lists the multiplicities over it. The local monodromies round all branch points of $\mathbb{P}^1$ have product $1$ and generate a transitive group (@prop:brc-covering-off-branch, @def:brc-monodromy, @prop:brc-monodromy-product, @alg:brc-monodromy).
- The Riemann-Hurwitz formula $2g - 2 = n (2h - 2) + \sum_p (e_p - 1)$ follows from a lifted triangulation. It gives genus $\lceil N/2 \rceil - 1$ to $y^2 = h(x)$ with $\deg h = N$ (@thm:brc-riemann-hurwitz, @prop:brc-hyperelliptic-genus, @alg:brc-genus).
- An irreducible $F(x, y) = 0$ defines a compact Riemann surface on which $x$ and $y$ are meromorphic, by continuation over the good points and charts $t$ with $t^k = x - s$ at the punctures. A smooth plane curve of degree $d$ is connected, of genus $(d - 1)(d - 2)/2$ (@thm:brc-algebraic-function, @eq:brc-puiseux, @prop:brc-plane-curve-genus).
- Each transitive action of $\pi_1(\mathbb{P}^1 \setminus B)$ on $n$ points is the monodromy of a unique branched covering of degree $n$ (@thm:brc-existence).
- A finite group $G$ of automorphisms has cyclic stabilizers, $X / G$ is a Riemann surface, and $2g - 2 = |G| (2h - 2 + \sum_i (1 - 1/m_i))$. For $g \ge 2$ this gives $|G| \le 84 (g - 1)$, reached by the Klein quartic with $168$ automorphisms (@lem:brc-stabilizer-cyclic, @thm:brc-quotient, @thm:brc-hurwitz-bound, @prop:brc-klein-automorphisms).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $e_p$ | the multiplicity of a holomorphic map at $p$ | @sec:brc-degree |
| $\deg(f)$ | the degree of a nonconstant holomorphic map of compact surfaces | @sec:brc-degree |
| $\rho$ | the monodromy representation of a branched covering | @sec:brc-coverings |
| $\sigma_i$ | the local monodromy round the branch point $b_i$ | @sec:brc-coverings |
| $X/G$ | the orbit space of a group $G$ acting on $X$ | @sec:brc-quotients |
| $G_x$ | the stabilizer of a point $x$, the elements $g$ with $g \cdot x = x$ | @sec:brc-quotients |
| $m_i$ | the order of the stabilizers over the branch point $y_i$ of $X \to X / G$ | @sec:brc-quotients |
