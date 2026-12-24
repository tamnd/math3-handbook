---
title: Summary
---

- An exotic sphere is a smooth manifold that is homeomorphic and not diffeomorphic to $S^n$ (@def:exot-exotic-sphere). There is none for $n \leq 3$.
- $M_{h,j}$ is a bundle over $S^4$ with fibre $S^3$. Its two halves are glued by $v \mapsto u^hvu^j$ with quaternions (@def:exot-milnor-bundle). It is a homotopy sphere exactly if $h + j = \pm 1$ (@prop:exot-homology-sphere), and $M_{1,0} \cong S^7$ (@ex:exot-hopf).
- For $h + j = 1$ the function $\operatorname{Re}(v)/\sqrt{1 + |u|^2}$ has two critical points, both nondegenerate. So $M_{h,j}$ is homeomorphic to $S^7$ (@thm:exot-topological-sphere).
- From outside we take Pontryagin classes and the equation $45\sigma = 7p_2 - p_1^2$ for closed smooth 8-manifolds (@thm:exot-pontryagin-facts). They give $p_1(E_{h,j}) = 2(h - j)\iota$ (@prop:exot-p1-bundle).
- If two 8-manifolds are glued along a homology 7-sphere, then $\sigma$ and $p_1^2$ of the result are differences (@lem:exot-signature-gluing). So $\ell(M) = 2p_1^2[W] - \sigma(W)$ modulo $7$ depends only on the oriented manifold $M = \partial W$ (@thm:exot-milnor-invariant).
- $\ell(M_{h,j}) = k^2 - 1$ with $k = h - j$. If this is not $0$, then $M_{h,j}$ is an exotic sphere (@thm:exot-seven-spheres). The first example is $M_{2,-1}$, where $p_2$ would be $81/7$ (@ex:exot-first-sphere).
- Plumbing glues two disc bundles over a square, with base and fibre exchanged (@def:exot-plumbing). Eight copies of the disc bundle of $TS^4$ along $E_8$ give a manifold with $p_1 = 0$ and $\sigma = 8$, and its boundary is an exotic sphere (@prop:exot-e8-plumbing).
- The oriented homotopy spheres of dimension $n \geq 3$ up to h-cobordism form a commutative group $\Theta_n$ with the connected sum. For $n \geq 5$ its elements are the diffeomorphism classes (@def:exot-theta, @thm:exot-group).
- For $n \geq 6$ each homotopy sphere is a twisted sphere $\Sigma_\varphi$. It is standard exactly if $\varphi$ extends to a diffeomorphism of the disc (@prop:exot-twisted). So there are diffeomorphisms of $S^6$ that do not extend to $D^7$ (@cor:exot-diffeomorphism-s6).
- $\Theta_n$ is finite for $n \geq 4$. Bernoulli numbers give the order of the subgroup $bP_{4k}$ (@thm:exot-kervaire-milnor). In dimension $7$ the group is cyclic of order $28$, and $\mu$ tells its elements apart (@thm:exot-eells-kuiper). $16$ of the $28$ classes are bundles $M_{h,1-h}$ (@ex:exot-sixteen).
- In odd dimensions only $S^1$, $S^3$, $S^5$ and $S^{61}$ have one smooth structure (@thm:exot-wang-xu). For $S^4$ the question is open.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $E_{h,j}$ | the vector bundle over $S^4$ with the gluing map $v \mapsto u^hvu^j$ | @sec:exot-bundles |
| $W_{h,j}$ | its disc bundle, a compact 8-manifold | @sec:exot-bundles |
| $M_{h,j}$ | the boundary of $W_{h,j}$, Milnor's sphere bundle | @sec:exot-bundles |
| $k$ | the odd number $h - j$ for $h + j = 1$ | @sec:exot-bundles |
| $p_1$, $p_2$ | the first two Pontryagin classes of a vector bundle | @sec:exot-invariant |
| $J$ | the isomorphism from $H^4(W, \partial W)$ to $H^4(W)$ | @sec:exot-invariant |
| $p_1^2[W]$ | the square of $p_1(TW)$ as an integer | @sec:exot-invariant |
| $\ell(M)$ | Milnor's invariant modulo $7$ | @sec:exot-invariant |
| $\Sigma_E$ | the boundary of the $E_8$ plumbing | @sec:exot-plumbing |
| $\Theta_n$ | the group of homotopy spheres of dimension $n$ | @sec:exot-group |
| $\Sigma_\varphi$ | two discs glued by the diffeomorphism $\varphi$ | @sec:exot-group |
| $bP_{n+1}$ | the classes in $\Theta_n$ that bound a parallelizable manifold | @sec:exot-table |
| $\mu(\Sigma)$ | the number of Eells and Kuiper | @sec:exot-table |
