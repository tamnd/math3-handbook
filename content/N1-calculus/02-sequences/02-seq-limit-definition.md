---
title: The definition of a limit
---

Take $a_n = (2n + 1)/(n + 1)$. Its terms $\tfrac32, \tfrac53, \tfrac74, \dots, \tfrac{21}{11}, \dots$ come close to 2, and we can say how close:
$$ \left\lvert a_n - 2 \right\rvert = \left\lvert \frac{2n + 1 - 2n - 2}{n + 1} \right\rvert = \frac{1}{n + 1} . $$ {#eq:seq-error}
So the distance to 2 is less than $0.25$ when $n + 1 > 4$, that is for all $n \ge 4$. It is less than $0.1$ for all $n \ge 10$, and less than $0.001$ for all $n \ge 1000$. However small a tolerance you name, the terms are within it from some index on. That is the content of the definition.

::: definition def:sequence-limit (Limit of a sequence)
Let $(a_n)$ be a sequence of real numbers and let $L \in \mathbb{R}$. The sequence tends to $L$, and $L$ is the **limit** of $(a_n)$, if for every $\varepsilon > 0$ there is an index $N$ such that
$$ \lvert a_n - L \rvert < \varepsilon \quad \text{for all } n \ge N . $$
We write $a_n \to L$ or $\lim_{n \to \infty} a_n = L$.
:::

::: lean def:sequence-limit
:::

In symbols, $a_n \to L$ means
$$ \forall \varepsilon > 0 \;\; \exists N \;\; \forall n \ge N : \;\; \lvert a_n - L \rvert < \varepsilon . $$ {#eq:seq-limit-quantifiers}
By @eq:reals-abs-interval the inequality $\lvert a_n - L \rvert < \varepsilon$ says $L - \varepsilon < a_n < L + \varepsilon$: the term lies in the open band of half-width $\varepsilon$ round $L$. @fig:seq-epsilon-band draws the band for two values of $\varepsilon$. The smaller $\varepsilon$ is, the later the index $N$ from which the terms stay inside.

::: figure fig:seq-epsilon-band {fig=n1-epsilon-band width=1}
The sequence $a_n = (2n + 1)/(n + 1)$ and the band of half-width $\varepsilon$ round its limit 2. (a) For $\varepsilon = 0.25$ every term from $N = 4$ on lies in the band. (b) For $\varepsilon = 0.1$ the band is thinner and $N = 10$. The grey terms before $N$ do not matter.
:::

::: definition def:convergent-sequence (Convergent and divergent sequences)
A sequence **converges**, or is **convergent**, if it has a limit $L \in \mathbb{R}$. A sequence that has no limit **diverges**, or is **divergent**.
:::

::: lean def:convergent-sequence
:::

## The definition as a game

Read @eq:seq-limit-quantifiers as a game between two players. The challenger names a tolerance $\varepsilon > 0$. The prover answers with an index $N$. The challenger then picks any $n \ge N$, and the prover wins the round if $\lvert a_n - L \rvert < \varepsilon$. The statement $a_n \to L$ says that the prover can win every round: whatever $\varepsilon$ comes, some answer $N$ works for all later $n$. A proof of $a_n \to L$ is a rule that computes a winning $N$ from $\varepsilon$. @fig:seq-epsilon-game shows one round won by each player.

::: figure fig:seq-epsilon-game {fig=n1-epsilon-game width=1}
One round of the game won by each player. (a) For $a_n = 1/\sqrt{n}$ and $L = 0$ the challenger names $\varepsilon = 0.2$. The prover answers $N = 26$: since $1/\sqrt{n} < 0.2$ exactly when $n > 25$, every term from $n = 26$ on is in the band. (b) For $a_n = (-1)^n$ and the claim $L = 1$, the challenger names $\varepsilon = \tfrac12$. Whatever $N$ the prover answers, the next odd $n$ gives $a_n = -1$, outside the band.
:::

::: example ex:seq-limit-proofs (Limits from the definition)
1. $1/n \to 0$. Given $\varepsilon > 0$, @cor:reals-one-over-n gives an $N$ with $1/N < \varepsilon$. For $n \ge N$ we have $\lvert 1/n - 0 \rvert = 1/n \le 1/N < \varepsilon$.
2. $(3n + 1)/(n + 2) \to 3$. Here $\lvert a_n - 3 \rvert = 5/(n + 2) < 5/n$. Given $\varepsilon > 0$, take an integer $N > 5/\varepsilon$. For $n \ge N$, $\lvert a_n - 3 \rvert < 5/n \le 5/N < \varepsilon$. For $\varepsilon = 0.01$ this proof answers $N = 501$. The smallest working answer is $N = 499$, since $5/(n + 2) < 0.01$ exactly when $n \ge 499$. The proof does not have to find the smallest $N$; any $N$ that works will do.
3. A constant sequence $a_n = c$ tends to $c$: every $N$ works, since $\lvert a_n - c \rvert = 0$.
4. $1/\sqrt{n} \to 0$. Given $\varepsilon > 0$, take an integer $N > 1/\varepsilon^2$. For $n \ge N$, $\sqrt{n} \ge \sqrt{N} > 1/\varepsilon$, so $1/\sqrt{n} < \varepsilon$.
:::

The proofs share a pattern. First simplify $\lvert a_n - L \rvert$ and bound it above by a simple expression in $n$, such as $5/n$. Then choose $N$ so that the simple expression is less than $\varepsilon$ for $n \ge N$. The bound may be generous: it only has to tend to 0.

## How to show that a sequence diverges

To negate @eq:seq-limit-quantifiers, F1, Chapter 2 tells you to swap each quantifier and negate the inequality. So $(a_n)$ does not tend to $L$ when
$$ \exists \varepsilon > 0 \;\; \forall N \;\; \exists n \ge N : \;\; \lvert a_n - L \rvert \ge \varepsilon . $$ {#eq:seq-not-limit}
In words: some band round $L$ is left again and again, however late you start. Panel (b) of @fig:seq-epsilon-game is a picture of this.

::: example ex:seq-alternating-diverges (The sequence $(-1)^n$ diverges)
Let $L$ be any real number and take $\varepsilon = 1$. By the triangle inequality,
$$ 2 = \lvert 1 - (-1) \rvert \le \lvert 1 - L \rvert + \lvert L - (-1) \rvert , $$
so at least one of the numbers $1$ and $-1$ has distance at least 1 from $L$. Every tail of $(-1)^n$ contains both values, so for every $N$ some $n \ge N$ has $\lvert (-1)^n - L \rvert \ge 1$. By @eq:seq-not-limit no $L$ is a limit, and the sequence diverges.
:::

::: pitfall pit:seq-quantifier-order
The order of the quantifiers matters. In @eq:seq-limit-quantifiers the index $N$ comes after $\varepsilon$ and may depend on it. If you swap them, "$\exists N \; \forall \varepsilon > 0 \; \forall n \ge N$", one $N$ must work for every $\varepsilon$. Then $\lvert a_n - L \rvert$ is less than every positive number, so $a_n = L$ for all $n \ge N$. That is a much stronger statement, and $1/n \to 0$ does not satisfy it.
:::

## Small changes in the definition

Two changes to the definition do not change its meaning, and proofs use them often.

::: remark rem:seq-c-epsilon (Any multiple of epsilon will do)
Suppose that there is a constant $C > 0$ such that for every $\varepsilon > 0$ some $N$ gives $\lvert a_n - L \rvert \le C \varepsilon$ for all $n \ge N$. Then $a_n \to L$. Given $\varepsilon > 0$, apply the condition to $\varepsilon' = \varepsilon/(2C)$: from some index on, $\lvert a_n - L \rvert \le \varepsilon/2 < \varepsilon$. So in a proof you may end with $3\varepsilon$ or with $\le \varepsilon$ in place of $< \varepsilon$.
:::

::: remark rem:seq-tails (Limits depend only on tails)
If $(a_n)$ and $(b_n)$ agree from some index $K$ on, then $a_n \to L$ if and only if $b_n \to L$: given $\varepsilon$, an index $N$ that works for one sequence makes $\max(N, K)$ work for the other. In particular a shift does not change the limit: $a_n \to L$ if and only if $a_{n+1} \to L$.
:::

## Computing the index

For a sequence of rational numbers with a known limit, a program can search for the index $N$. It cannot check infinitely many terms, so it looks at the terms up to a bound and returns the smallest $N$ from which those terms all lie in the band. The answer is evidence, not a proof: for $(-1)^n$ and $L = 1$ with bound 50, the last term is $1$ and the search answers $N = 50$, which is wrong.

::: algorithm alg:seq-index (The index for a tolerance)
1. given a sequence $(a_n)$, a number $L$, a tolerance $\varepsilon > 0$ and a bound $m$
2. set $N = m + 1$
3. for $n = m, m - 1, \dots, 1$
4. | if $\lvert a_n - L \rvert \ge \varepsilon$ then stop
5. | set $N = n$
6. return $N$
:::

The Go function below does this in exact rational arithmetic, with `math/big`. For $a_n = (3n + 1)/(n + 2)$, $L = 3$ and bound $10^5$ it returns $49$, $499$ and $4999$ for $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$. These agree with the exact answers from $5/(n + 2) < \varepsilon$.

```go file=examples/N1/limits/index.go region=index
// Index returns the smallest N <= max such that |a_n - L| < eps for every n with N <= n <= max,
// or max+1 if even a_max fails. It looks only at the terms up to max: a proof must cover the rest.
func Index(a Seq, L, eps *big.Rat, max int64) int64 {
    d := new(big.Rat)
    N := max + 1
    for n := max; n >= 1; n-- {
        d.Sub(a(n), L)
        d.Abs(d)
        if d.Cmp(eps) >= 0 {
            break // a_n is outside the band, so N cannot be n or smaller
        }
        N = n
    }
    return N
}
```

::: check chk:seq-limit-definition
1. For $a_n = (2n + 1)/(n + 1)$, find the smallest $N$ that works for $\varepsilon = 0.02$.
2. Prove from the definition that $(n - 1)/(2n) \to \tfrac12$.
3. Write the negation of "$a_n \to 0$" with quantifiers, and show that $a_n = 1 + 1/n$ satisfies it.
:::
