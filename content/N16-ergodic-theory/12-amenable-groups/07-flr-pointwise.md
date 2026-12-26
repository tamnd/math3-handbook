---
title: The pointwise theorem
---

We prove the pointwise theorem for the cubes $Q_n = [0, n)^d$. Then we see a Følner sequence of $\mathbb{Z}$ for which it is false.

## The largest average over cubes

The proof in Chapter 3 used the order of the integers. In $\mathbb{Z}^d$ we use the covering idea of Vitali (@thm:ldiff-vitali-lemma): among many cubes we choose disjoint ones, from the largest down (@fig:flr-vitali).

::: lemma lem:flr-corners (Corners of heavy cubes)
Let $a : \mathbb{Z}^d \to [0, \infty)$ be $0$ outside a finite set, and let $\lambda > 0$. Let $E$ be the set of the $v \in \mathbb{Z}^d$ for which some $n \ge 1$ satisfies $\sum_{u \in v + Q_n} a(u) > \lambda n^d$. Then
$$ \lvert E \rvert \le \frac{2^d}{\lambda} \sum_{u \in \mathbb{Z}^d} a(u) . $$ {#eq:flr-corners}
:::

::: proof
For $v \in E$ choose such an $n$ and call it $n(v)$. The cube $v + Q_{n(v)}$ is *heavy*. We have $n(v)^d < \frac1\lambda \sum_u a(u)$, and a heavy cube meets the finite set where $a \ne 0$. So $E$ is finite.

Choose a heavy cube with the largest side. Remove all heavy cubes that meet it. From the rest choose again a cube with the largest side, and go on until no cube is left. The chosen cubes $v_1 + Q_{n_1}, \dots, v_k + Q_{n_k}$ are disjoint.

Let $v \in E$. Its cube meets a chosen cube $v_i + Q_{n_i}$ with $n_i \ge n(v)$. A common point is $v + u = v_i + u'$ with $u \in Q_{n(v)}$ and $u' \in Q_{n_i}$. So $v - v_i = u' - u$ has all coordinates in $(-n_i, n_i)$. These are $(2n_i - 1)^d \le 2^dn_i^d$ points. So $\lvert E \rvert \le 2^d \sum_i n_i^d$. And $\lambda n_i^d$ is less than the sum of $a$ over $v_i + Q_{n_i}$. The chosen cubes are disjoint, so these sums add to at most $\sum_u a(u)$.
:::

::: figure fig:flr-vitali {fig=n16-flr-vitali width=0.95 panels=2}
Vitali's choice for $30$ squares. Left: the chosen squares are dark. They are disjoint, and each other square meets a chosen one that is at least as large. Right: the triples of the chosen squares cover all squares.
:::

The heavy cubes lie in the triples of the chosen ones. This gives the factor $3^d$ for the union of the cubes. For their corners $2^d$ is enough.

::: proposition prop:flr-maximal (Weak bound for the largest average)
Let $\mathbb{Z}^d$ act on $(X, \mathcal{B}, \mu)$ and keep $\mu$. For $f \in L^1(\mu)$ and $\lambda > 0$
$$ \mu \Big\{ \sup_{n \ge 1} A_{Q_n}\lvert f \rvert > \lambda \Big\} \le \frac{2^d}{\lambda} \lVert f \rVert_1 . $$ {#eq:flr-maximal}
:::

::: proof
We can take $f \ge 0$. For $R \ge 1$ let $E_R$ be the set of the $x$ with $A_{Q_n}f(x) > \lambda$ for some $n \le R$. Fix $x$ and $N$, and let $a(u) = f(T_ux)$ for $u \in Q_{N+R}$ and $a(u) = 0$ for all other $u$. Let $v \in Q_N$ with $T_vx \in E_R$. Then for some $n \le R$ the sum of $f(T_{v+u}x)$ over $u \in Q_n$ is larger than $\lambda n^d$. The points $v + u$ are in $Q_{N+R}$, so $v$ is in the set $E$ of @lem:flr-corners. So the number of these $v$ is at most $\frac{2^d}{\lambda}$ times the sum of $f(T_ux)$ over $u \in Q_{N+R}$. We integrate over $x$. Each $T_u$ keeps $\mu$, so $N^d \mu(E_R) \le \frac{2^d}{\lambda} (N + R)^d \lVert f \rVert_1$. Divide by $N^d$, and let $N \to \infty$ and then $R \to \infty$.
:::

::: theorem thm:flr-pointwise (Pointwise ergodic theorem for $\mathbb{Z}^d$)
Let $\mathbb{Z}^d$ act on the probability space $(X, \mathcal{B}, \mu)$ and keep $\mu$, and let $f \in L^1(\mu)$. Then $A_{Q_n}f \to \mathbb{E}[f \mid \mathcal{I}_{\mathbb{Z}^d}]$ almost everywhere and in $L^1(\mu)$.
:::

::: proof
The cubes are a Følner sequence (@ex:flr-cubes), so the convergence in $L^1$ is @thm:flr-mean-ergodic. Let $P$ be the conditional expectation on $\mathcal{I}_{\mathbb{Z}^d}$.

*A dense set.* For an invariant $f$ there is nothing to prove. For $f = V_hu - u$ with a bounded function $u$ we have $\lvert A_{Q_n}f \rvert \le \sup \lvert u \rvert \cdot \lvert (h + Q_n) \triangle Q_n \rvert / n^d \to 0$ at each point, and $Pf = 0$ by @lem:flr-invariant. Let $D$ be the span of all these functions. By the proof of @thm:flr-mean-ergodic the invariant functions of $L^2$ and the functions $V_hu - u$ with $u \in L^2$ span a dense subspace of $L^2$. A function $u \in L^2$ is a limit in $L^2$ of bounded functions. So $D$ is dense in $L^2$, and also in $L^1$.

*All functions.* Let $f \in L^1$ and $\varepsilon > 0$, and choose $g \in D$ with $\lVert f - g \rVert_1 < \varepsilon$. Almost everywhere
$$ \limsup_{n \to \infty} \lvert A_{Q_n}f - Pf \rvert \le \sup_{n \ge 1} A_{Q_n}\lvert f - g \rvert + \lvert P(f - g) \rvert . $$ {#eq:flr-limsup}
Let $\lambda > 0$. By @prop:flr-maximal the first term on the right is larger than $\lambda$ only on a set of measure at most $2^d\varepsilon / \lambda$. For the second term $\varepsilon / \lambda$ is such a bound, since $\lVert P(f - g) \rVert_1 \le \varepsilon$. So the left side is larger than $2\lambda$ on a set of measure at most $(2^d + 1)\varepsilon / \lambda$. This holds for each $\varepsilon$, so the measure is $0$ for each $\lambda = 1, \frac12, \frac13, \dots$
:::

## A sequence that is too fast

::: proposition prop:flr-bad-sequence (Intervals without a limit)
Let $l_n = \lfloor \log_2 n \rfloor + 1$ for $n \ge 1$. Put intervals of these lengths one after the other: $c_1 = 0$, $c_{n+1} = c_n + l_n$, and $F_n = [c_n, c_n + l_n)$. Then $(F_n)$ is a Følner sequence of $\mathbb{Z}$. For the shift on $\{0, 1\}^{\mathbb{Z}}$ with the measure of fair coins and $f(x) = x_0$, almost every $x$ satisfies
$$ \limsup_{n \to \infty} A_{F_n}f(x) = 1 , \qquad \liminf_{n \to \infty} A_{F_n}f(x) = 0 . $$ {#eq:flr-bad}
:::

::: proof
The step $1$ changes two points of $F_n$, and $\frac{2}{l_n} \to 0$. So $(F_n)$ is a Følner sequence by @lem:flr-generators.

The average $A_{F_n}f(x)$ is the mean of the symbols $x_u$ with $u \in F_n$. It is $1$ if they are all $1$. This event $E_n$ has the measure $2^{-l_n}$. Since $l_n \le \log_2 n + 1$, we have $2^{-l_n} \ge \frac{1}{2n}$, and the sum of these numbers is infinite. The intervals are disjoint, so the events $E_n$ are independent. By the second lemma of Borel and Cantelli (@thm:borel-cantelli-second) almost every $x$ is in infinitely many $E_n$. The same holds for the events that all symbols are $0$. All averages are in $[0, 1]$, so @eq:flr-bad follows.
:::

For large $n$ the average is close to $\frac12$ for most $x$, by @thm:flr-mean-ergodic. But almost every $x$ is an exception again and again (@fig:flr-bad).

::: figure fig:flr-bad {fig=n16-flr-bad width=0.95 panels=2}
Left: the first intervals $F_n$ of @prop:flr-bad-sequence, one row for each $n$. Right: the averages $A_{F_n}f(x)$ for one computed sequence $x$ of $200\,000$ fair coins, for $n \le 15\,454$. The large points show the values $1$ and $0$, for the last time at $n = 4053$ and $n = 14\,717$.
:::

## Tempered sequences

The cubes $Q_n$ exclude this. The differences $u - v$ of the points $u \in Q_n$ and $v \in Q_k$ with $k < n$ all lie in $(-n, n)^d$, and these are less than $2^d\lvert Q_n \rvert$ points.

::: definition def:flr-tempered (Tempered sequence)
A **tempered Følner sequence** is a Følner sequence $(F_n)_{n \ge 1}$ for which there is a $C$ with
$$ \Big\lvert \bigcup_{k<n} F_k^{-1}F_n \Big\rvert \le C \lvert F_n \rvert \qquad \text{for all } n \ge 2 . $$ {#eq:flr-tempered}
:::

For the intervals of @prop:flr-bad-sequence the union contains all integers from $1$ to $c_n$, because there is no gap. Here $c_n \ge n - 1$, but $\lvert F_n \rvert \le \log_2 n + 1$. So this sequence is not tempered.

::: theorem thm:flr-lindenstrauss (Lindenstrauss, stated)
Let $(F_n)$ be a tempered Følner sequence of the countable group $\Gamma$, and let $\Gamma$ act on the probability space $(X, \mathcal{B}, \mu)$ and keep $\mu$. Then for each $f \in L^1(\mu)$ we have $A_{F_n}f \to \mathbb{E}[f \mid \mathcal{I}_\Gamma]$ almost everywhere [@lindenstrauss2001].
:::

Each Følner sequence has a tempered subsequence (@exr:flr-tempered-subsequence). So each countable amenable group has a sequence for which the pointwise theorem holds in all its actions. No proof here rests on @thm:flr-lindenstrauss (see @exr:flr-lindenstrauss).

::: check chk:flr-pointwise
1. In @lem:flr-corners let $d = 1$, $a(0) = 1$ and $a(u) = 0$ for $u \ne 0$. Find $E$ for $\lambda = \frac1k - \varepsilon$ with a small $\varepsilon > 0$. Compare the two sides of @eq:flr-corners.
2. Let $l_n = n$ in place of $\lfloor \log_2 n \rfloor + 1$ in @prop:flr-bad-sequence. Prove that the averages of $f$ converge to $\frac12$ almost everywhere. Is this sequence tempered?
:::
