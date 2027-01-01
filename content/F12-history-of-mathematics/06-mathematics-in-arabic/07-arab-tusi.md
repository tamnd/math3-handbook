---
title: How many positive roots
---

Khayyam's figure for $x^3 + c = bx$ shows that the kind has two, one or no positive roots. It does not say which case occurs for given $b$ and $c$. Woepcke notes that other geometers who wrote in Arabic did better at this limit. Starting from the fact that $(a - x)x^2$ is largest at $x = \frac23 a$, they expressed the limits of solvability of problems of the third degree [@woepcke1851, pp. xvii-xviii]. One of the texts that he adds states the exact condition $4c^3 = 27a$ for $x^3 - cx^2 + a = 0$ [@woepcke1851, p. xviii].

## Sharaf al-Din al-Tusi

Sharaf al-Din al-Tusi wrote on the same kinds of cubic. The title of Hogendijk's paper of 1989, quoted in Section 6.2, names the question of this section: the number of positive roots of cubic equations. We have opened neither that paper nor Rashed's edition of 1986. So this section makes no claim about al-Tusi's methods. It proves the answer for one kind in modern form.

## The bound for a cube and a number equal roots

Write the kind as $bx - x^3 = c$. The left side is $0$ at $x = 0$ and at $x = \sqrt b$, and it is positive in between. A root is a place where the graph of $bx - x^3$ meets the level $c$. So the question is how high the graph rises.

::: theorem thm:arab-tusi (The positive roots of $x^3 + c = bx$) {lean="none: a statement about one real cubic, which the text proves from one factorization and the intermediate value theorem"}
Let $b, c > 0$ and put $m = \sqrt{b/3}$. The equation $x^3 + c = bx$ has

1. two positive roots, one in $(0, m)$ and one in $(m, \sqrt b)$, if $c < 2m^3$;
2. the one positive root $m$, a [[double-root|double root]], if $c = 2m^3$;
3. no positive root if $c > 2m^3$.
:::

::: proof
Put $f(x) = bx - x^3$, so the roots are the solutions of $f(x) = c$. Since $b = 3m^2$, we have $f(m) = 3m^3 - m^3 = 2m^3$, and
$$ f(m) - f(x) = x^3 - 3m^2 x + 2m^3 = (x - m)^2 (x + 2m) . $$ {#eq:arab-tusi}
For $x \ge 0$ the right side is at least $0$, and it is $0$ only at $x = m$. So $f(x) \le 2m^3$ for all $x \ge 0$, with equality only at $m$. This gives part 3. If $c = 2m^3$, then $x^3 - bx + c = (x - m)^2(x + 2m)$ by @eq:arab-tusi, so $m$ is a double root and the only positive root. This gives part 2.

Let $c < 2m^3$. For $u < v$ we have $f(v) - f(u) = (v - u)(b - u^2 - uv - v^2)$. If $0 \le u < v \le m$, then $u^2 + uv + v^2 < 3m^2 = b$, so $f(u) < f(v)$. If $m \le u < v$, then $u^2 + uv + v^2 > 3m^2$, so $f(u) > f(v)$. So $f$ is increasing on $[0, m]$ and decreasing on $[m, \infty)$, and it takes each value at most once on each part. Now $f(0) = 0 < c < f(m)$, and $f(\sqrt b) = 0 < c$. By the intermediate value theorem (@thm:intermediate-value), $f(x) = c$ has a root in $(0, m)$ and a root in $(m, \sqrt b)$. For $x \ge \sqrt b$ we have $f(x) \le 0 < c$. So there are exactly two positive roots.
:::

The derivative gives the same picture. Since $f'(x) = b - 3x^2$ is positive on $[0, m)$ and negative after $m$, @prop:derivative-sign-monotone shows where $f$ increases and decreases. The proof above needs no derivative.

Woepcke's note to Khayyam's second kind gives the same three cases. The cubic $x^3 - bx + c = 0$ always has a negative real root, which the Arabic algebraist does not count. The other two roots are imaginary, or positive and equal to $\sqrt{b/3}$, or positive and unequal [@woepcke1851, p. 36]. In Khayyam's figure the equal case is a single common point of the parabola and the hyperbola with $x > 0$, by @prop:arab-khayyam-second. Woepcke adds that Khayyam admits one root in this case and does not distinguish two equal roots [@woepcke1851, p. xvii].

## An example with $b = 12$

For $b = 12$ we get $m = 2$ and the bound $2m^3 = 16$. @fig:arab-tusi draws $12x - x^3$ with the levels $c = 11$, $16$ and $17$.

::: figure fig:arab-tusi {fig=f12-arab-tusi width=0.6}
The graph of $12x - x^3$ for $x \ge 0$, with its highest point $(2, 16)$. The level 11 meets it twice, the level 16 touches it at $x = 2$, and the level 17 misses it.
:::

The three equations behave as @thm:arab-tusi says.

- $x^3 + 11 = 12x$ factors as $(x - 1)(x^2 + x - 11) = 0$. Its positive roots are $1$ and $(-1 + \sqrt{45})/2 \approx 2.8541019662$.
- $x^3 + 16 = 12x$ factors as $(x - 2)^2(x + 4) = 0$. Its one positive root is 2.
- $x^3 + 17 = 12x$ has no positive root, since $17 > 16$.

The program in examples/F12/arabic computes the bound $2(b/3)^{3/2}$, and then sorts the equation into the three cases of the theorem.

```go file=examples/F12/arabic/arabic.go region=tusi
bound, m := TusiBound(b) // bound = 2m^3 with m = sqrt(b/3)
switch {
case math.Abs(a-bound) <= 1e-12*bound:
    return []float64{m} // the double root
case a > bound:
    return nil // no positive root
}
```

In the program the number is called $a$, as in Woepcke's notes. In the first case it finds the two roots by halving the intervals $(0, m)$ and $(m, \sqrt b)$ of the proof. For $a = 11$ and $b = 12$ it returns 1 and 2.8541019662.

::: check chk:arab-tusi

1. For which $c$ does $x^3 + c = 27x$ have two positive roots? What is the double root at the limit?
2. Check @eq:arab-tusi for $m = 1$ and $x = 3$.
3. Find the positive roots of $x^3 + 9 = 12x$. One root is a whole number.
:::
