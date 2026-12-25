---
title: The integral over a box
---

In N1 we integrated over a closed interval $[a, b]$. In $\mathbb{R}^n$ the simplest sets that play the same part are boxes: products of closed intervals. A box in $\mathbb{R}^2$ is a rectangle with sides parallel to the axes, and a box in $\mathbb{R}^3$ is a rectangular solid such as a brick.

::: definition def:box (Box)
A **box** in $\mathbb{R}^n$ is a set
$$ Q = [a_1, b_1] \times [a_2, b_2] \times \dots \times [a_n, b_n] = \{ \mathbf{x} \in \mathbb{R}^n : a_i \le x_i \le b_i \text{ for } i = 1, \dots, n \} , $$
with $a_i < b_i$ for each $i$. Its volume is the product of the lengths of its sides,
$$ v(Q) = (b_1 - a_1)(b_2 - a_2) \cdots (b_n - a_n) . $$
:::

::: lean def:box
:::

In $\mathbb{R}^2$ the volume is the area, and in $\mathbb{R}^1$ a box is a closed interval and its volume is its length. A box is closed and bounded, so it is compact by @thm:heine-borel.

## Partitions of a box

To cut a box into smaller boxes, cut each side into intervals, as in @def:ri-partition.

::: definition def:box-partition (Partition of a box) {lean="none: this library uses the Lebesgue integral of Mathlib and has no partitions of a box"}
Let $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$ be a box. A **partition of the box** $Q$ is a list $P = (P_1, \dots, P_n)$, where each $P_i$ is a partition of the interval $[a_i, b_i]$. If $P_i$ cuts $[a_i, b_i]$ into the intervals $I_{i,1}, \dots, I_{i,k_i}$, then the sub-boxes of $P$ are the boxes
$$ R = I_{1,j_1} \times I_{2,j_2} \times \dots \times I_{n,j_n} , $$
one for each choice of the indices $j_1, \dots, j_n$. A partition $P'$ of $Q$ is a refinement of $P$ if each $P'_i$ contains all the points of $P_i$.
:::

A partition has $k_1 k_2 \cdots k_n$ sub-boxes. @fig:mult-box-partition shows a partition of a rectangle with 4 intervals on one side and 3 on the other, so with 12 sub-boxes. Two sub-boxes meet at most along a face, and together they fill $Q$.

::: figure fig:mult-box-partition {fig=n2-box-partition width=0.55}
A partition of the box $Q = [0, 3] \times [0, 2]$. The side $[0, 3]$ is cut at $0.8$, $1.5$ and $2.3$, and the side $[0, 2]$ at $0.7$ and $1.2$. There are $4 \cdot 3 = 12$ sub-boxes, and the sub-box $[0.8, 1.5] \times [1.2, 2]$ is shaded.
:::

::: lemma lem:mult-volume-sum (The volumes add up) {lean="none: the statement uses partitions of a box, which this library has not defined yet"}
Let $P$ be a partition of the box $Q$. Then the volumes of the sub-boxes of $P$ add up to $v(Q)$.
:::

::: proof
Let $P_i$ cut $[a_i, b_i]$ into $k_i$ intervals, and write $h_{i,j}$ for the length of the $j$-th of them. These lengths add up to $b_i - a_i$. Multiply out the product of these $n$ sums:
$$ v(Q) = \prod_{i=1}^n (b_i - a_i) = \prod_{i=1}^n \sum_{j=1}^{k_i} h_{i,j} = \sum_{j_1, \dots, j_n} h_{1,j_1} \cdots h_{n,j_n} . $$
Each term of the last sum is the volume of one sub-box, and each sub-box appears once.
:::

Two partitions $P$ and $P'$ of $Q$ have a common refinement: on each side take all the points of $P_i$ and of $P'_i$ together.

## Lower and upper sums

Let $f \colon Q \to \mathbb{R}$ be bounded. For each sub-box $R$ of a partition $P$, let
$$ m_R(f) = \inf \{ f(\mathbf{x}) : \mathbf{x} \in R \} , \qquad M_R(f) = \sup \{ f(\mathbf{x}) : \mathbf{x} \in R \} . $$
The lower sum and the upper sum of $f$ for $P$ are
$$ L(f, P) = \sum_R m_R(f) \, v(R) , \qquad U(f, P) = \sum_R M_R(f) \, v(R) , $$ {#eq:mult-sums}
with one term for each sub-box $R$ of $P$. When $f \ge 0$ and $n = 2$, the term $m_R(f) \, v(R)$ is the volume of a column with base $R$ that lies under the graph of $f$, as in @fig:mult-riemann-boxes at the start of this chapter. So the lower sum is the volume of a solid of columns under the graph, and the upper sum is the volume of a solid of columns that contains the region under the graph.

::: lemma lem:mult-refinement (Refinement) {lean="none: the statement uses lower and upper sums over partitions of a box, which this library has not defined yet"}
Let $f \colon Q \to \mathbb{R}$ be bounded.

1. If $P'$ is a refinement of $P$, then $L(f, P) \le L(f, P')$ and $U(f, P') \le U(f, P)$.
2. For any two partitions $P$ and $P'$ of $Q$, $L(f, P) \le U(f, P')$.
:::

