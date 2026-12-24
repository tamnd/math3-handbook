---
title: Three distances
---

Bend the interval $[0, 1)$ to a circle of length $1$. Mark the points $0, \xi, 2\xi, \dots, (N-1)\xi$ modulo $1$ on it. They cut the circle into $N$ arcs. For ten multiples of the golden ratio we find five arcs of length $0.0902$, three of length $0.1459$ and two of length $0.0557$ (@fig:dcfr-three-distances). These are only three lengths, and $0.1459 = 0.0902 + 0.0557$.

::: figure fig:dcfr-three-distances {fig=t8-dcfr-three-distances width=0.95}
The points $k\xi$ for $0 \leq k \leq 9$ on the circle of length $1$, for the golden ratio (left) and for $e$ (right). The three kinds of line show the three lengths. The numbers of arcs are $5, 2, 3$ on the left and $3, 6, 1$ on the right, in the order of the next theorem.
:::

We write $\{x\} = x - \lfloor x\rfloor$. The point $k\xi$ on the circle is $\{k\xi\}$, and we go around the circle in the direction of increasing numbers.

::: theorem thm:dcfr-three-distances (Three-distance theorem) {lean="none: Mathlib has no three-distance theorem"}
Let $\xi$ be irrational and $N \geq 2$. Among the numbers $\{\xi\}, \{2\xi\}, \dots, \{(N-1)\xi\}$ let $\{r\xi\}$ be the least and $\{s\xi\}$ the largest, and put $\alpha = \{r\xi\}$ and $\beta = 1 - \{s\xi\}$. Then $r + s \geq N$, and the point after $k\xi$ is as follows.

| Index $k$ | Next point | Length of the arc | Number of arcs |
| --- | --- | --- | --- |
| $0 \leq k < N - r$ | $(k + r)\xi$ | $\alpha$ | $N - r$ |
| $s \leq k < N$ | $(k - s)\xi$ | $\beta$ | $N - s$ |
| $N - r \leq k < s$ | $(k + r - s)\xi$ | $\alpha + \beta$ | $r + s - N$ |

So the **three-distance theorem** holds: the arcs have at most three lengths, and if there are three, the largest is the sum of the other two. There are exactly two lengths if and only if $N = r + s$.
:::

For $N = 1$ there is one arc of length $1$. The plan of the proof: the two neighbors of $0$ determine all arcs, because a difference of two indices is again an index, up to sign. A point inside an arc would give an index $m < N$ for which $m\xi$ is nearer to $0$ than $r\xi$ or $s\xi$.

