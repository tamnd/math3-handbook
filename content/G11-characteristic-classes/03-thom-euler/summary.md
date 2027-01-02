---
title: Summary
---

- A tangent field on $S^2$ has zeros, and the sum of their indices is $2$ for each field with isolated zeros. The sphere $S^3$ has three independent fields (@sec:thsm-opening). This chapter finds the class in $H^2(S^2)$ that forces the zeros.
- The class $a_k$ generates $H^k(\mathbb{R}^k, \mathbb{R}^k \setminus 0)$, and a linear map changes it by the sign of its determinant (@lem:thsm-linear). An orientation of a bundle is a choice of a generator $u_b$ for each fibre that is locally of the form $h_b^* a_k$. Equivalently, it is a family of trivializations with positive transition functions (@def:thsm-orientation, @prop:thsm-orientation-forms).
- An oriented bundle $E$ of rank $k$ has exactly one class $u_E \in H^k(E, E_0; \mathbb{Z})$ that restricts to $u_b$ on each fibre. For each commutative ring $R$ the map $\varphi(x) = \pi^* x \cup u_E$ is an isomorphism $H^i(B; R) \to H^{i+k}(E, E_0; R)$. With coefficients in $\mathbb{Z}/2$ no orientation is needed (@thm:thsm-thom). The class is natural and multiplicative on sums (@prop:thsm-thom-natural), and the cap product with $u_E$ gives the same isomorphism in homology (@prop:thsm-homology). The pair $(D(E), S(E))$ has the same cohomology (@lem:thsm-disc).
- The Euler class $e(E) \in H^k(B; \mathbb{Z})$ is the pullback of $u_E$ by the zero section (@def:thsm-euler). It is natural, and it changes its sign with the orientation. It has order at most $2$ for odd $k$, it is multiplicative on sums, and it is $0$ if $E$ has a section without zeros. Also $\varphi(e(E)) = u_E \cup u_E$ (@prop:thsm-euler).
- The Gysin sequence is an exact sequence that relates the cohomology of the sphere bundle $S(E)$ to that of $B$, with the map $x \mapsto x \cup e(E)$ (@thm:thsm-gysin). It gives the rings of $\mathbb{C}P^n$ and $\mathbb{H}P^n$ from the spheres $S^{2n+1}$ and $S^{4n+3}$, and it shows that the unit tangent bundle of $S^2$ has $H^2 \cong \mathbb{Z}/2$.
- For a closed oriented manifold $M$, the Thom class of the normal bundle of a submanifold $Z$, extended by $0$, is dual to $[Z]$ (@prop:thsm-dual-class). The zero set $Z$ of a transverse section of $E$ has $e(E) \frown [M] = i_*[Z]$. For $k = n$ the number $\langle e(E), [M] \rangle$ is the sum of the signs of the zeros (@thm:thsm-zeros). For the tangent bundle this number is $\chi(M)$ (@thm:thsm-tangent). The tautological line bundle over $\mathbb{C}P^n$ has $e(\gamma) = -h$.
- For each bundle of rank $k$ the Euler class modulo $2$ is the top Stiefel-Whitney class $w_k$ (@prop:thsm-top-class). A transverse section counts $e_2$ modulo $2$ (@lem:thsm-mod-two-zeros), and $\langle w_n(TM), [M] \rangle = \chi(M) \bmod 2$ for each closed manifold, orientable or not (@cor:thsm-top-number). Thom's identity and Wu's formula are stated, with Steenrod squares.
- An oriented bundle of rank $n \geq 2$ over a CW complex of dimension at most $n$ has a section without zeros exactly if $e(E) = 0$ (@thm:thsm-obstruction). The proof builds a section over the $(n-1)$-skeleton (@lem:thsm-cells), reads the degrees on the $n$-cells as the class $o(s)$ (@lem:thsm-local-degree, @lem:thsm-obstruction-cells), and changes the section on the $(n-1)$-cells (@lem:thsm-difference). So $TS^{2m}$ is not a sum of two bundles of positive rank (@cor:thsm-indecomposable).
- A section with finitely many zeros, not necessarily transverse, counts the Euler number by the local degrees (@prop:thsm-index). This computes the Euler numbers of the bundles over $S^2$ by clutching and of the bundles over surfaces. A short program splits the Gysin sequence of a sphere bundle over a base with free cohomology by the Smith normal form (@eq:thsm-sphere-split).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a_k$ | the generator $a \times \cdots \times a$ of $H^k(\mathbb{R}^k, \mathbb{R}^k \setminus 0)$ | @sec:thsm-orientation |
| $u_V$, $u_b$ | the orientation class of an oriented vector space $V$, and of the fibre $E_b$ | @sec:thsm-orientation |
| $E_0$ | the complement of the zero section in the total space $E$ | @sec:thsm-thom |
| $D(E)$, $S(E)$ | the disc bundle and the sphere bundle of a bundle with a metric | @sec:thsm-thom |
| $u_E$ | the Thom class of $E$ in $H^k(E, E_0)$ | @sec:thsm-thom |
| $\varphi$ | the Thom isomorphism $x \mapsto \pi^* x \cup u_E$ | @sec:thsm-thom |
| $e(E)$ | the Euler class of an oriented bundle | @sec:thsm-euler |
| $e_2(E)$ | the Euler class modulo $2$ of a bundle | @sec:thsm-euler |
| $p_!$ | the map $H^{n}(S(E)) \to H^{n-k+1}(B)$ in the Gysin sequence | @sec:thsm-gysin |
| $\nu$ | the normal bundle of a submanifold | @sec:thsm-zeros |
| $\tau_Z$ | the class in $H^k(M)$ that is dual to a submanifold $Z$ of codimension $k$ | @sec:thsm-zeros |
| $o(s)$ | the obstruction class in $H^n(X, X^{n-1})$ of a unit section $s$ over the $(n-1)$-skeleton | @sec:thsm-obstruction |
| $\epsilon_n$ | the sign $\langle a_n, I_* \iota_n \rangle$, for the generator $\iota_n$ of $H_n(D^n, S^{n-1})$ | @sec:thsm-obstruction |
| $\operatorname{ind}_z(s)$ | the index of an isolated zero $z$ of a section $s$ | @sec:thsm-computing |
| $E_f$ | the bundle over $S^2$ with the clutching map $f$ | @sec:thsm-computing |
| $C^i$ | the cokernel of $\cup e(E)$ that maps into $H^i(S(E))$ by $p^*$ | @sec:thsm-computing |
| $K^i$ | the kernel of $\cup e(E)$ that is the image of $H^i(S(E))$ under $p_!$ | @sec:thsm-computing |
