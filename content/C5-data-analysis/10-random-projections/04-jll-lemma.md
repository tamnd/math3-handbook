---
title: The lemma of Johnson and Lindenstrauss
---

The bound @eq:jll-one-vector holds for one fixed vector. A set of $n$ points has $n(n - 1)/2$ differences, and the union bound keeps all of them, since the tail falls exponentially in $k$.

## The lemma

::: theorem thm:jll-lemma (Johnson and Lindenstrauss) {lean="none: the proof rests on the tail bound thm:jll-chi-squared, and Mathlib has no chi-squared law"}
Let $0 < \varepsilon < 1$ and $n \ge 2$, let $x_1, \dots, x_n \in \mathbb{R}^d$, and let $k$ be an integer with
$$ k \ge \frac{4 \ln n}{\varepsilon^2/2 - \varepsilon^3/3} . $$ {#eq:jll-bound}
Let $f$ be a Gaussian random projection with $k$ rows. Then with probability at least $1/n$, the map $f$ satisfies @eq:jll-keep for all $i$ and $j$. In particular, some linear map from $\mathbb{R}^d$ to $\mathbb{R}^k$ keeps all the squared distances of the $n$ points within the factors $1 - \varepsilon$ and $1 + \varepsilon$.
:::

::: proof
Take a pair $i < j$. If $x_i = x_j$, both sides of @eq:jll-keep are 0, and the pair cannot fail. Otherwise let $v = x_i - x_j \ne 0$. Since $f$ is linear, $f(x_i) - f(x_j) = f(v)$. By @eq:jll-one-vector and @eq:jll-bound, the pair fails with probability at most
$$ 2 e^{-k (\varepsilon^2/2 - \varepsilon^3/3)/2} \le 2 e^{-2 \ln n} = \frac{2}{n^2} . $$
There are $n(n - 1)/2$ pairs. By the union bound (@thm:union-bound), some pair fails with probability at most
$$ \frac{n(n - 1)}{2} \cdot \frac{2}{n^2} = 1 - \frac{1}{n} . $$
So all pairs hold with probability at least $1/n$. This probability is positive, so some value of $G$ gives a map with the property.
:::

This is the **Johnson-Lindenstrauss lemma**. W. Johnson and J. Lindenstrauss proved it in 1984 for a projection onto a random subspace [@johnson1984]. S. Dasgupta and A. Gupta found the constant of @eq:jll-bound for such a projection [@dasgupta2003], and the Gaussian proof here gives the same constant. The dimension $d$ does not appear in @eq:jll-bound.

## The number of rows

For the bitmaps, $n = 1797$. With $\varepsilon = 0.5$ the denominator of @eq:jll-bound is $\frac18 - \frac1{24} = \frac1{12}$, and the right side is $48 \ln 1797 = 359.706$, so 360 rows are enough. With $\varepsilon = 1$ the right side is 179.853, so for $k \le 179$ the lemma gives nothing. Solving @eq:jll-bound for $\varepsilon$ gives the dashed curve of @fig:jll-distortion, with $\varepsilon = 0.4997$ at $k = 360$ and $0.4664$ at $k = 400$.

The number of rows grows as $\ln n$ and as $\varepsilon^{-2}$. For $n = 10^6$ and $\varepsilon = 0.1$, @eq:jll-bound asks for 11842 rows. So the lemma helps when $d$ is much larger than $\varepsilon^{-2} \ln n$, and not for the 64 counts of Chapter 1.

## The probability of success

The lemma promises the probability $1/n$, which is $1/1797$ for the bitmaps. To raise it, draw again and check each draw by all the projected distances: $T$ independent draws all fail with probability at most $(1 - 1/n)^T \le e^{-T/n}$. More rows also raise it (@exr:jll-beta). In practice one draw usually succeeds, as in @fig:jll-distortion.

## No map can do much better

Could a map that looks at the points, and need not be linear, use fewer rows? K. Larsen and J. Nelson proved that it cannot, up to a constant factor [@larsen2017].

::: proposition prop:jll-lower-bound (Larsen and Nelson) {lean="none: the proof of Larsen and Nelson is an encoding argument over a large family of point sets, and Mathlib has no lower bounds of this kind for embeddings"}
There is a constant $c > 0$ with the following property. Let $n, d \ge 2$ be integers, and let $\min\{n, d\}^{-0.4999} < \varepsilon < 1$. Then some set of $n$ points in $\mathbb{R}^d$ has the property that every map $f$ from the set to $\mathbb{R}^m$ which satisfies @eq:jll-keep has $m \ge c \, \varepsilon^{-2} \ln n$.
:::

## Faster maps

A Gaussian map costs $kd$ multiplications for each point, and the sparse signs of @prop:jll-signs a third of this. The fast transform of N. Ailon and B. Chazelle multiplies $x$ by random signs, then by a Hadamard matrix in about $d \log_2 d$ operations, and then by a sparse random matrix [@ailon2009]. The first two steps spread the mass of $x$ over all its coordinates, and after this a sparse matrix is enough.

::: check chk:jll-lemma
1. Why do the pairs with $x_i = x_j$ not count in the union bound? Where does the proof use that $f$ is linear?
2. If $n$ is squared, how does the right side of @eq:jll-bound change? If $\varepsilon$ goes from 0.5 to 0.25?
3. For which $n$ does the lemma with $\varepsilon = 0.5$ give fewer rows than $d = 1024$?
:::
