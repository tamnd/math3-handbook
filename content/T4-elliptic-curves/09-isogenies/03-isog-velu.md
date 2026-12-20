---
title: Vélu's formulas
---

Every finite subgroup is the kernel of an isogeny, with explicit formulas.

## Quotients by finite subgroups

Let $G$ be a finite subgroup of $E(\overline{K})$. To get a function that is constant on the cosets $P + G$, add up the values of $x$ over the coset:
$$ X(P) = x(P) + \sum_{T \in G,\ T \neq O} \bigl(x(P + T) - x(T)\bigr) . $$ {#eq:isog-velu-sum}
The constants $x(T)$ make its expansion near $O$ begin like that of $x$. The addition formulas turn it into a rational function of $x(P)$, which gives the next theorem of Vélu [@velu1971].

::: theorem thm:isog-velu (Vélu's formulas)
Let $E$ be the curve @eq:isog-curve and $G$ a finite subgroup of $E(\overline{K})$. Let $S$ contain one point from each pair $\{Q, -Q\}$ with $Q \in G$, $Q \neq O$. For $Q = (x_Q, y_Q) \in S$ put
$$ g_Q = f'(x_Q) , \qquad v_Q = \begin{cases} g_Q & \text{if } 2Q = O , \\ 2g_Q & \text{otherwise} , \end{cases} \qquad u_Q = 4f(x_Q) , $$
and let $v = \sum_{Q \in S} v_Q$ and $w = \sum_{Q \in S}(u_Q + x_Qv_Q)$. Then
$$ E' : \ y^2 = x^3 + a_2x^2 + (a_4 - 5v)x + (a_6 - 4a_2v - 7w) $$ {#eq:isog-velu-curve}
is an elliptic curve, and $\phi(x, y) = (X, \ y\,X')$, where $X'$ is the derivative of
$$ X = x + \sum_{Q \in S}\Bigl(\frac{v_Q}{x - x_Q} + \frac{u_Q}{(x - x_Q)^2}\Bigr) , $$ {#eq:isog-velu-map}
is a separable isogeny $E \to E'$ with kernel $G$ and degree $\#G$. If $\prod_{Q \in S}(x - x_Q)$ has coefficients in $K$, then $E'$ and $\phi$ are defined over $K$.
:::

We do not prove the theorem; see [@velu1971] or [@washington2008, Section 12.3]. In outline, @eq:isog-velu-map equals @eq:isog-velu-sum, so it is constant on cosets of $G$, with poles at the points of $G$. @exr:isog-velu1971 does the case of order 2. The formulas for $v$ and $w$ together are **Vélu's formulas**, and $E'$ is written $E/G$.

The degree can be read off @eq:isog-velu-map. If $t$ points of $G$ have order 2 and $\#G = 1 + t + 2m$, the denominator of $X$ has degree $t + 2m$ and the numerator one more. They are coprime, since $v_Q = f'(x_Q) \neq 0$ when $2Q = O$ and $u_Q = 4y_Q^2 \neq 0$ otherwise. Since the second coordinate is $y\,X'$, we have $s = X'$ and $c_\phi = 1$ in @lem:isog-differential. Let $K$ be perfect, or let the points of $G$ have coordinates separable over $K$. Then the condition on $K$ holds when every automorphism of $\overline{K}$ over $K$ maps $G$ to itself.

::: algorithm alg:isog-velu (Vélu's formulas)
Input: $a_2, a_4, a_6$; the first coordinates $x_Q$ of a set $S$ as in @thm:isog-velu, each marked as of order 2 or not.
1. $v \gets 0$; $w \gets 0$
2. for each $x_Q$:
3. | $g \gets 3x_Q^2 + 2a_2x_Q + a_4$; $v_Q \gets g$ if of order 2, else $2g$; $u_Q \gets 4f(x_Q)$
4. | $v \gets v + v_Q$; $w \gets w + u_Q + x_Qv_Q$
5. return $a_2$, $a_4 - 5v$, $a_6 - 4a_2v - 7w$
:::

The package `examples/T4/isogeny` works over $\mathbb{Q}$ and $\mathbb{F}_p$. A kernel is a list of first coordinates with a flag for order 2.

```go file=examples/T4/isogeny/velu.go region=velu
// Velu returns the curve E/G: with v = sum v_Q and w = sum (u_Q + x_Q v_Q),
// it is y^2 = x^3 + a2 x^2 + (a4 - 5v) x + (a6 - 4 a2 v - 7w).
func Velu[E any](c *ellcurve.Curve[E], k Kernel[E]) (*ellcurve.Curve[E], error) {
    F := c.F
    if !F.Equal(c.A1, F.Zero()) || !F.Equal(c.A3, F.Zero()) {
        return nil, ErrForm
    }
    vs, us := terms(c, k)
    v, w := F.Zero(), F.Zero()
    for i := range vs {
        v = F.Add(v, vs[i])
        w = F.Add(w, F.Add(us[i], F.Mul(k.X[i], vs[i])))
    }
    A4 := F.Sub(c.A4, F.Mul(F.Int(5), v))
    A6 := F.Sub(F.Sub(c.A6, F.Mul(F.Mul(F.Int(4), c.A2), v)), F.Mul(F.Int(7), w))
    return ellcurve.New(F, F.Zero(), c.A2, F.Zero(), A4, A6), nil
}

```

## Examples

For $y^2 = x^3 - x$ and $G = \{O, (0, 0)\}$ we have $g = f'(0) = -1$, $v = -1$, $u = 0$ and $w = 0$. So $E'$ is $y^2 = x^3 + 4x$, and $X = x - 1/x$ is the map of @fig:isog-opening. With $(1, 0)$ instead, $v = f'(1) = 2$ and $w = 2$, which gives $y^2 = x^3 - 11x - 14$. With $(-1, 0)$ we get $y^2 = x^3 - 11x + 14$. These are the curves of @fig:isog-kernel, and `TestTwoIsogenyX3MinusX` checks all three.

The 2-isogeny of Chapter 4 is a case of Vélu's formulas, after a shift of $x$.

::: proposition prop:isog-two-isogeny (The 2-isogeny of Chapter 4)
Let $E : y^2 = x^3 + ax^2 + bx$ with $b(a^2 - 4b) \neq 0$, and $T = (0, 0)$. Vélu's formulas for $\{O, T\}$ give $y^2 = (x + a)(x^2 - 4b)$, and the shift $x \mapsto x - a$ takes it to $\bar{E}$. The map $\phi$ of @prop:mord-two-isogeny is Vélu's isogeny followed by this shift. It is a separable isogeny of degree 2 with kernel $\{O, T\}$.
:::

::: proof
Here $g = f'(0) = b$, so $v = b$, $u = 0$ and $w = 0$. Then $a_4 - 5v = -4b$ and $a_6 - 4a_2v - 7w = -4ab$, which gives $y^2 = x^3 + ax^2 - 4bx - 4ab = (x + a)(x^2 - 4b)$. The shift $x \mapsto x - a$ turns this cubic into $x(x^2 - 2ax + a^2 - 4b)$, the cubic of $\bar{E}$. Vélu's map has $X = x + b/x$. The map of Chapter 4 has first coordinate
$$ \frac{y^2}{x^2} = \frac{x^2 + ax + b}{x} = X + a , $$
and second coordinate $y(x^2 - b)/x^2 = y\,X'$. So it is Vélu's isogeny followed by the shift, and @thm:isog-velu gives its degree and kernel.
:::

On $y^2 = x^3 + 1$ we have $\psi_3 = 3x(x^3 + 4)$, and $x_Q = 0$ gives $G = \{O, (0, 1), (0, -1)\}$. Here $g = 0$, $v = 0$, $u = 4$ and $w = 4$. So $E'$ is $y^2 = x^3 - 27$, with
$$ \phi(x, y) = \Bigl(x + \frac{4}{x^2}, \ y\Bigl(1 - \frac{8}{x^3}\Bigr)\Bigr) . $$
The rational torsion of $E$ is cyclic of order 6, generated by $P = (2, 3)$, with $2P = (0, 1)$, $3P = (-1, 0)$ and $4P = (0, -1)$. The coset $P + G = \{(2, 3), (-1, 0), (2, -3)\}$ goes to the point $(3, 0)$ of order 2 on $E'$ (@fig:isog-velu).

::: figure fig:isog-velu {fig=t4-isog-velu width=0.95}
The 3-isogeny from $y^2 = x^3 + 1$ (left) to $y^2 = x^3 - 27$ (right), with kernel $G = \{O, (0, 1), (0, -1)\}$. The two open circles are the points of $G$ other than $O$; they go to $O'$. The three filled dots are the coset $\{(2, 3), (-1, 0), (2, -3)\}$, and the three arrows take them to the single point $(3, 0)$.
:::

Over a finite field the points of $G$ need not be rational. Take $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, with 9 points. Modulo 5,
$$ \psi_3 = 3(x - 1)(x - 2)(x^2 + 3x + 4) , $$
and the quadratic factor has discriminant $9 - 16 \equiv 3$, a nonsquare, so its roots lie in $\mathbb{F}_{25}$. Two subgroups of order 3 are defined over $\mathbb{F}_5$.

1. For $x_Q = 2$ the points $(2, \pm1)$ are rational. Here $v = 1$ and $w = 1$, so $E'$ is $y^2 = x^3 + x + 4$, with 9 points. The image of $E(\mathbb{F}_5)$ has $9/3 = 3$ points.
2. For $x_Q = 1$ we need $y^2 = 3$, which has no root in $\mathbb{F}_5$. The subgroup is still defined over $\mathbb{F}_5$. Here $v = 3$ and $w = 0$, so $E'$ is $E$ itself. Vélu's isogeny is an endomorphism of degree 3, and it is a bijection on $E(\mathbb{F}_5)$.

Section 9.5 finds both maps inside the endomorphism ring of $E$.

## The graph of 2-isogenies

Over $\mathbb{F}_p$ a curve $y^2 = f(x)$ has one 2-isogeny over $\mathbb{F}_p$ for each root of $f$ in $\mathbb{F}_p$. Joining $j(E)$ to $j(E/G)$ for each of them gives a graph on the j-invariants.

::: algorithm alg:isog-graph (The component of a curve in the 2-isogeny graph)
Input: a curve $E$ over $\mathbb{F}_p$, $p$ an odd prime.
1. mark $j(E)$; put $E$ in a queue
2. while the queue is not empty:
3. | take a curve $C$ from the queue
4. | for each root $e \in \mathbb{F}_p$ of the cubic of $C$:
5. | | $C' \gets$ @alg:isog-velu for $\{O, (e, 0)\}$; add the edge from $j(C)$ to $j(C')$
6. | | if $j(C')$ is not marked: mark it, and put $C'$ in the queue
7. return the marked vertices and the edges
:::

For $y^2 = x^3 + 2x + 3$ over $\mathbb{F}_{101}$, with 96 points, the cubic has the single root $100$. The function `TwoGraph` finds 12 vertices (@fig:isog-graph). Each edge is found from both ends, as @sec:isog-dual predicts. Every curve found has 96 points, by @exr:isog-isogenous-count.

::: figure fig:isog-graph {fig=t4-isog-graph width=0.85}
The component of $y^2 = x^3 + 2x + 3$ in the graph of 2-isogenies over $\mathbb{F}_{101}$, with 12 vertices labelled by j-invariants. The top three, 28, 30 and 65, form a triangle. Below them hang 27, 98 and 60, one under each, and below those hang the six leaves 45, 68, 22, 74, 39 and 62, two under each. The curve $y^2 = x^3 + 2x + 3$ is the leaf 74.
:::

A graph of this shape is a *volcano*: a cycle at the top, the crater, with trees below it. The depth and the size of the crater come from the endomorphism rings of the curves, which we do not treat. Here the trace is $a = 6$, and $a^2 - 4p = -368 = -16 \cdot 23$.

::: check chk:isog-velu
1. Apply @alg:isog-velu to $y^2 = x^3 + x$ and $G = \{O, (0, 0)\}$. Which curve do you get?
2. In @thm:isog-velu with $G = E[2]$, what is $\deg \phi$, and how does $\phi$ compare with $[2]$?
3. Why does a curve over $\mathbb{F}_p$ with $\#E(\mathbb{F}_p)$ odd have no 2-isogeny defined over $\mathbb{F}_p$ of the kind found by @alg:isog-graph?
:::
