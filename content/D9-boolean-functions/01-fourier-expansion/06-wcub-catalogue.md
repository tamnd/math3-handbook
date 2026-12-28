---
title: A catalogue
---

This section computes the expansions of the functions that occur again and again in this volume. Each computation uses one of three tools: the formula @eq:wcub-point for a point, a product over disjoint blocks of coordinates, or a symmetry of the function.

## Dictators, parities and AND

The **dictator function** $x \mapsto x_i$ copies one coordinate. It is the character $\chi_{\{i\}}$, so it has one nonzero coefficient, $\hat{f}(\{i\}) = 1$, and all its weight is at level 1. Its negative $-x_i$ is an anti-dictator. The parity $\chi_S$ has the single coefficient 1 at $S$, and its weight is all at level $|S|$.

The function $\mathrm{AND}_n$ is $-1$ only at the point $(-1, \dots, -1)$. By @eq:wcub-point the indicator of this point is $\prod_i \frac{1 - x_i}{2} = 2^{-n} \sum_S (-1)^{|S|} \chi_S$. So

$$ \mathrm{AND}_n = 1 - 2 \cdot 2^{-n} \sum_{S \subseteq [n]} (-1)^{|S|} \chi_S = \big( 1 - 2^{1-n} \big) + \sum_{S \ne \emptyset} (-1)^{|S|+1} \, 2^{1-n} \, \chi_S . $$ {#eq:wcub-and}

For $n \ge 2$ all $2^n$ coefficients are nonzero: the coefficient at $\emptyset$ is $1 - 2^{1-n} > 0$, and the others have the absolute value $2^{1-n}$. For $n = 1$ the formula gives $\mathrm{AND}_1 = x_1$, with the coefficient $0$ at $\emptyset$. For $n = 3$ the coefficient at $\emptyset$ is $\frac{3}{4}$, each set of one or three elements has $\frac{1}{4}$, and each pair has $-\frac{1}{4}$.

For large $n$ the weight of $\mathrm{AND}_n$ is almost all at level 0: $W^0[\mathrm{AND}_n] = (1 - 2^{1-n})^2$. The rest, $1 - (1 - 2^{1-n})^2 = 2^{2-n} - 2^{2-2n}$, spreads over all the other sets with the same amount $2^{2-2n}$ on each.

## Products on disjoint blocks

Many functions are products of smaller functions that look at different coordinates. Their coefficients are products too.

::: lemma lem:wcub-product (Product on disjoint blocks) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $[n] = A \cup B$ with $A \cap B = \emptyset$. Let $f$ depend only on the coordinates in $A$, and let $g$ depend only on the coordinates in $B$. Then for each $S \subseteq [n]$,

$$ \widehat{f g}(S) = \hat{f}(S \cap A) \, \hat{g}(S \cap B) . $$
:::

::: proof
Since $f$ does not depend on the coordinates in $B$, we have $f = \mathbb{E}_B f$. By @prop:wcub-averaging, $\hat{f}(S) = 0$ for each $S$ that meets $B$. In the same way $\hat{g}(T) = 0$ for each $T$ that meets $A$. So

$$ f g = \sum_{S \subseteq A} \sum_{T \subseteq B} \hat{f}(S) \, \hat{g}(T) \, \chi_S \chi_T = \sum_{S \subseteq A} \sum_{T \subseteq B} \hat{f}(S) \, \hat{g}(T) \, \chi_{S \cup T} , $$

because $\chi_S \chi_T = \chi_{S \triangle T}$ and $S \triangle T = S \cup T$ for disjoint sets. Each $U \subseteq [n]$ is $S \cup T$ for exactly one pair, namely $S = U \cap A$ and $T = U \cap B$. By the uniqueness in @thm:wcub-expansion, the coefficient of $fg$ at $U$ is $\hat{f}(U \cap A) \, \hat{g}(U \cap B)$.
:::

## The inner product modulo 2 and bent functions

Write a point of $\{-1, 1\}^{2k}$ as $(x, y)$ with $x, y \in \{-1, 1\}^k$. In bits, the inner product modulo 2 of two words $a, b$ is $a_1 b_1 + \dots + a_k b_k$ modulo 2. In signs, the function $\mathrm{IP}_{2k}(x, y)$ is $-1$ when the number of indices $i$ with $x_i = y_i = -1$ is odd, and $1$ otherwise. So

$$ \mathrm{IP}_{2k}(x, y) = \prod_{i=1}^{k} \mathrm{AND}_2(x_i, y_i) , $$

since the product is $-1$ when an odd number of factors are $-1$, and the factor $i$ is $-1$ only when $x_i = y_i = -1$.

::: definition def:wcub-bent (Bent function) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
A Boolean function $f \colon \{-1, 1\}^n \to \{-1, 1\}$ is a **bent function** if $|\hat{f}(S)| = 2^{-n/2}$ for every $S \subseteq [n]$.
:::

By @thm:wcub-parseval the $2^n$ squares $\hat{f}(S)^2$ of a Boolean function have the sum $1$. So their largest value is at least $2^{-n}$, and a bent function is a Boolean function whose largest coefficient, in absolute value, is as small as Parseval allows. Rothaus named and studied these functions [@rothaus1976].

::: proposition prop:wcub-bent (The inner product modulo 2 is bent) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
For $k \ge 1$, each coefficient of $\mathrm{IP}_{2k}$ is $2^{-k}$ or $-2^{-k}$. Precisely, let $S$ be a set of indices of the $x$ coordinates and $T$ a set of indices of the $y$ coordinates, both in $[k]$. Then the coefficient of $\mathrm{IP}_{2k}$ at the set of the coordinates $x_i$ for $i \in S$ and $y_i$ for $i \in T$ is $2^{-k} (-1)^{|S \cap T|}$. So $\mathrm{IP}_{2k}$ is a bent function on $2k$ bits.
:::

::: proof
The factors $\mathrm{AND}_2(x_i, y_i)$ look at the disjoint blocks $\{x_i, y_i\}$. Apply @lem:wcub-product $k - 1$ times. The coefficient of the product at a set $U$ is then the product over $i$ of the coefficient of $\mathrm{AND}_2(x_i, y_i)$ at the part of $U$ in the block $i$. By @ex:wcub-and-two this coefficient is $\frac{1}{2}$ at $\emptyset$, $\{x_i\}$ and $\{y_i\}$, and $-\frac{1}{2}$ at $\{x_i, y_i\}$. So each of the $k$ factors is $\pm \frac{1}{2}$, and the factor is $-\frac{1}{2}$ exactly when $i \in S \cap T$. The product is $2^{-k} (-1)^{|S \cap T|}$.
:::

So the sixteen coefficients of $\mathrm{IP}_4$ are all $\pm \frac{1}{4}$, as evenly spread as Parseval allows.

## The majority

Let $n$ be odd, and let $\mathrm{Maj}_n(x)$ be the sign of $x_1 + \dots + x_n$. Two symmetries cut the work down. The majority is odd: $\mathrm{Maj}_n(-x) = -\mathrm{Maj}_n(x)$. It is also symmetric: a permutation of the coordinates does not change its value.

::: proposition prop:wcub-majority (Coefficients of the majority) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $n = 2m + 1$ be odd, and let $S \subseteq [n]$ have $k$ elements. If $k$ is even, then $\widehat{\mathrm{Maj}_n}(S) = 0$. If $k = 2j + 1$ is odd, then

$$ \widehat{\mathrm{Maj}_n}(S) = (-1)^{j} \, \frac{\binom{m}{j}}{\binom{n-1}{k-1}} \cdot \frac{\binom{n-1}{m}}{2^{n-1}} . $$ {#eq:wcub-majority}
:::

::: proof
Plan: the oddness kills the even levels, and the symmetry reduces each odd level to one set. A difference in the first coordinate turns the majority into the indicator of a tie among the other $2m$ coordinates. A generating function then gives the coefficients of this indicator.

Write $f = \mathrm{Maj}_n$. Since $\chi_S(-x) = (-1)^{|S|} \chi_S(x)$ and $-x$ is uniform when $x$ is uniform,

$$ \hat{f}(S) = \mathbb{E}\big[ f(-x) \chi_S(-x) \big] = (-1)^{|S| + 1} \, \mathbb{E}\big[ f(x) \chi_S(x) \big] = (-1)^{|S|+1} \hat{f}(S) . $$

For $|S|$ even this says $\hat{f}(S) = -\hat{f}(S)$, so $\hat{f}(S) = 0$.

Next let $\pi$ be a permutation of $[n]$, and let $x^\pi$ be the point with the coordinates $(x^\pi)_i = x_{\pi(i)}$. Then $f(x^\pi) = f(x)$, and $\chi_S(x^\pi) = \chi_{\pi(S)}(x)$. Since $x^\pi$ is uniform when $x$ is uniform, $\hat{f}(S) = \mathbb{E}[f(x^\pi) \chi_S(x^\pi)] = \hat{f}(\pi(S))$. So $\hat{f}(S)$ depends only on $|S|$, and it is enough to take $S = [k]$ with $k \ge 1$ odd.

Write $x = (x_1, x')$ with $x' = (x_2, \dots, x_n)$. Take the mean over $x_1$ first:

$$ \hat{f}([k]) = \mathbb{E}_{x'}\Big[ \frac{f(1, x') - f(-1, x')}{2} \, \chi_{\{2, \dots, k\}}(x') \Big] . $$

The difference $\frac{1}{2}(f(1, x') - f(-1, x'))$ is $1$ when $x_2 + \dots + x_n = 0$, since then $x_1$ decides the vote. In all other cases the sum of the other $2m$ coordinates is at least $2$ in absolute value, $x_1$ does not change the sign, and the difference is $0$. Let $h$ be the indicator of the set $B$ of the points $y \in \{-1, 1\}^{2m}$ with $y_1 + \dots + y_{2m} = 0$. Then $\hat{f}([k]) = \hat{h}(T)$ for a set $T$ of $k - 1 = 2j$ coordinates. The function $h$ is symmetric too, so $\hat{h}(T)$ depends only on $|T|$. Let $c_i$ be its value for $|T| = i$.

Now take a real number $t$. Expand the product $\prod_{i=1}^{2m} (1 + t y_i) = \sum_{T} t^{|T|} \chi_T(y)$, and sum over $y \in B$. On the left, each $y \in B$ has $m$ coordinates $1$ and $m$ coordinates $-1$, so each term is $(1 + t)^m (1 - t)^m = (1 - t^2)^m$. On the right, $\sum_{y \in B} \chi_T(y) = 2^{2m} \, \mathbb{E}[h \chi_T] = 2^{2m} c_{|T|}$. So

$$ \binom{2m}{m} (1 - t^2)^m = 2^{2m} \sum_{i=0}^{2m} \binom{2m}{i} c_i \, t^i . $$

Both sides are polynomials in $t$, so their coefficients agree. The coefficient of $t^{2j}$ on the left is $\binom{2m}{m} (-1)^j \binom{m}{j}$, by the binomial theorem. So

$$ c_{2j} = (-1)^j \, \frac{\binom{m}{j}}{\binom{2m}{2j}} \cdot \frac{\binom{2m}{m}}{2^{2m}} . $$

With $2m = n - 1$ and $2j = k - 1$ this is @eq:wcub-majority.
:::

For $n = 3$ the formula gives $\frac{1}{2}$ at level 1 and $-\frac{1}{2}$ at level 3, as in @eq:wcub-maj3. For $n = 5$ it gives $\frac{3}{8}$, $-\frac{1}{8}$ and $\frac{3}{8}$, as @ex:wcub-majority-five found from the values. The table gives the coefficient at one set of each odd size $k$. The weight of an odd level $k$ is $W^k = \binom{n}{k} \widehat{\mathrm{Maj}_n}([k])^2$.

| $n$ | $k = 1$ | $k = 3$ | $k = 5$ | $k = 7$ | $k = 9$ |
|---|---|---|---|---|---|
| $3$ | $\frac{1}{2}$ | $-\frac{1}{2}$ | | | |
| $5$ | $\frac{3}{8}$ | $-\frac{1}{8}$ | $\frac{3}{8}$ | | |
| $7$ | $\frac{5}{16}$ | $-\frac{1}{16}$ | $\frac{1}{16}$ | $-\frac{5}{16}$ | |
| $9$ | $\frac{35}{128}$ | $-\frac{5}{128}$ | $\frac{3}{128}$ | $-\frac{5}{128}$ | $\frac{35}{128}$ |

The weight at level 1 is $0.75$, $0.703$, $0.684$ and $0.673$ for $n = 3, 5, 7, 9$. With $n = 2m + 1$, @eq:wcub-majority gives $W^1[\mathrm{Maj}_n] = n \binom{2m}{m}^2 / 2^{4m} = \prod_{j=1}^{m} \frac{(2j-1)(2j+1)}{(2j)^2}$. Each factor is less than $1$, so the weight decreases, and by Wallis's product (@thm:wallis-product) it tends to $2 / \pi \approx 0.6366$. So more than $63$ percent of the weight of each majority sits on the dictators.

The program in examples/D9/walsh computes @eq:wcub-majority with exact fractions, and its tests compare the result with the fast transform of the values for each odd $n \le 13$. Here `m` and `j` are $(n-1)/2$ and $(k-1)/2$, and `binom` is the binomial coefficient.

```go file=examples/D9/walsh/walsh.go region=majority
m, j := (n-1)/2, (k-1)/2
c := new(big.Rat).SetFrac(binom(m, j), binom(n-1, k-1))
c.Mul(c, new(big.Rat).SetFrac(binom(n-1, m), new(big.Int).Lsh(big.NewInt(1), uint(n-1))))
if j%2 == 1 {
    c.Neg(c)
}
```

@fig:wcub-weights puts four functions on five bits side by side. The weight of $\mathrm{AND}_5$ is $\frac{225}{256}$ at level 0, and the rest is spread over the other levels in the proportions $5 : 10 : 10 : 5 : 1$.

::: figure fig:wcub-weights {fig=d9-wcub-weights width=0.95}
The weights $W^0, \dots, W^5$ of four functions on five bits, as bars: the dictator $x_1$, the parity $\chi_{[5]}$, $\mathrm{AND}_5$ and $\mathrm{Maj}_5$. Each group of bars has the sum $1$.
:::

::: check chk:wcub-catalogue

1. Give the weights $W^0, \dots, W^n$ of the anti-dictator $-x_2$ and of the parity $\chi_{[n]}$.
2. Use @eq:wcub-majority to find $\widehat{\mathrm{Maj}_7}(\{1\})$, and compare it with the table.
3. Is $\mathrm{AND}_2$ a bent function?
:::
