---
title: The proof by lattice points
---

Eisenstein's lemma writes both $\left(\frac{q}{p}\right)$ and $\left(\frac{p}{q}\right)$ as signs of counts of lattice points. The two counts fill a rectangle, and this proves the law.

::: proposition prop:rcp-lattice-count (Two counts fill a rectangle)
Let $p$ and $q$ be distinct odd primes, $h = (p - 1)/2$ and $k = (q - 1)/2$. Then
$$
\sum_{x=1}^{h} \left\lfloor \frac{qx}{p} \right\rfloor + \sum_{y=1}^{k} \left\lfloor \frac{py}{q} \right\rfloor = hk.
$$
:::

::: proof
Count the $hk$ lattice points $(x, y)$ of the rectangle $1 \leq x \leq h$, $1 \leq y \leq k$. None lies on the diagonal $py = qx$, since $p \mid qx$ would force $p \mid x$, and $0 < x < p$. A point lies below the diagonal when $y < qx/p$. For a fixed $x$, these are the $y$ with $1 \leq y \leq \lfloor qx/p \rfloor$, and all of them are in the rectangle, since $qx/p < q/2$ gives $\lfloor qx/p \rfloor \leq k$. So the first sum counts the points below the diagonal. In the same way, with the roles of $x$ and $y$ exchanged, the second sum counts the points above it.
:::

::: lean prop:rcp-lattice-count
:::

@fig:rcp-lattice-counts shows the count for $p = 5$ and $q = 7$: 3 points below, 3 above, and $2 \cdot 3 = 6$ in all.

::: figure fig:rcp-lattice-counts {fig=t1-rcp-lattice-counts width=0.5}
The rectangle for $p = 5$ and $q = 7$. The diagonal $5y = 7x$ separates the points $(1, 1)$, $(2, 1)$, $(2, 2)$ below it from $(1, 2)$, $(1, 3)$, $(2, 3)$ above it. Both counts are 3, so $\left(\frac{7}{5}\right) = \left(\frac{5}{7}\right) = -1$.
:::

## The proof

We can now prove @thm:rcp-reciprocity.

::: proof (Proof of quadratic reciprocity)
Both $p$ and $q$ are odd. By Eisenstein's lemma, $\left(\frac{q}{p}\right) = (-1)^{T_1}$ and $\left(\frac{p}{q}\right) = (-1)^{T_2}$, where $T_1$ and $T_2$ are the two sums of @prop:rcp-lattice-count. So
$$
\left(\frac{q}{p}\right) \left(\frac{p}{q}\right) = (-1)^{T_1 + T_2} = (-1)^{hk} = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}.
$$
:::

The whole proof has three steps: Gauss's lemma (@thm:qres-gauss-lemma), Eisenstein's lemma (@thm:rcp-eisenstein) and the count of the rectangle. Each step uses only remainders and parities. The proof explains the sign: it is the parity of the number of points of a rectangle. The rectangle has an odd number of points exactly when both of its sides $h$ and $k$ are odd.

Gauss's third proof of 1808 counted in the same way, but without the picture. Eisenstein drew the lattice points in 1844 [@eisenstein1844], in a note of three pages, while he was a student in Berlin.

::: check chk:rcp-lattice
1. For $p = 3$ and $q = 7$, draw the rectangle and count the points below and above the diagonal.
2. Check @prop:rcp-lattice-count for $p = 11$ and $q = 13$, and deduce $\left(\frac{11}{13}\right) \left(\frac{13}{11}\right)$.
:::
