---
title: Exercises
---

::: exercise exr:ptab-partitions-five {level=1}
List the seven partitions of 5 and draw their diagrams. Find the conjugate of each. Which partition is its own conjugate?
:::

::: exercise exr:ptab-list-three-two {level=1}
Find $f^{(3, 2)}$ by writing down all standard tableaux of shape $(3, 2)$. Give the ballot sequence of each. Check your number with @eq:ptab-recurrence.
:::

::: exercise exr:ptab-hooks-four-two-one {level=1}
Compute the hook lengths of $(4, 2, 1)$ and the number $f^{(4, 2, 1)}$.
:::

::: exercise exr:ptab-weight-chain {level=1}
Let $T$ be the tableau with the rows $1\,1\,2\,4$, $2\,3$ and $4$. Check that it is semistandard. Find its weight and the chain of partitions of @lem:ptab-strips. Which cells does each strip have?
:::

::: exercise exr:ptab-du-three-one {level=1}
Compute $DU(3, 1)$ and $UD(3, 1)$, and check that the difference is $(3, 1)$.
:::

::: exercise exr:ptab-catalan {level=2}
Show with the hook length formula that $f^{(n, n)} = \frac{1}{n + 1} \binom{2n}{n}$, the Catalan number $C_n$. Then give a bijection from the standard tableaux of shape $(n, n)$ to the [[dyck-path|Dyck paths]] of D2 with $2n$ steps.
:::

::: exercise exr:ptab-two-rows {level=2}
Let $\lambda = (a, b)$ and $\mu = (c, d)$ with $\mu \subseteq \lambda$, and let $N = a + b - c - d$. Show that

$$ f^{\lambda/\mu} = \binom{N}{a - c} - \binom{N}{a - d + 1} , $$

where a binomial coefficient $\binom{N}{k}$ with $k > N$ is $0$. Hint: read a standard tableau as a path in the plane that starts at $(c, d)$, and reflect the paths that break the condition.
:::

::: exercise exr:ptab-distributive {level=2}

1. Show that $\lambda \cap (\mu \cup \nu) = (\lambda \cap \mu) \cup (\lambda \cap \nu)$ for all partitions $\lambda, \mu, \nu$. A lattice with this rule for meet and join is called distributive.
2. Show that $\lambda$ covers exactly one partition if and only if its diagram is a rectangle with at least one cell.
:::

::: exercise exr:ptab-inverse-hg {level=2}
Let $\lambda = (3, 2)$. Find the reverse plane partition that belongs to the table $m$ with the rows $1\,0\,2$ and $0\,1$ under the bijection of @thm:ptab-hillman-grassl. Check your answer by taking the paths away again.
:::

::: exercise exr:ptab-small-walks {level=2}

1. Write down the closed walks of length 4 from $\emptyset$ to $\emptyset$ in Young's lattice.
2. Count the closed walks of length 6 by the partition that they reach after three steps. Compare with @prop:ptab-closed-walks.
:::

::: exercise exr:ptab-involution-compute {level=2 compute=true}
Compute $t_n$ for all $n \leq 20$ in two ways: by the recursion of @thm:ptab-involutions, and as the sum of the numbers $f^\lambda$ from the hook length formula. How many partitions $\lambda$ does the second way need for $n = 20$?
:::

::: exercise exr:ptab-hook-sum {level=2}
For a partition $\lambda$ let $n(\lambda) = \sum_{i \geq 1} (i - 1) \lambda_i$. Show that

$$ \sum_{c \in \lambda} h(c) = n(\lambda) + n(\lambda') + \lvert \lambda \rvert . $$
:::

::: exercise exr:ptab-square-rpp {level=2}
Show without @thm:ptab-hillman-grassl that the generating function of the reverse plane partitions of shape $(2, 2)$ is

$$ \frac{1}{(1 - q)(1 - q^2)^2(1 - q^3)} . $$

Hint: write the entries as $x$, $x + u$, $x + v$ and $x + \max(u, v) + w$.
:::

::: exercise exr:ptab-lean-conjugate {level=2}
In Mathlib a Young diagram is a term of the type `YoungDiagram`, a finite set of pairs of natural numbers with a closure rule. The conjugate of `μ` is `μ.transpose`. Prove in Lean that the conjugate has the same number of cells, and that the conjugate of the conjugate is the diagram. Then prove that conjugation keeps the order: `μ.transpose ≤ ν.transpose` if and only if `μ ≤ ν`. So conjugation is a symmetry of Young's lattice.
:::

::: exercise exr:ptab-walks-any-end {level=3}
For odd $k \geq 1$ let $k!! = 1 \cdot 3 \cdots k$, and let $(-1)!! = 1$. Show that for $n \geq 0$ the coefficient of $\lambda$ in $(U + D)^n \emptyset$ is

$$ \binom{n}{\lvert \lambda \rvert} \, (n - \lvert \lambda \rvert - 1)!! \, f^\lambda $$

if $n - \lvert \lambda \rvert$ is even and $\geq 0$, and that it is 0 otherwise. What does this say about walks?
:::

::: exercise exr:ptab-two-row-count {level=3}
Show that the number of standard tableaux with $n$ cells and at most two rows is $\binom{n}{\lfloor n/2 \rfloor}$. Then describe the ballot sequences that this number counts.
:::

::: exercise exr:ptab-naruse-strip {level=4}
Let $\lambda$ be a partition with $\ell \geq 1$ rows, and let $\mu = (\lambda_2 - 1, \dots, \lambda_\ell - 1)$. Then $\lambda/\mu$ consists of the cells $(i, j)$ of $\lambda$ with $(i + 1, j + 1) \notin \lambda$. We call it the rim of $\lambda$. Prove Naruse's formula for $\lambda/\mu$ in the following steps. A path means a sequence of cells of $\lambda$ from $(\ell, 1)$ to $(1, \lambda_1)$, in which each step goes up by 1 or right by 1.

1. Show that the sets $\lambda \setminus D$, for the excited diagrams $D$ of $\mu$, are exactly the sets of cells of the paths. In particular each path has $N = \lambda_1 + \ell - 1$ cells.
2. Call a cell $p$ of a path a valley under two conditions. It is the first cell, or the path comes to it from below. It is also the last cell, or the path leaves it to the right. A cell is a peak if the path comes to it from the left and leaves it upward. Show that for each path the sum of $h(p)$ over the valleys minus the sum of $h(p)$ over the peaks is $h(1, 1) = N$.
3. For a path $A$ let $F(A) = \prod_{c \in A} \frac{1}{h(c)}$, and let $G(\lambda) = \sum_A F(A)$, with $G(\emptyset) = 1$. Use part 2 to express $N\, G(\lambda)$ by the numbers $G$ of smaller partitions.
4. Show that $\frac{1}{N!} f^{\lambda/\mu}$ satisfies the same recursion, by looking at the cell with the entry 1.
:::
