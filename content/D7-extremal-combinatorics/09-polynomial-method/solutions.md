---
title: Solutions
---

## Check yourself

::: answer chk:capm-opening
1. The sum of the two cards is $(1, 2, 2, 1)$ modulo 3. The third card is its negative, $(2, 1, 1, 2)$.
2. There are $\binom{3^n}{2}$ pairs of points, and each line contains 3 of them. So there are $\frac{3^n (3^n - 1)}{6}$ lines. For $n = 4$ this is $\frac{81 \cdot 80}{6} = 1080$.
3. The middle square has $x_1 = x_2 = 0$, and its large points are the corners. The third point has the same $x_1$ and $x_2$, so it is in the same square. For two corners on one side it is the middle of that side. For two opposite corners it is the point 0 in the middle.
:::

::: answer chk:capm-nullstellensatz
1. The top degree is 3, and both $x^2 y$ and $x y^2$ have it. So sizes $\lvert S_1 \rvert \ge 3$ and $\lvert S_2 \rvert \ge 2$ are enough, and $\lvert S_1 \rvert \ge 2$ and $\lvert S_2 \rvert \ge 3$ are enough too.
2. The weights $w_S(a)$ need the inverse of each difference $a - b \ne 0$. The proof also uses that a nonzero polynomial of degree at most $t$ has at most $t$ zeros. Both can fail in a ring like $\mathbb{Z}_6$.
3. Then the first product has total degree $n$ too, and its term with $x_1 \cdots x_n$ may cancel the term of the second product. For the hyperplanes $x_i = 1$ the two products are equal and $f = 0$.
:::

::: answer chk:capm-regular-subgraph
1. There are 7 vertices and $14 + 1 = 15$ edges. So we have 7 equations of degree 2 in 15 variables, and $2 \cdot 7 = 14 < 15$.
2. A solution may have $x_e = 1$ and $x_{e'} = 2$. Then $x_e + x_{e'} = 0$, although two edges are chosen. The squares count each chosen edge as 1.
3. There is a nonempty set of edges in which each vertex has degree 0, 3 or 6.
:::

::: answer chk:capm-slice-rank
1. It is 1. The function is not 0, and it is the slice $u(x) \, g(y, z)$ with $u = 1$ and $g = 1$.
2. The vector 0 has the empty support. One nonzero coordinate is impossible. The vector $(1, -1, 0)$ has two, and $(1, 1, -2)$ has three. So the supports are $\emptyset$, all pairs and the whole set. The last vector has $3 > 2 = \dim V$ nonzero coordinates. So the lemma gives a lower bound that can be exceeded.
3. For $y \ne z$ all terms $\lambda(x) \, T(x, y, z)$ are 0, so $M$ is diagonal. That is the second fact. The first fact gives $M(y, y) = \lambda(y) \, T(y, y, y) \ne 0$ on the support of $\lambda$, so the rank is large.
:::

::: answer chk:capm-cap-sets
1. We have $\lfloor \frac 83 \rfloor = 2$. So $M(4) = 1 + 4 + 10 = 15$ and $3M(4) = 45$.
2. Only in the first inequality, where $T$ is 0 outside the diagonal of $A \times A \times A$. If $A$ contains a line $x, y, z$, then $T(x, y, z) = 1$ with different points, and @lem:capm-diagonal does not apply.
3. It gives $3 \cdot 2.7552^{10}$, about $75\,600$. This is more than $3^{10} = 59\,049$, so it says nothing. The number $3M(10) = 15\,579$ is almost five times smaller.
:::

::: answer chk:capm-sunflowers
1. For $\{1\}, \{2\}, \{3\}$ each point lies in one set, so $T = 1 \cdot 1 \cdot 1 = 1$. This is a sunflower with an empty kernel. For the three pairs each point lies in exactly two sets, so $T = 0$, and they are not a sunflower.
2. The factor $n + 1$, since there is one family $\mathcal{F}_a$ only.
3. In $\mathbb{F}_3$ the values of $2 - s$ for $s = 0, 1, 2, 3$ are $2, 1, 0, 2$. Only $s = 2$ gives 0, so $\mathbb{F}_3$ works. In $\mathbb{F}_2$ also $s = 0$ gives 0, so a point outside all three sets makes $T = 0$, and the proof fails.
:::

