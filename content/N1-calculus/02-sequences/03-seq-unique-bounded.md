---
title: Uniqueness and boundedness
---

The notation $\lim a_n = L$ treats the limit as one number. Before we use it we must know that a sequence cannot tend to two different numbers.

::: theorem thm:limit-unique (A limit is unique)
If $a_n \to L$ and $a_n \to M$, then $L = M$.
:::

::: proof
Suppose that $L \neq M$ and let $\varepsilon = \lvert L - M \rvert / 2 > 0$. Since $a_n \to L$, some $N_1$ gives $\lvert a_n - L \rvert < \varepsilon$ for $n \ge N_1$. Since $a_n \to M$, some $N_2$ gives $\lvert a_n - M \rvert < \varepsilon$ for $n \ge N_2$. Take $n = \max(N_1, N_2)$. By the triangle inequality,
$$ \lvert L - M \rvert \le \lvert L - a_n \rvert + \lvert a_n - M \rvert < 2 \varepsilon = \lvert L - M \rvert , $$
which is impossible. So $L = M$.
:::

::: lean thm:limit-unique
:::

@fig:seq-limit-unique shows the idea. The two bands of half-width $\lvert L - M \rvert / 2$ do not meet, and a tail of the sequence cannot lie in both at once.

::: figure fig:seq-limit-unique {fig=n1-limit-unique width=1}
Two candidate limits $L = 1$ and $M = 2$ with the open bands of half-width $\tfrac12$ round them; the bands meet only at the line $1.5$, which belongs to neither. The sequence $a_n = 1 + 1/n$ is in the band round $L$ from $n = 3$ on, so no tail of it lies in the band round $M$.
:::

## Bounded sequences

::: definition def:bounded-sequence (Bounded sequence)
A sequence $(a_n)$ is a **bounded sequence** if there is a number $M$ with $\lvert a_n \rvert \le M$ for all $n$. It is bounded above if some $B$ has $a_n \le B$ for all $n$, and bounded below if some $b$ has $a_n \ge b$ for all $n$.
:::

::: lean def:bounded-sequence
:::

So $(a_n)$ is bounded exactly when its set of values is a bounded set in the sense of @def:reals-bounded. The sequences $1/n$ and $(-1)^n$ are bounded, with $M = 1$. The sequence $n^2$ is bounded below by 0 but not bounded above.

::: proposition prop:convergent-bounded (Convergent sequences are bounded)
Every convergent sequence is bounded.
:::

::: proof
Let $a_n \to L$. Take $\varepsilon = 1$ in the definition: some $N$ gives $\lvert a_n - L \rvert < 1$ for $n \ge N$. For those $n$,
$$ \lvert a_n \rvert = \lvert (a_n - L) + L \rvert \le \lvert a_n - L \rvert + \lvert L \rvert < 1 + \lvert L \rvert . $$
Only the finitely many terms $a_1, \dots, a_{N-1}$ remain. Let
$$ M = \max \bigl( \lvert a_1 \rvert, \dots, \lvert a_{N-1} \rvert, \; 1 + \lvert L \rvert \bigr) . $$
Then $\lvert a_n \rvert \le M$ for all $n$.
:::

::: lean prop:convergent-bounded
:::

::: example ex:seq-bound-numbers (The bound with numbers)
Let $a_n = 1 + 6(-1)^n/n$. Its terms are $-5, 4, -1, 2.5, -0.2, 2, \dots$ and $a_n \to 1$, since $\lvert a_n - 1 \rvert = 6/n$. With $\varepsilon = 1$ we need $6/n < 1$, so $N = 7$, and from there on $\lvert a_n \rvert < 2$. The six earlier terms have absolute values $5, 4, 1, 2.5, 0.2, 2$, so the proof gives $M = 5$. @fig:seq-bounded-sequence draws the band and the bound.
:::

::: figure fig:seq-bounded-sequence {fig=n1-bounded-sequence width=1}
The bound of @prop:convergent-bounded for $a_n = 1 + 6(-1)^n/n$. From $N = 7$ on every term lies in the band from $L - 1 = 0$ to $L + 1 = 2$. The six earlier terms are handled one by one, and the largest absolute value among them, 5, gives the bound $M = 5$.
:::

The converse fails: $(-1)^n$ is bounded and diverges (@ex:seq-alternating-diverges). The contrapositive is useful as a test. An unbounded sequence diverges, so $n^2$, $2^n$ and $(-1)^n n$ all diverge.

::: check chk:seq-unique-bounded
1. Where does the proof of @thm:limit-unique use that $\varepsilon > 0$?
2. Find a bound $M$ for $a_n = (n + 10)/(2n - 1)$ by the method of the proof, with $L = \tfrac12$.
3. Give a bounded sequence that is not convergent and has three values.
:::
