---
title: Exercises
---

::: exercise exr:vlc-limits {level=1}
Find the limits of $(t^2 : t : 1)$ and $(1/t : 1/t^2 : 1)$ in $\mathbb{P}^2$ at $t = 0$ and at $t = \infty$.
:::

::: exercise exr:vlc-reduction {level=1}
Reduce the point $(6 : 10 : 15)$ of $\mathbb{P}^2(\mathbb{Q})$ modulo $2$, $3$ and $5$. Then find a point with the reductions $(1 : 1 : 0)$ modulo $2$ and $(0 : 1 : 1)$ modulo $3$.
:::

::: exercise exr:vlc-diagonal-line {level=1}
1. Find the ideal of the diagonal of $\mathbb{A}^1_k$ in $\mathbb{A}^1_k \times_k \mathbb{A}^1_k = \operatorname{Spec} k[x, y]$.
2. Let $k = \mathbb{R}$, and let $P$ be the point $(x^2 + 1)$ of $\mathbb{A}^1_{\mathbb{R}}$. Find all points of the product that lie over the pair $(P, P)$. Which of them are on the diagonal?
:::

::: exercise exr:vlc-closed-immersion {level=1}
Show from @def:vlc-proper that a closed immersion is proper. When is an open immersion proper?
:::

::: exercise exr:vlc-composition {level=2}
Let $f : X \to Y$ and $g : Y \to Z$ be separated. Show that $g \circ f$ is separated. Write the diagonal of $X$ over $Z$ as a composite of two morphisms.
:::

::: exercise exr:vlc-two-planes {level=2}
Glue two copies $U_1$ and $U_2$ of $\mathbb{A}^2_k$ along the complements of the origins by the identity. Let $X$ be the result.

1. Show that $U_1 \cap U_2$ is not affine, and that $X$ is not separated over $k$.
2. Find a valuative diagram for $X \to \operatorname{Spec} k$ with two lifts.
3. Is $X \to \operatorname{Spec} k$ quasi-separated?
:::

::: exercise exr:vlc-open-point {level=2}
Let $R$ be a discrete valuation ring with the fraction field $K$. Show that $\operatorname{Spec} K \to \operatorname{Spec} R$ is of finite type and quasi-finite, and that it is not proper. Is it of finite type for each valuation ring $R$?
:::

::: exercise exr:vlc-proper-affine {level=2}
Let $A$ be a ring such that $\operatorname{Spec} A$ is proper over a field $k$. Show that $A$ has finite dimension over $k$. Look at the image of $\operatorname{Spec} A$ in $\mathbb{P}^1_k$ under one element $a \in A$.
:::

::: exercise exr:vlc-image {level=2}
Let $X$ be proper over $S$, let $Y$ be separated over $S$, and let $u : X \to Y$ be an $S$-morphism.

1. Prove with the valuative criterion that $u(X)$ is closed. Use @thm:vlc-closed-image and not @prop:vlc-image.
2. Let $S = \operatorname{Spec} k$ and let $Y$ be affine and of finite type over $k$. Show that $u(X)$ is a finite set.
:::

::: exercise exr:vlc-cancel {level=3}
Let $f : X \to Y$ and $g : Y \to Z$ be morphisms such that $g \circ f$ is proper and $g$ is separated. Show that $f$ is proper. Then give an example with $g \circ f$ proper, $g$ not separated and $f$ not proper.
:::

::: exercise exr:vlc-g7 {level=3}
Let $k$ be algebraically closed.

1. Prove @prop:vlc-g7. Show first that $(Y \times_k Y)_0$ is the product of the prevariety $Y_0$ with itself, with the same closed sets.
2. Let $Y$ be reduced and proper over $k$. Show that $Y_0$ is a complete variety.
:::

::: exercise exr:vlc-dvr-not-enough {level=3}
Let $V$ be the union of the rings $k[x^{1/n}]_{(x^{1/n})}$ for $n \ge 1$, inside the union $K$ of the fields $k(x^{1/n})$.

1. Show that $V$ is a valuation ring with the value group $\mathbb{Q}$, and that $j : \operatorname{Spec} K \to \operatorname{Spec} V$ is an open immersion of finite type.
2. Show that every valuative diagram for $j$ with a discrete valuation ring has exactly one lift.
3. Show that $j$ is not proper. In @sec:vlc-valuative-proper we said that discrete valuation rings are enough over a good base. Which hypothesis of this statement fails?
:::

::: exercise exr:vlc-plane {level=3}
Show that the morphism $(x : y) : \mathbb{A}^2_k \setminus \{0\} \to \mathbb{P}^1_k$ does not extend to $\mathbb{A}^2_k$. At which step does the proof of @thm:vlc-extend fail?
:::

::: exercise exr:vlc-valuations {level=3}
Show that $x \mapsto \mathcal{O}_{\mathbb{P}^1_k, x}$ is a bijection from the points of $\mathbb{P}^1_k$ to the valuation rings of $k(t)$ that contain $k$. Here $k(t)$ itself counts as a valuation ring. Which point gives it?
:::

::: exercise exr:vlc-curves-isomorphic {level=3}
Let $C$ and $C'$ be normal curves that are proper over $k$, with function fields that are isomorphic over $k$. Show that $C$ and $C'$ are isomorphic over $k$.
:::

::: exercise exr:vlc-quasi-finite {level=4 source=grothendieck1966}
Let $Y$ be a Noetherian scheme and $f : X \to Y$ a proper quasi-finite morphism. Show with @thm:mph-zariski that $f$ is finite. Give an example of a quasi-finite morphism that is surjective and separated and not finite.
:::

::: exercise exr:vlc-random {level=2 compute=true}
Write a program that finds one vector of integers without a common factor for a point of $\mathbb{P}^n(\mathbb{Q})$. For $100$ random points of $\mathbb{P}^3(\mathbb{Q})$ and all primes below $30$, reduce this vector and compare it with the result of @alg:vlc-reduce. Why must you compare points and not vectors?
:::

::: exercise exr:vlc-lean {level=2 lean=true}
State and prove in Lean that a closed immersion of schemes is proper. Do not use an instance for proper morphisms: give the three parts of the definition.
:::

::: lean exr:vlc-lean
:::

## Talk about it

1. Explain to a friend why "each sequence has at most one limit" and "the diagonal is closed" say the same for a metric space. What takes the place of the sequence for schemes?
2. A rational number has a denominator, but a rational point of $\mathbb{P}^1$ is an integral point. How can both be true?
3. Which properties of a compact manifold does a proper scheme over a field have? Which picture of a compact set is wrong here?

Project: choose a rational point of $\mathbb{P}^2(\mathbb{Q})$ and a plane cubic curve over $\mathbb{Z}$ through it. Reduce the point and the curve modulo the primes below $30$, and mark the primes where the reduced point is singular on the reduced curve.
