---
title: Polish spaces
---

Analysis and probability work in spaces such as $\mathbb{R}^n$, the Cantor set and spaces of continuous functions. They are complete and they have a countable dense set. The topology of such a space is the object of descriptive set theory.

::: definition def:cplt-polish (Polish space)
A **Polish space** is a [[separable-space|separable]] completely metrizable space.
:::

::: lean def:cplt-polish
:::

The spaces $\mathbb{R}^n$, $[0, 1]$, the Cantor set and the Hilbert cube are Polish, and so is $\mathbb{P}$, since a subspace of a separable metric space is separable. A closed or open subspace of a Polish space is Polish, and so is each $G_\delta$ subspace, by @thm:cplt-alexandrov. A countable product of Polish spaces is Polish (@exr:cplt-product-polish). A Polish space is second countable, by @prop:metz-necessary. The space $\mathbb{Q}$ is separable and not Polish.

## The space of sequences of natural numbers

::: definition def:cplt-baire-sequence-space (Baire space of sequences)
The **Baire space of sequences** is the product $\mathcal{N} = \mathbb{N}^{\mathbb{N}}$ of countably many copies of the discrete space $\mathbb{N} = \{ 0, 1, 2, \dots \}$. Its points are the sequences $x = (x_0, x_1, x_2, \dots)$ of natural numbers.
:::

::: lean def:cplt-baire-sequence-space
:::

Descriptive set theory calls $\mathcal{N}$ the Baire space. We add "of sequences" to keep it apart from the Baire spaces of @def:baire-space. For a finite sequence $s = (s_0, \dots, s_{k - 1})$, the *cylinder* $N_s$ is the set of the $x \in \mathcal{N}$ that begin with $s$. The cylinders are the basic open sets of the product topology, and they are also closed: the complement of $N_s$ is the union of the cylinders $N_t$ with $t$ of length $k$ and $t \ne s$. The finite sequences form a tree, and a point of $\mathcal{N}$ is an infinite branch of the tree (@fig:cplt-opening).

For $x \ne y$, let $n$ be the least index with $x_n \ne y_n$ and put $d(x, y) = 2^{-n}$; put $d(x, x) = 0$. The ball of radius $2^{-k}$ about $x$ is the cylinder $N_{(x_0, \dots, x_k)}$. So $d$ is a compatible metric. It is complete. If $(x^{(m)})$ is a Cauchy sequence, then for each $n$ the coordinates $x^{(m)}_n$ are constant for large $m$, and the sequence converges to the point of these constant values. The sequences that are $0$ from some index on form a countable dense set. So $\mathcal{N}$ is Polish.

The irrational numbers look different, but they form a copy of $\mathcal{N}$. We treat the irrationals in $(0, 1)$, and @exr:cplt-irrationals-nn extends the result to $\mathbb{P}$. Each irrational $x \in (0, 1)$ has a unique expansion as a continued fraction
$$ x = \cfrac{1}{a_1 + \cfrac{1}{a_2 + \cfrac{1}{a_3 + \dotsb}}} $$
with integers $a_i \ge 1$, and each such sequence $(a_i)$ gives an irrational $x$. The $a_i$ are the partial quotients of $x$. The algorithm takes $a_1 = \lfloor 1/x \rfloor$ and continues with $1/x - a_1$.

::: theorem thm:cplt-nn-irrationals (The irrationals and $\mathcal{N}$)
The map $\Phi \colon \mathcal{N} \to \mathbb{P} \cap (0, 1)$ that sends $x$ to the irrational number with the partial quotients $x_0 + 1, x_1 + 1, x_2 + 1, \dots$ is a homeomorphism.
:::

