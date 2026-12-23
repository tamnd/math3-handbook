---
title: The covering theorem of Besicovitch
---

Vitali's lemma says that disjoint balls $B$ of a family are enough if we enlarge them to $5B$. For Lebesgue measure this costs the factor $5^n$. For another measure $\mu$ there is no such bound: the quotient $\mu(5B) / \mu(B)$ can be as large as you like. This section proves a covering theorem that never enlarges a ball. The price is that the balls must have their centers in the set.

## The theorem

::: theorem thm:hcov-besicovitch (Besicovitch covering theorem)
Let $N(n) = 9^n$. Let $A \subset \mathbb{R}^n$ be any set, and let $\mathcal{F}$ be a family of closed balls whose radii are at most $R < \infty$. Suppose that every point of $A$ is the center of at least one ball of $\mathcal{F}$.

1. If $A$ is bounded, then there are $N(n)$ countable subfamilies of $\mathcal{F}$, each of disjoint balls, such that the balls of all these subfamilies together cover $A$.
2. If $A$ is unbounded, the same holds with $2 N(n)$ subfamilies.
:::

::: proof
*Plan.* We choose balls one after another, always with nearly the largest radius among the centers that are not covered yet. Then no chosen center lies in an earlier ball. So only a bounded number of earlier balls can meet a new one, and we can sort the balls into families like colors.

