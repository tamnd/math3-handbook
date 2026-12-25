---
title: Sequences
---

A word is a sequence of letters, a composition is a sequence of parts, and a tiling of a strip is a sequence of tiles. The sequence construction makes all of them at once. Its operation on generating functions is the formal geometric series $1/(1 - A)$, and this section uses it to count compositions with all kinds of restrictions.

## The sequence construction

::: definition def:smb-sequence (Sequence construction)
Let $\mathcal{B}$ be a class with no object of size 0. The **sequence construction** $\operatorname{SEQ}(\mathcal{B})$ is the class of the finite sequences $(\beta_1, \dots, \beta_k)$ with $k \ge 0$ and each $\beta_i \in \mathcal{B}$, with the size $\lvert \beta_1 \rvert + \dots + \lvert \beta_k \rvert$. So
$$ \operatorname{SEQ}(\mathcal{B}) = \mathcal{E} + \mathcal{B} + \mathcal{B} \times \mathcal{B} + \mathcal{B} \times \mathcal{B} \times \mathcal{B} + \cdots . $$
:::

::: lean def:smb-sequence
:::

The empty sequence, with $k = 0$, is the object of size 0. The condition $b_0 = 0$ is needed. If $\mathcal{B}$ had an object $\varepsilon$ of size 0, then the sequences $(\varepsilon)$, $(\varepsilon, \varepsilon)$, $(\varepsilon, \varepsilon, \varepsilon)$ and so on would all have the size 0, and $\operatorname{SEQ}(\mathcal{B})$ would not be a class.

