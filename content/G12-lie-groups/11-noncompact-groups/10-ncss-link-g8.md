---
title: Symmetric spaces
---

This section connects the chapter with the symmetric spaces of G8. Let $\mathfrak{g}$ have no compact simple ideal. The subgroup of a compact ideal fixes each point of $G/K$, so we lose nothing.

## The space $G/K$ {#sec:ncss-link-g8-space link=G8}

By @thm:ncss-cartan $G/K = \operatorname{Ad}(G)/K_1$ with the compact group $K_1 = \operatorname{Ad}(K)$, also if $K$ is not compact. So $(\operatorname{Ad}(G), K_1)$ is a symmetric pair (@def:rsym-pair). The $U \in \mathfrak{k}$ with $[U, \mathfrak{p}] = 0$ form an ideal of $\mathfrak{g}$ inside $\mathfrak{k}$. It is a compact ideal, so $U = 0$, and the pair is effective. We identify $\mathfrak{p}$ with the tangent space at $o = eK$. The Killing form is an inner product on $\mathfrak{p}$ that $K$ keeps, so it gives a metric on $G/K$ that $G$ keeps, and $G/K$ is a symmetric space (@thm:rsym-pair).

For orthonormal $X, Y \in \mathfrak{p}$ let $\operatorname{sec}(X, Y)$ be the sectional curvature of their plane, which G8 writes as $K(X, Y)$. By @thm:rsym-curvature and the invariance of $\kappa$
$$ \operatorname{sec}(X, Y) = -\kappa([[X, Y], Y], X) = \kappa([X, Y], [X, Y]) \le 0 . $$ {#eq:ncss-curvature}
The sign is right because $[X, Y] \in \mathfrak{k}$, where $\kappa$ is negative. For $SL(2, \mathbb{R})$ take $X = \operatorname{diag}(1, -1)/\sqrt8$ and $Y = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}/\sqrt8$. Then $[X, Y] = \frac14\begin{pmatrix} 0 & 1 \\ -1 & 0 \end{pmatrix}$, and @eq:ncss-kappa-sl2 gives the curvature $-\frac12$. So $G/K$ is the half-plane with another scale: $\kappa$ is twice the usual metric.

By @eq:rsym-ricci the Ricci curvature is $-\frac12\kappa$ on $\mathfrak{p}$, which is negative definite. So $G/K$ is of noncompact type (@def:rsym-types), and @thm:rsym-types applies. The geodesics through $o$ are $\exp(tX)o$ with $X \in \mathfrak{p}$. So the diffeomorphism $\mathfrak{p} \to G/K$ of the Cartan decomposition is the exponential map of Riemannian geometry. The curves $p_t$ in the proof of @thm:ncss-maximal-compact are geodesics.

## Flats and polar coordinates {#sec:ncss-link-g8-flats link=G8}

The set $\exp(\mathfrak{a})o$ is a flat, a copy of a Euclidean space, and the real rank is the rank of the symmetric space (@lem:rsym-flats, @def:rsym-rank). By @cor:ncss-kak each point is $k\exp(H)o$ with exactly one $H \in \overline{\mathfrak{a}^+}$. Its distance from $o$ is $\kappa(H, H)^{1/2}$. The density $\prod\sinh(\alpha(H))^{m_\alpha}$ of @thm:ncss-haar is the area of the orbit of $K$ through this point, up to a constant.

## Compact subgroups again {#sec:ncss-link-g8-compact link=G8}

For a second proof of @thm:ncss-maximal-compact let a compact subgroup $C$ act on the Hadamard manifold $G/K$. Its orbits are bounded. By @thm:chad-cartan-fixed-point it has a fixed point $go$, and $g^{-1}Cg \subseteq K$. G8 takes the center of the smallest ball around an orbit. Cartan used another center [@bridson1999]: the point $x$ for which the mean of $d(x, co)^2$ over $c \in C$ is smallest. Section 11.3 has the sum of the exponential functions @eq:ncss-convex in place of the squared distance. All three proofs use a convex function with one minimum.

The three planes of constant curvature are the simplest cases. The sphere $SU(2)/U(1)$ is the dual of $\mathbb{H}^2 = SL(2, \mathbb{R})/SO(2)$: its algebra is $\mathfrak{k} \oplus i\mathfrak{p}$, and the sign of the curvature changes (@prop:rsym-dual). The Euclidean plane is the quotient of its group of motions by the rotations. There $[\mathfrak{p}, \mathfrak{p}] = 0$, so the curvature is $0$, and the group is not semisimple.

::: check chk:ncss-link-g8
1. For which $X, Y \in \mathfrak{p}$ is the curvature @eq:ncss-curvature equal to $0$?
2. What is the largest dimension of a flat in $SL(n, \mathbb{R})/SO(n)$?
3. Does the curvature of $SL(3, \mathbb{R})/SO(3)$ have a negative upper bound?
:::
