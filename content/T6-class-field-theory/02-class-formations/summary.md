---
title: Summary
---

- For a finite field, $H^1 = 0$ and $H^2(G, \mathbb{Z})$ is cyclic of order $\lvert G \rvert$ for each layer, with a generator that the Frobenius fixes (@eq:clfm-model-groups).
- There is exactly one family of cup products $\widehat{H}^p(G, A) \times \widehat{H}^q(G, B) \to \widehat{H}^{p+q}(G, A \otimes B)$ for all $p, q \in \mathbb{Z}$ with three properties (@thm:clfm-cup). It is natural, it is $a \otimes b$ in degree $0$, and it commutes with $\delta$ up to the sign $(-1)^p$. It is associative and graded commutative, and it is compatible with restriction, corestriction and conjugation (@prop:clfm-cup-rules).
- In low degrees the products have explicit cocycles (@lem:clfm-low-degrees). For a cyclic group the periodicity is the cup product with a generator of $H^2(G, \mathbb{Z})$ (@prop:clfm-periodic-cup). For $G$ of order $n$, $\bar g \cup \delta\chi$ is the class of $n\tilde\chi(g)$ in $\widehat{H}^0(G, \mathbb{Z}) = \mathbb{Z}/n$, where $\tilde\chi(g)$ lifts $\chi(g)$ (@prop:clfm-character-cup).
- Tate's theorem: if $H^1(H, C) = 0$ and $H^2(H, C)$ is cyclic of order $\lvert H \rvert$ with the generator $\operatorname{res} u$ for every subgroup $H$, then $a \mapsto a \cup u$ is an isomorphism $\widehat{H}^q(G, \mathbb{Z}) \to \widehat{H}^{q+2}(G, C)$ in all degrees (@thm:clfm-tate). The proof uses the splitting module $C(u)$ (@def:clfm-splitting-module). In degree $-2$ it gives $G^{\mathrm{ab}} \cong C^G/N_GC$ (@cor:clfm-tate-ab).
- A class formation is a profinite group $G$ with a discrete module $C$, with $H^1(L/K) = 0$ and invariant isomorphisms $H^2(L/K) \to \frac{1}{[L : K]}\mathbb{Z}/\mathbb{Z}$ that are compatible with inflation and restriction (@def:clfm-formation). The trivial module $\mathbb{Z}$ over $\widehat{\mathbb{Z}}$ is one (@ex:clfm-zhat).
- The fundamental class $u_{L/K}$ has the invariant $\frac{1}{[L : K]}$ (@def:clfm-fundamental-class). Restriction, inflation and corestriction act on it by the rules of @prop:clfm-fundamental-class, and the invariant commutes with corestriction (@prop:clfm-cor).
- The reciprocity map $\operatorname{rec}_{L/K}\colon C_K/N_{L/K}C_L \to \operatorname{Gal}(L/K)^{\mathrm{ab}}$ inverts $\bar g \mapsto \bar g \cup u_{L/K}$ (@def:clfm-reciprocity). It is an isomorphism (@thm:clfm-reciprocity), and $\chi(\operatorname{rec}_{L/K}(a)) = \operatorname{inv}_{L/K}(a \cup \delta\chi)$ (@prop:clfm-character-formula). For the finite fields it sends $1$ to the Frobenius (@ex:clfm-zhat-rec).
- The reciprocity map is compatible with projections, with norms and inclusions, with inclusions and the transfer, and with conjugation (@thm:clfm-functorial).
- A norm group sees only the largest abelian subextension (@thm:clfm-norm-limitation). On finite abelian layers, $L \mapsto N_{L/K}C_L$ reverses inclusions, sends composites to intersections and intersections to sums, and every subgroup that contains a norm group is a norm group (@prop:clfm-lattice). No existence theorem is used.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $k_n$ | the extension of degree $n$ of a finite field $k$ | @sec:clfm-opening |
| $a \cup b$ | the cup product of Tate cohomology classes in all degrees | @sec:clfm-cup |
| $\bar g$ | the class in $\widehat{H}^{-2}(G, \mathbb{Z})$ of an element $g \in G$ | @sec:clfm-cup |
| $C(u)$ | the splitting module of a class $u \in H^2(G, C)$ | @sec:clfm-tate-theorem |
| $G_K$ | the open subgroup of $G$ that belongs to the field $K$ | @sec:clfm-class-formations |
| $C_K$ | the invariants $C^{G_K}$ | @sec:clfm-class-formations |
| $\operatorname{Gal}(L/K)$ | the group $G_K/G_L$ of a normal layer $L/K$ | @sec:clfm-class-formations |
| $H^q(L/K)$ | the group $H^q(\operatorname{Gal}(L/K), C_L)$ | @sec:clfm-class-formations |
| $N_{L/K}$ | the norm $C_L \to C_K$ | @sec:clfm-class-formations |
| $\operatorname{inv}_{L/K}$ | the invariant $H^2(L/K) \to \frac{1}{[L : K]}\mathbb{Z}/\mathbb{Z}$ | @sec:clfm-class-formations |
| $u_{L/K}$ | the fundamental class of a normal layer | @sec:clfm-class-formations |
| $K_m$, $F_{K_m}$ | the field with $G_{K_m} = m\widehat{\mathbb{Z}}$, and its Frobenius | @sec:clfm-class-formations |
| $\operatorname{rec}_{L/K}$ | the reciprocity map of a normal layer | @sec:clfm-reciprocity |
| $\mathcal{N}(L)$ | the norm group $N_{L/K}C_L$ of a finite abelian layer | @sec:clfm-norm-groups |
