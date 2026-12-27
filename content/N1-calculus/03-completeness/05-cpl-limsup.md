---
title: Limit superior and limit inferior
---

A bounded sequence may have no limit, but it always has a largest and a smallest limit of subsequences. These two numbers measure how far the sequence still swings as $n$ grows. They exist for every bounded sequence, and that makes them a good tool when you do not yet know whether a limit exists.

## The supremum of the tails

Let $(a_n)$ be bounded. For each $n$ take the supremum and the infimum of the tail from $n$ on:
$$ S_n = \sup \{ a_k : k \ge n \} , \qquad I_n = \inf \{ a_k : k \ge n \} . $$
They exist by completeness. The tail from $n + 1$ is part of the tail from $n$, so its supremum is not larger and its infimum is not smaller:
$$ I_1 \le I_2 \le I_3 \le \dots \le S_3 \le S_2 \le S_1 . $$
So $(S_n)$ is decreasing and bounded below by $I_1$, and $(I_n)$ is increasing and bounded above by $S_1$. Both converge by @thm:monotone-convergence.

::: definition def:limsup (Limit superior)
The **limit superior** of a bounded sequence $(a_n)$ is
$$ \limsup_{n \to \infty} a_n = \lim_{n \to \infty} \sup \{ a_k : k \ge n \} = \inf_{n \ge 1} \sup \{ a_k : k \ge n \} . $$
:::

::: lean def:limsup
:::

::: definition def:liminf (Limit inferior)
The **limit inferior** of a bounded sequence $(a_n)$ is
$$ \liminf_{n \to \infty} a_n = \lim_{n \to \infty} \inf \{ a_k : k \ge n \} = \sup_{n \ge 1} \inf \{ a_k : k \ge n \} . $$
:::

::: lean def:liminf
:::

The second form in each definition comes from @thm:monotone-convergence: a decreasing sequence tends to its infimum, and an increasing one to its supremum. Since $I_n \le S_n$ for every $n$, @prop:limit-preserves-le gives $\liminf a_n \le \limsup a_n$.

