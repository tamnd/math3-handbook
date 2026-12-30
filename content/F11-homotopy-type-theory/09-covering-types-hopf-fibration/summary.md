---
title: Summary
---

- A covering of a type is a family of sets over it (@def:hfib-covering). Over a pointed $0$-connected type, the coverings are the sets with an action of $\pi_1$: transport gives the action, and a set quotient gives the inverse (@thm:hfib-coverings). Paths of sets with structure are equivalences that keep the structure (@lem:hfib-action-paths).
- The universal covering $a \mapsto \lVert a_0 = a \rVert_0$ has a $1$-connected total space. For each covering with a chosen point over $a_0$, exactly one map from the universal covering to it sends $\lvert \mathrm{refl} \rvert_0$ to that point. The universal covering corresponds to $\pi_1$ acting on itself (@prop:hfib-universal). Small coverings of the circle and the figure eight are counted by conjugacy classes and by Burnside (@ex:hfib-circle-three, @ex:hfib-figure-eight-three).
- A pointed map $f : E \to B$ with fiber $F$ gives the fiber sequence $\Omega B \to F \to E \to B$, and the fiber of each map is the type before it (@def:hfib-fibre-sequence, @prop:hfib-fibre-of-fibre).
- The groups $\pi_k(F)$, $\pi_k(E)$ and $\pi_k(B)$ form a long exact sequence with the connecting maps $\partial_k$ (@thm:hfib-long-exact). In degree $0$ a pointed map with a trivial kernel need not be injective (@pit:hfib-degree-zero). An $n$-connected map gives bijections on $\pi_k$ for $k \le n$ and a surjection on $\pi_{n+1}$ (@prop:hfib-connected-map).
- An H-space is a pointed type with a product with a unit on both sides (@def:hfib-h-space). On a $0$-connected H-space each translation is an equivalence (@prop:hfib-translations). The circle is an H-space, by a loop at each point (@prop:hfib-circle-h-space).
- The Hopf construction on an H-space $A$ whose translations are equivalences is a family over $\Sigma A$ with fiber $A$. Its total space is $A * A$ (@thm:hfib-hopf-construction). On $\mathbf{2}$ with the exclusive or it gives the double cover of the circle (@ex:hfib-xor).
- On the circle it gives the Hopf fibration $S^1 \to S^3 \to S^2$ of types (@thm:hfib-hopf). Its long exact sequence gives $\pi_2(S^2) \cong \mathbb{Z}$, and $\pi_k(S^2) \cong \pi_k(S^3)$ for $k \ge 3$ (@cor:hfib-sphere-groups).
- The classical map $(z, w) \mapsto (2 z \bar w, |z|^2 - |w|^2)$ has circles as fibers, and two fibers link once. Its Hopf invariant is $\pm 1$ in Volume G5. A finite model or a numerical sum shows an example and proves no theorem (@sec:hfib-classical).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\mathcal{U}_i^{\leq n}$ | the type of $n$-types of the universe $\mathcal{U}_i$; this chapter uses $n = 0$, the sets | @sec:hfib-coverings |
| $\mathrm{Cov}(A)$ | the type of coverings of $A$, the families $A \to \mathcal{U}_i^{\leq 0}$ | @sec:hfib-coverings |
| $\mathrm{Act}(G)$ | the type of sets with an action of the group $G$ | @sec:hfib-coverings |
| $g \cdot x$ | the action of $g$ on $x$ | @sec:hfib-coverings |
| $\delta$ | the map $\Omega(B, b_0) \to \mathrm{fib}_f(b_0)$, $q \mapsto (e_0, f_0 \bullet q)$ | @sec:hfib-fibres |
| $\pi_k(X)$, $\pi_k(g)$ | for $k \ge 0$, the pointed set $\lVert \Omega^k(X) \rVert_0$ and the map of a pointed map $g$ | @sec:hfib-long-exact |
| $\partial_k$ | the connecting map $\pi_k(\delta) : \pi_{k+1}(B) \to \pi_k(F)$ | @sec:hfib-long-exact |
| $\theta_k$ | the equivalence from $\Omega^k$ of a fiber to the fiber of $\Omega^k$ of the map | @sec:hfib-long-exact |
| $\mu$ | the product of an H-space | @sec:hfib-h-spaces |
| $H$ | the family of the Hopf construction over $\Sigma A$ | @sec:hfib-hopf-construction |
| $E$, $p$ | the total space of the Hopf fibration and its projection to $S^2$ | @sec:hfib-hopf |
| $h$ | the classical map $S^3 \to S^2$ of Hopf | @sec:hfib-classical |