::: answer chk:capm-constructions
1. $c(7) \ge c(1) \, c(6) \ge 2 \cdot 112 = 224$. The other products give at most $9 \cdot 20 = 180$. For dimension 10 the best product is $c(4) \, c(6) \ge 20 \cdot 112 = 2240$. The product $c(5)^2 \ge 45^2 = 2025$ is smaller.
2. They are the complements of the triples of $\mathcal{B}$: $456$, $356$, $246$, $235$, $234$, $145$, $136$, $134$, $126$, $125$.
3. In the case $i = j < k$ the third word has a letter of $A_1$ at the place $i$, so condition 1 is used for $A_1$. In the case $i < j = k$ the first word has a letter of $A_2$ at the place $j$, so it is used for $A_2$. For each order of the indices we need one of them.
:::

::: answer chk:capm-limits
1. The two sums $x_1 + y_1 + z_1$ and $x_2 + y_2 + z_2$ are 0. The six sums $x_1 + y_1 + z_2$, $x_1 + y_2 + z_1$, $x_2 + y_1 + z_1$, $x_1 + y_2 + z_2$, $x_2 + y_1 + z_2$, $x_2 + y_2 + z_1$ are not 0. For $n = 1$ the triples $(0, 0, 0)$ and $(1, 1, 1)$ are an example. The six mixed sums are 1 or 2.
2. A sum of $r$ slices for the polynomial $T$ on all of $\mathbb{F}_3^n$ gives $N \le r$ for each tri-colored sum-free set of size $N$. By @rem:capm-sharp there are such sets with more than $2.7^n$ triples for large $n$. So $r > 2.7^n$ for each way to group.
3. It gives $c(n)^{1/n} \le 3 \cdot \big( \frac Cn \big)^{1/n}$. For $n \to \infty$ the second factor tends to 1. So we get only the limit 3.
:::

::: answer chk:capm-computing
1. The third points of the lines through two start points are $(2, 0)$, $(0, 2)$ and $(2, 2)$. So $(1, 1)$, $(1, 2)$ and $(2, 1)$ are free. These three points have the first coordinates $1, 1, 2$, so they are not a line. But $(1, 1) + (1, 2) + (1, 0) = 0$, $(1, 1) + (2, 1) + (0, 1) = 0$ and $(1, 2) + (2, 1) + (0, 0) = 0$. So any two of them exclude each other, and each one gives a cap with 4 points.
2. The affine group of the plane has $9 \cdot 48 = 432$ elements. It sends $(0, e_1, e_2)$ to each ordered triple of points that are not on a line, exactly once. Each such triple lies in 3 caps with 4 points. This gives $3 \cdot 432$ pairs of a cap and an ordered triple in it. Each cap contains $4 \cdot 3 \cdot 2 = 24$ ordered triples, so there are $\frac{3 \cdot 432}{24} = 54$ caps.
3. No. The classes have the sizes $4, 4, 1$ or $4, 3, 2$ or $3, 3, 3$, with $12$, $10$ or $9$ pairs. We need $4 \binom 92 = 144$ pairs in $13$ classes. The numbers $9, 0, 4$ of classes give $108 + 36 = 144$, so there is no contradiction.
:::

## Exercises

::: solution exr:capm-third-card
1. The sum is $(2, 2, 2, 1)$, and its negative is $(1, 1, 1, 2)$. In the coordinates we read $0, 2, 1$, then $1, 1, 1$, then $2, 0, 1$ and $1, 0, 2$. Each is all equal or all different.
2. Each of the other 80 cards lies on exactly one line with the given card, and each line has two other cards. So there are 40 lines.
3. In each coordinate each of the values $0, 1, 2$ occurs on 27 cards. So the sum of all 81 points is 0. The 26 lines have the sum 0 too. Hence the last three cards have the sum 0, and they are different, so they form a line.
:::

::: solution exr:capm-bowl
Let three points of the set have the sum 0, and let their first coordinates be $a_1, a_2, a_3$ and their second coordinates $b_1, b_2, b_3$. Three elements of $\mathbb{F}_3$ with the sum 0 are all equal or all different. In the first case the sum of their squares is $3a^2 = 0$. In the second case it is $0 + 1 + 1 = 2$. The third coordinates have the sum
$$ (a_1^2 + a_2^2 + a_3^2) + (b_1^2 + b_2^2 + b_3^2) = 0 . $$
Each bracket is 0 or 2. The sums $0 + 2 = 2$ and $2 + 2 = 1$ are not 0, so both brackets are 0. Then the $a_i$ are equal and the $b_i$ are equal, and the three points are equal. By @eq:capm-all-equal the set is a cap.
:::

