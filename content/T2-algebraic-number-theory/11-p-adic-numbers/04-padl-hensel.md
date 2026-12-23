---
title: Hensel's lemma
---

In @sec:padl-opening each new digit of $\sqrt2$ came from one linear congruence. Newton's method does the same in fewer steps.

## Newton's method in the p-adic integers

::: theorem thm:padl-hensel (Hensel's lemma)
Let $f(x) \in \mathbb{Z}_p[x]$ and $a \in \mathbb{Z}_p$ with
$$ \lvert f(a) \rvert_p < \lvert f'(a) \rvert_p^2 . $$ {#eq:padl-hensel}
Then there is exactly one root $\xi \in \mathbb{Z}_p$ of $f(x)$ with $\lvert \xi - a \rvert_p < \lvert f'(a) \rvert_p$. It satisfies $\lvert \xi - a \rvert_p = \lvert f(a)/f'(a) \rvert_p$ and $\lvert f'(\xi) \rvert_p = \lvert f'(a) \rvert_p$. Let $t = \lvert f(a) \rvert_p/\lvert f'(a) \rvert_p^2 < 1$. The sequence
$$ a_0 = a , \qquad a_{n + 1} = a_n - \frac{f(a_n)}{f'(a_n)} $$ {#eq:padl-newton}
is defined, and $\lvert \xi - a_n \rvert_p \leq \lvert f'(a) \rvert_p\, t^{2^n}$ for all $n$.
:::

::: lean thm:padl-hensel
:::

This is **Hensel's lemma for p-adic integers**. The most common case is $\lvert f'(a) \rvert_p = 1$. Then the hypothesis says that $a$ is a root modulo $p$ and $f'(a) \not\equiv 0 \pmod p$ (N3, @exr:cmpl-hensel-lemma).

::: proof
Let $d = \lvert f'(a) \rvert_p$, so $0 < d \leq 1$. We drop the index $p$ of the absolute value. For $x, h \in \mathbb{Z}_p$ the expansion of $f(x + h)$ in powers of $h$ has coefficients in $\mathbb{Z}_p$, so
$$ f(x + h) = f(x) + f'(x)h + g h^2 , \qquad f'(x + h) = f'(x) + g_1h $$ {#eq:padl-taylor}
with $g, g_1 \in \mathbb{Z}_p$ that depend on $x$ and $h$.

*One step.* Put $h = -f(a)/f'(a)$. Then $\lvert h \rvert = td < d \leq 1$, so $a_1 = a + h$ is in $\mathbb{Z}_p$. By @eq:padl-taylor, $f(a_1) = gh^2$, so $\lvert f(a_1) \rvert \leq t^2d^2$. Also $\lvert f'(a_1) \rvert = \lvert f'(a) + g_1h \rvert = d$, since $\lvert g_1h \rvert < d$. So $a_1$ satisfies the hypothesis with the same $d$ and with $t^2$ or less in place of $t$.

*All steps.* By induction the sequence is defined, $\lvert f'(a_n) \rvert = d$, $\lvert f(a_n) \rvert \leq d^2t^{2^n}$ and $\lvert a_{n + 1} - a_n \rvert \leq dt^{2^n}$. So $(a_n)$ is a Cauchy sequence. Its limit $\xi$ is in $\mathbb{Z}_p$. The function $f$ is continuous, so $f(\xi) = 0$ and $\lvert f'(\xi) \rvert = d$. For $m > n$ the strong triangle inequality gives $\lvert a_m - a_n \rvert \leq dt^{2^n}$, and $m \to \infty$ gives the bound for $\lvert \xi - a_n \rvert$.

*The distance.* If $t = 0$, then $\xi = a$. Otherwise $\lvert a_1 - a \rvert = td$ and $\lvert \xi - a_1 \rvert \leq dt^2 < td$. So $\lvert \xi - a \rvert = td$ by @eq:padl-isosceles, and this is $\lvert f(a)/f'(a) \rvert$.

*Only one root.* Let $\xi$ and $\xi + h$ be roots at distance less than $d$ from $a$. Then $\lvert h \rvert < d$. By @eq:padl-taylor at $\xi$ we have $f'(\xi)h = -gh^2$. The left side has absolute value $d\lvert h \rvert$ and the right side at most $\lvert h \rvert^2$. For $h \neq 0$ this gives $d \leq \lvert h \rvert$, a contradiction.
:::

::: example ex:padl-newton (Digits that double)
For $f(x) = x^2 - 2$ and $a = 3$ in $\mathbb{Z}_7$ we have $d = 1$ and $t = \frac17$. The sequence is $3$, $\frac{11}{6}$, $\frac{193}{132}, \dots$, and the errors are at most $7^{-1}, 7^{-2}, 7^{-4}, 7^{-8}, \dots$. So the first $1$, $2$, $4$, $8$ digits are correct (@fig:padl-newton). For real numbers Newton's method doubles the correct decimals only approximately. Here the count is exact.
:::

::: figure fig:padl-newton {fig=t2-padl-newton width=0.95}
The base $7$ digits of the first Newton approximations to $\sqrt2 \in \mathbb{Z}_7$, with the lowest digit on the left. The filled cells are the digits before the first error. Their number is $1$, $2$, $4$, $8$.
:::

::: algorithm alg:padl-newton (A root in $\mathbb{Z}_p$ by Newton's method) {lean="none: the specification of the iteration of Newton is its quadratic convergence modulo powers of p, and the Hensel lemma of Mathlib gives only the root"}
Input: a polynomial $f(x)$ with integer coefficients, an integer $a$ with @eq:padl-hensel, and $n$. Output: the root $\xi$ of @thm:padl-hensel modulo $p^n$.

```go file=examples/T2/padic/padic.go region=newton
// Root returns modulo p^n the root of f that belongs to a, by Newton's
// method. The hypothesis is |f(a)| < |f'(a)|^2, else ok is false.
func Root(f []int64, a, p int64, n int) (root *big.Int, ok bool) {
    x, g := big.NewInt(a), derivative(f)
    c := val(eval(g, x), p)
    if val(eval(f, x), p) <= 2*c {
        return nil, false
    }
    pc, q := pow(p, c), pow(p, n+c)
    for {
        y, d := eval(f, x), eval(g, x)
        if val(y, p) >= n+c { // the distance to the root is at most p^-n
            return x.Mod(x, pow(p, n)), true
        }
        y.Quo(y, pc)
        d.Quo(d, pc)
        y.Mul(y, d.ModInverse(d, q))
        x.Mod(x.Sub(x, y), q)
    }
}
```
:::

The program must divide by $f'(a_k)$, which can be divisible by $p^c$ with $c = v_p(f'(a))$. So it computes with $c$ more digits than it returns.

## Squares

::: proposition prop:padl-squares (Squares in $\mathbb{Q}_p$) {lean="none: the square classes of the p-adic numbers need the lemma of Hensel with case work at 2, a long proof that Mathlib does not have"}
Let $x = p^ku$ with $k \in \mathbb{Z}$ and a unit $u \in \mathbb{Z}_p$.

1. For odd $p$, $x$ is a square in $\mathbb{Q}_p$ exactly when $k$ is even and $u$ is a square modulo $p$.
2. For $p = 2$, $x$ is a square in $\mathbb{Q}_2$ exactly when $k$ is even and $u \equiv 1 \pmod 8$.

So $\mathbb{Q}_p^\times$ modulo the squares has $4$ elements for odd $p$ and $8$ elements for $p = 2$.
:::

The proof is @exr:padl-squares. For $p = 2$ the root is found from $a = 1$, with $f(x) = x^2 - u$. Here $f'(1) = 2$ is not a unit, and the hypothesis @eq:padl-hensel is $\lvert 1 - u \rvert_2 < \frac14$. This is the condition modulo $8$. @fig:padl-squares compares $\mathbb{Z}_7$ and $\mathbb{Z}_2$.

::: figure fig:padl-squares {fig=t2-padl-squares width=0.95}
The units of $\mathbb{Z}_7$ by their first digit, and the units of $\mathbb{Z}_2$ by their first three digits. The filled classes consist of squares, and the others contain no square. For $p = 7$ the first digit decides, and for $p = 2$ three digits are necessary.
:::

No field $\mathbb{Q}_p$ has an order. Indeed $1 - p^3$ is a square $y^2$ by the proposition. So $y^2 + 1 + \dots + 1 = 0$ with $p^3 - 1$ terms $1$, and in an ordered field a sum of nonzero squares is positive.

::: pitfall pit:padl-mod-2
A solution modulo $p$ is not enough when the derivative vanishes. The congruence $x^2 \equiv 3 \pmod 2$ has the solution $1$, but $3$ is not a square in $\mathbb{Q}_2$, since $3 \not\equiv 1 \pmod 8$. Always compare $\lvert f(a) \rvert_p$ with $\lvert f'(a) \rvert_p^2$.
:::

## Roots of unity

::: proposition prop:padl-roots-of-unity (The $(p - 1)$-th roots of unity) {lean="none: Mathlib has no Teichmüller lift into the p-adic integers, and the count of the roots of unity of order p minus 1 through the lemma of Hensel is long"}
The equation $x^{p - 1} = 1$ has exactly $p - 1$ solutions in $\mathbb{Q}_p$. They are units, and there is exactly one in each nonzero class modulo $p$.
:::

::: proof
A solution has $\lvert x \rvert_p^{p - 1} = 1$, so it is a unit. Let $f(x) = x^{p - 1} - 1$ and $a \in \{1, \dots, p - 1\}$. By Fermat's little theorem $f(a) \equiv 0 \pmod p$, and $f'(a) = (p - 1)a^{p - 2}$ is a unit. By @thm:padl-hensel there is exactly one root in the class of $a$.
:::

In $\mathbb{Q}_5$ the four solutions are $\pm1$ and the two square roots of $-1$. The digits of the one in the class of $2$ start with $2, 1, 2, 1$.

::: check chk:padl-hensel
1. For which of the primes $3$, $5$, $7$, $11$ does $x^2 = 5$ have a solution in $\mathbb{Q}_p$?
2. The polynomial $f(x) = x^2 - 17$ has $f(1) = -16$. What does @thm:padl-hensel say about the root in $\mathbb{Z}_2$ that it gives from $a = 1$? At what distance from $1$ does it lie?
3. Show that every unit $u \in \mathbb{Z}_3$ with $u \equiv 1 \pmod 9$ is a cube in $\mathbb{Z}_3$. Is $4$ a cube in $\mathbb{Z}_3$?
:::