::: theorem thm:smb-sequence (The sequence construction) {lean="none: needs `Nat.card` of the fibers of lists of an infinite class, long"}
Let $\mathcal{B}$ be a class with $b_0 = 0$. Then $\operatorname{SEQ}(\mathcal{B})$ is a class, and its generating function is
$$ \operatorname{SEQ}(\mathcal{B})(x) = \frac{1}{1 - B(x)} . $$ {#eq:smb-sequence}
:::

::: proof
Since $b_0 = 0$, each object of $\mathcal{B}$ has a size at least 1, and a sequence of size $n$ has at most $n$ terms. So the sequences of size $n$ lie in the finite union of the products $\mathcal{B}^k$ with $k \le n$, and there are finitely many. By @thm:smb-sum-product, the sequences with $k$ terms have the generating function $B(x)^k$. Since $B(x)^k$ has no term below $x^k$, the sum $\sum_{k \ge 0} B(x)^k$ is a formal power series, whose coefficient of $x^n$ is a finite sum over $k \le n$. It is the inverse of $1 - B(x)$, as in the formal geometric series of @thm:geometric-series-formal, since $(1 - B) \sum_{k=0}^{K} B^k = 1 - B^{K+1}$ agrees with 1 below $x^{K+1}$.
:::

The words over an alphabet of $m$ letters are $\operatorname{SEQ}(\mathcal{Z} + \dots + \mathcal{Z})$, so their generating function is $1/(1 - mx)$ and there are $m^n$ words of length $n$. The regular languages of @sec:tfm-automata are built from letters by sums, products and the sequence construction, which is one reason why their generating functions are rational.

## Compositions

::: definition def:smb-composition (Composition)
A **composition of an integer** $n \ge 0$ is a sequence $(c_1, \dots, c_k)$ of positive integers with $c_1 + \dots + c_k = n$. The $c_i$ are its parts, and $k$ is the number of parts.
:::

::: lean def:smb-composition
:::

A [[integer-partition|partition]] is a composition with the order of the parts forgotten. The compositions of 3 are $3$, $2 + 1$, $1 + 2$ and $1 + 1 + 1$, while 3 has only three partitions. @fig:smb-compositions draws the compositions of 4.

::: figure fig:smb-compositions {fig=d2-smb-compositions width=0.85}
The 8 compositions of 4 as a bar of 4 unit boxes cut into pieces. Each piece is a part and has its own colour. A composition is a choice of cuts among the 3 gaps between the boxes, so there are $2^3$ of them.
:::

::: proposition prop:smb-compositions (Counting compositions) {lean="none: this library has only the number of all compositions, not the generating function"}
Let $S$ be a set of positive integers and let $c_S(n)$ be the number of compositions of $n$ with all parts in $S$. Then
$$ \sum_{n \ge 0} c_S(n) \, x^n = \frac{1}{1 - \sum_{s \in S} x^s} . $$ {#eq:smb-compositions}
For $S$ the set of all positive integers, the series is $(1 - x)/(1 - 2x)$, and $n \ge 1$ has $2^{n-1}$ compositions. Exactly $\binom{n-1}{k-1}$ of them have $k$ parts.
:::

::: proof
Let $\mathcal{I}_S$ be the class of the integers in $S$, with $s$ of size $s$. Its generating function is $\sum_{s \in S} x^s$, and the compositions with parts in $S$ are $\operatorname{SEQ}(\mathcal{I}_S)$. So @eq:smb-compositions is @eq:smb-sequence. For all positive integers, $\sum_{s \ge 1} x^s = x/(1 - x)$, and
$$ \frac{1}{1 - \frac{x}{1 - x}} = \frac{1 - x}{1 - 2x} = 1 + \sum_{n \ge 1} 2^{n-1} x^n . $$
The compositions with $k$ parts are $\mathcal{I}^k$, with the series $x^k/(1 - x)^k$, and its coefficient of $x^n$ is $\binom{n-1}{k-1}$ by @eq:gf-negative-powers.
:::

The picture of @fig:smb-compositions gives the same counts without series. A composition of $n$ is a set of cuts among the $n - 1$ gaps of a bar, and a composition with $k$ parts is a set of $k - 1$ cuts. The series pays off when the parts are restricted.

- Parts in $\{1, 2\}$: the series is $1/(1 - x - x^2)$ and the count is the Fibonacci number $F_{n+1}$. These are the tilings of a $1 \times n$ strip by squares and dominoes, and also the domino tilings of the $2 \times n$ strip of @prop:tfm-domino-2n.
- Odd parts: $\sum_{s \text{ odd}} x^s = x/(1 - x^2)$, and the series is $(1 - x^2)/(1 - x - x^2)$. Its coefficients are $F_n$ for $n \ge 1$, as @exr:smb-odd-parts asks you to show.
- Parts at least 2: the series is $(1 - x)/(1 - x - x^2)$, and the count is $F_{n-1}$ for $n \ge 2$.

## Restricted sequences

Variants of $\operatorname{SEQ}$ fix the number of terms. The class $\operatorname{SEQ}_k(\mathcal{B}) = \mathcal{B}^k$ of the sequences with exactly $k$ terms has the series $B(x)^k$, and $\operatorname{SEQ}_{\ge k}(\mathcal{B})$ has the series $B(x)^k/(1 - B(x))$. So the class $\mathcal{I}$ of the positive integers is $\operatorname{SEQ}_{\ge 1}(\mathcal{Z})$, with the series $x/(1 - x)$: an integer is a nonempty sequence of units. The construction can be nested. A composition is $\operatorname{SEQ}(\operatorname{SEQ}_{\ge 1}(\mathcal{Z}))$, and the series of @prop:smb-compositions is the operation $1/(1 - A)$ applied to $A = x/(1 - x)$.

A word over $\{0, 1\}$ with no two adjacent ones is a sequence of blocks $0$ and $10$, followed by an optional final $1$. So the class is $\operatorname{SEQ}(\mathcal{Z} + \mathcal{Z}^2) \times (\mathcal{E} + \mathcal{Z})$, with the series $(1 + x)/(1 - x - x^2)$. Chapter 6 found the same series with a transfer matrix. Here the description is the proof, with no states to choose.

::: check chk:smb-sequence
1. How many compositions of 6 have all parts in $\{1, 3\}$?
2. How many compositions of 7 have exactly 3 parts?
3. Describe the words over $\{a, b\}$ in which each run of $a$ has even length by the constructions, and find their series.
:::
