---
title: Pell sequences
---

The road from polynomials to exponentiation passes through one family of equations, $x^2 - (a^2 - 1) y^2 = 1$. Its solutions grow like powers, and their residues obey rules sharp enough to be written as equations.

## The sequences

Fix $a \ge 2$ and let $d = a^2 - 1$. Since $(a - 1)^2 < d < a^2$, $d$ is not a square, so $\sqrt{d}$ is irrational and $r + s \sqrt{d}$ with integers $r, s$ determines $r$ and $s$.

::: definition def:mrdp-pell-sequence (Pell sequence)
For $a \ge 2$ and $n \ge 0$, the natural numbers $x_n(a)$ and $y_n(a)$ are defined by
$$ x_n(a) + y_n(a) \sqrt{d} = (a + \sqrt{d})^n , \qquad d = a^2 - 1 . $$
:::

These are the **Pell sequences** of $a$. We write $x_n$ and $y_n$ when $a$ is fixed. So $x_0 = 1$, $y_0 = 0$, $x_1 = a$ and $y_1 = 1$. For $a = 2$ the pairs are $(1, 0)$, $(2, 1)$, $(7, 4)$, $(26, 15)$, $(97, 56)$.

The map $r + s \sqrt{d} \mapsto r - s \sqrt{d}$ respects sums and products, so $x_n - y_n \sqrt{d} = (a - \sqrt{d})^n$. Multiplying the two gives $x_n^2 - d y_n^2 = (a^2 - d)^n = 1$. Since $(a + \sqrt{d})^{-1} = a - \sqrt{d}$, comparing $(a + \sqrt{d})^{m \pm n}$ with the product of the powers gives the addition formulas
$$ x_{m \pm n} = x_m x_n \pm d \, y_m y_n , \qquad y_{m \pm n} = x_n y_m \pm x_m y_n , $$
with $n \le m$ for the minus sign. Adding the formulas for $m + 1$ and $m - 1$ gives the recurrences
$$ x_{m + 1} = 2a \, x_m - x_{m - 1} , \qquad y_{m + 1} = 2a \, y_m - y_{m - 1} . $$
By the addition formula $y_{m + 1} = x_m + a y_m > y_m$, so $y_n$ increases and $y_n \ge n$, and likewise $x_n$ increases. The recurrence then gives $(2a - 1) y_m \le y_{m + 1} \le 2a \, y_m$, so $(2a - 1)^n \le y_{n + 1} \le (2a)^n$ (@fig:mrdp-growth). A common divisor of $x_n$ and $y_n$ divides $x_n^2 - d y_n^2 = 1$, so $\gcd(x_n, y_n) = 1$.

::: figure fig:mrdp-growth {fig=f5-mrdp-growth width=0.9}
$y_n(a)$ for $a = 2, 4, 10$ and $1 \le n \le 12$, on a logarithmic scale. Each sequence lies between the lines $(2a - 1)^{n - 1}$ and $(2a)^{n - 1}$, so the slope tells $a$.
:::

::: theorem thm:mrdp-pell-solutions (All solutions)
Let $a \ge 2$. The solutions $(x, y) \in \mathbb{N}^2$ of $x^2 - (a^2 - 1) y^2 = 1$ are exactly the pairs $(x_n(a), y_n(a))$ with $n \ge 0$.
:::

::: proof
The pairs are solutions. For the converse we use strong induction on $y$, with the invariant that every solution with second entry less than $y$ is some $(x_m, y_m)$. Let $(x, y)$ be a solution. If $y = 0$, then $x = 1 = x_0$. If $y \ge 1$, let
$$ x' + y' \sqrt{d} = (x + y \sqrt{d})(a - \sqrt{d}) , \quad \text{that is,} \quad x' = a x - d y , \; y' = a y - x . $$
Then $x'^2 - d y'^2 = 1$ by the same rule as above. We have $y' < y$, since $(a - 1)^2 y^2 < 1 + d y^2 = x^2$ by $(a - 1)^2 < d$. We have $y' \ge 0$, since $x^2 = 1 + d y^2 \le a^2 y^2$ by $y \ge 1$. And $x' > 0$, since $d^2 y^2 < a^2 (1 + d y^2) = a^2 x^2$ by $d < a^2$. By the invariant, $(x', y') = (x_m, y_m)$ for some $m$, and $x + y \sqrt{d} = (x_m + y_m \sqrt{d})(a + \sqrt{d})$ gives $(x, y) = (x_{m + 1}, y_{m + 1})$.
:::