::: solution exr:capm-m-three
Degree 0: $1$. Degree 1: $x_1, x_2, x_3$. Degree 2: $x_1^2, x_2^2, x_3^2, x_1 x_2, x_1 x_3, x_2 x_3$. The bound for the degree is $\frac{2 \cdot 3}{3} = 2$, so $M(3) = 1 + 3 + 6 = 10$.

The map $\alpha_i \mapsto 2 - \alpha_i$ changes the degree $k$ to $6 - k$. So there are also 10 monomials of degree at least 4, and $27 - 20 = 7$ of degree 3. They are $x_1 x_2 x_3$ and the six monomials $x_i^2 x_j$ with $i \ne j$.
:::

::: solution exr:capm-product-rank
$T$ is the slice $u(x) \, g(y, z)$ with $g(y, z) = v(y) \, w(z)$. So its slice rank is at most 1, and it is 0 exactly if $T = 0$, that is, if one of $u, v, w$ is the zero function.

Let $A = B = C = \{0, 1\}$, and let $T(x, y, z)$ be 1 for $y = z$ and 0 otherwise. It is one slice. If it were $u(x) \, v(y) \, w(z)$, then $T(0, 0, 0) = T(0, 1, 1) = 1$ would give $u(0), v(0), w(1) \ne 0$, so $T(0, 0, 1) \ne 0$. But $T(0, 0, 1) = 0$.
:::

::: solution exr:capm-all-functions
1. The polynomial $e_a(x) = \prod_{i=1}^{n} \big( 1 - (x_i - a_i)^{p-1} \big)$. If $x_i \ne a_i$ for some $i$, then this factor is $1 - 1 = 0$. At $a$ all factors are 1. Each variable has exponents at most $p - 1$.
2. A function $g$ is given by $\sum_a g(a) \, e_a(x)$, so there is at least one polynomial. The number of polynomials with exponents at most $p - 1$ is $p^{p^n}$, since there are $p^n$ monomials. The number of functions is also $p^{p^n}$. A map from a finite set onto a set of the same size is a bijection. So there is exactly one polynomial for each function.
3. If $g$ is not 0 only at $a$, then its polynomial is $g(a) \, e_a(x)$. The product of the terms $-x_i^{p-1}$ gives the monomial $\pm g(a) \, x_1^{p-1} \cdots x_n^{p-1}$. So the total degree is $n(p-1)$, the largest possible one. This is the second product in the proof of @thm:capm-chevalley.
:::

::: solution exr:capm-cauchy-davenport
1. Let $g \in \mathbb{F}_p$. The sets $A$ and $\{g - b : b \in B\}$ have together more than $p$ elements. So they have a common element $a = g - b$, and $g = a + b$. Hence $\lvert A + B \rvert = p$.
2. Let $\lvert A \rvert = s + 1$ and $\lvert B \rvert = t + 1$, so $s + t = \lvert A \rvert + \lvert B \rvert - 2 \le p - 2$. Suppose that $\lvert A + B \rvert \le s + t$. We choose a set $C \subseteq \mathbb{F}_p$ with $A + B \subseteq C$ and $\lvert C \rvert = s + t$. Let $f(x, y) = \prod_{c \in C} (x + y - c)$. Its total degree is $s + t$. The coefficient of $x^s y^t$ is the one in $(x + y)^{s+t}$, which is $\binom{s+t}{s}$. This number divides $(s + t)!$, and $s + t < p$, so it is not 0 modulo $p$. By @thm:capm-nullstellensatz there are $a \in A$ and $b \in B$ with $f(a, b) \ne 0$. But $a + b \in C$ gives $f(a, b) = 0$, a contradiction. So $\lvert A + B \rvert \ge s + t + 1$.

For two intervals $\{0, \dots, s\}$ and $\{0, \dots, t\}$ with $s + t < p$ the sum is $\{0, \dots, s + t\}$. So the bound cannot be improved.
:::

::: solution exr:capm-double-cover
We remove one hyperplane from the list. Each vertex except 0 is still covered at least once, and 0 is not covered. By @thm:capm-cube-cover the other $m - 1$ hyperplanes are at least $n$. The theorem allows repeated hyperplanes, since its proof uses only the product. So $m \ge n + 1$.

For $m = n + 1$ take $x_i = 1$ for $i = 1, \dots, n$ and $x_1 + \dots + x_n = 1$. A vertex with two or more ones lies in two or more of the first $n$ hyperplanes. A vertex with a single one lies in one of them and in the last one. The origin lies in none. For $n = 1$ the list is the hyperplane $x_1 = 1$ twice.

If each vertex but 0 must be covered three times, then the same argument gives only $m \ge n + 2$. A. Clifton and H. Huang proved that the right number for $n \ge 2$ is $n + 3$ [@cliftonhuang2020].
:::

