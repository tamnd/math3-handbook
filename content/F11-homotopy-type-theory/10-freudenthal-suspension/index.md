---
title: "The Freudenthal suspension theorem"
---

The suspension of a pointed type $X$ has a loop for each point of $X$. The loop starts at the north pole, goes down the meridian of the point, and comes back up the meridian of the base point. The theorem of Freudenthal says that this map $X \to \Omega \Sigma X$ is close to an equivalence when $X$ is highly connected. If $X$ is $n$-connected, the map is $2n$-connected, so it keeps the homotopy groups up to about twice the connectivity. For the spheres this gives $\pi_k(S^n) \cong \pi_{k+1}(S^{n+1})$ for $k \le 2n - 2$, and so $\pi_n(S^n) \cong \mathbb{Z}$ for every $n \ge 1$. @fig:freu-table shows the pattern in the known groups that the theorem explains.

::: figure fig:freu-table {fig=f11-freu-table width=0.85}
The groups $\pi_k(S^n)$ for $1 \le k \le 8$ and $1 \le n \le 6$. Below the diagonal $k = n$ all groups are $0$. Each diagonal stripe holds one stem $k - n$. The shaded places satisfy $k \le 2n - 2$, and there the group is isomorphic to the next group down the stripe, when the table has it.
:::

## Goals

After this chapter you can:

- define the suspension unit map $\sigma$ and state the Freudenthal suspension theorem for types;
- extend a map that is given on the two axes of a product of connected types, and say how truncated its values must be;
- build a family of codes over the paths of a suspension with univalence and suspension induction;
- prove that $\sigma$ is $2n$-connected for an $n$-connected type;
- compute the range in which $\pi_k(S^n) \to \pi_{k+1}(S^{n+1})$ is an isomorphism, and prove $\pi_n(S^n) \cong \mathbb{Z}$ and $\pi_3(S^2) \cong \mathbb{Z}$;
- tell which groups in the table of homotopy groups of spheres this book proves for types and which it cites.

## Prerequisites

You need Chapter 2: [[pointed-type|pointed types]], [[loop-space-of-type|loop spaces]] (@def:pths-loops), transport in families of paths (@thm:pths-transport-paths) and paths in a $\Sigma$-type (@thm:pths-sigma-paths). You need Chapter 3: the [[homotopy-fibre-of-map|homotopy fiber of a map]] and fiberwise equivalences (@thm:eqvt-total). You need Chapter 4: the [[univalence-axiom|univalence axiom]] and transport along $\mathrm{ua}$ (@lem:uafe-transport-ua). You need Chapter 6: the [[suspension-type|suspension]], the [[sphere-type|spheres]], the map of @thm:hits-suspension-loops and paths over in a family of functions (@lem:hits-over-functions). You need Chapter 7: [[connected-type|connected types]], [[connected-map|connected maps]] and induction along a connected map (@thm:trnc-connected-induction, @lem:trnc-precompose). You need Chapter 8: the [[homotopy-group-of-type|homotopy groups of a type]] (@prop:scir-groups) and the loops of the circle (@thm:scir-loops). You need Chapter 9: the [[long-exact-sequence-of-types|long exact sequence]], connected maps on homotopy groups (@prop:hfib-connected-map) and the [[hopf-fibration-type|Hopf fibration]] (@cor:hfib-sphere-groups).
