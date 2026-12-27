---
title: Pythagorean triples
---

::: definition def:dio-pythagorean-triple (Pythagorean triple)
A Pythagorean triple is a triple $(a, b, c)$ of positive integers with $a^2 + b^2 = c^2$. By the theorem of Pythagoras these are the right triangles with integer sides.
:::

::: lean def:dio-pythagorean-triple
:::

If $(a, b, c)$ is a triple, so is $(ka, kb, kc)$ for each $k \geq 1$. Conversely, if $d$ divides two of $a$, $b$, $c$, then $d^2$ divides the square of the third, so $d$ divides the third. So we can divide by the common factor and reduce to the following case.

::: definition def:dio-primitive (Primitive triple)
A Pythagorean triple $(a, b, c)$ is a **primitive Pythagorean triple** if $\gcd(a, b) = 1$. Then also $\gcd(a, c) = \gcd(b, c) = 1$.
:::

::: lean def:dio-primitive
:::

In a primitive triple, $a$ and $b$ are not both even. They are not both odd either, since then $a^2 + b^2 \equiv 2 \pmod 4$ would be a square. So exactly one leg is even, and $c$ is odd. We list the odd leg first.

::: theorem thm:dio-pythagorean (The primitive triples)
The primitive Pythagorean triples $(a, b, c)$ with $b$ even are exactly
$$
a = m^2 - n^2, \qquad b = 2mn, \qquad c = m^2 + n^2,
$$
where $m > n > 0$ are coprime integers of opposite parity. Different pairs $(m, n)$ give different triples.
:::

::: proof
Let $(a, b, c)$ be primitive with $b$ even. Then $c - a$ and $c + a$ are even, and
$$
\left(\frac b2\right)^2 = \frac{c + a}{2} \cdot \frac{c - a}{2} .
$$
Put $u = (c + a)/2$ and $v = (c - a)/2$. A common divisor of $u$ and $v$ divides $u + v = c$ and $u - v = a$, so $\gcd(u, v) = 1$. Two coprime positive integers whose product is a square are squares, by unique factorization. So $u = m^2$ and $v = n^2$ with $m > n > 0$ and $\gcd(m, n) = 1$. Then $c = m^2 + n^2$, $a = m^2 - n^2$ and $b = 2mn$. Since $c$ is odd, $m$ and $n$ have opposite parity.

Conversely, let $m$ and $n$ be as stated. The identity $(m^2 - n^2)^2 + (2mn)^2 = (m^2 + n^2)^2$ gives a triple, and $a$ is odd. If a prime $p$ divides $a$ and $c$, then $p$ is odd and divides $2m^2 = c + a$ and $2n^2 = c - a$, so $p$ divides $m$ and $n$. This is impossible, so the triple is primitive. Finally $m^2 = (c + a)/2$ and $n^2 = (c - a)/2$ recover $m$ and $n$ from the triple.
:::

::: lean thm:dio-pythagorean
:::

The pairs $(2, 1)$, $(3, 2)$, $(4, 1)$, $(4, 3)$, $(5, 2)$ give $(3, 4, 5)$, $(5, 12, 13)$, $(15, 8, 17)$, $(7, 24, 25)$ and $(21, 20, 29)$. The pair $(3, 1)$ is excluded: it gives $(8, 6, 10)$, twice $(4, 3, 5)$.

## Rational points on the circle

Dividing $a^2 + b^2 = c^2$ by $c^2$ gives a point $(a/c, b/c)$ with rational coordinates on the unit circle $x^2 + y^2 = 1$. So the triples correspond to the rational points of the circle. These can be found by geometry. The circle has the rational point $(-1, 0)$. A line through it with rational slope $t$ meets the circle in one more point, and that point is rational (@fig:dio-rational-circle).

::: figure fig:dio-rational-circle {fig=t1-dio-rational-circle width=0.45}
The line through $(-1, 0)$ with slope $t = 1/2$ meets the unit circle again at $(3/5, 4/5)$. This point gives the triple $(3, 4, 5)$.
:::

::: proposition prop:dio-rational-circle (The rational points of the circle)
The points of $x^2 + y^2 = 1$ with rational coordinates are $(-1, 0)$ and
$$
\left( \frac{1 - t^2}{1 + t^2}, \frac{2t}{1 + t^2} \right), \qquad t \in \mathbb{Q} .
$$
:::

::: proof
Put $y = t(x + 1)$ into $x^2 + y^2 = 1$. Then $x^2 - 1 + t^2 (x + 1)^2 = 0$, that is, $(x + 1)\bigl((1 + t^2) x - (1 - t^2)\bigr) = 0$. The root $x = -1$ is the known point, and the other root is $x = (1 - t^2)/(1 + t^2)$, with $y = t(x + 1) = 2t/(1 + t^2)$. These are rational if $t$ is. Conversely, if $(x, y) \neq (-1, 0)$ is a rational point, then $x \neq -1$, and the slope $t = y/(x + 1)$ is rational and leads back to $(x, y)$.
:::

