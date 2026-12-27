---
title: What the theorem does not say
---

@thm:lvpb-levi gives a function on $\Omega$ that extends beyond no boundary point. It says nothing about the values of this function near $\partial\Omega$, and it is a theorem on subsets of $\mathbb{C}^n$. We state three results that go further. Their proofs are not in this book, except for a part of the third.

## Functions that are smooth up to the boundary

The functions of @thm:lvpb-levi can be unbounded, as for $\frac1h$ in Section 6.1. Is there also a function without extension whose derivatives are all continuous up to the boundary? For the unit disc $\sum_k 2^{-k^2} z^{2^k}$ is an example. For domains with a smooth boundary the answer is yes [@catlin1980].

- Let $\Omega \subset \mathbb{C}^n$ be a bounded pseudoconvex domain with $C^\infty$ boundary. Then there is $f \in \mathcal{O}(\Omega)$ such that all derivatives of $f$ extend continuously to $\overline\Omega$, and $f$ has no holomorphic extension to a neighborhood of any boundary point.

For the same domains let $\mathcal{A}$ be the algebra of all $f \in \mathcal{O}(\Omega)$ with this regularity. Hakim and Sibony [@hakimsibony1980] show that each homomorphism of algebras $\mathcal{A} \to \mathbb{C}$ that is not 0 is the value at a point of $\overline\Omega$. So $\mathcal{A}$ determines the closed domain.

A smooth boundary is necessary here. For the Hartogs triangle $\{ \lvert z \rvert < \lvert w \rvert < 1 \}$ of Section 3.4 each function that is smooth up to the boundary extends to the bidisc: this is @exr:dhol-triangle-smooth.

## Increasing unions of manifolds

@cor:lvpb-union is a theorem on subsets of $\mathbb{C}^n$. On complex manifolds the *Stein manifolds* of Chapter 10 take the place of the domains of holomorphy. Fornæss [@fornaess1976] found an increasing sequence of Stein manifolds whose union is not Stein. In $\mathbb{C}^n$ the function $-\log d_\Omega$ controls the limit, and in general a manifold has no such function.

## Division with bounds

Let $g_1, \ldots, g_m \in \mathcal{O}(\Omega)$. Which functions $f$ have the form $f = \sum_j h_j g_j$ with $h_j \in \mathcal{O}(\Omega)$? Each common zero of the $g_j$ must be a zero of $f$, and this is not sufficient. Skoda's theorem [@skoda1972, Théorème 1] gives a sufficient condition by an integral. Let $\Omega$ be pseudoconvex, $\psi \in \operatorname{PSH}(\Omega)$, $\alpha > 1$, $q = \min(n, m - 1)$ and $\lvert g \rvert^2 = \sum_j \lvert g_j \rvert^2$. If the right side is finite, there are such $h_j$ with
$$ \int_\Omega \lvert h \rvert^2 \, \lvert g \rvert^{-2\alpha q} e^{-\psi} \, d\lambda \le \frac{\alpha}{\alpha - 1} \int_\Omega \lvert f \rvert^2 \, \lvert g \rvert^{-2\alpha q - 2} e^{-\psi} \, d\lambda . $$ {#eq:lvpb-skoda}

If the $g_j$ have no common zeros, a suitable $\psi$ makes the right side finite for each $f$. So each $f$ has this form. @exr:lvpb-two-functions and @exr:lvpb-more-functions prove this case with the methods of this chapter. For $m = 2$ @exr:lvpb-division proves the bound @eq:lvpb-skoda too.

::: check chk:lvpb-limits
1. Why does $\sum_k 2^{-k^2} z^{2^k}$ have continuous derivatives of all orders on the closed unit disc?
2. Which step of the proof of @cor:lvpb-union has no meaning on a complex manifold?
3. Let $m = 1$ in @eq:lvpb-skoda. What does the theorem say?
:::
