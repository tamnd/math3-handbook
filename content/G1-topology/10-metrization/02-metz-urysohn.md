---
title: The Urysohn metrization theorem
---

The cube $[0, 1]^{\mathbb{N}}$ is metrizable, and each of its subspaces is metrizable. So a space is metrizable when it embeds in this cube. Chapter 7 embedded each completely regular space in a cube $[0, 1]^J$, with one coordinate for each continuous function to $[0, 1]$. For a cube with countably many coordinates we need a countable family of functions that still separates points from closed sets.

::: lemma lem:metz-embedding (Embedding by countably many functions)
Let $X$ be a $T_1$ space, and let $f_1, f_2, \dots \colon X \to [0, 1]$ be continuous. Suppose that for each open set $W$ and each $x \in W$ there is an $n$ with $f_n(x) > 0$ and $f_n = 0$ on $X \setminus W$. Then the map $F(x) = (f_n(x))_{n \ge 1}$ is an embedding of $X$ in $[0, 1]^{\mathbb{N}}$.
:::

::: proof
The map $F$ is continuous by @thm:spq-product-universal, since its coordinates are continuous. Let $x \ne y$. The set $W = X \setminus \{ y \}$ is open, since $X$ is a $T_1$ space, and it contains $x$. So some $f_n$ has $f_n(x) > 0 = f_n(y)$, and $F(x) \ne F(y)$. So $F$ is injective.

It remains to show that $F$ maps each open set $W$ of $X$ to an open set of the subspace $F(X)$. Let $x \in W$, and choose $n$ with $f_n(x) > 0$ and $f_n = 0$ outside $W$. The set $V = \{ t : t_n > 0 \}$ is open in the cube, and $F(x) \in V$. If $F(y) \in V$, then $f_n(y) > 0$, so $y \in W$. So $V \cap F(X)$ is an open set of $F(X)$ with $F(x) \in V \cap F(X) \subseteq F(W)$. As $x$ was any point of $W$, the set $F(W)$ is open in $F(X)$.
:::

Regularity and a countable basis give such a family.

::: theorem thm:metz-urysohn (Urysohn metrization theorem)
A regular second countable space $X$ embeds in $[0, 1]^{\mathbb{N}}$. So it is metrizable.
:::

::: proof
A second countable space is a Lindelöf space by @thm:sax-second-countable, so $X$ is normal by @thm:sax-lindelof-normal. Let $\mathcal{B}$ be a countable basis. Call a pair $(B, B')$ of sets of $\mathcal{B}$ good when $\overline{B} \subseteq B'$. There are countably many good pairs. For each good pair, @thm:ury-urysohn gives a continuous $g \colon X \to [0, 1]$ with $g = 1$ on $\overline{B}$ and $g = 0$ on the closed set $X \setminus B'$. List these functions as $f_1, f_2, \dots$, with repeats if there are only finitely many.

Let $W$ be open and $x \in W$. Choose $B' \in \mathcal{B}$ with $x \in B' \subseteq W$. By @prop:sax-regular-nbhd there is an open $O$ with $x \in O$ and $\overline{O} \subseteq B'$. Choose $B \in \mathcal{B}$ with $x \in B \subseteq O$. Then $\overline{B} \subseteq \overline{O} \subseteq B'$, so $(B, B')$ is a good pair, and its function $f_n$ has $f_n(x) = 1$ and $f_n = 0$ outside $B'$, so outside $W$. By @lem:metz-embedding the map $F = (f_n)_n$ embeds $X$ in $[0, 1]^{\mathbb{N}}$. The cube is metrizable, for example by the metric $\sum_n 2^{-n} |s_n - t_n|$ of Section 3, and so is each of its subspaces.
:::

::: lean thm:metz-urysohn
:::

@fig:metz-hilbert-cube shows the two steps of the proof. The Hilbert cube $H$ of @def:cpt-hilbert-cube is homeomorphic to $[0, 1]^{\mathbb{N}}$, so the theorem places $X$ inside $H$.

::: figure fig:metz-hilbert-cube {fig=g1-metz-hilbert-cube width=1.0}
(a) A good pair $(B, B')$ with $\overline{B} \subseteq B'$, and the Urysohn function for it: it is $1$ on $\overline{B}$ and $0$ outside $B'$. (b) The first three coordinates of the embedding: a copy of $X$ in the box $[0, 1] \times [0, 1/2] \times [0, 1/3]$, which is the first face of the Hilbert cube $H$.
:::

Urysohn proved the theorem for normal spaces, in a paper that appeared in 1925, after his death. Tychonoff showed in a short paper of 1926 that a regular second countable space is normal, which is the first step of the proof above.

::: corollary cor:metz-separable (Separable metrizable spaces)
For a regular space $X$ these properties are equivalent.

1. $X$ is second countable.
2. $X$ is metrizable and separable.
3. $X$ is homeomorphic to a subspace of $[0, 1]^{\mathbb{N}}$.
:::

::: proof
The theorem shows that 1 implies 3. A subspace of $[0, 1]^{\mathbb{N}}$ is metrizable. The cube is second countable by @prop:sax-products, and so is each subspace, so it is separable. So 3 implies 2. A separable metrizable space is second countable by @prop:metz-necessary, so 2 implies 1.
:::

::: lean cor:metz-separable
:::

So among the regular spaces, the second countable ones are exactly the separable metrizable ones. A metrizable space need not be second countable: an uncountable discrete space is metrizable, and its points form an uncountable family of disjoint open sets. Section 5 removes the countability from the theorem.

::: check chk:metz-urysohn
1. Which step of the proof of @thm:metz-urysohn uses the $T_1$ condition?
2. The plane $\mathbb{R}^2$ has the countable basis of open discs with rational centres and rational radii. Name a good pair, and sketch its Urysohn function.
3. The Sorgenfrey line is regular and has a countable dense set. Why does the theorem not apply?
:::
