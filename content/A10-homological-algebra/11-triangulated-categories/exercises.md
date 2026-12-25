---
title: Exercises
---

::: exercise exr:tria-rotate {level=1}
Turn a distinguished triangle $(u, v, w)$ five times to the right by TR2. Write down the triangle with all signs.
:::

::: exercise exr:tria-iso {level=1}
Let $u\colon X \to Y$ be an isomorphism. Show that $X \xrightarrow{u} Y \to 0 \to X[1]$ is distinguished.
:::

::: exercise exr:tria-k0-shift {level=1}
Show in $K_0(\mathcal{T})$ that $[X[n]] = (-1)^n[X]$ and $[X \oplus Y] = [X] + [Y]$. Show that each element of $K_0(\mathcal{T})$ is $[X]$ for some object $X$.
:::

::: exercise exr:tria-sum {level=1}
Show that the direct sum of two distinguished triangles is distinguished. What is the third object of $0\colon X' \to X$?
:::

::: exercise exr:tria-composites {level=2}
Prove @prop:tria-composites. (Hint: compare with the triangle of $1_X$.)
:::

::: exercise exr:tria-mono-splits {level=2}
Prove @prop:tria-mono-splits.
:::

::: exercise exr:tria-two-of-three {level=2}
Let $(a, b, c)$ be a morphism of distinguished triangles. Show that if two of the three are isomorphisms, so is the third. Is a triple of isomorphisms $X \cong X'$, $Y \cong Y'$, $Z \cong Z'$ enough to make two distinguished triangles isomorphic?
:::

::: exercise exr:tria-split {level=2}
Let $(u, v, 0)$ be distinguished. Show that it is isomorphic to $X \to X \oplus Z \to Z \xrightarrow{0} X[1]$ with the inclusion and the projection.
:::

::: exercise exr:tria-graded {level=2}
Let $\mathcal{T}$ be the category of $\mathbb{Z}$-graded vector spaces with $V[1]^i = V^{i+1}$. Show that the triangles that are exact at all places make $\mathcal{T}$ triangulated, and that $\mathcal{T}$ is equivalent to $\mathsf{K}(\mathsf{Vect}_k)$.
:::

::: exercise exr:tria-kernel {level=2}
Let $H$ be a homological functor on $\mathcal{T}$. Show that the objects $X$ with $H(X[n]) = 0$ for all $n$ form a thick subcategory. When is a morphism in $S_{\mathcal{N}}$?
:::

::: exercise exr:tria-semisimple {level=3}
Let $\mathcal{T}$ be triangulated and abelian. Show that every short exact sequence in $\mathcal{T}$ splits. Deduce that $\mathsf{K}(\mathsf{Ab})$ is not abelian.
:::

::: exercise exr:tria-cone-not-functor {level=3}
Prove @prop:tria-cone-not-functor. (Hint: for a triangle $(u, v, w)$ with $C = C(u)$, the squares from $C[-1] \to 0$ to $u$ and from $u$ to $0 \to C$ give two endomorphisms $c$ and $e$ of $C$ with $wc = w$, $ev = v$ and $ec = 0$.)
:::

::: exercise exr:tria-nine {level=3}
Let $bu = u'a$ be a commutative square in $\mathcal{T}$. Show that it is the corner of a diagram with three rows and three columns that are distinguished triangles, in which all squares commute, except the last one, which commutes up to the sign $-1$. (Hint: use three octahedra on $bu = u'a$.)
:::

::: exercise exr:tria-idempotent {level=3}
Let $\mathcal{T}$ have countable coproducts, and let $e\colon X \to X$ satisfy $e^2 = e$. Show that $X \cong X_1 \oplus X_2$ such that $e$ is the projection to $X_1$. (Hint: take the telescopes of $e$ and of $1 - e$.)
:::

::: exercise exr:tria-no-model {level=4 source=muroschwedestrickland2007}
Let $\mathcal{T}$ be the category of finitely generated free modules over $\mathbb{Z}/4$ with $X[1] = X$. The cited paper shows that $\mathcal{T}$ has exactly one triangulated structure in which $\mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4 \xrightarrow{2} \mathbb{Z}/4$ is distinguished. Check TR2 for this triangle. Show that in every category $\mathsf{K}(\mathcal{A})$ the morphism $2$ is $0$ on the cone of $2\colon X \to X$. Deduce that $\mathcal{T}$ is not equivalent to a triangulated subcategory of a category $\mathsf{K}(\mathcal{A})$.
:::

::: exercise exr:tria-k-theory {level=4 source=schlichting2002}
The group $K_0$ depends only on the triangulated category. The cited paper is about the question whether this holds for the higher groups of K-theory. For $R = \mathbb{Z}/p^2$ and $R = \mathbb{F}_p[x]/(x^2)$, let $\mathcal{T}_R$ have the finitely generated $R$-modules as objects, and the $R$-linear maps modulo those that factor through a free module as morphisms. Show that both categories $\mathcal{T}_R$ are equivalent to the finite-dimensional vector spaces over $\mathbb{F}_p$. Which invariants of $R$ does $\mathcal{T}_R$ forget?
:::

::: exercise exr:tria-search {level=2 compute=true}
Take random complexes of $\mathbb{F}_2$-vector spaces in the degrees $0$ and $1$ with terms of dimension at most $2$, and random $u$ and $v$. Check with @alg:tria-octahedron that $(f, g, h)$ gives an exact sequence in cohomology. How often is $h$ not $0$ in cohomology?
:::

::: exercise exr:tria-lean {level=1 lean=true}
Prove in Lean with Mathlib that the composite of the first two morphisms of a distinguished triangle is $0$. State the claim for `Pretriangulated.distinguishedTriangles`.
:::

::: lean exr:tria-lean
:::
