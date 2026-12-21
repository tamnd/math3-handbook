---
title: "Link: the étalé space"
---

F6 built from each sheaf a space over the base, its étalé space. This section shows that the surfaces of analytic continuation are pieces of one such space. The later chapters do not depend on it.

## The étalé space of holomorphic germs {#sec:brc-link-etale link=F6}

The holomorphic functions on the open sets of $\mathbb{C}$ form a sheaf $\mathcal{O}$. A germ at $z_0$ is a power series in $z - z_0$ with a positive radius of convergence. Its étalé space $\operatorname{Et}(\mathcal{O})$ is the set of all germs, with the map $\pi$ to $\mathbb{C}$ and the topology of @def:shv-etale. A basic open set is the set of the germs of one function $f$ on a disc $U$, and $\pi$ maps it homeomorphically onto $U$.

This space is Hausdorff. Two germs over different points are separated by $\pi$. Let $[f]_{z_0} \ne [g]_{z_0}$, with $f$ and $g$ holomorphic on a disc $U$ round $z_0$. If the basic sets of $f$ and $g$ over $U$ met, then $f$ and $g$ would agree near some point of $U$. By the identity theorem (@thm:cif-identity) they would agree on $U$, and the two germs would be equal. Since $\pi$ is a local homeomorphism, the charts $\pi$ on the basic sets make each component of $\operatorname{Et}(\mathcal{O})$ a Riemann surface. That a component has a countable base is the Poincaré-Volterra theorem, which we use without proof. On it the evaluation map $[f]_z \mapsto f(z)$ is holomorphic, since on a basic set it is $f \circ \pi$.

A path in $\operatorname{Et}(\mathcal{O})$ lies over a path in $\mathbb{C}$, and the germs along it form an analytic continuation along that path (@def:gz-continuation-path). Conversely each continuation along a path is a path of germs. So the component of a germ is the set of all its continuations, the Riemann surface of the germ in Weierstrass's sense, with $\pi$ and the evaluation map as the two functions $x$ and $y$.

For a germ of a logarithm at $1$, the continuations are the germs of the branches of $\log$ on discs in $\mathbb{C} \setminus \{ 0 \}$. The evaluation map sends the component bijectively onto $\mathbb{C}$, and $\pi$ is then $\exp$. So the component is the plane, lying over $\mathbb{C} \setminus \{ 0 \}$ by the covering map $\exp$, as F6, Section 12.7 says.

For an irreducible $F(x, y)$ as in @eq:brc-algebraic, take the germ of a root $y_j(x)$ at a point $x_0 \notin S$. Over $\mathbb{C} \setminus S$, the map $[y_j]_x \mapsto (x, y_j(x))$ identifies its continuations with the curve $X_0$ of Section 2.5. By the connectedness in @thm:brc-algebraic-function, all $n$ roots lie in one component (@fig:brc-etale). That component may contain germs over some points of $S$, where a root is holomorphic, but it misses the points where $y$ has a pole or a branch point. There $y$ is no holomorphic function of $x$, so no germ of $\mathcal{O}$ sits there. The étalé space gives $X$ minus finitely many points, and the charts $t$ of Section 2.5 fill them in.

By @thm:shv-etale-equivalence, each local homeomorphism is the étalé space of its sheaf of sections. So the covering $X \setminus f^{-1}(B) \to Y \setminus B$ of @prop:brc-covering-off-branch is the étalé space of the sheaf of its local sections, which are the local inverses of $f$.

::: figure fig:brc-etale {fig=g6-brc-etale width=0.8}
Germs of $\sqrt{z}$ over the circle $|z| = 1$. Above each point, two dots stand for the two germs; the arcs join the germs that continue each other along the circle. Going once round $0$ carries each germ to the other one, so the two sheets form one component over the punctured plane.
:::
