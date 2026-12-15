---
title: The O, Ω and Θ notation
---

Suppose that an algorithm takes $T(n) = 3n^2 + 5n + 7$ steps. On a faster machine each step is shorter, and another compiler may turn the 3 into a 2. The term $3n^2$ is the one that matters for large $n$: at $n = 1000$ it is 3 000 000, while $5n + 7$ is 5007. What stays the same on every machine is that $T(n)$ grows like $n^2$. The notation of this section keeps exactly this information.

## Big O

In this section $f$ and $g$ are sequences of real numbers, $f(n)$ and $g(n)$ for the natural numbers $n$. They may be undefined or negative for a few small $n$, such as $\log_2 n$ at $n = 0$, since only large $n$ matter.

::: definition def:big-o (Big O)
We write $f(n) = O(g(n))$, and say that $f$ is **big O** of $g$, if there are a real number $C > 0$ and a natural number $n_0$ such that
$$ |f(n)| \le C \, |g(n)| \qquad \text{for all } n \ge n_0 . $$ {#eq:asy-big-o}
:::

So up to a constant factor, $|f|$ is at most $|g|$ from some point on. @fig:big-o-definition shows the picture. The constant $C$ absorbs the differences between machines, and $n_0$ lets us ignore small inputs.

::: figure fig:big-o-definition {fig=d1-big-o-definition width=0.9}
The meaning of $f(n) = O(g(n))$. The sequence $f$ (dots) may lie above $g$ for small $n$, and even above $C g$. From $n_0$ on it stays below $C g$ (the dashed curve).
:::

To prove $f(n) = O(g(n))$, you find one pair $C$, $n_0$ that works. Any pair will do, and it need not be the best one.

::: example ex:asy-quadratic (A quadratic polynomial)
Let $T(n) = 3n^2 + 5n + 7$. For $n \ge 1$ we have $n \le n^2$ and $1 \le n^2$, so
$$ T(n) \le 3n^2 + 5n^2 + 7n^2 = 15 n^2 . $$
So $T(n) = O(n^2)$ with $C = 15$ and $n_0 = 1$. A smaller constant needs a larger $n_0$. For example, $T(n) \le 4n^2$ holds when $n^2 \ge 5n + 7$, which is true for $n \ge 7$ ($49 \ge 42$) and false for $n = 6$ ($36 < 37$). So $C = 4$ and $n_0 = 7$ also work.
:::

To prove that $f(n) = O(g(n))$ is false, you show that no pair works.

::: example ex:asy-not-big-o (The square is not O(n))
Suppose that $n^2 \le C n$ for all $n \ge n_0$. Divide by $n$: then $n \le C$ for all $n \ge n_0$. This is false for $n = \max(n_0, \lceil C \rceil + 1)$. So $n^2$ is not $O(n)$.
:::

The sign $=$ in $f(n) = O(g(n))$ is a tradition, and it is not an equation. We have $n = O(n^2)$ and $n^2 = O(n^2)$, but not $n = n^2$. Read $O(g(n))$ as "some function that is at most a constant times $|g(n)|$ for large $n$", and read the sign $=$ as "is". The statement only makes sense from left to right: $O(n) = n$ is not written. In this book $O$ for sequences always refers to $n \to \infty$. N1 uses the same letter for functions near a point, with the same idea.

## Big Omega and big Theta

Big O gives an upper bound. Two more symbols give a lower bound and both bounds together.

::: definition def:big-omega (Big Omega)
We write $f(n) = \Omega(g(n))$, and say that $f$ is **big Omega** of $g$, if there are a real number $c > 0$ and a natural number $n_0$ such that $|f(n)| \ge c \, |g(n)|$ for all $n \ge n_0$.
:::

::: definition def:big-theta (Big Theta)
We write $f(n) = \Theta(g(n))$, and say that $f$ is **big Theta** of $g$, if $f(n) = O(g(n))$ and $f(n) = \Omega(g(n))$. So there are $c > 0$, $C > 0$ and $n_0$ with
$$ c \, |g(n)| \le |f(n)| \le C \, |g(n)| \qquad \text{for all } n \ge n_0 . $$
:::

So $f(n) = \Omega(g(n))$ exactly when $g(n) = O(f(n))$: take $C = 1/c$. And $f(n) = \Theta(g(n))$ says that $f$ and $g$ have the same growth, up to constant factors. In @ex:asy-quadratic, $T(n) \ge 3n^2$ for all $n$, so $T(n) = \Theta(n^2)$.

::: pitfall pit:asy-big-o-is-not-theta (O is only an upper bound)
The statement "insertion sort takes $O(n^2)$ steps" is true, and so is "binary search takes $O(n^2)$ steps". The second statement is weak, since binary search takes $O(\log n)$ steps. When you want to say that a cost grows exactly like $g$, write $\Theta(g)$. Many texts write $O$ where they mean $\Theta$; read them with care.
:::

## The rules

A few rules give most results without any constants.

::: theorem thm:big-o-rules (Rules for O)
Let $f_1(n) = O(g_1(n))$ and $f_2(n) = O(g_2(n))$, and let $a$ be a real number.

1. $a f_1(n) = O(g_1(n))$.
2. $f_1(n) + f_2(n) = O(|g_1(n)| + |g_2(n)|)$. If $|g_1(n)| \le |g_2(n)|$ for all large $n$, then $f_1(n) + f_2(n) = O(g_2(n))$.
3. $f_1(n) f_2(n) = O(g_1(n) g_2(n))$.
4. If $g_1(n) = O(h(n))$, then $f_1(n) = O(h(n))$.
5. If $|u(k)| \le C v(k)$ for all $k \ge 1$, with a constant $C$, then $\sum_{k=1}^{n} u(k) = O\bigl( \sum_{k=1}^{n} v(k) \bigr)$.
:::

::: proof
Let $|f_1(n)| \le C_1 |g_1(n)|$ for $n \ge n_1$, and $|f_2(n)| \le C_2 |g_2(n)|$ for $n \ge n_2$. Let $N = \max(n_1, n_2)$.

1. $|a f_1(n)| \le (|a| + 1) C_1 |g_1(n)|$ for $n \ge n_1$. We use $|a| + 1$ and not $|a|$, since the constant must be positive.
2. By the triangle inequality, $|f_1(n) + f_2(n)| \le C_1 |g_1(n)| + C_2 |g_2(n)| \le \max(C_1, C_2) (|g_1(n)| + |g_2(n)|)$ for $n \ge N$. If also $|g_1(n)| \le |g_2(n)|$, the right side is at most $2 \max(C_1, C_2) |g_2(n)|$.
3. $|f_1(n) f_2(n)| \le C_1 C_2 |g_1(n) g_2(n)|$ for $n \ge N$.
4. Let $|g_1(n)| \le C_3 |h(n)|$ for $n \ge n_3$. Then $|f_1(n)| \le C_1 C_3 |h(n)|$ for $n \ge \max(n_1, n_3)$.
5. $\bigl| \sum_{k=1}^{n} u(k) \bigr| \le \sum_{k=1}^{n} |u(k)| \le C \sum_{k=1}^{n} v(k)$ for all $n \ge 1$, and the right side is nonnegative.
:::

Rule 2 says that in a sum the largest term wins. Rule 3 says that $O$ goes through products. Rule 4 says that bounds can be chained. Rule 5 lets you bound a loop term by term, but note that the constant $C$ must be the same for all $k$.

::: corollary cor:asy-polynomial (Polynomials)
Let $p(n) = a_d n^d + a_{d-1} n^{d-1} + \dots + a_0$ with real coefficients and $a_d > 0$. Then $p(n) = \Theta(n^d)$.
:::

::: proof
Each term satisfies $a_k n^k = O(n^d)$, by rule 1 and since $n^k \le n^d$ for $n \ge 1$. By rule 2, $p(n) = O(n^d)$. For the lower bound, let $A = |a_0| + \dots + |a_{d-1}|$. For $n \ge 1$ we have $|a_k n^k| \le |a_k| n^{d-1}$ when $k < d$, so
$$ p(n) \ge a_d n^d - A n^{d-1} = n^{d-1} (a_d n - A) \ge \tfrac{a_d}{2} n^d $$
as soon as $n \ge 2A / a_d$.
:::

## Sums

Loops add up costs, so we often need the growth of a sum.

::: proposition prop:asy-power-sum (Sums of powers)
For each natural number $d$,
$$ \sum_{k=1}^{n} k^d = \Theta(n^{d+1}) . $$
:::

::: proof
Each of the $n$ terms is at most $n^d$, so the sum is at most $n^{d+1}$. For the lower bound, keep only the terms with $k \ge n/2$. There are at least $n/2$ of them, and each is at least $(n/2)^d$. So the sum is at least $(n/2)^{d+1} = 2^{-d-1} n^{d+1}$.
:::

The trick of the lower bound, to keep the upper half of the terms, works for many sums. The exact values $\sum k = n(n+1)/2$ and $\sum k^2 = n(n+1)(2n+1)/6$ agree with the proposition.

::: example ex:asy-all-pairs (A double loop)
A program compares each pair $i < j$ of $n$ items:

```text
for i = 0, ..., n-1:
    for j = i+1, ..., n-1:
        compare item i with item j
```

The inner loop runs $n - 1 - i$ times, so the number of comparisons is $\sum_{i=0}^{n-1} (n - 1 - i) = \binom{n}{2} = \Theta(n^2)$. Rule 5 gives the upper bound with no computation: at most $n$ passes of the inner loop for each of $n$ values of $i$.
:::

::: check chk:asy-big-o
1. Find constants $C$ and $n_0$ with $2n^3 + 10 n^2 \le C n^3$ for $n \ge n_0$. Find a second pair with $C < 3$.
2. Is $2^{n+1} = O(2^n)$? Is $2^{2n} = O(2^n)$?
3. Show that $f(n) = \Theta(g(n))$ is the same as $g(n) = \Theta(f(n))$.
:::