::: proof
Since $\xi$ is irrational, the points are different. For $1 \leq m \leq N - 1$ we have
$$ \alpha \leq \{m\xi\} \leq 1 - \beta . $$ {#eq:dcfr-neighbors}
Let $i\xi$ be another point, and let $\delta \in (0, 1)$ be the length of the way from $k\xi$ to $i\xi$. So $\delta = \{(i-k)\xi\}$.

*First case, $k < N - r$.* The point $(k+r)\xi$ is at the distance $\alpha$ after $k\xi$. Suppose $\delta < \alpha$. If $i > k$, then $\{(i-k)\xi\} = \delta < \alpha$ contradicts @eq:dcfr-neighbors for $m = i - k$. If $i < k$, then $m = k + r - i$ satisfies $r < m \leq k + r \leq N - 1$ and $\{m\xi\} = \alpha - \delta < \alpha$, again a contradiction.

*Second case, $k \geq s$.* Replace $\xi$ by $-\xi$. This turns the circle around, and it exchanges $r$ with $s$ and $\alpha$ with $\beta$. By the first case the point before $h\xi$ is $(h+s)\xi$ at the distance $\beta$, for $0 \leq h < N - s$. With $h = k - s$ this is the claim.

If $r + s < N$, then $k = s$ would be in both cases, and $k + r = k - s$. This is false, so $r + s \geq N$. The indices that remain are those with $N - r \leq k < s$.

*Third case, $N - r \leq k < s$.* The index $k + r - s$ lies between $0$ and $N - 1$, and its point is at the distance $\alpha + \beta$ after $k\xi$. If $r = s$, then the least and the largest number are the same, so $N = 2$ and no such $k$ exists. So $r \neq s$ and $\alpha + \beta < 1$. Suppose $0 < \delta < \alpha + \beta$.

- If $i > k$, then $\delta \geq \alpha$ by @eq:dcfr-neighbors. Here $i \neq k + r$, because $k + r \geq N$. So $0 < \delta - \alpha < \beta$. For $m = k + r - i$ we have $1 \leq m < r$ and $\{m\xi\} = 1 - (\delta - \alpha) > 1 - \beta$, a contradiction.
- If $i < k$, then $\{(k-i)\xi\} = 1 - \delta$, so $\delta \geq \beta$. Here $i \neq k - s$, because $k < s$. So $0 < \delta - \beta < \alpha$. For $m = i - k + s$ we have $1 \leq m < s$ and $\{m\xi\} = \delta - \beta < \alpha$, a contradiction.

The numbers of arcs are the numbers of indices in the three cases. The first two are at least $1$. Here $\alpha \neq \beta$, because otherwise $\{r\xi\} + \{s\xi\} = 1$ and $(r+s)\xi$ is an integer. So there are two lengths for $r + s = N$ and three for $r + s > N$.
:::

## The lengths and the convergents

The points $r\xi$ and $s\xi$ are the neighbors of $0$ on its two sides, so $r$ and $s$ are denominators of good approximations. Let $\delta_i = \lvert q_i\xi - p_i\rvert$ for $i \geq -1$, so $\delta_{-1} = 1$ and $\delta_{i-1} = a_{i+1}\delta_i + \delta_{i+1}$.

::: proposition prop:dcfr-arcs-convergents (The two neighbors of 0) {lean="none: Mathlib has no three-distance theorem"}
Let $N \geq 2$. There is exactly one pair $(n, j)$ with $n \geq 0$, $0 \leq j < a_{n+1}$, $(n, j) \neq (0, 0)$ and
$$ \max(q_n,\ q_{n-1} + jq_n) < N \leq q_{n-1} + (j+1)q_n . $$
Then $\{r, s\} = \{q_n,\ q_{n-1} + jq_n\}$. The two small arcs have the lengths $\delta_n$ and $\delta_{n-1} - j\delta_n$. For even $n$ we have $r = q_n$, and for odd $n$ we have $s = q_n$.
:::

::: proof
For $n = 0$ the intervals of the proposition are $j < N \leq j + 1$ with $1 \leq j < a_1$. For $n \geq 1$ they go from $q_n$ over the numbers $q_{n-1} + jq_n$ to $q_{n-1} + a_{n+1}q_n = q_{n+1}$. Together they cover each $N \geq 2$ once.

Put $u = q_n$, $v = q_{n-1} + jq_n$ and $u' = p_n$, $v' = p_{n-1} + jp_n$. Then $uv' - u'v = \pm1$ (@prop:cfr-determinant). The number $u\xi - u'$ has the sign $(-1)^n$ and the absolute value $\delta_n$. The number $v\xi - v'$ has the other sign and the absolute value $\delta_{n-1} - j\delta_n > 0$.

Let $1 \leq k < N$ and let $h$ be any integer. Since the determinant is $\pm1$, there are integers $a, b$ with $k = au + bv$ and $h = au' + bv'$. We have $1 \leq k < u + v$, so $a, b$ are not both positive and not both $\leq 0$. If $a \geq 1$ and $b \leq 0$, then
$$ k\xi - h = a(u\xi - u') + b(v\xi - v') $$
has the sign $(-1)^n$ and an absolute value of at least $\delta_n$, with equality for $k = u$. If $a \leq 0$ and $b \geq 1$, it has the other sign and an absolute value of at least $\delta_{n-1} - j\delta_n$, with equality for $k = v$. Both $u$ and $v$ are less than $N$. So their points are the neighbors of $0$ on the two sides.
:::

For the golden ratio and $N = 10$ we have $n = 5$, $j = 0$ and the denominators $q_5 = 8$ and $q_4 = 5$. So there are $10 - 5 = 5$ arcs of length $\delta_4 = 0.0902$, $10 - 8 = 2$ of length $\delta_5 = 0.0557$ and $8 + 5 - 10 = 3$ of the length $\delta_4 + \delta_5$. By the theorem two lengths occur exactly for $N = q_{n-1} + (j+1)q_n$. In particular they occur for each $N = q_n \geq 2$.

If all partial quotients of $\xi$ are at most $A$, then the arcs are of the same order. The smallest arc is $\delta_n > \frac{1}{2q_{n+1}} \geq \frac{1}{2(A+1)q_n} > \frac{1}{2(A+1)N}$, and the largest is at most $\delta_{n-1} + \delta_n < \frac{2}{q_n} \leq \frac{2(A+1)}{N}$, because $q_n < N \leq q_{n+1} \leq (A+1)q_n$. So the points $k\xi$ are spread evenly for all $N$. A large partial quotient makes arcs of different order for many $N$.

::: check chk:dcfr-three-distances
1. List the arcs for the golden ratio and $N = 5$.
2. In the example with $N = 10$, which index follows $k = 6$?
3. Which $n$ and $j$ belong to $N = 10$ and $\xi = \sqrt2 - 1$? The denominators are $1, 2, 5, 12, \dots$.
:::
