---
title: The cube and its functions
---

All functions in this volume live on one space, the set of sign vectors with the uniform probability. This section fixes this space, the words that turn bits into signs, and the inner product that the rest of the chapter uses.

::: definition def:wcub-cube (Boolean cube) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $n \ge 1$. The **Boolean cube** is the set $\{-1, 1\}^n$ of the vectors $x = (x_1, \dots, x_n)$ with each $x_i \in \{-1, 1\}$, with the uniform probability: each of its $2^n$ points has the probability $2^{-n}$.
:::

We also allow $n = 0$. Then the cube has one point, the empty vector.

The Boolean cube is a [[finite-probability-space|finite probability space]] (@def:finite-probability-space) with equal weights. When $x$ is a uniform random point, its coordinates $x_1, \dots, x_n$ are independent, and each is $1$ or $-1$ with probability $\frac{1}{2}$. We write $[n] = \{1, \dots, n\}$. For a function $f \colon \{-1, 1\}^n \to \mathbb{R}$, the [[expectation|expectation]] is the mean of its values:

$$ \mathbb{E}[f] = \mathbb{E}_x[f(x)] = \frac{1}{2^n} \sum_{x \in \{-1, 1\}^n} f(x) . $$ {#eq:wcub-mean}

A function $f$ on the cube is *Boolean* if each value $f(x)$ is $-1$ or $1$. If a text in this volume means values in $\{0, 1\}$, it says so. For a set $A$ of points, $1_A$ is the function that is $1$ on $A$ and $0$ outside, and $\mu(A) = \mathbb{E}[1_A] = |A| / 2^n$ is the measure of $A$.

For two points $x$ and $y$, the point $xy$ is the product of the coordinates, $(xy)_i = x_i y_i$. With this product the cube is a group: the point $(1, \dots, 1)$ is the unit, and each point is its own inverse, since $x_i^2 = 1$. For $i \in [n]$, the point $x^{\oplus i}$ is $x$ with the sign of $x_i$ changed, and $x^{i \to b}$ is $x$ with $x_i$ replaced by $b \in \{-1, 1\}$. Two points $x$ and $x^{\oplus i}$ are neighbours in the [[hypercube-graph|hypercube]] $Q_n$ (@def:graph-hypercube), when we write each point as a word of bits by the rule of the next paragraph.

## Signs, bits and truth values

A bit $b \in \{0, 1\}$ becomes the sign $(-1)^b$. So the bit $0$ is the sign $1$, and the bit $1$ is the sign $-1$. Addition of bits modulo 2 becomes the product of signs, since $(-1)^{b + c} = (-1)^b (-1)^c$. We read the bit $1$ as "true" and the bit $0$ as "false". The table gives the dictionary.

| bit | sign | truth value |
| --- | --- | --- |
| $0$ | $1$ | false |
| $1$ | $-1$ | true |

With these words, the function $\mathrm{AND}_n$ is $-1$ only at the point $(-1, \dots, -1)$, where all inputs are true. The function $\mathrm{OR}_n$ is $1$ only at the point $(1, \dots, 1)$. The majority $\mathrm{Maj}_n$, for $n$ odd, is the sign of $x_1 + \dots + x_n$. It is $-1$ when more than half of the inputs are true.

The map from bits to signs turns the order round: the bit $0$ is smaller than the bit $1$, but the sign $1$ is larger than the sign $-1$. We call $f$ *increasing* if $f(x) \le f(y)$ whenever $x_i \le y_i$ for each $i$. It turns round the order of the inputs and the order of the values. So a function that is increasing in the bits is increasing in the signs.

::: example ex:wcub-and-order (AND in both codes)
In bits, $\mathrm{AND}_2(a_1, a_2) = a_1 a_2$, and it is increasing: it is $1$ only at $(1, 1)$, the largest point. In signs, $\mathrm{AND}_2$ is $-1$ only at $(-1, -1)$, the smallest point, and $1$ at the three other points. So it is increasing in the signs as well.
:::

## The space of functions

The functions $f \colon \{-1, 1\}^n \to \mathbb{R}$ form a real [[vector-space|vector space]] with the operations on values. The $2^n$ functions $1_{\{a\}}$, one for each point $a$, are a basis, since $f = \sum_a f(a) 1_{\{a\}}$ and this sum is the only way to write $f$ with them. So the space has [[dimension|dimension]] $2^n$.

On this space we use the [[inner-product|inner product]] and the norms of the probability measure, not of the counting measure. For $1 \le p < \infty$,

$$ \langle f, g \rangle = \mathbb{E}[f g] , \qquad \lVert f \rVert_p = \mathbb{E}\big[ |f|^p \big]^{1/p} , \qquad \lVert f \rVert_\infty = \max_x |f(x)| . $$ {#eq:wcub-inner}

So $\lVert f \rVert_2^2 = \langle f, f \rangle$, and $\lVert 1 \rVert_p = 1$ for each $p$. A Boolean function has $|f| = 1$ at each point, so $\lVert f \rVert_p = 1$ for every $p$. The inner product is positive definite: $\langle f, f \rangle = 0$ forces $f(x) = 0$ at each point, since each point has a positive weight.

For Boolean functions the inner product counts the points where two functions agree.

::: proposition prop:wcub-distance (Inner product and disagreement) {lean="none: planned for Math3/D9/Ch01Fourier.lean, which is not written yet"}
Let $f, g \colon \{-1, 1\}^n \to \{-1, 1\}$. Then $\langle f, g \rangle = 1 - 2 \Pr_x[f(x) \ne g(x)]$.
:::

::: proof
At a point where $f(x) = g(x)$ we have $f(x) g(x) = 1$, and at a point where $f(x) \ne g(x)$ we have $f(x) g(x) = -1$. Let $q = \Pr_x[f(x) \ne g(x)]$. Then $\mathbb{E}[f g] = (1 - q) \cdot 1 + q \cdot (-1) = 1 - 2q$.
:::

So $\langle f, g \rangle = 1$ when $f = g$, and $\langle f, g \rangle = -1$ when $g = -f$. Two Boolean functions are orthogonal when they agree at exactly half of the points.

::: example ex:wcub-dictator-majority (A voter and the result)
Let $f(x) = x_1$ and $g = \mathrm{Maj}_3$. The first voter loses when the two others agree with each other and not with $x_1$. These are the points $(1, -1, -1)$ and $(-1, 1, 1)$, two of the eight points. So $\Pr[x_1 \ne \mathrm{Maj}_3(x)] = \frac{1}{4}$, and $\langle x_1, \mathrm{Maj}_3 \rangle = 1 - \frac{2}{4} = \frac{1}{2}$. This is the coefficient of $x_1$ in the polynomial of @sec:wcub-opening, and @sec:wcub-expansion shows that this is no accident.
:::

::: pitfall pit:wcub-two-codes (Two codes for truth)
Many books write true as $1$ and false as $-1$, or use the values $0$ and $1$. The formulas of this volume use $-1$ for true, so that true is the bit $1$. When you compare with another book, translate first. If you exchange the two signs, only signs of the coefficients of @sec:wcub-expansion change. The values $0$ and $1$ change their sizes too.
:::

::: check chk:wcub-cube

1. Compute $\mathbb{E}[\mathrm{OR}_3]$ and $\Pr[\mathrm{OR}_3(x) = -1]$.
2. Let $f = \mathrm{AND}_2$ and $g = \mathrm{OR}_2$ on two bits. Find $\langle f, g \rangle$ in two ways: from the values, and from @prop:wcub-distance.
3. Is the parity $x_1 x_2$ increasing in the signs? Is it increasing in the bits?
:::
