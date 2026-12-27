---
title: The Levi problem
---

Chapter 3 says what a domain of holomorphy is, and Chapter 4 finds a condition that each one satisfies: pseudoconvexity. This condition speaks about second derivatives of real functions. Is it sufficient? The answer is yes, and the proof must produce holomorphic functions on $\Omega$ from a real function. It is the thick arrow of @fig:lvpb-implications.

::: figure fig:lvpb-implications {fig=n15-lvpb-implications width=0.8}
The proof as a circle, with the sections that contain the steps. Only the thick arrow uses the $\bar\partial$-equation. The Levi condition needs a boundary of class $C^2$.
:::

The tool is the solution of $\bar\partial u = f$ with a weight. Take a compact set $K$ in a pseudoconvex $\Omega$ and a point $a$ that a plurisubharmonic function separates from $K$. We cut off the constant 1 near $a$ and correct the error. If the weight has a pole at $a$ and is large where the error is, the result is $F \in \mathcal{O}(\Omega)$ with
$$ F(a) = 1 \qquad \text{and} \qquad \lvert F \rvert \le \varepsilon \text{ on } K . $$ {#eq:lvpb-goal}
From this one lemma the solution follows in a few lines.

The same three steps solve other problems of the same type: approximation, extension from a hyperplane, and functions with given poles or given values. For given zeros the topology of $\Omega$ can stop us, and we shall see an example.

## Goals

After this chapter you can:

- make a holomorphic function with the value 1 at a point that is small on a compact set, and say in which order the constants are chosen;
- prove that domains of holomorphy, holomorphically convex sets and pseudoconvex sets are the same;
- decide which compact sets of the plane are polynomially convex, and approximate functions on them;
- solve the first Cousin problem with a partition of unity and one equation $\bar\partial u = f$;
- find the topological obstacle in the second Cousin problem.

## Prerequisites

From the earlier chapters of this book we use:

- Chapter 1: @thm:hsev-taylor, @thm:hsev-identity, @prop:hsev-dbar and @eq:hsev-l2-bound;
- Chapter 2: @thm:hart-figure, @thm:hart-laurent, @cor:hart-isolated and @prop:hart-punctured;
- Chapter 3: @def:dhol-domain, @lem:dhol-boundary, @def:dhol-hull, @thm:dhol-cartan-thullen, @prop:dhol-operations, @thm:dhol-reinhardt and @def:dhol-polynomial with Section 3.8;
- Chapter 4: @prop:plsh-operations, @prop:plsh-calculus, @thm:plsh-holomorphy, @cor:plsh-local, @prop:plsh-hartogs-domain, @thm:plsh-exhaustion, @cor:plsh-hull, @thm:plsh-levi and @thm:plsh-tube;
- Chapter 5: above all @thm:dbar-smooth and @lem:dbar-vanish, and step 2 in the proof of @thm:dbar-hormander.

Some exercises use @prop:plsh-narasimhan, @lem:plsh-strong, @cor:dbar-degenerate, @cor:dbar-local and @lem:dbar-weyl.

G4 gives smooth partitions of unity, @thm:pou-partition-exists. From N6 we use @thm:mct-monotone and polar coordinates, @thm:cvar-polar.

As before, $\mathcal{O}(\Omega)$ is the set of the holomorphic functions on $\Omega$, $\lambda$ is the Lebesgue measure and $\Delta$ the unit disc. The program is in `examples/N15/levi-problem/`.
