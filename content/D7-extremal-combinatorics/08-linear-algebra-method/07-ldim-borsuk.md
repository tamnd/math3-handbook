---
title: Two theorems on space
---

## Parts of smaller diameter

The [[set-diameter|diameter]] of a set in $\mathbb{R}^d$ is the supremum of the distances of two of its points. For a finite set it is the largest distance. Now let $X$ be a bounded set in $\mathbb{R}^d$ with diameter $D > 0$. **Borsuk's problem** asks if $X$ is always a union of $d + 1$ sets whose diameters are smaller than $D$. Borsuk asked this in 1933 [@borsuk1933]. Fewer parts are not enough in general. The $d + 1$ corners of a regular simplex have equal distances, so each part contains at most one corner.

For $d = 2$ the answer is yes. Each plane set of diameter 1 lies in a regular hexagon whose opposite sides have the distance 1. The left part of @fig:ldim-borsuk cuts this hexagon into three parts of diameter $\frac12 \sqrt 3$. For $d = 3$ the answer is yes as well. We state both facts without proof [@aigner2018]. For $d \ge 4$ the question was open for sixty years. Then Kahn and Kalai used the theorem of Frankl and Wilson to show that it is no in high dimensions [@kahnkalai1993].

::: figure fig:ldim-borsuk {fig=d7-ldim-borsuk width=1}
Left: a regular hexagon with opposite sides at distance 1. Three segments from the center to the middle points of three sides cut it into three congruent parts. The dashed segment shows the diameter $\frac12 \sqrt 3 \approx 0.866$ of one part. Middle and right: the map from $x$ to $x \otimes x$ in the plane, drawn for unit vectors up to a scaling. The angle of a vector doubles, so $x$ and $-x$ go to the same point. The perpendicular vectors $x$ and $y$ go to opposite points, and this is the largest distance.
:::

We need a finite set in which every large part contains two points at the largest distance. @thm:ldim-frankl-wilson says that a large family of sets contains two sets with a given intersection. So we look for a map from sets to points such that this intersection becomes the largest distance.

Let $p$ be a prime and $n = 4p$. A *half set* is a subset $A$ of $[4p]$ with $2p$ elements and with $1 \in A$. Its *sign vector* $x = x_A \in \mathbb{R}^{4p}$ has the entry $1$ at the places in $A$ and the entry $-1$ at the others. So $x_1 = 1$ and $\sum_i x_i = 0$. For two half sets $A$ and $B$ let $c = \lvert A \cap B \rvert$. Then $2p - c$ elements are only in $A$, and $2p - c$ are only in $B$. The vectors differ at these $4p - 2c$ places, so