::: example ex:cpl-limsup-alternating (A sequence that swings between two values)
Let $a_n = (-1)^n (1 + 1/n)$. The largest term of the tail from $n$ is the first even term in it, so $S_n = 1 + 1/m$, where $m$ is the least even number with $m \ge n$. For example $S_1 = S_2 = \tfrac32$ and $S_3 = S_4 = \tfrac54$. In the same way $I_n = -(1 + 1/m')$, where $m'$ is the least odd number with $m' \ge n$. So
$$ \limsup_{n \to \infty} a_n = 1 , \qquad \liminf_{n \to \infty} a_n = -1 . $$
@fig:cpl-limsup-liminf draws the two step curves.
:::

::: figure fig:cpl-limsup-liminf {fig=n1-limsup-liminf width=1}
The sequence $a_n = (-1)^n (1 + 1/n)$ for $n = 1, \dots, 24$. The upper steps are $S_n = \sup \{ a_k : k \ge n \}$ and fall toward $\limsup a_n = 1$; the lower steps are $I_n = \inf \{ a_k : k \ge n \}$ and rise toward $\liminf a_n = -1$. The steps change only at the terms where the tail loses its largest or its smallest element.
:::

More examples:

1. $a_n = 1/n$: $S_n = 1/n$ and $I_n = 0$, so both are 0.
2. $a_n = (-1)^n$: $S_n = 1$ and $I_n = -1$ for every $n$, so $\limsup a_n = 1$ and $\liminf a_n = -1$.
3. $a_n = \cos(n \pi / 3)$: the values repeat with period 6 and are $\tfrac12, -\tfrac12, -1, -\tfrac12, \tfrac12, 1$. So $\limsup a_n = 1$ and $\liminf a_n = -1$.

Note that $\limsup a_n$ need not be a term of the sequence, and that $\sup_n a_n$ can be larger. For $a_n = (-1)^n (1 + 1/n)$ the supremum of all terms is $\tfrac32$, but the limit superior is 1. Finitely many terms change the supremum, but they do not change the limit superior.

## A test with epsilon

The definition is a limit of suprema, which is hard to use in a proof. The next proposition says what $\limsup a_n = L$ means for the terms themselves.

::: proposition prop:limsup-characterization (Limit superior with epsilon)
Let $(a_n)$ be bounded and $L \in \mathbb{R}$. Then $L = \limsup a_n$ if and only if, for every $\varepsilon > 0$:

1. $a_n < L + \varepsilon$ for all $n$ from some index $N$ on, and
2. $a_n > L - \varepsilon$ for infinitely many $n$.
:::

::: proof
Suppose that $L = \limsup a_n$, and let $\varepsilon > 0$. Since $S_n$ decreases to $L$, there is an $N$ with $S_N < L + \varepsilon$, and then $a_n \le S_N < L + \varepsilon$ for $n \ge N$. That is condition 1. Also $S_n \ge L$ for every $n$, since $L$ is the infimum of the $S_n$. So $L - \varepsilon$ is less than the supremum $S_n$ of the tail from $n$, and by @prop:reals-sup-approx some $k \ge n$ has $a_k > L - \varepsilon$. This holds for every $n$, so it holds for infinitely many $k$. That is condition 2.

Suppose next that conditions 1 and 2 hold, and let $\varepsilon > 0$. By condition 1, $S_n \le L + \varepsilon$ for $n \ge N$, and so $\limsup a_n \le L + \varepsilon$. By condition 2, every tail contains a term above $L - \varepsilon$, so $S_n > L - \varepsilon$ for every $n$, and $\limsup a_n \ge L - \varepsilon$. This holds for every $\varepsilon > 0$, so $\limsup a_n = L$.
:::

::: lean prop:limsup-characterization
:::

In words: only finitely many terms lie above $L + \varepsilon$, but infinitely many lie above $L - \varepsilon$. The same holds for the limit inferior with the inequalities turned round.

## The largest limit of a subsequence

::: proposition prop:cpl-limsup-subsequence (The largest and the smallest limit of subsequences)
Let $(a_n)$ be bounded. Then some subsequence tends to $\limsup a_n$, and some subsequence tends to $\liminf a_n$. If a subsequence tends to $x$, then $\liminf a_n \le x \le \limsup a_n$.
:::

::: proof
Let $L = \limsup a_n$. We choose $n_1 < n_2 < \dots$ step by step. For $\varepsilon = 1/k$, condition 1 of @prop:limsup-characterization gives an $N_k$, and condition 2 gives an index $n_k > \max\{ n_{k-1}, N_k \}$ with $a_{n_k} > L - 1/k$. Then $L - 1/k < a_{n_k} < L + 1/k$, so $a_{n_k} \to L$. The proof for $\liminf a_n$ is the same.

If $a_{n_k} \to x$, then $I_{n_k} \le a_{n_k} \le S_{n_k}$ for every $k$. The subsequences $(S_{n_k})$ and $(I_{n_k})$ tend to $\limsup a_n$ and $\liminf a_n$ by @prop:cpl-subsequence-limit, and @prop:limit-preserves-le gives the inequalities.
:::

::: lean prop:cpl-limsup-subsequence
:::

So $\limsup a_n$ is the largest limit of a convergent subsequence, and $\liminf a_n$ is the smallest. The proposition gives a third proof of @thm:bolzano-weierstrass, and this proof names the limit.

::: proposition prop:cpl-converges-iff-equal (Convergence through limsup and liminf)
A bounded sequence $(a_n)$ converges if and only if $\limsup a_n = \liminf a_n$. The common value is then the limit.
:::

::: proof
If $\limsup a_n = \liminf a_n = L$, then $I_n \le a_n \le S_n$, and both outer sequences tend to $L$. So $a_n \to L$ by @thm:squeeze. If $a_n \to L$, then the whole sequence is a subsequence of itself that tends to $L$, and every subsequence tends to $L$ by @prop:cpl-subsequence-limit. By @prop:cpl-limsup-subsequence the numbers $\limsup a_n$ and $\liminf a_n$ are limits of subsequences, so both equal $L$.
:::

::: lean prop:cpl-converges-iff-equal
:::

For a sequence that is not bounded above, we write $\limsup a_n = \infty$, and for one that is not bounded below, $\liminf a_n = -\infty$. With these conventions every sequence has a limit superior and a limit inferior. The root test of Chapter 4 (@prop:ser-root-test) asks for the limit of $\sqrt[n]{a_n}$. It holds with $\limsup \sqrt[n]{a_n}$ in place of that limit, and so it decides also when the roots have no limit. @exr:cpl-root-test-limsup asks for the proof.

::: check chk:cpl-limsup
1. Find $\limsup a_n$ and $\liminf a_n$ for $a_n = (-1)^n + 1/n$.
2. Find $\sup_n a_n$ and $\limsup a_n$ for $a_n = 1 + (-1)^n / n$.
3. A bounded sequence has $\limsup a_n = 3$. Can infinitely many terms be larger than $3.01$? Can infinitely many terms be larger than $2.99$? Must they be?
:::
