---
title: Summary
---

- A short exact sequence of chain complexes gives a long exact sequence in homology. The connecting homomorphism lifts a cycle, takes its boundary and pulls it back, and the sequence is natural (@thm:exc-long-exact, @eq:exc-connecting).
- In a map of two exact rows of five groups, if the four outer maps are isomorphisms, so is the middle one (@prop:exc-five-lemma).
- The relative homology $H_n(X, A)$ is the homology of $C_\bullet(X) / C_\bullet(A)$. Each pair and each triple has a long exact sequence, and $H_n(X, A) = 0$ when $A \to X$ is a homotopy equivalence (@def:exc-relative, @prop:exc-pair-sequence).
- Excision: if the closure of $Z$ lies in the interior of $A$, then $H_n(X \setminus Z, A \setminus Z) \cong H_n(X, A)$. The proof subdivides simplices barycentrically until each piece is small, and chains of small simplices have the same homology as all chains (@thm:exc-excision, @def:exc-subdivision, @lem:exc-diameter, @prop:exc-small-chains).
- For a good pair, $H_n(X, A) \cong \tilde{H}_n(X / A)$. With it, simplicial and singular homology agree, for spaces and for pairs (@def:exc-good-pair, @prop:exc-good-pair-quotient, @lem:exc-simplex-pair, @thm:shom-simplicial-singular, @prop:exc-simplicial-singular).
- The suspension shifts reduced homology by one, and $\tilde{H}_k(S^n)$ is $\mathbb{Z}$ for $k = n$ and $0$ otherwise. So $D^n$ does not retract onto $S^{n-1}$, each map $D^n \to D^n$ has a fixed point, and open sets of $\mathbb{R}^m$ and $\mathbb{R}^n$ are not homeomorphic for $m \ne n$ (@prop:exc-suspension, @thm:exc-spheres, @cor:exc-brouwer, @cor:exc-invariance-dimension).
- If the interiors of $A$ and $B$ cover $X$, the Mayer-Vietoris sequence in homology links $H_n(A \cap B)$, $H_n(A) \oplus H_n(B)$ and $H_n(X)$. It gives $H_n(M_g) \cong \mathbb{Z}, \mathbb{Z}^{2g}, \mathbb{Z}$ and $H_n(N_h) \cong \mathbb{Z}, \mathbb{Z}^{h-1} \oplus \mathbb{Z}/2, 0$, the homology of wedge sums, and the homology of $S^1$ for the four point circle (@thm:exc-mayer-vietoris, @eq:exc-two-cell, @eq:exc-wedge).
- Over $\mathbb{Q}$, the Betti numbers of $X = A \cup B$ follow from those of the pieces and the ranks $\varphi_n$, and the Go package `mayervietoris` computes them (@eq:exc-mv-ranks, @alg:exc-subdivide, @alg:exc-mv).
- The local homology $H_n(M, M - x)$ is $\mathbb{Z}$ at an interior point of an $n$-manifold and $0$ at a boundary point, so the boundary is well defined (@def:exc-local-homology, @prop:exc-manifold-local, @cor:exc-boundary).
- An embedded disc does not separate $S^n$, and an embedded $(n-1)$-sphere separates it into two parts, each with the sphere as boundary. A continuous injective map of an open set of $\mathbb{R}^n$ into $\mathbb{R}^n$ is open (@prop:exc-complements, @thm:exc-jordan-brouwer, @thm:exc-invariance-domain).
- The long exact sequence is the snake lemma of A6 applied in each degree (Section 7.7).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\partial_n$ | the connecting homomorphism $H_n(C_\bullet) \to H_{n-1}(A_\bullet)$, written $\partial$ | @sec:exc-long-exact |
| $C_\bullet(X, A)$ | the relative chains $C_\bullet(X) / C_\bullet(A)$ | @sec:exc-long-exact |
| $H_n(X, A)$ | the relative homology group of the pair $(X, A)$ | @sec:exc-long-exact |
| $\operatorname{Sd}$ | the barycentric subdivision of chains, of a simplex or of a complex | @sec:exc-excision |
| $C^{\mathcal{U}}_\bullet(X)$, $H^{\mathcal{U}}_n(X)$ | the chains of simplices that are small for the cover $\mathcal{U}$, and their homology | @sec:exc-excision |
| $\Phi$, $\Psi$ | the maps $x \mapsto (i_* x, -j_* x)$ and $(y, z) \mapsto k_* y + l_* z$ of the Mayer-Vietoris sequence | @sec:exc-mayer-vietoris |
| $\varphi_n$ | the rank of $\Phi$ in degree $n$, over $\mathbb{Q}$ | @sec:exc-mayer-vietoris |
| $H_n(X, X - x)$ | the local homology group of $X$ at $x$ | @sec:exc-invariance |
| $\mathbb{H}^n$ | the closed half-space $y_n \ge 0$ of $\mathbb{R}^n$ | @sec:exc-invariance |
