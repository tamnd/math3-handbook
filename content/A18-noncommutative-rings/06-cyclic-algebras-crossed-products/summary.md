---
title: Summary
---

- For a finite group $G$ of automorphisms of a field $K$ with fixed field $F = K^G$, Artin's theorem gives $[K : F] = \lvert G \rvert$ (@thm:divr-artin). The proof uses Dedekind's lemma (@prop:divr-independence) and no Galois theory. The norm and the trace of $a \in K$ lie in $F$ (@eq:divr-norm).
- A factor set is a function $c : G \times G \to K^\times$ with the cocycle condition @eq:divr-cocycle. The crossed product $(K, G, c)$ has the basis $u_\sigma$ over $K$, with $u_\sigma a = \sigma(a) u_\sigma$ and $u_\sigma u_\tau = c(\sigma, \tau) u_{\sigma\tau}$. It is associative exactly when $c$ satisfies the cocycle condition (@lem:divr-associative), and its $1$ is $c(1, 1)^{-1} u_1$.
- $(K, G, c)$ is a central simple algebra of dimension $n^2$ over $F$ with $C_A(K) = K$ (@thm:divr-crossed-product). Conversely, each central simple algebra of dimension $n^2$ with such a subfield $K$ is a crossed product (@prop:divr-crossed-converse).
- A change of basis multiplies $c$ by a coboundary (@eq:divr-coboundary). For $c = 1$ the map $\Phi$ to $\operatorname{End}_F(K)$ is an isomorphism, so $(K, G, 1) \cong M_n(F)$ (@prop:divr-split). The classes of factor sets form $H^2(G, K^\times)$, which corresponds to $\operatorname{Br}(K/F)$; we state this without proof.
- For $G$ cyclic with generator $\sigma$ the crossed products are the cyclic algebras $(K/F, \sigma, b)$ with $u^n = b \in F^\times$ (@def:divr-cyclic-algebra, @lem:divr-cyclic-crossed). They satisfy $(c u)^n = N(c) \, b$ (@eq:divr-cu-power), and $b$ matters only up to norms (@eq:divr-change-b).
- The norm criterion: $(K/F, \sigma, b) \cong M_n(F)$ exactly when $b$ is a norm. If no $b^i$ with $0 < i < n$ is a norm, the algebra is a division algebra. For $n$ prime it is a division algebra exactly when $b$ is not a norm (@thm:divr-norm-criterion).
- For the cubic field $K = \mathbb{Q}(\theta)$ with $\theta^3 + \theta^2 - 2\theta - 1 = 0$ and $\sigma(\theta) = \theta^2 - 2$, every norm has $v_2$ a multiple of $3$. So $(K/\mathbb{Q}, \sigma, 2)$ is a division algebra of dimension $9$ over $\mathbb{Q}$ (@prop:divr-degree-three).
- The twisted Laurent series $K((t; \sigma))$ form a division ring. For $\sigma$ of order $n$ it is a cyclic algebra of degree $n$ over its center $F((t^n))$. For $\sigma$ of infinite order its center is $F$ and it has infinite dimension (@prop:divr-laurent).
- In characteristic $\neq 2$ the cyclic algebras of degree $2$ are the quaternion algebras, and every central division algebra of degree $2$ is one (@prop:divr-degree-two). Wedderburn proved that every central division algebra of degree $3$ is cyclic (@thm:divr-wedderburn-cubic, stated).
- Amitsur found division algebras that are not crossed products (@thm:divr-amitsur-noncrossed, stated). Over number fields every central division algebra is cyclic. We know no answer on 2026-12-30 to the question whether every division algebra of prime degree $p \geq 7$ is cyclic.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K^G$ | the fixed field of a group $G$ of automorphisms of $K$ | @sec:divr-artin |
| $N(a)$, $\operatorname{Tr}(a)$ | the norm $\prod_{\sigma \in G} \sigma(a)$ and the trace $\sum_{\sigma \in G} \sigma(a)$ of $a \in K$ | @sec:divr-artin |
| $c(\sigma, \tau)$ | a factor set, a function $G \times G \to K^\times$ with the cocycle condition | @sec:divr-crossed-product |
| $(K, G, c)$ | the crossed product of $K$ and $G$ with the factor set $c$ | @sec:divr-crossed-product |
| $u_\sigma$ | the basis element of $(K, G, c)$ for $\sigma \in G$ | @sec:divr-crossed-product |
| $H^2(G, K^\times)$ | the group of factor sets modulo coboundaries | @sec:divr-factor-sets |
| $\operatorname{Br}(K/F)$ | the relative Brauer group, the classes in $\operatorname{Br}(F)$ that $K$ splits | @sec:divr-factor-sets |
| $(K/F, \sigma, b)$ | the cyclic algebra with $u a = \sigma(a) u$ and $u^n = b$ | @sec:divr-cyclic |
| $v_2(x)$ | the exponent of $2$ in a nonzero rational number $x$ | @sec:divr-degree-three |
| $K((t; \sigma))$ | the twisted Laurent series with $t a = \sigma(a) t$ | @sec:divr-laurent |
| $\operatorname{ord}(f)$ | the order of a nonzero Laurent series, the smallest $i$ with $a_i \neq 0$ | @sec:divr-laurent |
| $\operatorname{Nrd}(x)$ | the reduced norm of $x$ in a cyclic algebra of degree $3$ | @exr:divr-reduced-norm |
