---
title: Summary
---

- The cyclic algebras $(K_3/\mathbb{Q}_p, \operatorname{Frob}, p)$ and $(K_3/\mathbb{Q}_p, \operatorname{Frob}, p^2)$ are two division algebras of degree $3$ that are not isomorphic, and each is the opposite of the other (@sec:lgco-opening).
- The closed subgroups of the group of every Galois extension correspond to the intermediate fields (@thm:lgco-krull). Kummer theory describes all abelian extensions of exponent dividing $n$ when $\mu_n \subseteq K$ (@prop:lgco-kummer-theory). Each central division algebra has a separable maximal subfield (@prop:lgco-separable-splitting), so $\operatorname{Br}(K) \cong H^2(G_K, K^{\mathrm{sep}\times})$ is the union of the groups $\operatorname{Br}(L/K)$ for every field $K$ (@prop:lgco-brauer-limit).
- A module that is complete for a filtration with cohomologically trivial layers is cohomologically trivial (@lem:lgco-complete-limit). The units of an unramified extension have no cohomology (@prop:lgco-units-unramified). So $H^2(\operatorname{Gal}(K_n/K), K_n^\times) \cong \frac1n\mathbb{Z}/\mathbb{Z}$ through the valuation and the Frobenius (@thm:lgco-unramified-h2), and this defines the invariant on the unramified part (@def:lgco-inv-unramified).
- The units of a Galois extension contain an open cohomologically trivial subgroup (@lem:lgco-open-trivial). So $h(U_L) = 1$ and $h(L^\times) = n$ for a cyclic extension (@cor:lgco-herbrand), and $\lvert H^2(G, L^\times) \rvert = [K^\times : N(L^\times)] = n$ (@prop:lgco-cyclic-order). For every Galois extension of degree $n$ the order of $H^2$ divides $n$ (@prop:lgco-order-divides).
- For a local field, $\operatorname{Br}(L/K) = \operatorname{Br}(K_n/K)$ for each Galois $L/K$ of degree $n$, and $\operatorname{inv}_K \colon \operatorname{Br}(K) \to \mathbb{Q}/\mathbb{Z}$ is an isomorphism (@thm:lgco-brauer). Restriction to an extension of degree $n$ multiplies the invariant by $n$ (@prop:lgco-res), and corestriction keeps it (@prop:lgco-cor). So $(G_K, K^{\mathrm{sep}\times})$ is a class formation (@thm:lgco-formation).
- For $\mathbb{R}$ the Tate groups of $\mathbb{C}^\times$ are $\mathbb{Z}/2$ in the even degrees and $0$ in the odd degrees, $\operatorname{Br}(\mathbb{R}) = \{[\mathbb{R}], [\mathbb{H}]\}$ and $\operatorname{Br}(\mathbb{C}) = 0$ (@prop:lgco-real), and $\operatorname{inv}_{\mathbb{R}}(\mathbb{H}) = \frac12$ gives a class formation (@prop:lgco-real-formation).
- $\operatorname{inv}_K\big((K_m/K, \operatorname{Frob}, a)\big) = v(a)/m$ (@prop:lgco-cyclic-invariant), and $(a, b) = (-1)^{2 \operatorname{inv}_K(\mathsf A_{a, b})}$ for quaternion algebras (@prop:lgco-quaternion-invariant). The period divides the index over every field (@lem:lgco-period-divides). Over a local field they are equal, each division algebra of degree $m$ contains $K_m$, and there are $\varphi_{\mathrm{E}}(m)$ division algebras of degree $m$ (@thm:lgco-period-index).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K_n$ | the unramified extension of degree $n$ of a local field $K$ | @sec:lgco-opening |
| $\operatorname{Frob}$ | the arithmetic Frobenius, $\operatorname{Frob}(x) \equiv x^q$ modulo the maximal ideal | @sec:lgco-opening |
| $K^{\mathrm{sep}}$, $G_K$ | a separable closure of $K$ and the group $\operatorname{Gal}(K^{\mathrm{sep}}/K)$ | @sec:lgco-galois-cohomology |
| $H^q(K, A)$ | the cohomology $H^q(G_K, A)$ of a discrete $G_K$-module | @sec:lgco-galois-cohomology |
| $\operatorname{Br}(K^{\mathrm{ur}}/K)$ | the unramified part of $\operatorname{Br}(K)$, the classes split by some $K_n$ | @sec:lgco-unramified |
| $\operatorname{inv}_{L/K}$ | the invariant $H^2(\operatorname{Gal}(L/K), L^\times) \to \frac1n\mathbb{Z}/\mathbb{Z}$ | @sec:lgco-unramified |
| $\operatorname{inv}_K$ | the invariant map $\operatorname{Br}(K) \to \mathbb{Q}/\mathbb{Z}$ | @sec:lgco-invariant |
| $u_{L/K}$ | the local fundamental class, the element of invariant $\frac1n$ | @sec:lgco-invariant |
| $\operatorname{per}(A)$, $\operatorname{ind}(A)$ | the period and the index of a central simple algebra | @sec:lgco-algebras |
| $\varphi_{\mathrm{E}}$ | Euler's function | @sec:lgco-algebras |