::: solution exr:capm-permutation
1. Let $S = \{b_1, \dots, b_k\}$. Suppose that $f(s) \ne 0$ for a point $s \in S^k$. Then $s_i \ne s_j$ for $i \ne j$, so $s_i = b_{\sigma(i)}$ for a permutation $\sigma$. Also $a_i + s_i \ne a_j + s_j$ for $i \ne j$, so the sums are different. So we need a point of $S^k$ with $f \ne 0$.
2. There are $\binom k2$ pairs $i < j$, so $f$ has total degree at most $k(k-1)$. The terms of this degree come from the parts without $a_i$ and $a_j$. So they are the terms of
$$ \prod_{i < j} (x_i - x_j)^2 = \Big( \sum_{\pi} \operatorname{sgn}(\pi) \, x_1^{\pi(1)} \cdots x_k^{\pi(k)} \Big)^2 . $$
We get $x_1^{k-1} \cdots x_k^{k-1}$ from the pairs $\pi, \pi'$ with $\pi'(i) = k - 1 - \pi(i)$ for all $i$. For each $\pi$ there is one such $\pi'$. It is $\pi$ followed by the map that reverses the order of $\{0, \dots, k-1\}$. This map has $\binom k2$ inversions, so $\operatorname{sgn}(\pi') = (-1)^{\binom k2} \operatorname{sgn}(\pi)$. The coefficient is $(-1)^{\binom k2} \, k!$, and it is not 0 modulo $p$, because $k < p$.

So $\deg f = k(k-1)$, each exponent is $t_i = k - 1$, and $\lvert S \rvert = k > t_i$. By @thm:capm-nullstellensatz the point exists.
:::

::: solution exr:capm-line-counts
1. Each of the $\binom s2$ pairs of points of $A$ lies on one line, and its third point is not in $A$. So $\binom s2$ lines have exactly two points. Each point lies on $\frac{3^n - 1}{2}$ lines, so the numbers of points of $A$ on all lines have the sum $s \cdot \frac{3^n - 1}{2}$. Lines with two points contribute $2 \binom s2 = s(s-1)$. So $s \cdot \frac{3^n - 1}{2} - s(s-1)$ lines have exactly one point. The other lines have none. There are $\frac{3^n(3^n - 1)}{6}$ lines in all.
2. In dimension 4 there are 1080 lines, 40 through each point.

| Cap | two points | one point | no point |
| --- | --- | --- | --- |
| product, $s = 16$ | 120 | $640 - 240 = 400$ | 560 |
| 20 points | 190 | $800 - 380 = 420$ | 470 |

