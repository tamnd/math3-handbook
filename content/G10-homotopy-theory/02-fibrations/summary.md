---
title: Summary
---

- The Hopf map $\eta \colon S^3 \to S^2$ has circles as fibres and lifts homotopies, and this gives $\pi_2(S^2) \cong \mathbb{Z}$ and $\pi_n(S^3) \cong \pi_n(S^2)$ for $n \ge 3$ (@sec:fibr-opening, @cor:fibr-hopf-s2).
- A Hurewicz fibration lifts homotopies of maps from all spaces, and a Serre fibration lifts homotopies of maps from cubes. A Serre fibration lifts relative to each CW pair (@def:fibr-hurewicz-fibration, @def:fibr-serre-fibration, @prop:fibr-cw-lifting).
- A fibre bundle is a Serre fibration, and pullbacks keep each of the three kinds of map (@thm:fibr-bundle-serre, @prop:fibr-pullback) [@hatcher2002, Proposition 4.48].
- For a Serre fibration $F \to E \to B$, the map $p_* \colon \pi_n(E, F) \to \pi_n(B)$ is a bijection, and the sequence $\cdots \to \pi_n(F) \to \pi_n(E) \to \pi_n(B) \xrightarrow{\partial} \pi_{n-1}(F) \to \cdots \to \pi_0(E) \to \pi_0(B)$ is exact. Maps of fibrations give maps of the sequences (@lem:fibr-relative-iso, @thm:fibr-long-exact, @prop:fibr-les-natural).
- The quotient maps $S^{2n+1} \to \mathbb{C}P^n$ and $S^{4n+3} \to \mathbb{H}P^n$ and the octonionic map $S^{15} \to S^8$ are fibre bundles with the fibres $S^1$, $S^3$ and $S^7$ (@prop:fibr-hopf-bundles, @lem:fibr-octonions).
- The last column gives bundles $G(n) \to G(n + 1) \to S$ for $G = SO, U, SU$, and the last vector gives bundles of Stiefel manifolds. So $\pi_1(SO(n)) \cong \mathbb{Z}/2$ for $n \ge 3$, $\pi_1(U(n)) \cong \mathbb{Z}$, and $V_k(\mathbb{R}^n)$ is $(n - k - 1)$-connected (@prop:fibr-homogeneous, @prop:fibr-so3, @cor:fibr-classical-groups).
- Each map $f \colon A \to B$ is the composite of a homotopy equivalence $A \to E_f$ and a Hurewicz fibration $E_f \to B$. Its fibre is the homotopy fibre $F_f$. For a Serre fibration the inclusion of the fibre in the homotopy fibre induces bijections on all $\pi_n$ (@thm:fibr-replacement, @def:fibr-homotopy-fibre, @prop:fibr-fibre-homotopy-fibre).
- A path $\gamma$ in the base of a Hurewicz fibration gives a transport $L_\gamma$ between the fibres. It is a homotopy equivalence whose class depends only on the class of $\gamma$, and it gives the action of $\pi_1(B, b_0)$ on $[Z, F]$ and on $H_k(F)$ (@prop:fibr-transport, @def:fibr-monodromy-action).
- Pullbacks of a Hurewicz fibration along homotopic maps are fibre homotopy equivalent. So a Hurewicz fibration over a contractible base is fibre homotopy equivalent to a product (@prop:fibr-homotopic-pullbacks, @cor:fibr-contractible-base).
- The inclusion of the bottom of a mapping cylinder is a cofibration (@def:fibr-cofibration, @prop:fibr-cylinder-cofibration). The mapping cones of a based map $f$ give the Puppe sequence $A \to B \to C_f \to \Sigma A \to \Sigma B \to \cdots$, with the map $- \Sigma f$ after $q$ (@def:fibr-mapping-cone, @thm:fibr-puppe) [@may1999b, Chapter 8, Section 4].
- Based maps out of the Puppe sequence into a space $Z$ form an exact sequence, of groups from the fourth term on (@thm:fibr-cofibre-exact).
- The homotopy fibres of a based map $f$ give the fibre sequence $\cdots \to \Omega E \to \Omega B \to F_f \to E \to B$. Based maps from a space $Z$ into it form an exact sequence (@def:fibr-principal, @thm:fibr-fibre-sequence-exact) [@may1999b, Chapter 8, Section 6].
- Compare the fibre of a Serre fibration with its homotopy fibre. In degree $n \ge 2$ the connecting map $\partial$ becomes $(-1)^n$ times the map $\Omega B \to F_p$ of the fibre sequence (@prop:fibr-connecting-sign).
- The groups $SO(n)$, $U(n)$, $SU(n)$ and $Sp(n)$ are path-connected with $\pi_2 = 0$. Their groups $\pi_3$ are trivial, $\pi_3(S^3)$ or $\pi_3(S^3)^2$, except that $\pi_3(SO(n))$ for $n \ge 5$ is a quotient of $\pi_3(S^3)^2$. Their groups $\pi_i$ do not change with $n$ in the stable ranges (@prop:fibr-symplectic-bundle, @prop:fibr-low-degrees, @prop:fibr-pi3, @cor:fibr-stable-ranges).
- In an exact sequence of finitely generated abelian groups, the ranks and, for finite groups, the orders fit. The Go package `fibrations` uses this and three other rules to fill in the sequences of the bundles of the classical groups (@lem:fibr-ranks-orders, @alg:fibr-exact-solve, @ex:fibr-solver).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $g_t$ | the map $G(\cdot, t)$ of a homotopy $G$ | @sec:fibr-fibrations |
| $F \to E \to B$ | a fibre bundle with the fibre $F$, the total space $E$ and the base $B$ | @sec:fibr-fibrations |
| $f^* E$ | the pullback of $p \colon E \to B$ along $f \colon A \to B$ | @sec:fibr-fibrations |
| $\partial$ | the connecting map $\pi_n(B, b_0) \to \pi_{n-1}(F, x_0)$ of a fibration | @sec:fibr-long-exact |
| $\varphi_F$ | the restriction of a map of fibrations to the fibres | @sec:fibr-long-exact |
| $\mathbb{H}P^n$, $[z]$ | the quaternionic projective space and its points | @sec:fibr-hopf |
| $\mathbb{O}$ | the octonions | @sec:fibr-hopf |
| $V_k(\mathbb{R}^n)$ | the Stiefel manifold of orthonormal $k$-frames in $\mathbb{R}^n$ | @sec:fibr-hopf |
| $c_q$ | the rotation $x \mapsto q x \bar{q}$ of the imaginary quaternions | @sec:fibr-hopf |
| $E_f$ | the space of pairs $(a, \gamma)$ with $\gamma(0) = f(a)$ | @sec:fibr-replacement |
| $F_f$ | the homotopy fibre of $f$ | @sec:fibr-replacement |
| $P X$ | the space of paths in $X$ that start at the base point | @sec:fibr-replacement |
| $\gamma^{[t]}$ | the rest of the path $\gamma$ after the time $t$ | @sec:fibr-replacement |
| $L_\gamma$ | a transport along the path $\gamma$ | @sec:fibr-transport |
| $[\gamma] \cdot a$ | the action of $\pi_1(B, b_0)$ on the fibre | @sec:fibr-transport |
| $C A$, $[s, a]$ | the reduced cone on $A$ and its points | @sec:fibr-cofibration |
| $C_f$, $i$, $q$ | the mapping cone of $f$, the inclusion $B \to C_f$ and the map $C_f \to \Sigma A$ | @sec:fibr-cofibration |
| $\nu$, $- \Sigma g$ | the reflection of the suspension coordinate and the map $\Sigma g \circ \nu$ | @sec:fibr-cofibration |
| $X_k$, $g_k$ | the terms and the maps of the Puppe sequence or of the fibre sequence | @sec:fibr-cofibration |
| $E_\varphi$ | the principal fibration induced by $\varphi$ | @sec:fibr-fibre-sequence |
| $\pi$, $\iota$ | the maps $F_f \to E$ and $\Omega B \to F_f$ of the fibre sequence | @sec:fibr-fibre-sequence |
| $Sp(n)$ | the group of quaternionic $n \times n$ matrices $A$ with $A^* A = I$ | @sec:fibr-computing |
| $L_q$ | the left multiplication $x \mapsto q x$ by a unit quaternion | @sec:fibr-computing |