::: proof
The map is a bijection by the uniqueness of the expansion. The numbers with the first partial quotients $a_1, \dots, a_k$ form the irrationals of an open interval $I(a_1, \dots, a_k)$. For $k = 1$ this interval is $(1/(a_1 + 1), 1/a_1)$, and at each step the interval of the next quotient is a subinterval, in the same way (@fig:cplt-continued-fraction). So $\Phi$ maps each cylinder onto the irrationals of an open interval, and $\Phi^{-1}$ is continuous. The intervals of the $k$-th step have lengths at most $2^{-(k - 1)}$, since the denominators of the endpoints grow at least as fast as the Fibonacci numbers. So for $x$ and $\varepsilon > 0$ there is a $k$ with $\Phi(N_{(x_0, \dots, x_k)})$ inside the $\varepsilon$-interval about $\Phi(x)$, and $\Phi$ is continuous.
:::

::: figure fig:cplt-continued-fraction {fig=g1-cplt-continued-fraction width=1.0}
The intervals of the irrationals in $(0, 1)$ with a given first partial quotient $a_1 = 1, 2, 3, \dots$; they accumulate at $0$. Below, the second partial quotient $a_2$ splits the interval with $a_1 = 2$ again. These intervals are the images of the cylinders of $\mathcal{N}$.
:::

So the irrationals are homeomorphic to $\mathcal{N}$. The space $\mathcal{N}$ is more than one example. It maps onto each Polish space.

::: theorem thm:cplt-polish-image (Polish spaces are images of $\mathcal{N}$)
Each nonempty Polish space $X$ is the image of a continuous map $f \colon \mathcal{N} \to X$.
:::

::: proof
Let $d$ be a complete compatible metric on $X$. Each nonempty closed set $F$ of $X$ is, for each $\varepsilon > 0$, the union of countably many nonempty closed sets of diameter at most $\varepsilon$. Take a countable dense subset $\{ p_0, p_1, \dots \}$ of $F$, which exists since $X$ is second countable, and the sets $F \cap \overline{B}(p_i, \varepsilon/2)$.

By this remark we choose, for each finite sequence $s$, a nonempty closed set $F_s$. Let $F_{()} = X$. Given $F_s$ with $s$ of length $k$, let $F_s = \bigcup_n F_{s n}$ with each $F_{s n}$ nonempty, closed and of diameter at most $2^{-k}$; repeat sets if the union has finitely many terms. For $x \in \mathcal{N}$ the sets $F_{(x_0, \dots, x_k)}$ are nested, closed and nonempty, and their diameters tend to $0$. By @thm:cmpl-cantor-intersection they have exactly one common point $f(x)$ (@fig:cplt-polish-image).

If $x$ and $y$ agree up to index $k$, then $f(x)$ and $f(y)$ lie in $F_{(x_0, \dots, x_k)}$, so $d(f(x), f(y)) \le 2^{-k}$. So $f$ is continuous. Let $p \in X$. Choose $n_0$ with $p \in F_{(n_0)}$, then $n_1$ with $p \in F_{(n_0, n_1)}$, and so on. Then $p = f(n_0, n_1, \dots)$, so $f$ maps onto $X$.
:::

::: lean thm:cplt-polish-image
:::

::: figure fig:cplt-polish-image {fig=g1-cplt-polish-image width=0.95}
The map of @thm:cplt-polish-image. On the left, the cylinders $N_{(0)}, N_{(1)}, N_{(2)}$ of $\mathcal{N}$ and the cylinders $N_{(1, 0)}, N_{(1, 1)}, N_{(1, 2)}$ inside $N_{(1)}$. On the right, a Polish space covered by closed sets $F_{(0)}, F_{(1)}, F_{(2)}$, which overlap, and by smaller closed sets inside $F_{(1)}$. Each cylinder maps into the closed set with the same index.
:::

::: check chk:cplt-polish
1. In $\mathcal{N}$, what is $d(x, y)$ for $x = (1, 2, 3, 0, 0, \dots)$ and $y = (1, 2, 4, 0, 0, \dots)$?
2. Is the cylinder $N_{(2, 5)}$ compact? (Look at the points $(2, 5, m, 0, 0, \dots)$.)
3. What are the first two partial quotients of $x = 3/(7 + \sqrt{2})$? Hint: compute $1/x$.
:::
