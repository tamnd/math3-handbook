---
title: Nakayama's lemma
---

## The lemma

For a two-sided ideal $I$ and a left module $M$, the set $IM$ of finite sums $\sum a_i m_i$ with $a_i \in I$ is a submodule (@sec:lmod-carry-over).

::: theorem thm:jrad-nakayama (Nakayama's lemma)
Let $M$ be a finitely generated left $R$-module, and $J = J(R)$.

1. If $JM = M$, then $M = 0$.
2. If $N$ is a submodule with $N + JM = M$, then $N = M$.
:::

::: proof
1. Suppose $M \neq 0$, and take generators $m_1, \dots, m_n$ with $n \geq 1$ as small as possible. Since $m_1 \in JM$, and each element of $JM$ is a sum $\sum a_k y_k$ with $a_k \in J$ and $y_k$ a combination of the $m_i$, we get $m_1 = r_1 m_1 + \dots + r_n m_n$ with all $r_i \in J$, since $J$ is two-sided (@thm:jrad-characterizations). So $(1 - r_1) m_1 = r_2 m_2 + \dots + r_n m_n$. By @thm:jrad-characterizations, $1 - r_1$ is a unit. So $m_1$ is a combination of $m_2, \dots, m_n$, and these $n - 1$ elements generate $M$. This contradicts the choice of $n$.

2. The quotient $M/N$ is finitely generated, and $J(M/N) = (JM + N)/N = M/N$. By 1, $M/N = 0$.
:::

::: lean thm:jrad-nakayama
:::

This is **Nakayama's lemma**. The proof extends @exr:proj-kaplansky from local commutative rings to any ring.

The lemma needs finite generation. Let $R = \mathbb{Z}_{(p)}$, the fractions $a/b$ with $p \nmid b$. Its radical is $p\mathbb{Z}_{(p)}$, since $R$ is local. The module $M = \mathbb{Q}$ has $pM = M$, since $x = p \cdot (x/p)$, so $J(R)M = M$ and $M \neq 0$. Here $\mathbb{Q}$ is not finitely generated over $\mathbb{Z}_{(p)}$. For finitely many fractions there is an $e$ such that $p^e$ times each of them has no $p$ in its denominator. The same holds for their combinations, and so $1/p^{e+1}$ is not one of them.

## Lifting generators

::: corollary cor:jrad-lift-generators (Generators modulo the radical)
Let $M$ be finitely generated, and let $m_1, \dots, m_n \in M$ have images that generate $M/J(R)M$. Then $m_1, \dots, m_n$ generate $M$.
:::

::: proof
Let $N = Rm_1 + \dots + Rm_n$. Each $m \in M$ is $\sum r_i m_i$ modulo $J(R)M$, so $N + J(R)M = M$. By @thm:jrad-nakayama, $N = M$.
:::

::: lean cor:jrad-lift-generators
:::

Take $R = \mathbb{Z}/4$, with $J(R) = (2)$, and $M = R^2$ (@fig:jrad-nakayama). Then $JM = 2M$ has $4$ elements, and $M/JM \cong (\mathbb{Z}/2)^2$. The elements $u = (1, 2)$ and $v = (2, 3)$ map to $(1, 0)$ and $(0, 1)$, which generate $(\mathbb{Z}/2)^2$. So $u$ and $v$ generate $M$. Indeed the matrix with columns $u$ and $v$ has determinant $3 - 4 = -1$, a unit of $\mathbb{Z}/4$. The ideal must lie in the radical. For $M = \mathbb{Z}$ the image of $3$ generates $M/5M$, and $3$ does not generate $\mathbb{Z}$. Here $5\mathbb{Z} \not\subseteq J(\mathbb{Z}) = 0$.

::: figure fig:jrad-nakayama {fig=a6-jrad-nakayama width=0.85}
Left: the $16$ elements of $M = (\mathbb{Z}/4)^2$, with the $4$ elements of $JM = 2M$ in the accent colour. Right: the quotient $M/JM \cong (\mathbb{Z}/2)^2$. The elements $u = (1, 2)$ and $v = (2, 3)$ map to the basis $(1, 0)$ and $(0, 1)$ of the quotient, so they generate $M$.
:::

## Minimal generating sets over a local ring

A generating set of $M$ is minimal when no proper subset generates $M$. Over $\mathbb{Z}$ the sets $\{1\}$ and $\{2, 3\}$ are both minimal generating sets of $\mathbb{Z}$, of different sizes. Over a local ring this cannot happen.

::: proposition prop:jrad-minimal-generators (Minimal generating sets) {lean="none: this library has not stated the minimal generating sets and the bases yet"}
Let $R$ be a local ring with $\mathfrak{m} = J(R)$ and $D = R/\mathfrak{m}$, and let $M$ be finitely generated. Then $M/\mathfrak{m}M$ is a vector space over the division ring $D$ of finite dimension $d$. A finite set $m_1, \dots, m_n$ is a minimal generating set of $M$ exactly when the images form a basis of $M/\mathfrak{m}M$. So every minimal generating set has $d$ elements.
:::

::: proof
The ideal $\mathfrak{m}$ kills $M/\mathfrak{m}M$, so $M/\mathfrak{m}M$ is a $D$-module, spanned by the images of any generators of $M$. Let $m_1, \dots, m_n$ be a minimal generating set. The images span. If they were dependent, one image would lie in the span of the others. Then the others span $M/\mathfrak{m}M$, and by @cor:jrad-lift-generators they generate $M$, against minimality. So the images form a basis. Conversely, if the images form a basis, the $m_i$ generate $M$ by @cor:jrad-lift-generators. A proper subset has images that do not span, so it does not generate $M$. Bases of a $D$-vector space have the same size, by @thm:lmod-ibn-division.
:::

In $R = k[[x, y]]$ the units are the series with constant term $\neq 0$, so $R$ is local with $\mathfrak{m} = (x, y)$. Let $I = (x^2, xy, y^2)$. Then $\mathfrak{m}I$ is the set of series with no terms of degree below $3$, and $I/\mathfrak{m}I$ has the basis $x^2$, $xy$, $y^2$. So every minimal generating set of $I$ has $3$ elements. The set $\{x^2, xy, y^2, x^2 + y^3\}$ generates $I$ and is not minimal, since $x^2 + y^3$ and $x^2$ have the same image.

## Projective modules over a local ring

::: proposition prop:jrad-local-free (Projective modules over a local ring are free)
Let $R$ be a local ring. Each finitely generated projective left $R$-module $P$ is free.
:::

::: proof
Let $\mathfrak{m} = J(R)$, $D = R/\mathfrak{m}$, and choose $x_1, \dots, x_n \in P$ whose images form a basis of $P/\mathfrak{m}P$. Let $p : R^n \to P$ send $e_i$ to $x_i$. It is onto by @cor:jrad-lift-generators. Since $P$ is projective, $p$ splits (@thm:proj-equivalent), so $R^n \cong P \oplus K$ with $K = \ker p$. Then $K$ is finitely generated, as an image of $R^n$ under the projection. Reducing modulo $\mathfrak{m}$ gives $D^n \cong P/\mathfrak{m}P \oplus K/\mathfrak{m}K$. The dimensions give $n = n + \dim_D K/\mathfrak{m}K$, so $K = \mathfrak{m}K$. By @thm:jrad-nakayama, $K = 0$, and $p$ is an isomorphism.
:::

::: lean prop:jrad-local-free
:::

Without the local condition the proposition fails. In $T_2(k)$, which is not local, the first column $T_2(k) E_{11} = k E_{11}$ is a summand of the ring, so it is projective. It has dimension $1$, and a free module $T_2(k)^n$ has dimension $3n$.

::: check chk:jrad-nakayama
1. Do $(3, 1)$ and $(1, 3)$ generate $(\mathbb{Z}/9)^2$?
2. Over $\mathbb{Z}_{(3)}$, is $\{2, 3\}$ a minimal generating set of the ring? How many elements has a minimal generating set?
3. Find a minimal generating set of the ideal $(x^2, x^3)$ of $k[[x]]$.
:::
