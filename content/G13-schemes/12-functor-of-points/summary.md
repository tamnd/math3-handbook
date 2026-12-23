---
title: Summary
---

- A scheme $X$ is the functor $T \mapsto X(T)$, and natural maps between such functors are morphisms. The points with values in rings are enough (@thm:fop-rings), but points over fields are not (@pit:fop-fields).
- The functor of a scheme is a Zariski sheaf (@prop:fop-sheaf). A Zariski sheaf with a cover by representable open subfunctors comes from a scheme (@thm:fop-representable).
- A $T$-point of $\mathbb{P}^n$ is a quotient of $\mathcal{O}_T^{n + 1}$ that is a line bundle. A $T$-point of $\operatorname{Gr}(r, n)$ is a subsheaf of $\mathcal{O}_T^n$ that is locally a direct summand of rank $r$. The Grassmannian is smooth and proper over $\mathbb{Z}$, of relative dimension $r(n - r)$ (@thm:fop-grassmannian).
- Tangent vectors are points over $k[\varepsilon]$. For a scheme they form the dual of $\mathfrak{m}/\mathfrak{m}^2$ (@prop:fop-tangent), and for the Grassmannian the space $\operatorname{Hom}_k(W, V/W)$ (@prop:fop-tangent-grassmannian).
- A group scheme has a group $G(T)$ for each $T$ (@def:fop-group-scheme). In characteristic $p$ the schemes $\mu_p$ and $\alpha_p$ have one point and are not smooth. In characteristic $0$ this does not happen (@thm:fop-cartier).
- Families of $n$ points on a line are monic polynomials of degree $n$ (@prop:fop-points-on-line). Closed subschemes of projective schemes have a Hilbert scheme (@thm:fop-hilbert). The functor $T \mapsto \operatorname{Pic}(X_T)$ is not a sheaf (@prop:fop-pic).
- A fine moduli space carries a universal family. Automorphisms of the objects can prevent its existence (@ex:fop-no-moduli).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $h_X$ | the functor $T \mapsto X(T)$ | @sec:fop-yoneda |
| $\operatorname{Gr}(r, n)$ | the Grassmannian scheme over $\mathbb{Z}$ | @sec:fop-grassmannian |
| $p_I$ | the Plücker coordinate of the index set $I$ | @sec:fop-grassmannian |
| $\mathbb{P}(\mathcal{E})$ | the projective bundle of the invertible quotients of $\mathcal{E}$ | @sec:fop-grassmannian |
| $T_xF$ | the tangent space of the functor $F$ at $x \in F(k)$ | @sec:fop-tangent |
| $\mathbb{G}_a$, $\mathbb{G}_m$ | the additive and the multiplicative group scheme | @sec:fop-groups |
| $\operatorname{GL}_n$ | the group scheme of the invertible matrices | @sec:fop-groups |
| $\mu_n$ | the scheme of $n$-th roots of unity | @sec:fop-groups |
| $\alpha_p$ | the kernel of the Frobenius map of $\mathbb{G}_a$, where $p = 0$ | @sec:fop-groups |
| $\operatorname{Hilb}^P$ | the part of the Hilbert scheme with the polynomial $P$ | @sec:fop-moduli |
