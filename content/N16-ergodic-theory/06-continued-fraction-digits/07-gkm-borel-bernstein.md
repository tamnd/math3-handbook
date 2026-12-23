---
title: Large digits
---

Among the first $430$ digits of $\pi$ the largest is $436$. Then comes $a_{431} = 20776$. If the digits were independent, the two lemmas of Borel and Cantelli would say which bounds $b_n$ are passed infinitely often. They are not independent, and @eq:gkm-quasi has to help.

::: theorem thm:gkm-borel-bernstein (Theorem of Borel and Bernstein)
Let $b_1, b_2, \dots \ge 1$ be real numbers.

1. If $\sum \frac{1}{b_n} < \infty$, then for almost every $x$ we have $a_n(x) \ge b_n$ for only finitely many $n$.
2. If $\sum \frac{1}{b_n} = \infty$, then for almost every $x$ we have $a_n(x) \ge b_n$ for infinitely many $n$.
:::

::: proof
The set $\{ x : a_1(x) \ge b \}$ is $(0, \frac{1}{\lceil b \rceil}]$ without the point $1$, and $b \le \lceil b \rceil \le 2b$ for $b \ge 1$. So its length is between $\frac{1}{2b}$ and $\frac1b$. Let $I$ be an interval of rank $n - 1$. We have $a_n(x) = a_1(G^{n-1}x)$, so @eq:gkm-quasi gives
$$ \frac{1}{4 b_n} \, m(I) \le m(I \cap \{ a_n \ge b_n \}) \le \frac{2}{b_n} \, m(I) . $$ {#eq:gkm-large}
For $n = 1$ this holds too.

1. Add the right half over all $I$: $m \{ a_n \ge b_n \} \le \frac{2}{b_n}$. Now use the first lemma of Borel and Cantelli (@prop:mct-borel-cantelli).
2. For $M \le n$ let $A_n$ be the set of the $x \in X$ with $a_j < b_j$ for $M \le j \le n$, and $A_{M-1} = X$. The set $A_{n-1}$ is a union of intervals of rank $n - 1$, up to rational points. By the left half of @eq:gkm-large
$$ m(A_n) \le \Big( 1 - \frac{1}{4 b_n} \Big) m(A_{n-1}) \le \exp \Big( - \sum_{j=M}^n \frac{1}{4 b_j} \Big) \to 0 . $$
So for each $M$, almost every $x$ has some $n \ge M$ with $a_n \ge b_n$. Take the union of the null sets over $M$.
:::

For example, take $b_n = n \log n$ or $b_n = n (\log n)^2$ for $n \ge 3$. Almost every $x$ has $a_n \ge n \log n$ infinitely often and $a_n \ge n (\log n)^2$ only finitely often. The largest of the first $n$ digits has the size of $n$: divided by $\frac{n}{\log 2}$ it has a limit law (@exr:gkm-largest). For $n = 431$ this unit is $622$, so $20776$ is $33$ times as large. The law gives such a value or a larger one the probability $0.03$ (@fig:gkm-large).

::: figure fig:gkm-large {fig=n16-gkm-large width=0.75}
The largest of the first $n$ digits of $\pi$ on two logarithmic scales, with the line $\frac{n}{\log 2}$. The steps are at $n = 2$, $4$, $307$ and $431$.
:::

## Approximation by fractions

By @eq:gkm-error each convergent of $x \in X$ has $\lvert x - \frac{p_n}{q_n} \rvert < \frac{1}{q_n q_{n+1}} \le \frac{1}{q_n^2}$, and a large digit gives a smaller error. So we need @thm:gkm-borel-bernstein with the scale $q_n$ in place of $n$, and @thm:gkm-levy translates. The result is **Khinchin's theorem on approximation**.

::: theorem thm:gkm-khinchin-approx (Khinchin's theorem on approximation)
Let $\psi(1), \psi(2), \dots$ be positive numbers, and consider the inequality
$$ \Big\lvert x - \frac pq \Big\rvert < \frac{\psi(q)}{q} . $$ {#eq:gkm-approx}

1. If $\sum \psi(q) < \infty$, then for almost every real $x$ only finitely many pairs $(p, q)$ satisfy @eq:gkm-approx.
2. If $\sum \psi(q) = \infty$ and $q \psi(q)$ does not increase, then for almost every real $x$ infinitely many fractions $\frac pq$ satisfy @eq:gkm-approx.
:::

::: proof
A shift of $x$ by an integer changes only $p$. So let $x \in (0, 1)$.

1. Let $E_q$ be the set of the $x \in (0, 1)$ for which some $p$ satisfies @eq:gkm-approx. Then the integer $p$ with the smallest distance to $qx$ does it too, and $0 \le p \le q$. So $m(E_q) \le (q + 1) \frac{2 \psi(q)}{q} \le 4 \psi(q)$. By @prop:mct-borel-cantelli almost every $x$ is in only finitely many $E_q$. For each $q$ only finitely many $p$ are possible.
2. Let $\phi(q) = q \psi(q)$, which does not increase. Then $\psi(q)$ does not increase either. So the condensation test (@prop:ser-condensation) gives $\sum_j \phi(2^j) = \sum_j 2^j \psi(2^j) = \infty$. Since $\phi(2^{2n}) + \phi(2^{2n+1}) \le 2 \phi(4^n)$, also $\sum_n \phi(4^n) = \infty$. Let $b_{n+1} = \max(1, 1 / \phi(4^n))$. Then $\sum \frac{1}{b_{n+1}} = \sum \min(1, \phi(4^n)) = \infty$. By @thm:gkm-borel-bernstein almost every $x$ has $a_{n+1} \ge b_{n+1}$ for infinitely many $n$. By @thm:gkm-levy it also has $q_n \le 4^n$ for all large $n$, since $\frac{\pi^2}{12 \log 2} < \log 4$. For such $x$ and $n$ we get $a_{n+1} \ge \frac{1}{\phi(4^n)} \ge \frac{1}{\phi(q_n)}$, and @eq:gkm-error gives
$$ \Big\lvert x - \frac{p_n}{q_n} \Big\rvert < \frac{1}{a_{n+1} q_n^2} \le \frac{\phi(q_n)}{q_n^2} = \frac{\psi(q_n)}{q_n} . $$
The convergents are different fractions, so there are infinitely many.
:::

With $\psi(q) = \frac{1}{q \log q}$ for $q \ge 2$ the series diverges, and with $\frac{1}{q (\log q)^2}$ it converges.

If $q \psi(q) \le \frac12$ for all $q$, then all solutions of @eq:gkm-approx are convergents. This is the next lemma, which Section 6.8 needs too.

::: lemma lem:gkm-legendre (Legendre's criterion)
Let $x \in X$, and let $p$ and $q \ge 1$ be integers with $\lvert x - \frac pq \rvert < \frac{1}{2 q^2}$. Then $\frac pq$ is a convergent of $x$.
:::

::: proof
Suppose that $\frac pq$ is not a convergent. Since $q_0 = 1$ and $q_n \to \infty$, there is an $n \ge 0$ with $q_n \le q < q_{n+1}$. The determinant in @prop:gkm-convergents is $\pm 1$, so there are integers $u$, $v$ with $p = u p_n + v p_{n+1}$ and $q = u q_n + v q_{n+1}$.

We have $v \ne 0$, since $\frac pq \ne \frac{p_n}{q_n}$. If $u = 0$, or if $u$ and $v$ had the same sign, then $q \ge q_{n+1}$. So $u$ and $v$ have opposite signs, and so have $q_n x - p_n$ and $q_{n+1} x - p_{n+1}$. So in $qx - p = u (q_n x - p_n) + v (q_{n+1} x - p_{n+1})$ both terms have the same sign, and
$$ \lvert q_n x - p_n \rvert \le \lvert q x - p \rvert < \frac{1}{2q} . $$
The integer $p q_n - p_n q$ is not $0$. So $\frac{1}{q q_n} \le \lvert \frac pq - \frac{p_n}{q_n} \rvert < \frac{1}{2 q^2} + \frac{1}{2 q q_n}$. This gives $q < q_n$, a contradiction.
:::

::: check chk:gkm-borel-bernstein
1. Is $a_n \ge n^2$ infinitely often for almost every $x$? What about $a_n \ge 10^6$?
2. Give bounds for the probability of $a_{10} \ge 100$ for a random $x$ from @eq:gkm-large.
3. For which $s > 0$ does almost every $x$ have infinitely many fractions with $\lvert x - \frac pq \rvert < q^{-s}$?
:::
