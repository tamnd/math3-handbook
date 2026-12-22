---
title: The picture that comes back
---

## A permutation of the pixels

The cat map is the map $T(x, y) = (2x + y, \, x + y)$ of the torus $\mathbb{T}^2$ (@def:sst-cat-map). Its matrix $A = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}$ has the determinant $1$, so the inverse has integer entries too. Hence $T$ permutes the points $(i/N, j/N)$, the pixels of a picture.

Some power of a permutation of a finite set is the identity. So each picture comes back, whatever it shows, after the least $t \ge 1$ with $A^t \equiv I$ modulo $N$. This is the period of the cat map on the grid, and N10 computes it (@alg:sst-cat-period). For $N = 124$ it is $15$, for $N = 128$ it is $96$, and for $N = 150$ it is $300$. @fig:prc-periods shows no simple rule, since the period depends on the prime factors of $N$. None is above $3N$, and the period is $3N$ only for $N = 10$, $50$ and $250$.

::: figure fig:prc-periods {fig=n16-prc-periods width=0.95}
The period of the cat map on the grid of $N \times N$ pixels for $N \le 300$. The dashed line is $3N$.
:::

## No picture on the torus comes back

Now let the picture be a set $E$ on the torus itself, with $0 < m(E) < 1$ for the Lebesgue measure $m$. No power of $T$ is the identity. More is true: Chapter 4 proves that $m(E \cap T^{-n}E)$ tends to $m(E)^2$, and that no $T^n$ with $n \ge 1$ keeps $E$, even up to a null set.

Does a point come back? The points with rational coordinates do, because they lie on a grid. These are all the periodic points (@prop:sst-cat-periodic), and they are countable, so they form a null set.

What is left is a return *near* the start. A pixel is a small square $S$. Is there for $x \in S$ an $n \ge 1$ with $T^n x \in S$? The grid cannot tell us, since its period is not bounded in $N$. The next section says yes for almost every $x$, and infinitely often, for all maps that keep a finite measure. Three questions follow. How long does a return take on average? How soon do some points of $S$ come back? Can a point be near its start at the times $n, 2n, \dots, kn$ together?

::: check chk:prc-opening
1. Find the period of the cat map on the grid with $N = 2$ by hand.
2. Why can a picture with $N = 150$ return in less than $300$ steps?
3. The map $(i, j) \mapsto (2i, 2j)$ modulo $N$ is not a permutation for even $N$. What happens to a picture for $N = 4$?
:::