@fig:mrdp-pell shows the steps for $a = 2$.

::: figure fig:mrdp-pell {fig=f5-mrdp-pell width=0.9}
The hyperbola $x^2 - 3 y^2 = 1$ with its solutions $(1, 0)$, $(2, 1)$, $(7, 4)$, $(26, 15)$ in $\mathbb{N}^2$. Each arrow multiplies $x + y \sqrt{3}$ by the unit $2 + \sqrt{3}$, which sends $(x, y)$ to $(2x + 3y, x + 2y)$.
:::

## Congruences

::: proposition prop:mrdp-congruences (Congruences of the Pell sequences)
Let $a \ge 2$ and $n, t \ge 0$.

1. $y_n \equiv n \pmod{a - 1}$ and $y_n \equiv n \pmod 2$.
2. If $b \ge 2$ and $a \equiv b \pmod c$, then $x_n(a) \equiv x_n(b)$ and $y_n(a) \equiv y_n(b) \pmod c$.
3. If $1 \le m \le a$, then $x_n - y_n (a - m) \equiv m^n \pmod{2am - m^2 - 1}$.
4. If $n \ge 1$, then $y_n \mid y_t$ exactly when $n \mid t$, and $y_n^2 \mid y_t$ implies $y_n \mid t$.
5. If $n \ge 1$, then $x_{2n + j} \equiv -x_j$ and $x_{4n + j} \equiv x_j \pmod{x_n}$ for every $j \ge 0$, and $x_{2n - j} \equiv -x_j$ and $x_{4n - j} \equiv x_j \pmod{x_n}$ for $0 \le j \le 2n$.
:::

::: proof
For parts 1 to 3, both sides take the same values at $n = 0$ and $n = 1$, and both satisfy $u_{n + 1} \equiv 2a \, u_n - u_{n - 1}$ modulo the modulus, so they agree by induction on $n$. For part 1, $n + 1 = 2n - (n - 1)$ and $2a \equiv 2 \pmod{a - 1}$, while modulo $2$ both sides satisfy $u_{n + 1} \equiv u_{n - 1}$. For part 2, the recurrences for $a$ and $b$ agree modulo $c$. For part 3, the values at $0$ and $1$ are $1$ and $a - (a - m) = m$, and $m^{n + 1} = 2a \, m^n - m^{n - 1} + m^{n - 1} (m^2 - 2am + 1)$.

For part 4, if $t = n l$ then $y_n \mid y_{nl}$ by induction on $l$, from $y_{n(l + 1)} = x_n y_{nl} + x_{nl} y_n$. Conversely, let $y_n \mid y_t$, and write $t = q n + r$ with $0 \le r < n$. Then $y_t = x_r y_{qn} + x_{qn} y_r$, so $y_n \mid x_{qn} y_r$. A prime dividing $y_n$ and $x_{qn}$ would divide $y_{qn}$ and $x_{qn}$, so $y_n \mid y_r$. As $y_r < y_n$, $y_r = 0$ and $r = 0$. For the second claim, let $t = nl$ and expand $(x_n + y_n \sqrt{d})^l$ by the binomial theorem. The terms with $y_n^3$ or a higher power drop out modulo $y_n^3$, so $y_{nl} \equiv l \, x_n^{l - 1} y_n \pmod{y_n^3}$. Now $y_n^2 \mid y_{nl}$ gives $y_n \mid l \, x_n^{l - 1}$, so $y_n \mid l$ and $y_n \mid t$.

For part 5, the addition formulas give $x_{2n} = 2 x_n^2 - 1 \equiv -1$ and $y_{2n} = 2 x_n y_n \equiv 0 \pmod{x_n}$. So $x_{2n + j} = x_{2n} x_j + d \, y_{2n} y_j \equiv -x_j$ for every $j \ge 0$, and $x_{2n - j} = x_{2n} x_j - d \, y_{2n} y_j \equiv -x_j$ for $j \le 2n$. Using the plus sign once more, $x_{4n \pm j} = x_{2n + (2n \pm j)} \equiv -x_{2n \pm j} \equiv x_j$.
:::

