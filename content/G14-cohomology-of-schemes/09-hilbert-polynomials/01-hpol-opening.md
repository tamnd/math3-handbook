---
title: Three lines of numbers
---

## Counting forms on a curve

Let $k$ be a field. We use the coordinates $x, y, z, w$ of $\mathbb{P}^3_k$, and for $a \in k$ the map
$$ \mathbb{P}^1_k \to \mathbb{P}^3_k , \qquad (s : t) \mapsto (s^3 : s^2t : ast^2 : t^3) . $$ {#eq:hpol-curves}
For $a \neq 0$ its image $C_a$ is a [[twisted-cubic|twisted cubic]]. For $a = 0$ the image lies in the plane $z = 0$ and is the curve $y^3 = x^2w$ there. This plane cubic has a cusp at the point $(0 : 0 : 0 : 1)$.

How many forms of degree $m$ are different on such a curve? We restrict all forms of degree $m$ to the curve and take the dimension of the space of restrictions.

*On $C_a$ with $a \neq 0$.* A monomial of degree $m$ in $s^3, s^2t, ast^2, t^3$ is a multiple of $s^{3m-j}t^j$. Every $j$ from $0$ to $3m$ occurs. So for $m \geq 0$ the restrictions are all forms of degree $3m$ in $s$ and $t$, a space of dimension $3m + 1$.

*On the plane cubic.* The forms of degree $m$ in $x, y, w$ have dimension $\binom{m+2}{2}$. The forms that vanish on the cubic are the multiples of $y^3 - x^2w$, of dimension $\binom{m-1}{2}$ for $m \geq 1$. The difference is
$$ \binom{m+2}{2} - \binom{m-1}{2} = \frac{(m^2 + 3m + 2) - (m^2 - 3m + 2)}{2} = 3m \qquad (m \geq 1) . $$
On the parametrized curve we see the reason. The products of $s^3$, $s^2t$ and $t^3$ give all $s^{3m-j}t^j$ except the one with $j = 3m - 1$.

So we have two lines of numbers, for $m = 0, 1, 2, \dots$:

| $m$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | formula |
|---|---|---|---|---|---|---|---|
| twisted cubic $C_a$ | $1$ | $4$ | $7$ | $10$ | $13$ | $16$ | $3m + 1$ |
| plane cubic | $1$ | $3$ | $6$ | $9$ | $12$ | $15$ | $3m$ for $m \geq 1$ |

The curves $C_a$ move towards the plane cubic as $a$ goes to $0$, but their numbers do not.

## The third line

We look at the equations and not at the points. On $C_a$ these four forms vanish:
$$ xz - ay^2 , \qquad yz - axw , \qquad z^2 - a^2yw , \qquad y^3 - x^2w . $$ {#eq:hpol-cubic-forms}
At $a = 0$ they become $xz$, $yz$, $z^2$ and $y^3 - x^2w$. The form $z$ also vanishes on the plane cubic, but it is not in this list. Count the forms of degree $m$ modulo the ideal $(xz, yz, z^2, y^3 - x^2w)$. Each monomial with the factor $z$ is $0$, except $zw^{m-1}$. The forms without $z$ give the $3m$ of the plane cubic. So the sum is $3m + 1$ again for $m \geq 1$, and it is $1$ for $m = 0$:

| $m$ | $0$ | $1$ | $2$ | $3$ | $4$ | $5$ | formula |
|---|---|---|---|---|---|---|---|
| $(xz, yz, z^2, y^3 - x^2w)$ | $1$ | $4$ | $7$ | $10$ | $13$ | $16$ | $3m + 1$ |

The missing $1$ is the monomial $zw^{m-1}$. In the chart $w = 1$ it is the function $z$. This function is not $0$ on the scheme of the four forms at $a = 0$, but $x$, $y$ and $z$ kill it. So it lives at the cusp alone. The limit of the curves $C_a$ is the plane cubic with an embedded point at the cusp, which points out of the plane. Section 9.4 proves that this scheme is the limit.

The cubic form is needed. For $a \neq 0$ the three quadrics generate the ideal of $C_a$, since $x(yz - axw) - y(xz - ay^2) = a(y^3 - x^2w)$. At $a = 0$ the quadrics $xz, yz, z^2$ alone leave the whole plane $z = 0$. For $m = 3, 4, 5$ their numbers are $11, 16, 22$, which is too much. How do we know that four forms are enough?

The answer is a theorem. The three lines are values of polynomials for $m \geq 1$, and the polynomial of a family of subschemes over a curve stays the same if and only if the family is flat. So a list of equations is long enough when its count is $3m + 1$. To prove this we need the polynomials for arbitrary sheaves. This is the plan of the first four sections.

::: check chk:hpol-opening

1. What are the rows of the table for a line in $\mathbb{P}^3$ and for a smooth conic in a plane?
2. Which monomial $s^{3m-j}t^j$ is missing on the plane cubic for $m = 1$, and which coordinate of $\mathbb{P}^3$ gives it on $C_a$?
3. Why does the function $z$ not vanish on the scheme $xz = yz = z^2 = y^3 - x^2w = 0$, although $z = 0$ at all its points?
:::