With $t = n/m$ the point is $\bigl((m^2 - n^2)/(m^2 + n^2), 2mn/(m^2 + n^2)\bigr)$, the formula of @thm:dio-pythagorean again. The geometric proof works for every conic with one rational point, as @sec:dio-conics shows.

## A Babylonian table

The oldest known list of Pythagorean triples is the clay tablet Plimpton 322, now at Columbia University. It was written in the city of Larsa, in southern Iraq, around 1800 BCE [@robson2002]. Its fifteen rows give the short side $s$ and the diagonal $d$ of right triangles with sides in sexagesimal numerals. A few entries are miscopied, and @fig:dio-plimpton shows the rows with these corrected.

::: figure fig:dio-plimpton {fig=t1-dio-plimpton width=0.95}
The rows of Plimpton 322 in modern numerals: the short side $s$, the diagonal $d$, and the long side $l$, which is not on the tablet. The coloured entries are corrections of copying errors, after [@robson2002].
:::

The triples are not small: row 4 is $(12709, 13500, 18541)$. They cannot come from trial. Each row comes from a number $x$ and its reciprocal, with $s/l = (x - 1/x)/2$ and $d/l = (x + 1/x)/2$ [@robson2002]. With $x = m/n$ these are the formulas of @thm:dio-pythagorean divided by $2mn$. The values of $x$ fall from $12/5$ in the first row to $9/5$ in the last. Robson argues that the tablet was a teacher's list of problems, not a theory of triples [@robson2002].

## The tree of primitive triples

Each primitive triple $(a, b, c)$ with odd $a$, other than $(3, 4, 5)$, has a parent, and so these triples form a tree. B. Berggren described it in 1934 [@berggren1934]. The three maps
$$
\begin{aligned} A(a, b, c) &= (a - 2b + 2c,\ 2a - b + 2c,\ 2a - 2b + 3c), \\ B(a, b, c) &= (a + 2b + 2c,\ 2a + b + 2c,\ 2a + 2b + 3c), \\ C(a, b, c) &= (-a + 2b + 2c,\ -2a + b + 2c,\ -2a + 2b + 3c) \end{aligned}
$$
send a primitive triple with odd $a$ to another one with a larger hypotenuse. @fig:dio-berggren-tree shows the first three levels. Each map preserves $a^2 + b^2 - c^2$. For a primitive triple with odd $a$ other than $(3, 4, 5)$, exactly one of the three inverse maps gives positive entries, and it lowers $c$. @exr:dio-berggren proves that every primitive triple with odd $a$ appears exactly once in the tree.

::: figure fig:dio-berggren-tree {fig=t1-dio-berggren-tree width=0.95}
The first three levels of the tree of primitive Pythagorean triples. The maps $A$, $B$ and $C$ send each triple to its three children, left to right. The odd leg comes first in every triple.
:::

::: algorithm alg:dio-triples (The primitive triples by the tree)
1. given a bound $M$
2. put $(3, 4, 5)$ on a stack
3. while the stack is not empty
4. | take a triple $(a, b, c)$ from the stack
5. | if $c \leq M$
6. | | output the triple
7. | | put $A(a, b, c)$, $B(a, b, c)$ and $C(a, b, c)$ on the stack
:::

The Go function `Triples` follows the algorithm and sorts the result by $c$. Its tests compare it with @thm:dio-pythagorean for $c \leq 10^4$:

```go file=examples/T1/dio/dio.go region=triples
// Triples returns every primitive Pythagorean triple (a, b, c) with a odd and
// c <= max. It starts at (3, 4, 5) and applies the three maps of Berggren's
// tree. Each map sends a primitive triple with a odd to another one with a
// larger c, and every such triple other than (3, 4, 5) has exactly one
// parent, so each triple appears once.
func Triples(max int64) []Triple {
    var out []Triple
    stack := []Triple{{3, 4, 5}}
    for len(stack) > 0 {
        t := stack[len(stack)-1]
        stack = stack[:len(stack)-1]
        if t.C > max {
            continue
        }
        out = append(out, t)
        a, b, c := t.A, t.B, t.C
        stack = append(stack,
            Triple{a - 2*b + 2*c, 2*a - b + 2*c, 2*a - 2*b + 3*c},
            Triple{a + 2*b + 2*c, 2*a + b + 2*c, 2*a + 2*b + 3*c},
            Triple{-a + 2*b + 2*c, -2*a + b + 2*c, -2*a + 2*b + 3*c})
    }
    sort.Slice(out, func(i, j int) bool {
        if out[i].C != out[j].C {
            return out[i].C < out[j].C
        }
        return out[i].A < out[j].A
    })
    return out
}
```

::: check chk:dio-pythagoras
1. Which pair $(m, n)$ gives the triple $(20, 21, 29)$?
2. List the primitive triples with $c < 50$.
3. Which value of $t$ in @prop:dio-rational-circle gives the point $(5/13, 12/13)$?
:::