$$ x_A \cdot x_B = 4p - 2(4p - 2c) = 4 \lvert A \cap B \rvert - 4p . $$ {#eq:ldim-half-product}

So the two vectors are perpendicular exactly when $\lvert A \cap B \rvert = p$.

::: lemma lem:ldim-half-sets (Half sets without a perpendicular pair)
Let $p$ be a prime, and let $\mathcal{F}$ be a family of half sets of $[4p]$ such that $\lvert A \cap B \rvert \ne p$ for all $A, B \in \mathcal{F}$. Then $\lvert \mathcal{F} \rvert \le \binom{4p-1}{p-1}$.
:::

::: proof
Remove the element 1 from each member. We get sets with $k = 2p - 1$ elements in a ground set of $4p - 1$ elements. For $A \ne B$ the new intersection has $\lvert A \cap B \rvert - 1$ elements. This number is between $0$ and $2p - 2$, and it is not $p - 1$. In this range $p - 1$ is the only number that is congruent to $-1$ modulo $p$. So the class of the new intersection is in $L = \{0, 1, \dots, p - 2\}$. The class of $k = 2p - 1$ is that of $-1$, so it is not in $L$. Also $s = p - 1 \le k$. By @thm:ldim-frankl-wilson there are at most $\binom{4p-1}{p-1}$ sets.
:::

For $x \in \mathbb{R}^n$ let $x \otimes x \in \mathbb{R}^{n^2}$ be the vector with the $n^2$ entries $x_i x_j$. Then

$$ (x \otimes x) \cdot (y \otimes y) = \sum_{i,j} x_i x_j y_i y_j = (x \cdot y)^2 . $$ {#eq:ldim-square}

This is the main idea. A product $x \cdot y$ can be negative, but its square is smallest when $x \cdot y = 0$. If all vectors have the same length, then a smaller product means a larger distance. So perpendicular vectors go to points at the largest distance.

The next lemma moves an example from one dimension to the next one.

::: lemma lem:ldim-apex (One more dimension)
Let $X \subset \mathbb{R}^d$ be a finite set with diameter $D > 0$ that lies on a sphere of radius $\rho \le D / \sqrt 2$. Suppose that $X$ is not a union of $m$ sets of diameter smaller than $D$. Then there is a finite set $X'$ in $\mathbb{R}^{d+1}$ with diameter $D$ that lies on a sphere of radius at most $D / \sqrt 2$ and is not a union of $m + 1$ sets of diameter smaller than $D$.
:::

::: proof
Let 0 be the center of the sphere. Put $h = \sqrt{D^2 - \rho^2}$, so $h \ge D / \sqrt 2 > 0$. Let $X'$ contain the points $(x, 0)$ with $x \in X$ and the point $z = (0, h)$. Each $(x, 0)$ has the distance $\sqrt{\rho^2 + h^2} = D$ from $z$. So $X'$ has diameter $D$.

Suppose that $X'$ is a union of $m + 1$ sets of smaller diameter. A set that contains $z$ contains no other point of $X'$. So the other $m$ sets cover $X$, a contradiction.

The point $(0, t)$ with $t = (h^2 - \rho^2)/(2h)$ has the distance $h - t = (h^2 + \rho^2)/(2h) = D^2/(2h)$ from $z$. Its distance from $(x, 0)$ is $\sqrt{\rho^2 + t^2}$, and $\rho^2 + t^2 = (h - t)^2$ by the choice of $t$. So $X'$ lies on a sphere of radius $D^2/(2h) \le D / \sqrt 2$.
:::

::: theorem thm:ldim-borsuk (Kahn-Kalai)
For each integer $d \ge 1325$ there is a finite set in $\mathbb{R}^d$ with diameter $D > 0$ that is not a union of $d + 1$ sets with diameters smaller than $D$.
:::

::: proof
First let $p$ be any prime and $n = 4p$. Let $X$ be the set of the points $x_A \otimes x_A$ for all half sets $A$ of $[4p]$.

*The number of points.* If $x \otimes x = y \otimes y$, then the entries with $i = 1$ give $x_1 x_j = y_1 y_j$. Since $x_1 = y_1 = 1$, we get $x = y$. So $X$ has $\binom{4p-1}{2p-1}$ points.

*The diameter.* Each sign vector has $x \cdot x = 4p$. By @eq:ldim-square,

$$ \lvert x \otimes x - y \otimes y \rvert^2 = 2 (4p)^2 - 2 (x \cdot y)^2 \le 2 (4p)^2 , $$

with equality exactly when $x \cdot y = 0$. This happens for the half sets $\{1, \dots, 2p\}$ and $\{1, \dots, p\} \cup \{2p + 1, \dots, 3p\}$. So the diameter is $D = 4p \sqrt 2$.

*The parts.* A subset of $X$ with a smaller diameter has no two points that come from perpendicular vectors. By @eq:ldim-half-product and @lem:ldim-half-sets it has at most $\binom{4p-1}{p-1}$ points. So if $X$ is a union of $m$ such subsets, then

$$ m \ge \binom{4p-1}{2p-1} \Big/ \binom{4p-1}{p-1} . $$ {#eq:ldim-parts}

*The dimension.* The entries of $x \otimes x$ at $(i, j)$ and at $(j, i)$ are equal, and the entries at $(i, i)$ are 1. So the $\binom{4p}{2}$ entries with $i < j$ determine the point, in a linear way. They also satisfy one more linear equation: from $\sum_i x_i = 0$ we get $\sum_{i < j} x_i x_j = \frac12 (0 - 4p) = -2p$. So $X$ lies in an affine subspace of dimension $\binom{4p}{2} - 1$.

*The case $p = 13$.* Here $\binom{52}{2} - 1 = 1325$, and the quotient in @eq:ldim-parts is

$$ \binom{51}{25} \Big/ \binom{51}{12} = \frac{247\,959\,266\,474\,052}{158\,753\,389\,900} = 1561.9\dots $$

So $X$ is a set in dimension 1325 that is not a union of 1561 sets of smaller diameter. All points of $X$ have the distance $4p = D / \sqrt 2$ from the origin of $\mathbb{R}^{n^2}$. So they lie on a sphere in the affine subspace whose center is the foot of the perpendicular from the origin, and its radius is at most $D / \sqrt 2$. We can apply @lem:ldim-apex, and apply it again to the result. For each $j \ge 0$ we get a set in dimension $1325 + j$ that is not a union of $1561 + j$ sets of smaller diameter. Since $1561 + j \ge 1326 + j$, the theorem follows with $d = 1325 + j$.
:::

::: example ex:ldim-borsuk-numbers (Why $p = 13$)
For a prime $p$ let $m(p)$ be the quotient in @eq:ldim-parts, rounded up. We need $m(p) > d + 1$ for $d = \binom{4p}{2} - 1$.

| $p$ | dimension $d$ | $d + 1$ | $m(p)$ |
|---|---|---|---|
| 7 | 377 | 378 | 68 |
| 11 | 945 | 946 | 549 |
| 13 | 1325 | 1326 | 1562 |
| 17 | 2277 | 2278 | 12660 |

For $p = 11$ the bound 549 is smaller than 946, so this case proves nothing. For $p = 13$ we have $1562 > 1326$. From here on the number of parts grows exponentially in $p$, but the dimension only as $8 p^2$. @fig:ldim-borsuk-count shows the two numbers.
:::

::: figure fig:ldim-borsuk-count {fig=d7-ldim-borsuk-count width=1}
The number $m(p)$ of parts that the proof forces (solid line), and the number $d + 1 = \binom{4p}{2}$ of parts that Borsuk's problem allows (dashed line), for the primes $p = 7, 11, 13, 17$. The vertical scale is logarithmic. The forced number passes the allowed number between $p = 11$ and $p = 13$.
:::

The set $X$ lies even in a smaller space. For each $i$ the equation $\sum_{j \ne i} x_i x_j = x_i (0 - x_i) = -1$ holds. For $p = 13$ these are 52 independent equations for 1326 entries, so the affine dimension is at most 1274, and the theorem is true for all $d \ge 1274$. Better vectors give much smaller dimensions. The refereed results reach dimension 64 [@jenrich2014]. The notes tell more about this.

For large $d$ the number of parts is much larger than $d + 1$. In @eq:ldim-parts, $\binom{4p-1}{2p-1}$ is $16^p$ and $\binom{4p-1}{p-1}$ is $(256/27)^p$, both up to factors that are at most a power of $p$. So the quotient is $(27/16)^{(1 + o(1)) p}$ with $p \approx \sqrt{d/8}$. This is about $1.203^{\sqrt d}$, and there is a prime $p$ near each large number, as we use below. The upper bounds known to us are exponential in $d$, not in $\sqrt d$, so the true growth is open.

## The chromatic number of space

Color all points of $\mathbb{R}^n$ such that two points at distance 1 always have different colors. The least number of colors is written $\chi(\mathbb{R}^n)$. It is finite: cut space into small cubes and repeat a finite pattern of colors. In the plane we need at least 4 colors (@exr:ldim-plane), and in fact at least 5 [@degrey2018]. How does the number grow with $n$?

In Chapter 3 of this volume we met the unit distance graph of a finite point set. A finite set of points in $\mathbb{R}^n$ whose unit distance graph has no large independent set needs many colors. The sets of @thm:ldim-frankl-wilson give such points.

::: theorem thm:ldim-chromatic-space (The chromatic number of space)
For each real number $c$ with $0 < c < \frac12 (1 + \sqrt 2) = 1.2071\dots$ there is a number $n_0$ that depends only on $c$, such that $\chi(\mathbb{R}^n) \ge c^n$ for all $n \ge n_0$.
:::

::: proof
*A bound for one prime.* Let $p$ be a prime with $2p - 1 \le n$. Take the incidence vectors $v_A \in \mathbb{R}^n$ of all $(2p-1)$-subsets $A$ of $[n]$. For two of them,

$$ \lvert v_A - v_B \rvert^2 = 2 (2p - 1 - \lvert A \cap B \rvert) . $$

So the distance is $\sqrt{2p}$ exactly when $\lvert A \cap B \rvert = p - 1$. Divide all vectors by $\sqrt{2p}$, and color space with $\chi(\mathbb{R}^n)$ colors as above. Then two sets $A \ne B$ of one color have $\lvert A \cap B \rvert \ne p - 1$. The size of the intersection is at most $2p - 2$, so it is not congruent to $-1$ modulo $p$. The size $2p - 1$ is congruent to $-1$. As in @lem:ldim-half-sets, @thm:ldim-frankl-wilson with $s = p - 1$ shows that each color occurs at most $\binom{n}{p-1}$ times. So

$$ \chi(\mathbb{R}^n) \ge \binom{n}{2p-1} \Big/ \binom{n}{p-1} . $$ {#eq:ldim-chi-prime}

*The size of the quotient.* Let $h(x) = -x \log x - (1 - x) \log (1 - x)$ for $0 < x < 1$, with natural logarithms. (In Chapter 7 the function $h$ has logarithms to the base 2.) For $0 < k < n$ the binomial expansion of $\bigl( \frac kn + \frac{n-k}{n} \bigr)^n = 1$ has $n + 1$ terms, and the largest one is $\binom{n}{k} (\frac kn)^k (\frac{n-k}{n})^{n-k} = \binom nk e^{-n h(k/n)}$. So $\frac{1}{n+1} e^{n h(k/n)} \le \binom{n}{k} \le e^{n h(k/n)}$, and $\frac1n \log \binom nk = h(k/n) + o(1)$ as $n \to \infty$.

*The choice of $p$.* Let $\alpha = \frac14 (2 - \sqrt 2) = 0.1464\dots$, and let $p$ be the largest prime with $p \le \alpha n$. As in the proof of @thm:tur-c4 we use that for every $\varepsilon > 0$ and all large $x$ there is a prime between $(1 - \varepsilon) x$ and $x$. This follows from the prime number theorem, and we do not prove it here. So $p / n \to \alpha$ as $n \to \infty$, and $2p - 1 \le n$ for large $n$. The function $h$ is continuous, so @eq:ldim-chi-prime gives

$$ \tfrac1n \log \chi(\mathbb{R}^n) \ge h(2 \alpha) - h(\alpha) + o(1) . $$

*The value.* Write $h(x) = -\log(1 - x) + x \log \frac{1-x}{x}$. The number $\alpha$ is a root of $8 \alpha^2 - 8 \alpha + 1 = 0$, and this says that $(1 - 2 \alpha)^2 = 4 \alpha (1 - \alpha)$. Divide by $4 \alpha^2$ and take logarithms: $2 \log \frac{1 - 2\alpha}{2 \alpha} = \log \frac{1 - \alpha}{\alpha}$. So $2 \alpha \log \frac{1 - 2\alpha}{2\alpha} = \alpha \log \frac{1-\alpha}{\alpha}$, and these two terms cancel in the difference:

$$ h(2 \alpha) - h(\alpha) = \log \frac{1 - \alpha}{1 - 2 \alpha} = \log \frac{(2 + \sqrt 2)/4}{\sqrt 2 / 2} = \log \frac{1 + \sqrt 2}{2} . $$

So $\frac1n \log \chi(\mathbb{R}^n) \ge \log \frac{1 + \sqrt 2}{2} + o(1)$. For $0 < c < \frac12 (1 + \sqrt 2)$ this is at least $\log c$ when $n$ is large.
:::

The equation for $\alpha$ is not a trick. It says that the derivative of $h(2x) - h(x)$ is 0 at $x = \alpha$, so this choice of $p$ is the best one for the bound @eq:ldim-chi-prime.

The growth is exponential, and it cannot be faster than exponential: $\chi(\mathbb{R}^n) \le (3 + o(1))^n$ as $n \to \infty$ [@larmanrogers1972]. The base 1.2071 can be improved. With vectors that have entries $-1, 0, 1$ Raigorodskii reached the base 1.239 [@raigorodskii2000], see @exr:ldim-raigorodskii.

::: pitfall pit:ldim-large (A statement for large $n$)
The theorem does not say that $\chi(\mathbb{R}^n) \ge 1.2^n$ for each $n$. The factor $\frac{1}{n+1}$ and the gap between $\alpha n$ and the largest prime $p \le \alpha n$ are lost in $o(1)$. For a given $n$ use @eq:ldim-chi-prime. For $n = 10$ the prime $p = 2$ gives $\binom{10}{3} / \binom{10}{1} = 12$ colors, more than $1.2071^{10} \approx 6.6$, but other methods do better in small dimensions.
:::

::: check chk:ldim-borsuk
1. For $p = 2$, how many half sets of $[8]$ are there, and what does @lem:ldim-half-sets say?
2. Why do we take $x \otimes x$ and not $x$ itself?
3. What does @eq:ldim-chi-prime give for $n = 5$ and $p = 2$?
:::