3. Let $A$ and $B$ be complete, and let $(u, v) \notin A \times B$. If $u \notin A$, there are different points $a, a' \in A$ with $a + a' + u = 0$, because $A \cup \{u\}$ is not a cap. If $v \notin B$, there are $b, b' \in B$ with $b + b' + v = 0$ in the same way. If both hold, then $(u, v)$ is on a line with $(a, b)$ and $(a', b')$. If $u \in A$ and $v \notin B$, it is on a line with $(u, b)$ and $(u, b')$. The case $u \notin A$, $v \in B$ is the same. So nothing can be added to $A \times B$.

The set $\{0, 1\} \subseteq \mathbb{F}_3$ is a complete cap, since $\mathbb{F}_3$ is a line. So all powers $\{0, 1\}^n$ are complete. For $n \ge 3$ the product of a cap with 9 points in dimension 3 and $\{0, 1\}^{n-3}$ has $9 \cdot 2^{n-3} > 2^n$ points.
:::

::: solution exr:capm-matrix-rank
1. Let $M$ have rank $r$, and let $g_1, \dots, g_r$ be a basis of the space of its rows, as functions on $B$. Each row is a combination of them, so $M(x, y) = \sum_i u_i(x) \, g_i(y)$ with coefficients $u_i(x)$. Conversely, let $M(x, y) = \sum_{i=1}^{r} u_i(x) \, g_i(y)$. Then each row lies in the span of $g_1, \dots, g_r$, so the rank is at most $r$.
2. It is 1 if $M \ne 0$, and 0 if $M = 0$. Indeed $T(x, y, z) = 1 \cdot M(x, y)$ is one slice of the third form, with the constant function 1 of $z$. The rank of $M$ does not matter. This is why the proof of @lem:capm-diagonal takes a sum over one variable and does not fix it.
:::

::: solution exr:capm-diagonal-k
As in @eq:capm-trivial-slices the slice rank is at most $\lvert A \rvert$. For the lower bound we use induction on $k$, for all finite sets $A$. For $k = 2$ the function is a diagonal matrix without 0 on the diagonal, and its rank is $\lvert A \rvert$.

Let $k \ge 3$, and let $T$ be a sum of $r$ slices. Let $a$ of them have the form $u_i(x_1) \, f_i(x_2, \dots, x_k)$. The other $r - a$ split off one of the variables $x_2, \dots, x_k$. By @lem:capm-support there is a $\lambda \in F^A$ with $\sum_x \lambda(x) \, u_i(x) = 0$ for these $a$ functions $u_i$ and with a support $S$ of at least $\lvert A \rvert - a$ elements. Let
$$ T'(x_2, \dots, x_k) = \sum_{x_1 \in A} \lambda(x_1) \, T(x_1, x_2, \dots, x_k) . $$
The first $a$ slices give 0. In each other slice, for example $v(x_2) \, g(x_1, x_3, \dots, x_k)$, the sum over $x_1$ gives $v(x_2)$ times a function of $x_3, \dots, x_k$. This is a slice for $k - 1$ variables. So $T'$ has slice rank at most $r - a$, on $A^{k-1}$ and also on $S^{k-1}$. On $S^{k-1}$ the function $T'$ is not 0 exactly at the points $(y, \dots, y)$, where its value is $\lambda(y) \, T(y, \dots, y)$. By the induction hypothesis for the set $S$ its slice rank is $\lvert S \rvert$. Hence $\lvert A \rvert - a \le \lvert S \rvert \le r - a$, so $r \ge \lvert A \rvert$.
:::

::: solution exr:capm-field-five
1. Let $T(x, y, z) = \prod_{i=1}^{n} \big( 1 - (x_i - 2y_i + z_i)^4 \big)$ over $\mathbb{F}_5$. It is 1 if $x - 2y + z = 0$, and 0 otherwise. For $x = y = z$ the equation holds. Now let $x, y, z \in A$ be a solution. The three points are not all different. If $x = z$, then $2x = 2y$, so $x = y$. If $x = y$, then $z = 2y - x = x$. If $y = z$, then $x = 2y - z = y$. So all three are equal, and $T$ is nonzero on $A \times A \times A$ exactly on the diagonal. By @lem:capm-diagonal its slice rank is $\lvert A \rvert$. The total degree is $4n$, and all exponents are at most 4. So @lem:capm-low-degree with $d = 4$ and $D = 4n$ gives $\lvert A \rvert \le 3 M_5(n)$.
2. For $n = 4$ the sum is at most $\lfloor \frac{16}{3} \rfloor = 5$. The number of $\alpha \in \{0, 1, 2, \dots\}^4$ with the sum $k$ is $\binom{k+3}{3}$. For $k = 0, \dots, 5$ this is $1, 4, 10, 20, 35, 56$. For $k = 5$ we remove the four vectors with an exponent 5. So $M_5(4) = 1 + 4 + 10 + 20 + 35 + 52 = 122$, and $\lvert A \rvert \le 366$. This is less than $5^4 = 625$.
:::

::: solution exr:capm-optimum
1. The derivative of $\log \varphi(u) = \log(1 + u + u^2) - \frac 23 \log u$ is
$$ \frac{1 + 2u}{1 + u + u^2} - \frac{2}{3u} = \frac{3u + 6u^2 - 2 - 2u - 2u^2}{3u(1 + u + u^2)} = \frac{4u^2 + u - 2}{3u(1 + u + u^2)} . $$
The numerator grows for $u > 0$. It is $-2$ for $u = 0$ and $3$ for $u = 1$. So it has exactly one zero $u_0$ between them. The function $\varphi$ decreases before $u_0$ and increases after it. The root is $u_0 = \frac{\sqrt{33} - 1}{8} = 0.5930\ldots$

2. From $u_0^2 = \frac{2 - u_0}{4}$ we get $1 + u_0 + u_0^2 = \frac 34 (2 + u_0)$, so
$$ \varphi(u_0)^3 = \frac{(1 + u_0 + u_0^2)^3}{u_0^2} = \frac{27}{64} \cdot \frac{(2 + u_0)^3}{u_0^2} . $$
Next $u_0^3 = \frac{2u_0 - u_0^2}{4} = \frac{9u_0 - 2}{16}$. Hence
$$ (2 + u_0)^3 = 8 + 12 u_0 + 6 u_0^2 + u_0^3 = \frac{174 + 177 u_0}{16} . $$
Let $w = \frac{1}{u_0}$. The equation for $u_0$ becomes $2w^2 = w + 4$, so $w = \frac{1 + \sqrt{33}}{4}$. Then
$$ \frac{(2 + u_0)^3}{u_0^2} = \frac{174 w^2 + 177 w}{16} = \frac{87(w + 4) + 177 w}{16} = \frac{66 w + 87}{4} = \frac{207 + 33 \sqrt{33}}{8} . $$
So $\varphi(u_0)^3 = \frac{27}{512} \big( 207 + 33 \sqrt{33} \big)$. The cube root is the claim, with the value $2.75510\ldots$
:::

::: solution exr:capm-other-equations
1. Take all points with $x_1 = 1$. They are $p^{n-1}$ points. For three of them the first coordinate of the sum is 3, and this is not 0 modulo $p$, since $p \ge 5$. The proof fails at the diagonal: for $x = y = z \ne 0$ the sum $3x$ is not 0, so the function $T$ is 0 there. In fact $T$ is 0 on all of $A \times A \times A$ for this set $A$, and its slice rank is 0.
2. Let $x, y, z \in A$ with $ax + by + cz = 0$. Two of the points are equal. If $x = y$, then $0 = (a + b)x + cz = c(z - x)$, so $z = x$. The other two cases are the same. Conversely $x = y = z$ is a solution, because $a + b + c = 0$. So
$$ T(x, y, z) = \prod_{i=1}^{n} \big( 1 - (a x_i + b y_i + c z_i)^{p-1} \big) $$
is nonzero on $A \times A \times A$ exactly on the diagonal. Its total degree is $(p-1)n$, and its exponents are at most $p - 1$. By @lem:capm-diagonal and @lem:capm-low-degree $\lvert A \rvert \le 3N$, where $N$ counts the $\alpha \in \{0, \dots, p-1\}^n$ with $\lvert \alpha \rvert \le \frac{(p-1)n}{3}$. As in @eq:capm-chernoff, for $0 < u \le 1$
$$ N \le \psi(u)^n \qquad \text{with} \qquad \psi(u) = u^{-(p-1)/3} (1 + u + \dots + u^{p-1}) . $$
We have $\psi(1) = p$. The derivative of $\log \psi$ at $u = 1$ is $-\frac{p-1}{3} + \frac{1 + 2 + \dots + (p-1)}{p} = \frac{p-1}{6} > 0$. So $\psi(u) < p$ for some $u < 1$ near 1. We fix such a $u$, which depends only on $p$, and take $\theta_p = \psi(u)$. (For $p = 2$ there are no such $a, b, c$, because $1 + 1 + 1 \ne 0$.)
:::

::: solution exr:capm-more-values
1. We read the values $0, 1, 2$ as elements of $\mathbb{F}_3$. Three elements are all equal or all different exactly if their sum is 0. So three different vectors form a sunflower exactly if they form a line. Hence $\mathcal{F}$ is a cap set, and @thm:capm-ellenberg-gijswijt gives the bound.
2. In each coordinate $i$ choose a set $R_i$ of three of the $D$ values, uniformly and independently. A fixed vector lies in $R_1 \times \dots \times R_n$ with probability $\big( \frac 3D \big)^n$. So the mean number of members of $\mathcal{F}$ in this product is $\lvert \mathcal{F} \rvert \big( \frac 3D \big)^n$, and some choice has at least so many. We rename the three values in each coordinate as $0, 1, 2$. This keeps "all equal" and "all different", so the members in the product become a family without a sunflower for $D = 3$. By part 1 it is a cap set, and it has at most $2.7552^n$ members by @cor:capm-limit. So $\lvert \mathcal{F} \rvert \big( \frac 3D \big)^n \le 2.7552^n$.
3. For $D = 4$ we get $\frac 43 \cdot 2.7552 = 3.6736$, so $\lvert \mathcal{F} \rvert \le 3.6736^n$. The trivial bound is $D^n$, and the ratio of the two is $\big( \frac{2.7552}{3} \big)^n < 0.9185^n$ for every $D$.
:::

::: solution exr:capm-olson
1. From $(1 + t)^p \equiv 1 + t^p$ modulo $p$ we get $(1 + t)^q \equiv 1 + t^q$ by repeated $p$-th powers. Write $s - 1 = q\ell + b$ with $0 \le b < q$. Then $(1 + t)^{s-1} \equiv (1 + t^q)^{\ell} (1 + t)^b$ modulo $p$. The terms with $t^q$, $t^{2q}, \dots$ do not contribute to $t^{q-1}$. So $\binom{s-1}{q-1} \equiv \binom{b}{q-1}$. This is 1 for $b = q - 1$ and 0 for $b < q - 1$. And $b = q - 1$ means that $q$ divides $s$.

2. For $x \in \{0, 1\}^m$ the product $\prod_j \big( 1 + x_j((1 + t)^{a_j} - 1) \big)$ is $(1 + t)^s$ with $s = \sum_j a_j x_j$. Let $E_k(x)$ be the coefficient of $t^k$ in the product. Each bracket $(1 + t)^{a_j} - 1$ is divisible by $t$, so at most $k$ of the variables occur in a term of $t^k$. So $E_k$ is a polynomial of total degree at most $k$, and $E_k(x) = \binom sk$ on $\{0, 1\}^m$. Let
$$ P(x) = \sum_{k=0}^{q-1} (-1)^{q-1-k} E_k(x) \in \mathbb{F}_p[x_1, \dots, x_m] . $$
Its total degree is at most $q - 1$. The sum is the coefficient of $t^{q-1}$ in the power series $(1 + t)^s \cdot (1 + t)^{-1}$. For $s \ge 1$ this is $\binom{s-1}{q-1}$, and part 1 gives the values 1 and 0 as asked. The only point with $s = 0$ is $x = 0$, since all $a_j \ge 1$. There the value is $(-1)^{q-1}$. This is 1 for odd $q$. For even $q$ we have $p = 2$, and $-1 = 1$.

3. Write $g_j = (a_{1j}, \dots, a_{rj})$ with whole numbers $a_{ij} \ge 1$ as representatives. For each $i$ let $P_i$ be the polynomial of part 2 for $q_i$ and the numbers $a_{i1}, \dots, a_{im}$. Then $P = P_1 \cdots P_r$ has total degree at most $\sum_i (q_i - 1) < m$. On $\{0, 1\}^m$ it is 1 if $\sum_j x_j g_j = 0$ in $G$, and 0 otherwise. Suppose that no nonempty part of $g_1, \dots, g_m$ has the sum 0. Then $P$ is 1 at the origin and 0 at all other points of $\{0, 1\}^m$. So the polynomial
$$ f(x) = P(x) - \prod_{j=1}^{m} (1 - x_j) $$
is 0 on all of $\{0, 1\}^m$. But its total degree is $m$, and the coefficient of $x_1 \cdots x_m$ is $-(-1)^m \ne 0$. By @thm:capm-nullstellensatz with $t_j = 1$ and $S_j = \{0, 1\}$ this is impossible.

4. Let the graph have $n$ vertices and $m$ edges. The average degree is $\frac{2m}{n} > 2q - 2$, so $m > n(q-1)$. Let $G = \mathbb{Z}_q^n$ with one coordinate for each vertex. For the edge $e$ from $v$ to $v'$ let $g_e$ have the entry 1 at $v$ and $v'$ and 0 elsewhere. By part 3 there is a nonempty set $H$ of edges with $\sum_{e \in H} g_e = 0$. So the degree of each vertex in $H$ is divisible by $q$. It is at most $2q - 1$, so it is 0 or $q$. The edges of $H$ and the vertices at them form a $q$-regular subgraph.
:::

::: solution exr:capm-dimension-four
1. A class of three parallel hyperplanes $a \cdot x = 0, 1, 2$ belongs to a pair of vectors $a, -a \ne 0$. So there are $\frac{81 - 1}{2} = 40$ classes. Two points $x \ne y$ are in a common hyperplane of the class if $a \cdot (x - y) = 0$. This equation has $27 - 1 = 26$ solutions $a \ne 0$, so this happens in 13 classes. Three points $x, y, z$ of a cap are not on a line, so $y - x$ and $z - x$ are linearly independent. The two equations $a \cdot (y - x) = a \cdot (z - x) = 0$ have $9 - 1 = 8$ solutions $a \ne 0$, so three points are in a common hyperplane in 4 classes. The sums are $13 \cdot 210 = 2730$ and $4 \cdot 1330 = 5320$.

2. A hyperplane is a copy of $\mathbb{F}_3^3$, so it contains at most $c(3) = 9$ points of $A$ (@prop:capm-small-caps). Three numbers of at most 9 with the sum 21 are in the table.

| Points | $P$ | $T$ | $3T - 16P$ |
| --- | --- | --- | --- |
| $9, 9, 3$ | 75 | 169 | $-693$ |
| $9, 8, 4$ | 70 | 144 | $-688$ |
| $9, 7, 5$ | 67 | 129 | $-685$ |
| $9, 6, 6$ | 66 | 124 | $-684$ |
| $8, 8, 5$ | 66 | 122 | $-690$ |
| $8, 7, 6$ | 64 | 111 | $-691$ |
| $7, 7, 7$ | 63 | 105 | $-693$ |

3. By part 1 the sum of $3T - 16P$ over all 40 classes is $3 \cdot 5320 - 16 \cdot 2730 = -27720 = 40 \cdot (-693)$. No class has a value below $-693$. So each class has exactly this value, and its numbers are $9, 9, 3$ or $7, 7, 7$. Let $h$ classes be of the first kind. The sum of $P$ is
$$ 75h + 63(40 - h) = 2520 + 12h = 2730 . $$
So $12h = 210$, but 210 is not divisible by 12. This is a contradiction. A cap with more than 21 points contains one with 21 points, so $c(4) \le 20$.
:::

::: solution exr:capm-compute-m
The program of @sec:capm-computing gives the coefficients of $(1 + t + t^2)^n$, and $M(n)$ is the sum of those of degree at most $\lfloor \frac{2n}{3} \rfloor$.

1. $M(100) = 8845969200673059603962232596619425062261020$, a number with 43 digits. Its root is $2.68823\ldots$, as in the table.
2. For $n = 4, 7, 10, \dots, 100$, that is, exactly for the $n \ge 4$ of the form $3k + 1$. The degree bound $\lfloor \frac{2n}{3} \rfloor$ is $2k$ both for $n = 3k$ and for $n = 3k + 1$. The mean degree $n$ grows by 1, but the bound does not. So the allowed degrees are farther below the mean, and the root falls. In the two other steps the bound grows by 1.
3. It is $n = 45$, where $3M(n)$ is $1.15$ percent of $3^n$. For $46 \le n \le 100$ the program finds shares below one percent. For $n > 100$ the bound $3 \cdot \big( \frac{2.7552}{3} \big)^n$ for the share is below $0.001$.
:::

::: solution exr:capm-lean
A subset of the plane is a choice of nine truth values, one for each point. The first theorem goes through all $2^9 = 512$ choices with `decide +kernel`: a choice with 5 points contains one of the 12 lines. The second theorem writes the size of $s$ as a sum over the nine points and reads the line from the answer. The last theorem goes back to `ZMod 3`, which is `Fin 3` by definition.

```lean
/-- The check of the 512 subsets of the plane, with one variable for each of the 9 points. -/
theorem five_check : ∀ a b c d e f g h i : Bool,
    (a.toNat + b.toNat + c.toNat) + (d.toNat + e.toNat + f.toNat) +
      (g.toNat + h.toNat + i.toNat) = 5 →
    (a && b && c) || (d && e && f) || (g && h && i) ||
    (a && d && g) || (b && e && h) || (c && f && i) ||
    (a && e && i) || (b && f && g) || (c && d && h) ||
    (a && f && h) || (b && d && i) || (c && e && g) := by
  decide +kernel

/-- Five points contain a line. Here the coordinates have the type `Fin 3`. -/
theorem five_points_fin (s : Finset (Fin 3 × Fin 3)) (h : s.card = 5) :
    ∃ x ∈ s, ∃ y ∈ s, ∃ z ∈ s,
      x ≠ y ∧ y ≠ z ∧ x ≠ z ∧ x + y + z = 0 := by
  have hs : ∑ p, (decide (p ∈ s)).toNat = 5 := by
    have e (p : Fin 3 × Fin 3) : (decide (p ∈ s)).toNat = if p ∈ s then 1 else 0 := by
      by_cases hp : p ∈ s <;> simp [hp]
    simp [e, h]
  simp only [Fintype.sum_prod_type, Fin.sum_univ_three] at hs
  have ht := five_check _ _ _ _ _ _ _ _ _ hs
  simp only [Bool.or_eq_true, Bool.and_eq_true, decide_eq_true_eq] at ht
  rcases ht with (((((((((((k | k) | k) | k) | k) | k) | k) | k) | k) | k) | k) | k) <;>
    exact ⟨_, k.1.1, _, k.1.2, _, k.2, by decide⟩

/-- Five points of the plane over the field with 3 elements contain a line. -/
theorem five_points (s : Finset (ZMod 3 × ZMod 3)) (h : s.card = 5) :
    ∃ x ∈ s, ∃ y ∈ s, ∃ z ∈ s,
      x ≠ y ∧ y ≠ z ∧ x ≠ z ∧ x + y + z = 0 :=
  five_points_fin s h
```
:::
