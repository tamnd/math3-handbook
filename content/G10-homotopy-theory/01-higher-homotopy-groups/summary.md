---
title: Summary
---

- The Hopf map $\eta \colon S^3 \to S^2$ is zero on reduced homology, but it is not homotopic to a constant map (@sec:hhgp-opening).
- $\pi_n(X, x_0)$ is the set of classes of maps $(I^n, \partial I^n) \to (X, x_0)$, and also the set of based classes of maps $(S^n, s_0) \to (X, x_0)$ (@def:hhgp-homotopy-group, @lem:hhgp-cube-sphere). It is a group for $n \ge 1$ and abelian for $n \ge 2$, and based maps induce homomorphisms (@prop:hhgp-abelian, @prop:hhgp-induced).
- $\pi_i(S^n)$ has one element for $i < n$, and the degree maps $\pi_n(S^n)$ onto $\mathbb{Z}$ (@prop:hhgp-spheres).
- A path $\gamma$ from $x_0$ to $x_1$ gives an isomorphism $\beta_\gamma \colon \pi_n(X, x_1) \to \pi_n(X, x_0)$ that depends only on the class of $\gamma$. So $\pi_1$ acts on $\pi_n$, and for $n = 1$ the action is conjugation (@prop:hhgp-change-basepoint). A homotopy equivalence induces isomorphisms on all $\pi_n$ (@prop:hhgp-homotopy-invariance).
- For a CW complex $Z$ and a path-connected $X$, the free classes $[Z, X]$ are the orbits of $\pi_1(X, x_0)$ on the based classes $[Z, X]_*$ (@prop:hhgp-free-classes).
- $\pi_n$ takes products to products, and a covering induces isomorphisms on $\pi_n$ for $n \ge 2$ (@prop:hhgp-product, @prop:hhgp-covering). So $\pi_n(S^1) = \pi_n(T^2) = 0$ and $\pi_n(\mathbb{R}P^m) \cong \pi_n(S^m)$ for $n \ge 2$, and $\mathbb{R}P^2$ is not an abelian space (@ex:hhgp-circle-torus-rp, @ex:hhgp-rp2-action).
- The degrees on the spheres of the universal cover map $\pi_2(S^1 \vee S^2)$ onto $\mathbb{Z}[t, t^{-1}]$ (@ex:hhgp-wedge-pi2).
- The relative groups $\pi_n(X, A, x_0)$ satisfy the compression criterion and fit into the long exact sequence of a pair (@def:hhgp-relative, @prop:hhgp-compression-criterion, @thm:hhgp-pair-sequence).
- $[\Sigma X, Y]_* \cong [X, \Omega Y]_*$ and $\pi_n(\Omega X) \cong \pi_{n+1}(X)$ (@thm:hhgp-suspension-loop, @cor:hhgp-loop-shift). For a CW complex, the reduced and the unreduced suspension have the same homotopy type (@prop:hhgp-reduced-unreduced).
- In an H-space, $\pi_1$ acts as the identity on based classes, and the sum of $\pi_n$ is the product by $\mu$ (@prop:hhgp-h-space-action, @lem:hhgp-eckmann-hilton, @cor:hhgp-h-space-sum).
- $S^k \wedge S^l \cong S^{k+l}$, and the attaching map of the top cell of $S^k \times S^l$ gives the Whitehead product $[\alpha, \beta] \in \pi_{k+l-1}(X)$ (@prop:hhgp-smash-spheres, @def:hhgp-whitehead-product).
- The Hopf invariant $H \colon \pi_{2n-1}(S^n) \to \mathbb{Z}$ is a homomorphism, and $H([\iota_n, \iota_n]) = \pm 2$ for even $n$. So $\pi_{2n-1}(S^n)$ has a summand $\mathbb{Z}$ (@prop:hhgp-hopf-homomorphism, @prop:hhgp-whitehead-hopf, @cor:hhgp-z-summand). The map $(z, w) \mapsto [z^a : w^b]$ has the Hopf invariant $ab$ (@lem:hhgp-hopf-composite, @ex:hhgp-hopf-ab).
- The degree of a simplicial map of spheres is a signed count of the preimages of one simplex (@prop:hhgp-simplicial-degree). The Go package `degrees` computes it, and it computes the linking number of two fibres (@alg:hhgp-simplicial-degree, @alg:hhgp-linking).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $I^n$, $\partial I^n$ | the unit cube and its boundary | @sec:hhgp-groups |
| $\pi_n(X, x_0)$ | the $n$-th homotopy group of $X$ at $x_0$ | @sec:hhgp-groups |
| $f + g$ | the sum of two maps of $I^n$ along the first coordinate | @sec:hhgp-groups |
| $\varphi_n$, $s_0$ | the fixed map $I^n \to S^n$ and the base point of $S^n$ | @sec:hhgp-groups |
| $\iota_n$ | the class of the identity in $\pi_n(S^n, s_0)$ | @sec:hhgp-groups |
| $\varphi_*$ | the homomorphism that a based map $\varphi$ induces | @sec:hhgp-groups |
| $\beta_\gamma$ | the change of base point along a path $\gamma$ | @sec:hhgp-basepoint |
| $\gamma \cdot a$ | the action of $[\gamma] \in \pi_1(X, x_0)$ on $a \in \pi_n(X, x_0)$ | @sec:hhgp-basepoint |
| $[Z, X]_*$ | the based homotopy classes of based maps $Z \to X$ | @sec:hhgp-basepoint |
| $J^{n-1}$ | the closure of the faces of $I^n$ other than $s_n = 0$ | @sec:hhgp-relative |
| $\pi_n(X, A, x_0)$ | the $n$-th relative homotopy group | @sec:hhgp-relative |
| $\Omega X$ | the loop space of $X$ at its base point | @sec:hhgp-loops |
| $\Sigma X$, $t \wedge x$ | the reduced suspension of $X$ and its points | @sec:hhgp-loops |
| $E$ | the suspension homomorphism $\pi_i(X) \to \pi_{i+1}(\Sigma X)$ | @sec:hhgp-loops |
| $f \odot g$ | the product of two maps into an H-space by $\mu$ | @sec:hhgp-h-spaces |
| $X \wedge Y$, $x \wedge y$ | the smash product of $X$ and $Y$ and its points | @sec:hhgp-whitehead-product |
| $[\alpha, \beta]$ | the Whitehead product of two homotopy classes | @sec:hhgp-whitehead-product |
| $H(f)$ | the Hopf invariant with a sign of a map $(I^{2n-1}, \partial I^{2n-1}) \to (S^n, s_0)$ | @sec:hhgp-whitehead-product |
| $g_{a,b}$ | the map $(z, w) \mapsto [z^a : w^b]$ from $S^3$ to $S^2$ | @sec:hhgp-whitehead-product |