By part 5, $x_t \bmod x_n$ is periodic in $t$ with period $4n$. By part 2, the residues modulo $c$ depend only on $a \bmod c$ (@fig:mrdp-congruence).

::: figure fig:mrdp-congruence {fig=f5-mrdp-congruence width=1.0}
$x_n(3)$ and $x_n(8)$ modulo $5$ for $n \le 23$. Since $3 \equiv 8 \pmod 5$, the two rows agree, by part 2 of @prop:mrdp-congruences. Both repeat the block $1, 3, 2, 4, 2, 3$ of length $6$.
:::

The last fact is the heart of Matiyasevich's argument. It recovers an index from a residue, as @fig:mrdp-step-down shows for $a = 2$.

::: proposition prop:mrdp-step-down (Step-down lemma)
Let $n \ge 1$, $0 < i \le n$ and $0 \le j < 4n$. If $x_i \equiv x_j \pmod{x_n}$, then $j = i$ or $j = 4n - i$.
:::

::: proof
First, $2 x_{n - 1} < x_n$ unless $a = 2$ and $n = 1$. For $n \ge 2$ the recurrence gives $x_n \ge (2a - 1) x_{n - 1} \ge 3 x_{n - 1}$, and for $n = 1$, $x_0 = 1$ and $x_1 = a$. The residues of $x_0 < \cdots < x_{n - 1}$ then lie in $(0, x_n / 2)$, the residue of $x_n$ is $0$, and by part 5 of @prop:mrdp-congruences the residues of $x_{n + 1}, \dots, x_{2n}$ are $x_n - x_{n - 1}, \dots, x_n - x_0$, in $(x_n / 2, x_n)$. So $x_0, \dots, x_{2n}$ are pairwise incongruent modulo $x_n$. For $a = 2$ and $n = 1$ the residues of $x_0, x_1, x_2$ are $1, 0, 1$, and the only coincidence is between the indices $0$ and $2$.

If $j \le 2n$, this gives $j = i$, since $0 < i \le n$ keeps $i$ out of that coincidence. If $2n < j < 4n$, then $x_j \equiv x_{4n - j}$ by part 5, with $0 < 4n - j < 2n$, so $4n - j = i$.
:::

::: figure fig:mrdp-step-down {fig=f5-mrdp-step-down width=1.0}
The step-down lemma for $a = 2$ and $n = 3$, with $x_3 = 26$. Top: $j = 0, \dots, 11$. Bottom: $x_j \bmod 26$. The row is symmetric, $x_j \equiv x_{12 - j}$ for $0 < j < 12$, and no other residues repeat, so $x_2 \equiv x_j$ only for $j = 2$ and $j = 10$.
:::

## Checking the facts

::: algorithm alg:mrdp-pell (Pell sequences and their congruences)
Input: $a \ge 2$ and a bound $N$.

1. Set $x_0 = 1$, $x_1 = a$, $y_0 = 0$, $y_1 = 1$, and compute $x_k, y_k$ for $k \le N$ by the recurrences, in big integers.
2. Check $x_k^2 - d y_k^2 = 1$, the addition formulas, the bounds on $y_k$, and parts 1, 3 and 4 of @prop:mrdp-congruences for all indices up to $N$. Check part 5 and @prop:mrdp-step-down modulo $x_m$ for each $m$ with $4m \le N$.
:::

```go file=examples/F5/dioph/pell.go region=pell
for k := 2; k <= n; k++ {
    x = append(x, sub(mul(twoA, x[k-1]), x[k-2]))
    y = append(y, sub(mul(twoA, y[k-1]), y[k-2]))
}
```

`CheckPell` runs the checks for every $a \le 20$ with $N = 50$ and finds no failure, and `TestShift` checks part 2. The numbers grow fast: $y_{20}(10)$ has $25$ digits.

::: check chk:mrdp-pell
1. Compute $x_3(3)$ and $y_3(3)$, and check that they solve $x^2 - 8 y^2 = 1$.
2. What is $y_{10}(5) \bmod 4$?
3. Why does the step-down lemma assume $i > 0$?
:::
