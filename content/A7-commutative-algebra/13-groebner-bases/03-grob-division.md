---
title: Division in several variables
---

Fix a monomial order on $P$. The opening example becomes a theorem and an algorithm.

::: theorem thm:grob-division (Division in several variables)
Let $f \in P$, and let $f_1, \dots, f_s$ be nonzero polynomials in $P$, with $s \ge 0$. There are $q_1, \dots, q_s, r \in P$ with
$$ f = q_1 f_1 + \dots + q_s f_s + r $$ {#eq:grob-division}
such that

1. no term of $r$ is divisible by any of $\mathrm{LM}(f_1), \dots, \mathrm{LM}(f_s)$;
2. $\mathrm{LM}(q_i f_i) \le \mathrm{LM}(f)$ for every $i$ with $q_i \ne 0$, and $\mathrm{LM}(r) \le \mathrm{LM}(f)$ if $r \ne 0$.
:::

::: proof
We keep polynomials $p, q_1, \dots, q_s, r$ with
$$ f = p + q_1 f_1 + \dots + q_s f_s + r . $$ {#eq:grob-invariant}
At the start $p = f$ and the others are $0$. While $p \ne 0$, we do one step.

- If some $\mathrm{LM}(f_i)$ divides $\mathrm{LM}(p)$, take the first such $i$ and let $t = \mathrm{LT}(p)/\mathrm{LT}(f_i)$. Replace $p$ by $p - t f_i$ and $q_i$ by $q_i + t$.
- Otherwise replace $p$ by $p - \mathrm{LT}(p)$ and $r$ by $r + \mathrm{LT}(p)$.

Both steps keep @eq:grob-invariant. In the first, $\mathrm{LT}(t f_i) = \mathrm{LT}(p)$, so the leading terms cancel. So in both cases the new $p$ is $0$ or has a smaller leading monomial. By @prop:grob-well-ordered the descent stops, and it stops only with $p = 0$. This gives @eq:grob-division.

Property 1 holds because every term that enters $r$ passed the test. For property 2, always $\mathrm{LM}(p) \le \mathrm{LM}(f)$. So every term of $r$ has a monomial at most $\mathrm{LM}(f)$. Also $q_i f_i$ is a sum of polynomials $t f_i$ with $\mathrm{LM}(t f_i) = \mathrm{LM}(p) \le \mathrm{LM}(f)$ for the $p$ of that step.
:::

::: lean thm:grob-division
:::

The procedure in the proof is the **division algorithm in several variables**. We call $q_1, \dots, q_s$ its quotients and $r$ its *remainder* on division by the list $f_1, \dots, f_s$. If $f = 0$, there is no step, and all quotients and the remainder are $0$. For $n = 1$ and $s = 1$ this is the usual division.

As an example, divide $f = x^3 + 2xy + y$ by $f_1 = x^2 - y$ and $f_2 = xy - 1$ in lex. @fig:grob-division shows the four steps. The result is
$$ x^3 + 2xy + y = x(x^2 - y) + 3(xy - 1) + (y + 3) . $$ {#eq:grob-division-run}

::: figure fig:grob-division {fig=a7-grob-division width=0.9}
The division of $x^3 + 2xy + y$ by $x^2 - y$ and $xy - 1$ in lex. Each row shows what is left, and the arrow shows where its leading term goes: to the first quotient, to the second quotient, or to the remainder.
:::

::: algorithm alg:grob-divide (Division in several variables)
Input: a polynomial `f` and a list `fs` of nonzero polynomials with rational coefficients, each sorted with the largest monomial first in the order `o`. Output: the quotients and the remainder of @thm:grob-division.

```go file=examples/A7/groebner/groebner.go region=divide
// Divide returns the quotients and the remainder of f on division by fs.
// It tries the divisors in the order of the list, and none of them is 0.
func (o Order) Divide(f Poly, fs []Poly) (q []Poly, r Poly) {
    q = make([]Poly, len(fs))
    for len(f) > 0 {
        lead, i := f[0], 0
        for i < len(fs) && !divides(fs[i][0].E, lead.E) {
            i++
        }
        if i == len(fs) {
            r, f = append(r, lead), f[1:]
            continue
        }
        t := quo(lead, fs[i][0])
        q[i] = append(q[i], t)
        f = o.sub(f, t, fs[i])
    }
    return q, r
}
```
:::

The remainder depends on the order of the divisors, as @eq:grob-first and @eq:grob-second show. It is also not a test for membership: $x - y$ lies in $(xy - 1, y^2 - 1)$ and is its own remainder. Only one direction holds. If the remainder is $0$, then @eq:grob-division puts $f$ in $(f_1, \dots, f_s)$. It even gives more, namely a bound on the products.

A *standard representation* of $f \ne 0$ by nonzero $g_1, \dots, g_s$ is an equation $f = h_1 g_1 + \dots + h_s g_s$ with $\mathrm{LM}(h_i g_i) \le \mathrm{LM}(f)$ whenever $h_i \ne 0$. For $f = 0$ we take all $h_i = 0$. So a remainder $0$ gives a standard representation. In @eq:grob-hidden the products have the leading monomial $xy^2 > x$, so that equation is not a standard representation of $x - y$.

::: check chk:grob-division
1. Divide $x^3 + 2xy + y$ by $xy - 1$ and $x^2 - y$, in this order, in lex.
2. Divide $x^2$ by $x - y$ and $x - z$ in lex, in both orders of the list.
3. What does @thm:grob-division say for $s = 0$, and when one $f_i$ is a constant?
:::
