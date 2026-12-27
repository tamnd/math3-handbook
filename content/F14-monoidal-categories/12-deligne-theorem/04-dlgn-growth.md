---
title: Growth
---

The power $(K^d)^{\otimes n}$ has the dimension $d^n$. In a general abelian category there are no dimensions of spaces, but we can count simple pieces. How many pieces must $X^{\otimes n}$ have if no Schur functor kills $X$?

For $n = 3$ the decomposition $X^{\otimes 3} \cong S_{(3)}(X) \oplus S_{(2, 1)}(X)^2 \oplus S_{(1^3)}(X)$ has $1 + 2 + 1 = 4$ parts. For general $n$ it has $\sum_\lambda f^\lambda$ parts. For $n = 1, \dots, 9$ these numbers are $1, 2, 4, 10, 26, 76, 232, 764, 2620$. They grow faster than each power $N^n$.

::: definition def:dlgn-growth (Moderate growth)
Let $\mathcal{C}$ be a monoidal abelian category. An object $X$ has **moderate growth** if there is a natural number $N$ such that for all $n \geq 0$ the object $X^{\otimes n}$ has finite length and
$$ \operatorname{length}(X^{\otimes n}) \leq N^n . $$ {#eq:dlgn-moderate}
:::

A representation $V$ of a group has moderate growth with $N = \dim V$, since a chain of subrepresentations is a chain of subspaces. In general, let $F \colon \mathcal{C} \to \mathsf{sVect}_K$ be an exact faithful strong monoidal functor to super spaces of finite dimension. By @lem:rgpv-length $N = \dim F(X)$ works for $X$, where we count the even and the odd basis vectors. So moderate growth of all objects is necessary for a functor to super spaces.

::: proposition prop:dlgn-growth-schur (Growth and Schur functors)
Let $K$ have characteristic 0. Let $\mathcal{C}$ be a symmetric monoidal abelian category that is linear over $K$, and let $X$ be an object.

1. If $S_\lambda(X) \neq 0$ for all partitions $\lambda$ of $n$, then $\operatorname{length}(X^{\otimes n}) \geq \sum_{\lambda \vdash n} f^\lambda \geq \sqrt{n!}$.
2. If $X$ has moderate growth, then $S_\lambda(X) = 0$ for some $\lambda$.
3. If $S_\mu(X) = 0$ and the diagram of $\mu$ is contained in that of $\lambda$, then $S_\lambda(X) = 0$.
:::

::: proof
*Part 1.* An abelian category has direct sums and split idempotents, so @thm:dlgn-schur-decomposition holds. It writes $X^{\otimes n}$ as a direct sum of $\sum_\lambda f^\lambda$ nonzero objects. The partial sums are a chain of this length. By @prop:ytab-sum-squares $\sum_\lambda (f^\lambda)^2 = n!$, and $(\sum_\lambda f^\lambda)^2 \geq \sum_\lambda (f^\lambda)^2$.

*Part 2.* Assume $S_\lambda(X) \neq 0$ for all $\lambda$. By part 1 and @eq:dlgn-moderate $n! \leq N^{2 n}$ for all $n$. But $n! / N^{2 n}$ is multiplied by $(n + 1) / N^2$ when $n$ grows by 1, and this factor is at least $2$ for $n + 1 \geq 2 N^2$. So the quotient has no bound, a contradiction.

*Part 3.* Let $\mu \vdash m$ and $\lambda \vdash n$. We use the branching rule (@thm:ytab-branching) $n - m$ times: $S^\mu$ is a summand of the restriction of $S^\lambda$ to $S_m$. So $e_\mu \in K[S_m] \subseteq K[S_n]$ acts on $S^\lambda$ by a matrix with some nonzero entry $a$, in row $i$ and column $j$ say. Then $E^\lambda_{1i} \, e_\mu \, E^\lambda_{j1} = a \, e_\lambda$. The idempotent $P(e_\mu)$ on $X^{\otimes n}$ has the image $S_\mu(X) \otimes X^{\otimes (n - m)} = 0$. So $P(e_\mu) = 0$, and $P(e_\lambda) = a^{-1} P(E^\lambda_{1i}) P(e_\mu) P(E^\lambda_{j1}) = 0$.
:::

::: figure fig:dlgn-growth {fig=f14-dlgn-growth width=0.95}
The number $\sum_\lambda f^\lambda$ (points) and the lower bound $\sqrt{n!}$ (curve), with the lines $2^n$ and $3^n$. The vertical scale is logarithmic. An object that no Schur functor kills has a length above the points. The curve passes $2^n$ at $n = 9$ and $3^n$ at $n = 22$.
:::

The two crossings are where $n! > N^{2n}$ holds for the first time: $9! = 362880 > 4^9 = 262144$, and $22! > 9^{22}$.

Part 3 explains the shape in @fig:dlgn-hook-shape. The diagrams with $S_\lambda(X) \neq 0$ are closed under removing boxes. If one box $(p + 1, q + 1)$ is missing in all of them, then they fill at most $p$ rows and $q$ columns.

## Dimensions are integers

The dimension formula gives a test that needs only one number.

::: corollary cor:dlgn-integer (Moderate growth makes the dimension an integer)
Let $K$ have characteristic 0. Let $\mathcal{C}$ be an abelian category that is a compact closed linear monoidal category over $K$ with $\operatorname{End}(I) = K$. If $\dim X$ is not an integer, then $\operatorname{length}(X^{\otimes n}) \geq \sqrt{n!}$ for all $n$, and $X$ does not have moderate growth.
:::

::: proof
The contents are integers. So no factor $t + c(i, j)$ of @eq:dlgn-dimension is $0$, and $\dim S_\lambda(X) \neq 0$ for all $\lambda$. Hence $S_\lambda(X) \neq 0$, and @prop:dlgn-growth-schur applies.
:::

A dimension that is an integer proves nothing: we will see an object of dimension $-1$ that is no odd line and does not have moderate growth (@prop:dlgn-no-fibre).

::: check chk:dlgn-growth
1. Compute $\sum_\lambda f^\lambda$ for $n = 4$ from the hook lengths, and compare it with $\sqrt{4!}$.
2. Which $\lambda$ with $S_\lambda(X) = 0$ do we get if $X^{\otimes n}$ has length at most $2^n$ for all $n$? Give a bound for $\lvert \lambda \rvert$ from the numbers at the start of this section.
3. Let $S_\lambda(X) = 0$ for $\lambda = (2, 2)$ in a category as in @cor:dlgn-integer. Which values can $\dim X$ have?
:::
