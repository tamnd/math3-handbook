---
title: Sharkovskii's theorem
---

The logistic family meets its periods in a curious order. The periods $1, 2, 4, 8, \ldots$ come first, in the cascade, and only beyond $\mu_\infty$ do the other periods appear, the period $3$ last of all at $1 + \sqrt8$. Sharkovskii discovered in 1964 that this is no accident of the family. For every continuous map of an interval, some periods force others, and the forcing follows one fixed order of the positive integers [@sharkovskii1964]. The tool of the proof is the intermediate value theorem, applied to intervals that cover each other.

## The Sharkovskii order

::: definition def:logi-sharkovskii-order (Sharkovskii order)
The **Sharkovskii order** $\triangleright$ of the positive integers lists first the odd numbers from $3$ up, then their doubles, then $4$ times the odd numbers, and so on, and finally the powers of $2$ in decreasing order:
$$ 3 \triangleright 5 \triangleright 7 \triangleright \cdots \triangleright 2 \cdot 3 \triangleright 2 \cdot 5 \triangleright \cdots \triangleright 2^2 \cdot 3 \triangleright 2^2 \cdot 5 \triangleright \cdots \triangleright 2^3 \triangleright 2^2 \triangleright 2 \triangleright 1 . $$ {#eq:logi-sharkovskii}
:::

Each positive integer has the form $n = 2^a m$ with $m$ odd, and it appears exactly once: in the row $a$ if $m > 1$, and in the final row of the powers of $2$ if $m = 1$. In the order, $3$ is the first number and $1$ is the last. There is no first power of $2$: each power of $2$ is preceded by a larger one. @fig:logi-sharkovskii draws the order.

::: figure fig:logi-sharkovskii {fig=n10-logi-sharkovskii panels=1 width=0.9}
The Sharkovskii order @eq:logi-sharkovskii, read row by row: the odd numbers from $3$ up, their doubles, $4$ times the odd numbers, and so on, and last the powers of $2$, in decreasing order. A period of a continuous map of an interval forces every period that follows it.
:::

::: theorem thm:logi-sharkovskii (Sharkovskii's theorem)
Let $f$ be a continuous map of an interval $I$ into itself. If $f$ has a point of prime period $n$ and $n \triangleright k$, then $f$ has a point of prime period $k$.
:::

The periods of $f$ therefore form a tail of the order: with each period, all later ones. A map with a $2$-cycle has a fixed point, a map with a $4$-cycle has a $2$-cycle, and a map with a $3$-cycle has cycles of every period. A map with a cycle of a period that is not a power of $2$ has cycles of infinitely many periods. The logistic maps before $\mu_\infty$ have only the periods $1, 2, \ldots, 2^n$, the tail of $2^n$.

## Intervals that cover each other

Let $f$ be continuous. For closed bounded intervals $K$ and $L$ we say that $K$ *covers* $L$, and write $K \to L$, if $f(K) \supseteq L$. A point counts as a closed interval.

::: proposition prop:logi-covering (Covering intervals)
Let $f$ be a continuous map of an interval into itself, and let $K$ and $L$ be closed bounded intervals in it.

1. If $K \to K$, then $f$ has a fixed point in $K$.
2. If $K \to L$, then there is a closed interval $K' \subseteq K$ with $f(K') = L$.
3. If $K_0 \to K_1 \to \cdots \to K_{n-1} \to K_0$, then there is a point $x \in K_0$ with $f^n(x) = x$ and $f^j(x) \in K_j$ for $0 \le j < n$.
:::

::: proof
1. Let $K = [a, b]$. Since $f(K) \supseteq K$, there are $u, v \in K$ with $f(u) = a \le u$ and $f(v) = b \ge v$. The function $f(x) - x$ is $\le 0$ at $u$ and $\ge 0$ at $v$, so by @thm:intermediate-value it vanishes between them.

2. Let $L = [c, d]$, with $c < d$; for a point the claim is clear. Choose $u, v \in K$ with $f(u) = c$ and $f(v) = d$, and suppose $u < v$; the case $u > v$ is the mirror image. Let $v'$ be the least $x \in [u, v]$ with $f(x) = d$, and $u'$ the largest $x \in [u, v']$ with $f(x) = c$. Both exist, since these sets are closed and not empty. If some $x \in (u', v')$ had $f(x) > d$, then $f$ would take the value $d$ between $u'$ and $x$, before $v'$. If some $x$ had $f(x) < c$, then $f$ would take the value $c$ between $x$ and $v'$, after $u'$. So $f([u', v']) \subseteq [c, d]$, and equality holds by @thm:intermediate-value. Take $K' = [u', v']$.

3. Work backwards. By part 2 there is a closed interval $L_{n-1} \subseteq K_{n-1}$ with $f(L_{n-1}) = K_0$. Since $K_{n-2} \to K_{n-1} \supseteq L_{n-1}$, there is $L_{n-2} \subseteq K_{n-2}$ with $f(L_{n-2}) = L_{n-1}$. Continuing, we get closed intervals $L_j \subseteq K_j$ with $f(L_j) = L_{j+1}$ for $j < n - 1$. Then $f^j(L_0) = L_j \subseteq K_j$ and $f^n(L_0) = K_0 \supseteq L_0$. Part 1, applied to $f^n$ and $L_0$, gives the point $x$.
:::

A finite set of intervals with the arrows $K \to L$ between them forms a directed graph, the covering graph, and part 3 turns each closed loop in the graph into a periodic point. The work is to show that its prime period is the length of the loop.

## Period three implies all periods

The first case of @thm:logi-sharkovskii shows the method in its simplest form.

::: theorem thm:logi-period-three (Period three implies all periods)
Let $f$ be a continuous map of an interval into itself with a point of prime period $3$. Then $f$ has a point of prime period $n$ for every $n \ge 1$.
:::

::: proof
Let $a < b < c$ be the points of the $3$-cycle. Either $f(a) = b$, $f(b) = c$ and $f(c) = a$, or $f(a) = c$, $f(c) = b$ and $f(b) = a$. The second case turns into the first under the change of variable $x \mapsto -x$, so we assume the first. Let $I = [a, b]$ and $J = [b, c]$. By @thm:intermediate-value, $f(I)$ contains $[b, c] = J$, and $f(J)$ contains $[a, c] = I \cup J$. So
$$ I \to J , \qquad J \to I , \qquad J \to J , $$
the covering graph of @fig:logi-covering. The loop $J \to J$ gives a fixed point. Let $n \ge 2$ and consider the loop
$$ I \to J \to J \to \cdots \to J \to I $$
with $n - 1$ copies of $J$. By @prop:logi-covering there is an $x \in I$ with $f^n(x) = x$ and $f^j(x) \in J$ for $1 \le j \le n - 1$. Suppose that $x$ has a prime period $k < n$. Then $x = f^k(x)$ lies in $J$, so $x \in I \cap J = \{ b \}$, and $k = 3$ is the prime period of $b$. Then $n \ge 6$, and $f^2(x) = a$ must lie in $J$, which it does not. So $x$ has the prime period $n$.
:::

::: figure fig:logi-covering {fig=n10-logi-covering panels=2 width=1.0}
The covering graph of a $3$-cycle. (a) The logistic map at $\mu = 3.8319$, where $\frac12$ lies on a $3$-cycle $a < b = \frac12 < c$ with $f(a) = b$, $f(b) = c$ and $f(c) = a$, with the diagonal (dashed). The braces mark $I = [a, b]$ and $J = [b, c]$. (b) The covering graph: $I \to J$, $J \to I$ and $J \to J$. Its loops give points of every period.
:::

The logistic map $f_4$ has a $3$-cycle. The tent map $T$ of Chapter 1 has the $3$-cycle $\frac27 \mapsto \frac47 \mapsto \frac67 \mapsto \frac27$, and the conjugacy of @prop:orb-tent-logistic carries it to the $3$-cycle $\sin^2 \frac{\pi}{7} = 0.1883$, $\sin^2 \frac{2\pi}{7} = 0.6113$, $\sin^2 \frac{3\pi}{7} = 0.9505$ of $f_4$. So $f_4$ has every period, as we knew from Chapter 1.

## The proof of Sharkovskii's theorem

The general theorem needs more bookkeeping, and we only outline it. The first step is a computation with the iterates of $f$.

::: lemma lem:logi-iterate-period (Periods of an iterate)
Let $x$ have the prime period $r$ under $f$, and let $s \ge 1$. Then $x$ has the prime period $r / \gcd(r, s)$ under $f^s$.
:::

::: proof
By @lem:orb-prime-period, $(f^s)^j(x) = x$ exactly when $r$ divides $sj$, that is, when $r / \gcd(r, s)$ divides $j$.
:::

Every cycle forces a fixed point: if $x_1 < \cdots < x_n$ is a cycle, the interval $K = [x_1, x_n]$ satisfies $f(K) \supseteq K$, and @prop:logi-covering applies. The rest of the proof works with the intervals between consecutive points of a cycle.

::: proof (Outline of the proof of @thm:logi-sharkovskii)
*The odd case.* Let $m \ge 3$ be odd and let $f$ have a point of prime period $m$. We may assume that $m$ is the least odd prime period greater than $1$, since a smaller one comes earlier in the order. Let $x_1 < \cdots < x_m$ be the cycle, and consider the covering graph of the $m - 1$ intervals $[x_i, x_{i+1}]$. Let $j$ be the largest index with $f(x_j) > x_j$. Then $f(x_j) \ge x_{j+1}$ and $f(x_{j+1}) \le x_j$, so the interval $I_1 = [x_j, x_{j+1}]$ covers itself. One shows that the graph contains a loop $I_1 \to I_2 \to \cdots \to I_{m-1} \to I_1$ through all the intervals, and that $I_{m-1}$ covers every $I_j$ with $j$ odd; a shorter loop would give an odd period less than $m$. For $k > m$, the loop that runs $k - m + 2$ times around $I_1$ and then through $I_2, \ldots, I_{m-1}$ gives the prime period $k$. For an even $k < m$, the loop $I_{m-1} \to I_{m-k} \to I_{m-k+1} \to \cdots \to I_{m-1}$ gives the prime period $k$. As in the proof of @thm:logi-period-three, the point is to show that the periodic point that a loop gives has the length of the loop as its prime period.

*The powers of $2$.* A similar argument with the covering graph shows that a cycle of prime period $n \ge 2$ forces a cycle of prime period $2$. Let $f$ have a point of prime period $n$, and let $n \triangleright 2^b$ with $b \ge 1$. By @lem:logi-iterate-period the point has a prime period greater than $1$ under $g = f^{2^{b-1}}$, so $g$ has a point of prime period $2$. By @lem:logi-iterate-period again, this point has the prime period $2^b$ under $f$.

*The general case.* Let $n = 2^a m$ with $m > 1$ odd, and let $k = 2^b m'$ with $n \triangleright k$ and $m' > 1$ odd, so that $b > a$, or $b = a$ and $m' > m$. Under $f^{2^a}$ the point has the odd prime period $m$, and the odd case gives a point of prime period $2^{b-a} m'$ under $f^{2^a}$. @lem:logi-iterate-period shows that its prime period under $f$ is $2^b m'$ when $b > a$. When $b = a$ the period under $f$ is $2^c m'$ for some $c \le a$, and an induction on $a$, which passes from $f$ to $f^2$, settles this case. @exr:logi-sharkovskii-full fills in the details.
:::

## Every tail occurs

Sharkovskii also proved the converse: for every $n$ there is a map whose periods are exactly $n$ and the numbers after it. The construction doubles the periods of a given map. For a continuous $g \colon [0, 1] \to [0, 1]$ let $D g$ be the map of $[0, 1]$ with
$$ D g(x) = \frac23 + \frac{g(3x)}{3} \quad \left( 0 \le x \le \frac13 \right) , \qquad D g(x) = x - \frac23 \quad \left( \frac23 \le x \le 1 \right) , $$ {#eq:logi-doubling}
and linear on $[\frac13, \frac23]$.

::: proposition prop:logi-tails (Doubling the periods)
Let $g \colon [0, 1] \to [0, 1]$ be continuous with the set $S$ of prime periods. Then $D g$ has the set of prime periods $\{ 1 \} \cup 2S$. In particular the map $D^a(\mathrm{id})$ has the prime periods $1, 2, \ldots, 2^a$, and if $g$ has exactly the prime periods of the tail of an odd number $m$, then $D^a g$ has exactly the prime periods of the tail of $2^a m$.
:::

::: proof
Write $F = D g$. It maps $[0, \frac13]$ into $[\frac23, 1]$ and $[\frac23, 1]$ onto $[0, \frac13]$, and for $x \in [0, \frac13]$
$$ F^2(x) = \frac{g(3x)}{3} . $$
So the map $h(x) = 3x$ conjugates $F^2$ on $[0, \frac13]$ to $g$ on $[0, 1]$. On the middle third, $F$ decreases linearly from $F(\frac13) \ge \frac23$ to $F(\frac23) = 0$, with a slope at most $-2$. It has one fixed point $z$ there, and every other point of the middle third leaves it, since the distance to $z$ at least doubles at each step. An orbit that enters the outer thirds stays in them and alternates between them. So every periodic point other than $z$ lies in the outer thirds and has an even prime period $2k$, and $x \in [0, \frac13]$ has the prime period $2k$ under $F$ exactly when $3x$ has the prime period $k$ under $g$. The points of $[\frac23, 1]$ are images of points of $[0, \frac13]$. This proves the first claim.

The identity has the prime periods $\{ 1 \}$, and induction gives $1, 2, \ldots, 2^a$ for $D^a(\mathrm{id})$. Let the prime periods of $g$ be the tail of the odd number $m$: the odd numbers $m' \ge m$, all numbers $2^b m'$ with $b \ge 1$ and $m' > 1$ odd, and all powers of $2$. Then $D^a g$ has the prime periods $1, 2, \ldots, 2^{a-1}$ together with $2^a$ times these, which is the tail of $2^a m$.
:::

The odd case needs a map with exactly the periods of the tail of $m$. For $m = 3$ any map with a $3$-cycle will do, such as $f_4$. For odd $m \ge 5$ a piecewise linear map through a cycle with the shape of the odd case works; @exr:logi-period-five builds it for $m = 5$. The logistic map $f_{\mu_\infty}$ has exactly the powers of $2$ as periods. So every tail of the order occurs.

::: check chk:logi-sharkovskii
1. Put $12$, $10$, $24$, $7$, $1$, $64$ and $96$ in the Sharkovskii order.
2. A continuous map of an interval has a point of prime period $20$. Which of the periods $3$, $5$, $40$, $28$ and $16$ must it have?
3. Can a continuous map of an interval have points of prime period $6$ but none of prime period $10$?
:::
