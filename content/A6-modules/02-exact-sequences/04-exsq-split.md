---
title: Splitting
---

## The splitting lemma over any ring

A short exact sequence $0 \to N \xrightarrow{f} M \xrightarrow{g} P \to 0$ [[split-exact-sequence|splits]] when $g$ has a right inverse $s$, a homomorphism with $gs = \mathrm{id}_P$. A4 proved the splitting lemma (@thm:modh-split): the sequence splits exactly when $f$ has a left inverse, and exactly when there is an isomorphism $N \oplus P \to M$ that fits the maps. The proof uses sums, kernels and the exactness of the row and never multiplies two scalars, so it holds word for word for left modules over any ring. The short five lemma gives the last condition at once. If $s$ exists, the map $h(n, p) = f(n) + s(p)$ is a map of short exact sequences from $0 \to N \to N \oplus P \to P \to 0$ to the given one, with the identity at both ends. So $h$ is an isomorphism by @prop:exsq-short-five.

## Sequences that do not split

Let $p$ be a prime. The sequence
$$ 0 \to \mathbb{Z}/p \xrightarrow{\ f\ } \mathbb{Z}/p^2 \xrightarrow{\ g\ } \mathbb{Z}/p \to 0, \qquad f(x) = px, \quad g(x) = x \bmod p, $$ {#eq:exsq-zp2}
is exact: $f$ is one to one, $g$ is onto, and both $\operatorname{im} f$ and $\ker g$ are the multiples of $p$. It does not split. A splitting $s$ would send $1$ to an element $y$ with $py = s(p \cdot 1) = s(0) = 0$. In $\mathbb{Z}/p^2$ the elements with $py = 0$ are the multiples of $p$, and $g$ sends them to $0$, not to $1$. Another way to see it: a splitting would give $\mathbb{Z}/p^2 \cong \mathbb{Z}/p \oplus \mathbb{Z}/p$, but $\mathbb{Z}/p^2$ has an element of order $p^2$ and $\mathbb{Z}/p \oplus \mathbb{Z}/p$ has none. @fig:exsq-split compares the two groups of order $4$.

::: figure fig:exsq-split {fig=a6-exsq-split width=0.9}
The addition tables of $\mathbb{Z}/2 \oplus \mathbb{Z}/2$, where $ab$ stands for $(a, b)$, and of $\mathbb{Z}/4$, in the order $0, 2, 1, 3$. The tinted cells are the sums that fall in the subgroup of the first two elements. The outlined cells hold $x + x$ for the two elements $x$ over $1$. On the left they hold $(0, 0)$, so the sequence splits. On the right they hold $2$, so no element over $1$ has order $2$ and the sequence does not split.
:::

## Over a division ring every sequence splits

Over a field every short exact sequence of vector spaces splits (A2, @prop:quo-split). The proof works over a division ring.

::: proposition prop:exsq-division-ring-splits (Sequences over a division ring split)
Let $D$ be a division ring. Every short exact sequence $0 \to N \to M \xrightarrow{g} P \to 0$ of left $D$-modules splits.
:::

::: proof
The proof of A2 that every vector space has a basis (@thm:fld-basis-exists) uses Zorn's lemma, sums, and the inverses of nonzero scalars. It never uses $ab = ba$, so it holds for left $D$-modules: $P$ has a basis, so $P$ is free. A short exact sequence that ends in a free module splits (A4, @prop:modh-free-splits), and that proof also holds over any ring: choose $m_i$ with $g(m_i) = e_i$ for each basis vector $e_i$ of $P$, and let $s(e_i) = m_i$.
:::

::: lean prop:exsq-division-ring-splits
:::

So over a division ring every submodule is a direct summand. Chapter 10 shows that the rings with this property for all their modules are exactly the semisimple rings, such as $M_n(D)$ and the group algebras $\mathbb{C}[G]$ of finite groups. Over $\mathbb{Z}$ the property fails, as @eq:exsq-zp2 shows.

::: check chk:exsq-split
1. Does $0 \to \mathbb{Z}/2 \xrightarrow{f} \mathbb{Z}/6 \xrightarrow{g} \mathbb{Z}/3 \to 0$ split, with $f(x) = 3x$ and $g(x) = x \bmod 3$? Give $s$ if it does.
2. Does $0 \to 2\mathbb{Z} \to \mathbb{Z} \to \mathbb{Z}/2 \to 0$ split?
3. Over $\mathbb{H}$, the left module $\mathbb{H}^2$ has the submodule $\mathbb{H} \cdot (1, i)$. Find a complement.
:::
