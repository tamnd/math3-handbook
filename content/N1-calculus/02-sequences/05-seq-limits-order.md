---
title: Limits and order
---

Limits respect inequalities, with one change: strict inequalities between terms become weak ones between limits.

::: proposition prop:limit-preserves-le (Limits preserve weak inequalities)
Let $a_n \to a$ and $b_n \to b$, and suppose that $a_n \le b_n$ for all $n$ from some index $K$ on. Then $a \le b$.
:::

::: proof
Suppose that $a > b$ and let $\varepsilon = (a - b)/2$. For all large $n$ we have both $\lvert a_n - a \rvert < \varepsilon$ and $\lvert b_n - b \rvert < \varepsilon$, and so
$$ a_n > a - \varepsilon = \frac{a + b}{2} = b + \varepsilon > b_n . $$
Take such an $n$ with $n \ge K$ as well. Then $a_n > b_n$, which contradicts the hypothesis. So $a \le b$.
:::

::: lean prop:limit-preserves-le
:::

With a constant sequence on one side: if $a_n \le c$ for all large $n$ and $a_n \to a$, then $a \le c$. In the same way $a_n \ge c$ gives $a \ge c$.

::: pitfall pit:seq-strict-not-preserved
Strict inequalities are not preserved. Every term of $1/n$ is positive, and the limit is 0. Every term of $1 - 1/n$ is less than 1, and the limit is 1. From $a_n < b_n$ for all $n$ you may only conclude $\lim a_n \le \lim b_n$.
:::

## The squeeze theorem

::: theorem thm:squeeze (Squeeze theorem)
Suppose that $a_n \le b_n \le c_n$ for all $n$ from some index $K$ on, and that $a_n \to L$ and $c_n \to L$. Then $b_n \to L$.
:::

::: proof
Let $\varepsilon > 0$. Choose $N \ge K$ such that $L - \varepsilon < a_n$ and $c_n < L + \varepsilon$ for all $n \ge N$. For those $n$,
$$ L - \varepsilon < a_n \le b_n \le c_n < L + \varepsilon , $$
so $\lvert b_n - L \rvert < \varepsilon$.
:::

::: lean thm:squeeze
:::

Note that the theorem proves that $(b_n)$ converges. @prop:limit-preserves-le by itself would need that as a hypothesis. @fig:seq-squeeze shows the theorem at work for $(\sin n)/n$.

::: figure fig:seq-squeeze {fig=n1-squeeze width=1}
The squeeze theorem for $b_n = (\sin n)/n$. Since $-1 \le \sin n \le 1$, every point lies between the points of $a_n = -1/n$ and $c_n = 1/n$, drawn with dashed curves. Both outer sequences tend to 0, and they squeeze $b_n$ to 0 with them.
:::

::: example ex:seq-squeeze-examples (Squeezing)
1. For the sine function of school, $\lvert \sin x \rvert \le 1$ for all $x$, so $-1/n \le (\sin n)/n \le 1/n$ and $(\sin n)/n \to 0$. @fig:seq-squeeze draws it. Chapter 16 defines the sine and proves this bound.
2. $0 \le n/(n^2 + 1) \le n/n^2 = 1/n$, so $n/(n^2 + 1) \to 0$.
3. $\lvert a_n \rvert \to 0$ implies $a_n \to 0$, since $-\lvert a_n \rvert \le a_n \le \lvert a_n \rvert$. The converse holds too, since $\bigl\lvert \lvert a_n \rvert - 0 \bigr\rvert = \lvert a_n - 0 \rvert$.
:::

The third example generalizes. To prove $a_n \to L$ it is enough to find a sequence $e_n \to 0$ with $\lvert a_n - L \rvert \le e_n$ for all large $n$. The sequence $e_n$ is an error bound, and the squeeze theorem turns the bound into the limit. Most proofs in the next section have this form.

::: check chk:seq-limits-order
1. Let $a_n \to a$ and $0 \le a_n \le 1/2$ for all $n$. What can you say about $a$?
2. Use the squeeze theorem to find $\lim (n + (-1)^n)/(n + 1)$.
3. Find sequences with $a_n < b_n$ for all $n$ and $\lim a_n = \lim b_n$.
:::
