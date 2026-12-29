---
title: Summary
---

- A topology by itself cannot tell the chain $\mathbf{3}$ from $\mathbf{2} \times \mathbf{2}$. The order of inclusion of the prime filters can.
- A Priestley space is a compact space with a partial order in which clopen up-sets separate $x$ from $y$ when $x \not\le y$. Each one is a Boolean space (@prop:prd-hausdorff). Finite posets, $\omega + 1$ and the cubes $2^S$ are examples.
- The dual space $X(L)$ is the set of the prime filters of $L$, ordered by inclusion, with the topology of $2^L$. It is a Priestley space (@thm:prd-dual-space).
- The map $a \mapsto \widehat{a}$ is an isomorphism of $L$ onto $\operatorname{ClopUp} X(L)$. Each Priestley space $X$ is homeomorphic and order isomorphic to $X(\operatorname{ClopUp} X)$ (@thm:prd-recover). Both proofs use compactness: part 1 through @lem:prd-separate, and part 2 through the finite intersection property.
- Bounded homomorphisms $L \to M$ correspond to continuous maps $X(M) \to X(L)$ that keep the order. Injective homomorphisms give surjections, and surjective ones give order embeddings (@thm:prd-maps).
- For a finite lattice, $X(L)$ is $J(L)$ with the order reversed, and the duality gives Birkhoff's theorem (@prop:prd-finite).
- A lattice is Boolean exactly when the order of $X(L)$ is equality, and then Priestley duality is Stone duality (@prop:prd-boolean). The free bounded distributive lattice on $S$ has the dual space $2^S$ (@prop:prd-free). Filters correspond to closed up-sets (@prop:prd-filters).
- Esakia duality describes the Heyting algebras by the condition that $\mathord{\downarrow} K$ is clopen for each clopen $K$ (@thm:prd-esakia).
- The open up-sets of a Priestley space form a spectral topology, and this gives a bijection with the spectral spaces. The spectral spaces are the spectra of the commutative rings (@thm:prd-spectral, with part 3 stated).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{ClopUp} X$ | the lattice of the clopen up-sets of a Priestley space $X$ | @sec:prd-ordered-spaces |
| $e(s)$ | the set of the points $x$ of the cube with $x(s) = 1$ | @sec:prd-ordered-spaces |
| $X(L)$ | the dual space of a bounded distributive lattice $L$ | @sec:prd-dual-space |
| $\widehat{a}$ | the set of the prime filters that contain $a$ | @sec:prd-dual-space |
| $\varepsilon(x)$ | the prime filter of the clopen up-sets that contain $x$ | @sec:prd-recover |
| $h^*$ | the dual map of a bounded homomorphism $h$ | @sec:prd-maps |
| $J(L)$ | the set of the join-irreducible elements of a finite lattice $L$ | @sec:prd-maps |
| $a \to b$ | the largest $c$ with $a \wedge c \le b$, in a Heyting algebra | @sec:prd-heyting |
| $\mathord{\downarrow} K$ | the set of the points below some point of $K$ | @sec:prd-heyting |
| $V(I)$ | the set of the prime ideals that contain an ideal $I$ of a ring | @sec:prd-spectral |
