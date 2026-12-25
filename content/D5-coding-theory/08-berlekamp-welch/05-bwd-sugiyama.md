---
title: The Euclidean algorithm of Sugiyama
---

Euclid's algorithm on $a$ and $b$ produces small polynomials $r_i$ and $t_i$ with $r_i \equiv t_i b \pmod a$ (@prop:ffc-euclid-degrees). For $a = x^{2t}$ and $b = S$ this is a solution of the key equation, once the degrees are small enough.

::: proposition prop:bwd-sugiyama-unique (All solutions of the key equation) {lean="none: rests on thm:bwd-key-equation"}
Let $w \le t$. The solutions of the key equation @eq:bwd-key are the pairs
$$ (A, B) = (h\Lambda, h\Omega) , \qquad h \in \mathbb{F}_q[x] , \quad h \ne 0 , \quad \deg h \le t - w . $$
So the solutions with the least $\deg A$ are the constant multiples of $(\Lambda, \Omega)$.
:::

::: proof
These pairs are solutions, since $\deg(h\Lambda) \le t$ and $\deg(h\Omega) < t$. Conversely let $(A, B)$ be a solution. Then $A\Omega \equiv A \Lambda S \equiv \Lambda B \pmod{x^{2t}}$. Both $A\Omega$ and $\Lambda B$ have degree less than $t + w \le 2t$, so $A\Omega = \Lambda B$. By @thm:bwd-key-equation $\Lambda$ and $\Omega$ are coprime, so $\Lambda$ divides $A$. Write $A = h\Lambda$. Then $B = h\Omega$, and $\deg h = \deg A - w \le t - w$.
:::

::: theorem thm:bwd-sugiyama (Sugiyama, Kasahara, Hirasawa and Namekawa) {lean="none: rests on prop:ffc-euclid-degrees"}
Let $w \le t$ and $S \ne 0$. Run Euclid's algorithm @eq:ffc-euclid on $r_0 = x^{2t}$ and $r_1 = S$, and stop at the first index $i$ with $\deg r_i < t$. Then $t_i = h\Lambda$ and $r_i = h\Omega$ with a constant $h \ne 0$.
:::

::: proof
The degrees fall from $2t$, and the last remainder is 0, so the index $i$ exists and $i \ge 1$. By the choice of $i$ we have $\deg r_{i-1} \ge t$. Since $\deg S < 2t$, @prop:ffc-euclid-degrees gives $\deg t_i = 2t - \deg r_{i-1} \le t$ and $t_i \ne 0$. From $r_i = s_i x^{2t} + t_i S$ we get $t_i S \equiv r_i \pmod{x^{2t}}$. So $(t_i, r_i)$ is a solution of the key equation, and by @prop:bwd-sugiyama-unique $t_i = h\Lambda$ and $r_i = h\Omega$ for some $h \ne 0$.

It remains to show that $h$ is constant. We have $s_i x^{2t} = r_i - t_i S = h(\Omega - \Lambda S)$. The polynomial $\Omega - \Lambda S$ is divisible by $x^{2t}$, so $h$ divides $s_i$. It also divides $t_i$. By @eq:ffc-euclid the polynomial $s_i t_{i-1} - s_{i-1} t_i$ changes only its sign from one step to the next. For $i = 1$ it is $-1$. So $s_i$ and $t_i$ have no common factor of positive degree, and $h$ is constant.
:::

If $S = 0$ and $w \le t$, then $w = 0$ by @thm:bwd-pgz, and the program returns $(1, 0)$. @fig:bwd-euclid shows a run.

::: figure fig:bwd-euclid {fig=d5-bwd-euclid width=0.95}
Euclid's algorithm for a word of $\operatorname{RS}_{32}[31, 15]$ with $t = 8$ and 6 errors. The dark bars are the degrees of the remainders $r_i$, and the light bars are the degrees of $t_i$. The algorithm stops at the first remainder below the line at 8. There $\deg t_i = 6$ is the number of errors.
:::

::: algorithm alg:bwd-sugiyama (Locator and evaluator by Euclid's algorithm)
1. input: $S \ne 0$, with $\deg S < 2t$
2. $(r, u) \leftarrow (x^{2t}, 0)$ and $(r', u') \leftarrow (S, 1)$
3. while $\deg r' \ge t$: divide $r = Q r' + \rho$, and replace $(r, u), (r', u')$ by $(r', u'), (\rho, u - Q u')$
4. output $\Lambda = u'$ and $\Omega = r'$, right up to a common constant factor
:::

In the program a polynomial is its list of coefficients, and `t0`, `t1` stand for $u$, $u'$.

```go file=examples/D5/rsdecode/rsdecode.go region=sugiyama
r0, r1 := append(make([]int, 2*t), 1), trim(s) // x^(2t) and S(x)
t0, t1 := []int(nil), []int{1}
for len(r1) > t { // the degree of r1 is at least t
    quo, rem := c.divMod(r0, r1)
    r0, r1 = r1, rem
    t0, t1 = t1, c.subMul(t0, quo, t1)
}
```

::: example ex:bwd-sugiyama (The running example)
For $S = 1 + x + 2x^2 + 2x^3$ over $\mathbb{F}_7$ and $t = 2$ the rows are

| $i$ | $r_i$ | $t_i$ |
| --- | --- | --- |
| 0 | $x^4$ | $0$ |
| 1 | $2x^3 + 2x^2 + x + 1$ | $1$ |
| 2 | $4x^2 + 4$ | $3x + 4$ |
| 3 | $6x + 6$ | $2x^2 + 6$ |

The algorithm stops at $i = 3$. We have $t_3 = 6(1 + 5x^2) = 6\Lambda$ and $r_3 = 6(1 + x) = 6\Omega$.
:::

A step with the quotient $Q$ costs $O(t (1 + \deg Q))$ operations. The degrees of the quotients add up to $\deg t_i \le t$, by the proof of @prop:ffc-euclid-degrees. So the algorithm takes $O(t^2)$ operations.

::: check chk:bwd-sugiyama
1. Let $w \le t$. In a run with $t = 5$ the degrees of $r_0, r_1, \dots$ are $10, 9, 8, 7, 2$. How many errors are there?
2. The stop is at the first remainder of degree less than $t$. What goes wrong if we take one step more?
:::
