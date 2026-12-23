---
title: "Link: submersions over ℂ"
---

This section is for readers who know manifolds from G4. No later chapter depends on it.

## Smooth morphisms and submersions {#sec:smo-link-g4-submersions link=G4}

All schemes in this section are of finite type over $\mathbb{C}$. For $X = V(h_1, \dots, h_m) \subseteq \mathbb{A}^N_{\mathbb{C}}$ the set $X(\mathbb{C})$ of the closed points is a subset of $\mathbb{C}^N$ and has the usual topology. A morphism between two such schemes is given by polynomials, so it is continuous on the complex points. Hence the topology does not depend on the embedding, and we can glue it for all $X$. If $X$ is smooth over $\mathbb{C}$, then $X(\mathbb{C})$ is a complex manifold. For affine varieties this is Section 5.8 of G7 (@sec:tspc-link-g4). Here is the relative statement.

::: proposition prop:smo-submersion (Submersions) {lean="none: the statement compares with the submersions of G4, a link that is left to a later pass"}
Let $f : X \to S$ be a morphism of smooth schemes over $\mathbb{C}$ and $x \in X(\mathbb{C})$. Then $f$ is smooth at $x$ exactly when the holomorphic map $X(\mathbb{C}) \to S(\mathbb{C})$ is a submersion at $x$. In this case it is, near $x$ and in suitable local coordinates, a projection $\mathbb{C}^{e + d} \to \mathbb{C}^e$, where $d$ is the relative dimension. If $f$ is étale at $x$, it is a biholomorphic map from a neighbourhood of $x$ onto an open set.
:::

*From smooth to submersion.* Near $s = f(x)$ let $S = V(h) \subseteq \mathbb{C}^m$. Near $x$ let $X$ be given over $S$ by equations $f_1, \dots, f_r$ in $x_1, \dots, x_n$, as in @eq:smo-standard. The coefficients of the $f_i$ are polynomials in the coordinates $c \in \mathbb{C}^m$. So we can regard the $f_i$ as polynomials on $\mathbb{C}^m \times \mathbb{C}^n$. The matrix $(\partial f_i/\partial x_j)_{i, j \le r}$ is invertible at $x$. By N2, @thm:implicit-function, the equations $f_1 = \dots = f_r = 0$ are near $x$ equivalent to
$$ (x_1, \dots, x_r) = G(c, x_{r + 1}, \dots, x_n) $$
with a differentiable map $G$. As in G7, its derivative is linear over $\mathbb{C}$, so $G$ is holomorphic. Hence near $x$ the space $X(\mathbb{C})$ is the product of an open set in $S(\mathbb{C})$ and an open set in $\mathbb{C}^{n - r}$, and $f$ is the projection. This is a submersion (G4, @def:sie-submersion). For $n = r$ it is locally biholomorphic.

*From submersion to smooth.* This part uses algebra only. The tangent space of $X(\mathbb{C})$ at $x$ is the dual of $\Omega_{X/\mathbb{C}} \otimes \kappa(x)$. So $f$ is a submersion at $x$ exactly when $\Omega_{S/\mathbb{C}} \otimes \kappa(s) \to \Omega_{X/\mathbb{C}} \otimes \kappa(x)$ is injective. Let $t_1, \dots, t_e$ be étale coordinates of $S$ at $s$. Then the $d(f^\flat(t_i))$ are independent at $x$. We add functions $g_1, \dots, g_d$ and get étale coordinates of $X$ at $x$ (@thm:smo-etale-local). So near $x$ and $s$ both $X$ and $S \times \mathbb{A}^d$ are étale over $\mathbb{A}^{e + d}$. By @exr:smo-etale-maps the morphism $(f, g) : X \to S \times \mathbb{A}^d$ is étale. Its composition with the projection to $S$ is $f$, and it is smooth.

What did we use from outside? From N2 we used the implicit function theorem for real functions. From complex analysis we used that a differentiable map with a complex linear derivative is holomorphic. From G4 we used charts and submersions. By the rank theorem of G4 (@thm:sie-rank-theorem) each submersion of manifolds is locally a projection. In algebraic geometry an étale morphism takes the place of the chart (@thm:smo-etale-local), because the Zariski open sets are too large for charts.

::: example ex:smo-link-power (The power map)
The morphism $z \mapsto z^n$ from $\mathbb{G}_m$ to itself is étale over $\mathbb{C}$. On the complex points each point of the target has a small disc over which the map is $n$ copies of the disc. In the Zariski topology a nonempty open set $U$ of the target always has a connected preimage, for each $n$, since $\mathbb{G}_m$ is irreducible.
:::

::: check chk:smo-link-g4
1. Is $(x, y) \mapsto x^2 + y^2$ from $\mathbb{C}^2$ to $\mathbb{C}$ a submersion at $(1, i)$? Which curve is the fibre through this point?
2. The map $x \mapsto x^3$ from $\mathbb{R}$ to $\mathbb{R}$ is a homeomorphism. Is $x \mapsto x^3$ étale as a morphism of $\mathbb{A}^1_{\mathbb{R}}$ at $0$?
:::
