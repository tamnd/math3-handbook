---
title: Monotone sequences
---

A sequence that only moves in one direction cannot oscillate. If it also stays below a ceiling, it has nowhere to go but toward the lowest ceiling, its supremum. This section turns that picture into a theorem.

::: definition def:monotone-sequence (Monotone sequence)
A sequence $(a_n)$ is **increasing** if $a_n \le a_{n+1}$ for all $n$, and **decreasing** if $a_n \ge a_{n+1}$ for all $n$. It is **monotone** if it is increasing or decreasing. With strict inequalities we say strictly increasing and strictly decreasing.
:::

::: lean def:monotone-sequence
:::

Some books say "nondecreasing" where we say increasing. A constant sequence is both increasing and decreasing. The sequence $1/n$ is strictly decreasing, $2n/(n + 1)$ is strictly increasing, and $(-1)^n$ is not monotone.

## The monotone convergence theorem

::: theorem thm:monotone-convergence (Monotone convergence theorem)
1. An increasing sequence that is bounded above converges, and its limit is $\sup \{ a_n : n \ge 1 \}$.
2. A decreasing sequence that is bounded below converges, and its limit is $\inf \{ a_n : n \ge 1 \}$.
:::

::: proof
1. The set $A = \{ a_n : n \ge 1 \}$ is nonempty and bounded above, so it has a supremum $s$ by the completeness axiom (@def:reals-complete-field). Let $\varepsilon > 0$. The number $s - \varepsilon$ is not an upper bound of $A$, so some term has $a_N > s - \varepsilon$. For $n \ge N$ the sequence increases, and $s$ is an upper bound, so
$$ s - \varepsilon < a_N \le a_n \le s . $$
Thus $\lvert a_n - s \rvert < \varepsilon$ for all $n \ge N$, and $a_n \to s$.
2. The sequence $(-a_n)$ is increasing and bounded above by $-\inf A$. By part 1 it tends to $\sup(-A) = -\inf A$, so $a_n \to \inf A$ by @thm:limit-algebra.
:::

::: lean thm:monotone-convergence
:::

The proof is @fig:cpl-monotone-bounded in words. The index $N$ comes from the approximation property of the supremum (@prop:reals-sup-approx), and monotonicity carries the bound from $a_N$ to all later terms.

The theorem fails in $\mathbb{Q}$. The decimal truncations $1, 1.4, 1.41, 1.414, \dots$ of $\sqrt{2}$ are rational, increase and stay below 2, but no rational number is their limit. So the theorem is a form of completeness. @exr:cpl-mct-implies-complete shows that it is equivalent to the completeness axiom, given the Archimedean property.

::: corollary cor:cpl-monotone-infinity (Unbounded monotone sequences)
An increasing sequence that is not bounded above tends to $\infty$. So a monotone sequence converges exactly when it is bounded.
:::

::: proof
Let $M$ be given. Since $M$ is not an upper bound, some $a_N > M$, and then $a_n \ge a_N > M$ for all $n \ge N$. The second claim follows with @prop:convergent-bounded and its mirror for decreasing sequences.
:::

::: lean cor:cpl-monotone-infinity
:::

## Sequences given by a recursion

Monotone convergence is the standard tool for a recursion $a_{n+1} = f(a_n)$. The plan has three steps: prove a bound by induction, prove monotonicity by induction, and find the limit from the equation $L = f(L)$.

::: example ex:cpl-sqrt-recursion (A nested square root)
Let $a_1 = 1$ and $a_{n+1} = \sqrt{2 + a_n}$. The terms are $1, 1.7321, 1.9319, 1.9829, 1.9957, \dots$.

1. Bound. If $0 < a_n < 2$, then $2 < 2 + a_n < 4$ and so $0 < a_{n+1} < 2$. By induction $0 < a_n < 2$ for all $n$.
2. Monotonicity. $a_{n+1}^2 - a_n^2 = 2 + a_n - a_n^2 = (2 - a_n)(1 + a_n) > 0$, so $a_{n+1} > a_n$.
3. Limit. By @thm:monotone-convergence the sequence has a limit $L$, with $1 \le L \le 2$ by @prop:limit-preserves-le. The shifted sequence $(a_{n+1})$ has the same limit, so the algebra of limits applied to $a_{n+1}^2 = 2 + a_n$ gives $L^2 = 2 + L$. The roots of this equation are $2$ and $-1$, and so $L = 2$.
:::

::: pitfall pit:cpl-limit-first (Prove that the limit exists first)
The equation $L = f(L)$ only says what the limit must be if there is one. For $a_1 = 1$ and $a_{n+1} = 2 a_n$ the equation $L = 2L$ gives $L = 0$, but $a_n = 2^{n-1} \to \infty$. Step 3 is valid only after steps 1 and 2.
:::

## Heron's iteration