::: proof
1. Each sub-box $R$ of $P$ is cut by $P'$ into sub-boxes $R'$, and these form a partition of $R$. By @lem:mult-volume-sum their volumes add up to $v(R)$. On each $R'$ the infimum of $f$ is at least the infimum on the larger set $R$, so
$$ m_R(f) \, v(R) = \sum_{R' \subseteq R} m_R(f) \, v(R') \le \sum_{R' \subseteq R} m_{R'}(f) \, v(R') . $$
Add over all $R$ to get $L(f, P) \le L(f, P')$. The proof for the upper sums is the same, with the inequality the other way.
2. Let $P''$ be a common refinement of $P$ and $P'$. For one partition, $L(f, P'') \le U(f, P'')$, because $m_R(f) \le M_R(f)$ on each sub-box. With part 1,
$$ L(f, P) \le L(f, P'') \le U(f, P'') \le U(f, P') . $$
:::

## The integral

So each lower sum is at most each upper sum. The definition of the integral now runs as in N1.

::: definition def:riemann-integral-box (Integral over a box) {lean="none: this library uses the Lebesgue integral of Mathlib and has no lower and upper integrals"}
Let $Q$ be a box in $\mathbb{R}^n$ and let $f \colon Q \to \mathbb{R}$ be bounded. The lower integral of $f$ is the supremum of $L(f, P)$ over all partitions $P$ of $Q$, and the upper integral is the infimum of $U(f, P)$. If they are equal, $f$ is integrable on $Q$, and their common value is the integral of $f$ over $Q$,
$$ \int_Q f = \int_Q f(\mathbf{x}) \, d\mathbf{x} . $$
For $n = 2$ we also write $\iint_Q f(x, y) \, dA$ and call it a **double integral**. For $n = 3$ we write $\iiint_Q f(x, y, z) \, dV$ and call it a **triple integral**. All of these are **multiple integrals**.
:::

By @lem:mult-refinement the lower integral is at most the upper integral. The criterion of N1 (@thm:riemann-criterion) carries over with the same proof.

::: proposition prop:mult-riemann-criterion (Riemann's criterion on a box) {lean="none: the statement uses lower and upper sums over partitions of a box, which this library has not defined yet"}
A bounded function $f \colon Q \to \mathbb{R}$ is integrable if and only if for each $\varepsilon > 0$ there is a partition $P$ of $Q$ with $U(f, P) - L(f, P) < \varepsilon$. Then $L(f, P) \le \int_Q f \le U(f, P)$ for each partition $P$.
:::

::: proof
If $f$ is integrable with integral $I$, choose $P'$ with $L(f, P') > I - \varepsilon/2$ and $P''$ with $U(f, P'') < I + \varepsilon/2$. Their common refinement $P$ has $U(f, P) - L(f, P) < \varepsilon$ by @lem:mult-refinement. Conversely, for each partition $P$ the lower and upper integrals lie between $L(f, P)$ and $U(f, P)$, so they differ by less than each $\varepsilon > 0$, and they are equal.
:::

::: example ex:mult-xy (The function $xy$ on the unit square)
Let $f(x, y) = xy$ on $Q = [0, 1] \times [0, 1]$, and let $P$ cut both sides into $n$ equal pieces. The sub-box $R_{ij} = [\frac{i-1}{n}, \frac{i}{n}] \times [\frac{j-1}{n}, \frac{j}{n}]$ has the volume $1/n^2$. Since $f$ grows in $x$ and in $y$, its smallest value on $R_{ij}$ is $(i - 1)(j - 1)/n^2$ and its largest value is $ij/n^2$. The double sum splits into a product:
$$ L(f, P) = \frac{1}{n^4} \sum_{i=1}^n \sum_{j=1}^n (i - 1)(j - 1) = \frac{1}{n^4} \Big( \sum_{i=1}^n (i - 1) \Big)^2 = \Big( \frac{n - 1}{2n} \Big)^2 . $$
In the same way $U(f, P) = \big(\frac{n + 1}{2n}\big)^2$. The difference is $U - L = \frac{(n+1)^2 - (n-1)^2}{4n^2} = \frac1n$, so $f$ is integrable by @prop:mult-riemann-criterion. Both sums tend to $\frac14$, so $\iint_Q xy \, dA = \frac14$.
:::

As in N1 (@def:riemann-sum), a Riemann sum chooses a point $\mathbf{t}_R$ in each sub-box and forms $\sum_R f(\mathbf{t}_R) \, v(R)$. It lies between $L(f, P)$ and $U(f, P)$, so for an integrable function it is close to the integral when $U(f, P) - L(f, P)$ is small.

::: check chk:mult-boxes
1. Let $f(x, y) = x + y$ on $Q = [0, 1] \times [0, 2]$, and cut each side into two equal intervals. Compute $L(f, P)$ and $U(f, P)$.
2. Show that a constant function $c$ is integrable on each box $Q$, with $\int_Q c = c \, v(Q)$.
:::