*Step 1: the choice.* For each $x \in A$ choose one ball $\overline{B}(x, r(x))$ of $\mathcal{F}$. If a center has several balls, any one of them will do. Let $A_1 = A$ be bounded and not empty. As long as $A_j \ne \varnothing$, let $M_j = \sup_{A_j} r$, choose $x_j \in A_j$ with $r_j = r(x_j) > \frac45 M_j$, and let $A_{j+1} = A_j \setminus \overline{B}(x_j, r_j)$. Write $\overline{B}_j$ for $\overline{B}(x_j, r_j)$. For $i < j$ the center $x_j$ is not in $\overline{B}_i$, and $r_j \le M_j \le M_i$, so
$$ |x_i - x_j| > r_i , \qquad r_j < \tfrac54 r_i \qquad \text{for } i < j . $$ {#eq:hcov-choice}

*Step 2: the chosen balls cover $A$.* This holds if the choice stops. If it does not stop, look at the balls $\overline{B}(x_i, \frac49 r_i)$. For $i < j$ we have $\frac49 (r_i + r_j) < \frac49 \cdot \frac94 r_i = r_i < |x_i - x_j|$, so these balls are disjoint. They lie in a bounded set, so $\sum_i r_i^n < \infty$ and $r_i \to 0$. Then also $M_j < \frac54 r_j \to 0$. A point $x \in A$ that no ball covers would be in every $A_j$, and then $0 < r(x) \le M_j$ for all $j$. This is impossible.

*Step 3: few earlier balls meet a new one.* Fix $k$, and let $I$ be the set of the $i < k$ with $\overline{B}_i \cap \overline{B}_k \ne \varnothing$. We claim that $I$ has at most $9^n - 1$ elements. Shift and scale the picture so that $x_k = 0$ and $r_k = 1$. By @eq:hcov-choice, each $i \in I$ has
$$ r_i > \tfrac45 , \qquad r_i < |x_i| \le r_i + 1 . $$ {#eq:hcov-around}
Far centers are pulled back to the sphere with radius $2$: let $y_i = x_i$ if $|x_i| \le 2$, and $y_i = 2 x_i / |x_i|$ otherwise. Then $|y_i| > \frac45$. We show that $|y_i - y_j| > \frac12$ for two different elements $i$ and $j$ of $I$.

- Let $|x_i|, |x_j| \le 2$. Then $|y_i - y_j| = |x_i - x_j|$ is larger than one of the two radii, so it is larger than $\frac45$.
- Let $|x_i| \le 2 < |x_j|$. Here $|x_j| - 2 \le r_j - 1$, so $|y_i - y_j| \ge |x_i - x_j| - (|x_j| - 2) \ge |x_i - x_j| - r_j + 1$. If $j < i$, then $|x_i - x_j| > r_j$, and the bound is larger than $1$. If $i < j$, then $|x_i - x_j| > r_i$ and $r_j < \frac54 r_i$. The bound is larger than $1 - \frac14 r_i > \frac12$, because $r_i < |x_i| \le 2$.
- Let $2 < |x_i| \le |x_j|$. Put $\rho = |x_i|$. The point $z = \rho x_j / |x_j|$ has $|y_i - y_j| = \frac2\rho |x_i - z|$ and $|x_i - z| \ge |x_i - x_j| - |x_j| + \rho$. If $j < i$, then $|x_i - x_j| > r_j \ge |x_j| - 1$. So $|x_i - z| > \rho - 1$ and $|y_i - y_j| > 2 - \frac2\rho > 1$. If $i < j$, then $|x_i - x_j| > r_i$ and $|x_j| \le r_j + 1 < \frac54 r_i + 1$. So $|x_i - z| > \rho - 1 - \frac14 r_i > \frac34 \rho - 1$, and $|y_i - y_j| > \frac32 - \frac2\rho > \frac12$.

So the points $y_i$ with $i \in I$ and the point $0$ have distances larger than $\frac12$ from each other. The balls with radius $\frac14$ around them are disjoint, and they lie in the ball with radius $\frac94$ around $0$. Compare the volumes: there are at most $(\frac94)^n / (\frac14)^n = 9^n$ of them.

*Step 4: the families.* Go through the chosen balls in their order. Put $\overline{B}_k$ into the first of the $9^n$ families that has no ball that meets $\overline{B}_k$. By step 3 there is such a family. This proves part 1.

*Step 5: unbounded sets.* For $l = 0, 1, 2, \dots$ apply part 1 to the points of $A$ with $2Rl \le |x| < 2R(l + 1)$. Balls with centers in the shells $l$ and $l' \ge l + 2$ are disjoint, since their centers have a distance larger than $2R$. So the first families of all even $l$ together form one family of disjoint balls, and so on. This gives $9^n$ families for the even $l$ and $9^n$ for the odd $l$.
:::

The number $9^n$ comes from this proof, and it is far too large. In dimension $1$ two families are enough for a finite set of centers (@exr:hcov-besicovitch-line). But every bound must grow like a power of a number larger than $1$ (@exr:hcov-many-balls). The proof uses only the rules of a norm. So it also works for cubes, which are the balls of the norm $\max_i |x_i|$ (@exr:hcov-cubes).

::: figure fig:hcov-besicovitch {fig=n20-hcov-besicovitch width=0.95}
Step 3 of the proof. The shaded disc is the new ball $\overline{B}_k$, scaled to the radius $1$. (a) Earlier balls that meet it. No center lies in an earlier ball. (b) The points $y_i$: the centers farther away than $2$ are pulled back to the circle with radius $2$. The points and $0$ have distances larger than $\frac12$, so there is room for only a few. The marked angle belongs to two far centers.
:::

::: example ex:hcov-eight-intervals (Eight intervals)
Take eight points on the line, each with one closed interval around it.

| Center | $1$ | $2$ | $3$ | $4$ | $6$ | $7$ | $9$ | $10$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Radius | $1.0$ | $1.2$ | $0.6$ | $2.0$ | $1.9$ | $0.5$ | $1.6$ | $1.0$ |

The largest radius is $2$, so the first interval is $[2, 6]$. It covers the centers $2$, $3$, $4$ and $6$. Of the rest, the center $9$ has the largest radius, and the interval $[7.4, 10.6]$ covers $9$ and $10$. Then comes the center $1$ with $[0, 2]$, and at last $7$ with $[6.5, 7.5]$. The third interval meets the first, and the fourth meets the second. So the families are $\{ [2, 6], [7.4, 10.6] \}$ and $\{ [0, 2], [6.5, 7.5] \}$. Two families cover all eight centers. One family is not enough. Only $[2, 6]$ contains the center $4$, and both intervals that contain $1$ meet it.
:::

::: figure fig:hcov-colors {fig=n20-hcov-colors width=0.95}
The choice of the proof for $60$ random centers in a square, each with one disc. Chosen discs are drawn in the shade of their family, and discs of one family are disjoint. The dots are the $60$ centers, and every one of them lies in a chosen disc.
:::

@fig:hcov-colors shows the families in the plane. The bound of the proof is $81$ there, and the picture needs four.

::: pitfall pit:hcov-centers (Centers matter)
It is not enough that every point of $A$ lies in some ball of $\mathcal{F}$. For a unit vector $u \in \mathbb{R}^2$ let $\overline{B}_u$ be the closed disc with center $u$ and radius $1$, and let $A$ be the circle with radius $2$ around $0$. The disc $\overline{B}_u$ contains the point $2u$ and no other point of $A$. So we need all discs. But every disc contains $0$, so no two of them are disjoint, and no countable number of families is enough.
:::

## Filling a set for a general measure

Now we can prove @lem:hcov-fill for every Radon measure. We may even prescribe which balls we want to use, as long as they get arbitrarily small.

::: theorem thm:hcov-fill-radon (Filling for a Radon measure)
Let $\mu$ be a Radon measure on an open set $\Omega \subset \mathbb{R}^n$, and let $A \subset U \subset \Omega$ with $U$ open and $A$ arbitrary. Let $\mathcal{F}$ be a family of closed balls with centers in $A$, and suppose that each point of $A$ is the center of balls of $\mathcal{F}$ with arbitrarily small radii. Then there are countably many disjoint balls $\overline{B}_j \in \mathcal{F}$ with $\overline{B}_j \subset U$ and
$$ \mu \Big( A \setminus \bigcup_j \overline{B}_j \Big) = 0 . $$ {#eq:hcov-fill-radon}
:::

::: proof
*Step 1.* Let $0 < \mu(A) < \infty$ and $N = 2 \cdot 9^n$. The balls of $\mathcal{F}$ that lie in $U$ and have radii at most $1$ still satisfy the hypothesis. By @thm:hcov-besicovitch some of them form $N$ families of disjoint balls that together cover $A$. So one family $\mathcal{G}$ covers a part of $A$ with an outer measure of at least $\frac1N \mu(A)$. For disjoint Borel sets $B$ the numbers $\mu(A \cap B)$ add up to the measure of the union, so finitely many balls of $\mathcal{G}$ cover a part with a measure of at least $\frac{1}{2N} \mu(A)$. Let $F$ be the union of these balls. It is closed, and
$$ \mu(A \setminus F) \le \Big( 1 - \frac1{2N} \Big) \mu(A) . $$

*Step 2.* Repeat step 1 with $A \setminus F$ in the place of $A$ and the open set $U \setminus F$ in the place of $U$. The new balls are disjoint from the old ones. After $k$ rounds the rest of $A$ has at most the measure $(1 - \frac{1}{2N})^k \mu(A)$, and this tends to $0$. If the rest is a null set after some round, we stop.

*Step 3.* Let $\mu(A) = \infty$. The function $f(x) = \max \big( |x|, 1/\operatorname{dist}(x, \mathbb{R}^n \setminus \Omega) \big)$, with $f(x) = |x|$ for $\Omega = \mathbb{R}^n$, is continuous on $\Omega$, and the sets $\{ f \le t \}$ are compact. So they have finite measure, and only countably many of the disjoint sets $\{ f = t \}$ can have positive measure. Choose $0 = t_0 < t_1 < t_2 < \dots$ with $t_i \to \infty$ and $\mu(\{ f = t_i \}) = 0$ for $i \ge 1$. Apply the first two steps to $A$ and $U$ in each open set $\{ t_{i-1} < f < t_i \}$, and also in $\{ f < t_1 \}$ for $i = 1$.
:::

The balls must be closed, since step 2 needs an open rest. In the next sections we use this theorem with balls on which we know the quotient of two measures.

::: check chk:hcov-besicovitch
1. Two closed balls have the same radius, and neither center lies in the other ball. They both contain $0$. Show that their centers are seen from $0$ under an angle larger than $60$ degrees.
2. In the example with eight intervals, let the proof take any radius larger than $\frac45$ of the largest one. Which other first choices are possible?
3. Why is there no version of @thm:hcov-besicovitch for $\mathcal{F}$ with unbounded radii and unbounded $A$? Look at the balls $\overline{B}(k, k)$ on the line.
:::