Heron of Alexandria, in the first century, computed square roots with the following rule [@heath1921]. To find $\sqrt{c}$, start from a guess $x > 0$. If $x$ is too large, then $c/x$ is too small, and the other way round, since their product is $c$. So take their mean as the next guess:
$$ x_{n+1} = \frac{1}{2} \Bigl( x_n + \frac{c}{x_n} \Bigr) . $$ {#eq:cpl-heron}
Each guess is the side of a rectangle of area $c$, and the next rectangle is closer to a square. @fig:cpl-heron-iteration shows both pictures for $c = 2$ and $x_1 = 2$.

::: figure fig:cpl-heron-iteration {fig=n1-heron-iteration width=1}
Heron's iteration for $\sqrt{2}$ from $x_1 = 2$. (a) The terms $x_n$ (filled points) fall toward $\sqrt{2}$ and the numbers $2/x_n$ (hollow points) rise toward it; from $n = 3$ on the two points overlap at this scale. (b) The rectangles of area 2 with sides $x_n$ and $2/x_n$: $2 \times 1$, then $\tfrac32 \times \tfrac43$, then $\tfrac{17}{12} \times \tfrac{24}{17}$, which is close to a square.
:::

::: proposition prop:cpl-heron (Heron's iteration converges)
Let $c > 0$, $x_1 > 0$, and define $x_{n+1}$ by @eq:cpl-heron. Then $x_n \ge \sqrt{c}$ for $n \ge 2$, the sequence decreases from $n = 2$ on, and $x_n \to \sqrt{c}$. Moreover
$$ x_{n+1} - \sqrt{c} = \frac{(x_n - \sqrt{c})^2}{2 x_n} . $$ {#eq:cpl-heron-error}
:::

::: proof
All terms are positive, by induction. Expand the square:
$$ x_{n+1}^2 - c = \frac{1}{4} \Bigl( x_n^2 + 2c + \frac{c^2}{x_n^2} \Bigr) - c = \frac{1}{4} \Bigl( x_n - \frac{c}{x_n} \Bigr)^2 \ge 0 . $$
So $x_n^2 \ge c$ for $n \ge 2$. Then $c/x_n \le x_n$, and the mean $x_{n+1}$ of the two numbers is at most $x_n$. From $n = 2$ on the sequence decreases and is bounded below by 0, so it has a limit $L$ by @thm:monotone-convergence. From $x_n^2 \ge c$ we get $L^2 \ge c$, so $L > 0$. The algebra of limits applied to $2 x_n x_{n+1} = x_n^2 + c$ gives $2L^2 = L^2 + c$, so $L^2 = c$ and $L = \sqrt{c}$. For @eq:cpl-heron-error, $2 x_n (x_{n+1} - \sqrt{c}) = x_n^2 + c - 2 x_n \sqrt{c} = (x_n - \sqrt{c})^2$.
:::

::: lean prop:cpl-heron
:::

By @eq:cpl-heron-error the error is squared at each step, up to a factor $1/(2x_n) \approx 0.35$. In practice the number of correct digits doubles at each step. For $c = 2$ and $x_1 = 2$:

| $n$ | $x_n$ | $x_n$ in decimals | $x_n^2 - 2$ |
| --- | --- | --- | --- |
| 1 | $2$ | $2$ | $2$ |
| 2 | $3/2$ | $1.5$ | $1/4$ |
| 3 | $17/12$ | $1.41667$ | $1/144$ |
| 4 | $577/408$ | $1.4142157$ | $1/166464$ |
| 5 | $665857/470832$ | $1.41421356237469$ | about $4.5 \times 10^{-12}$ |

Each $x_n = p/q$ from $n = 2$ on has $p^2 - 2q^2 = 1$, so $x_n^2 - 2 = 1/q^2$. Every term is rational, and the limit is not. This is the gap of Chapter 1 once more: the iteration lives in $\mathbb{Q}$, and only the completeness of $\mathbb{R}$ gives it a limit.

::: algorithm alg:cpl-heron (Heron's iteration)
1. given $c > 0$, a start $x > 0$ and a count $n$ of steps
2. repeat $n$ times
3. | set $x = (x + c/x)/2$
4. return $x$
:::

The Go function below runs @alg:cpl-heron on exact rationals with `math/big` and keeps all the terms. For $c = 2$ and $x_1 = 2$ it returns the fractions of the table, and the tests check $x_n^2 - 2 = 1/q^2$ for each of them. The fractions grow fast: the denominator of $x_n$ has about twice as many digits as that of $x_{n-1}$, so exact arithmetic is good for a few steps and floating point takes over after that.

```go file=examples/N1/heron/heron.go region=heron
x := new(big.Rat).Set(x1)
out := []*big.Rat{x}
for k := 0; k < n; k++ {
    q := new(big.Rat).Quo(c, x) // c/x lies on the other side of the root
    next := new(big.Rat).Add(x, q)
    next.Quo(next, two) // the mean of x and c/x
    out = append(out, next)
    x = next
}
return out
```

::: check chk:cpl-monotone
1. Is $a_n = n/(n^2 + 1)$ monotone? Prove your answer.
2. Compute the first three terms of Heron's iteration for $c = 3$ from $x_1 = 2$.
3. Let $a_1 = 3$ and $a_{n+1} = (a_n + 4)/2$. Show that $(a_n)$ converges and find its limit.
:::
