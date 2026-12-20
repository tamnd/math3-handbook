---
title: Vélu's formulas
---

An isogeny has a finite kernel. Conversely, every finite subgroup is a kernel, and there are explicit formulas for the isogeny and the new curve.

## Quotients by finite subgroups

Let $G$ be a finite subgroup of $E(\overline{K})$. One way to build a function of $P$ that is constant on the cosets $P + G$ is to add up the values of $x$ over the coset. So consider
$$ X(P) = x(P) + \sum_{T \in G,\ T \neq O} \bigl(x(P + T) - x(T)\bigr) . $$ {#eq:isog-velu-sum}
It is constant on cosets of $G$, and the constants $x(T)$ make its expansion near $O$ begin like that of $x$. The addition formulas turn each $x(P + T) + x(P - T)$ into a rational function of $x(P)$. The result is the next theorem, due to Vélu [@velu1971].

::: theorem thm:isog-velu (Vélu's formulas)
Let $E$ be the curve @eq:isog-curve and $G$ a finite subgroup of $E(\overline{K})$. Let $S$ contain one point from each pair $\{Q, -Q\}$ with $Q \in G$, $Q \neq O$. For $Q = (x_Q, y_Q) \in S$ put
$$ g_Q = f'(x_Q) , \qquad v_Q = \begin{cases} g_Q & \text{if } 2Q = O , \\ 2g_Q & \text{otherwise} , \end{cases} \qquad u_Q = 4f(x_Q) , $$
and let $v = \sum_{Q \in S} v_Q$ and $w = \sum_{Q \in S}(u_Q + x_Qv_Q)$. Then
$$ E' : \ y^2 = x^3 + a_2x^2 + (a_4 - 5v)x + (a_6 - 4a_2v - 7w) $$ {#eq:isog-velu-curve}
is an elliptic curve, and $\phi(x, y) = (X, \ y\,X')$, where $X'$ is the derivative of
$$ X = x + \sum_{Q \in S}\Bigl(\frac{v_Q}{x - x_Q} + \frac{u_Q}{(x - x_Q)^2}\Bigr) , $$ {#eq:isog-velu-map}
is a separable isogeny $E \to E'$ with kernel $G$ and degree $\#G$. If $\prod_{Q \in S}(x - x_Q)$ has coefficients in $K$, then $E'$ and $\phi$ are defined over $K$.
:::

We do not prove the theorem; see [@velu1971] or [@washington2008, Section 12.3]. The plan of the proof is as follows. The function @eq:isog-velu-map equals @eq:isog-velu-sum, so it is constant on cosets of $G$, and its poles are the points of $G$. A similar sum gives the second coordinate. Expanding both near $O$ and comparing terms shows that they satisfy @eq:isog-velu-curve. @exr:isog-velu1971 carries this out for a subgroup of order 2. The formulas for $v$ and $w$ together are **Vélu's formulas**, and $E'$ is written $E/G$.

The degree can be read off @eq:isog-velu-map. Write $\#G = 1 + t + 2m$, where $t$ points of $G$ have order 2. The denominator of $X$ has degree $t + 2m$ and the numerator one more, and they are coprime, since $v_Q = f'(x_Q) \neq 0$ when $2Q = O$ and $u_Q = 4y_Q^2 \neq 0$ otherwise. Since the second coordinate is $y\,X'$, we have $s = X'$ and $c_\phi = 1$ in @lem:isog-differential. So Vélu's isogeny is separable, as the theorem says. The condition on $K$ holds when $G$ is mapped to itself by every automorphism of $\overline{K}$ over $K$, even when its points are not defined over $K$.

::: algorithm alg:isog-velu (Vélu's formulas)
Input: $a_2, a_4, a_6$; the first coordinates $x_Q$ of a set $S$ as in @thm:isog-velu, each marked as of order 2 or not.
1. $v \gets 0$; $w \gets 0$
2. for each $x_Q$:
3. | $g \gets 3x_Q^2 + 2a_2x_Q + a_4$; $v_Q \gets g$ if of order 2, else $2g$; $u_Q \gets 4f(x_Q)$
4. | $v \gets v + v_Q$; $w \gets w + u_Q + x_Qv_Q$
5. return $a_2$, $a_4 - 5v$, $a_6 - 4a_2v - 7w$
:::

The package `examples/T4/isogeny` works over $\mathbb{Q}$ and over $\mathbb{F}_p$ through the curves of `examples/T4/ellcurve`. A kernel is a list of first coordinates with a flag for order 2. `Apply` evaluates @eq:isog-velu-map and $Y = y\,X'$ at a point.

```go file=examples/T4/isogeny/velu.go region=velu
```

## Examples

For $y^2 = x^3 - x$ and $G = \{O, (0, 0)\}$ we have $g = f'(0) = -1$, $v = -1$, $u = 0$ and $w = 0$. So $E'$ is $y^2 = x^3 + 4x$, and $X = x - 1/x$ is the map of @fig:isog-opening. With $(1, 0)$ instead, $v = f'(1) = 2$ and $w = 2$, which gives $y^2 = x^3 - 11x - 14$. With $(-1, 0)$ we get $y^2 = x^3 - 11x + 14$. These are the curves of @fig:isog-kernel. The test `TestTwoIsogenyX3MinusX` checks all three over $\mathbb{Q}$ and over $\mathbb{F}_{11}$.

The 2-isogeny of Chapter 4 is a case of Vélu's formulas, after a shift of $x$.

::: proposition prop:isog-two-isogeny (The 2-isogeny of Chapter 4)
Let $E : y^2 = x^3 + ax^2 + bx$ with $b(a^2 - 4b) \neq 0$, and $T = (0, 0)$. Vélu's formulas for $\{O, T\}$ give $y^2 = (x + a)(x^2 - 4b)$, and the shift $x \mapsto x - a$ takes it to $\bar{E}$. The map $\phi$ of @prop:mord-two-isogeny is Vélu's isogeny followed by this shift. It is a separable isogeny of degree 2 with kernel $\{O, T\}$.
:::

::: proof
Here $g = f'(0) = b$, so $v = b$, $u = 0$ and $w = 0$. Then $a_4 - 5v = -4b$ and $a_6 - 4a_2v - 7w = -4ab$, which gives $y^2 = x^3 + ax^2 - 4bx - 4ab = (x + a)(x^2 - 4b)$. Replacing $x$ by $x - a$ gives $x(x^2 - 2ax + a^2 - 4b)$, the cubic of $\bar{E}$. Vélu's map has $X = x + b/x$. The map of Chapter 4 has first coordinate
$$ \frac{y^2}{x^2} = \frac{x^2 + ax + b}{x} = X + a , $$
and second coordinate $y(x^2 - b)/x^2 = y\,X'$. So it is Vélu's isogeny followed by the shift, which is an isomorphism. Its degree is 2 and its kernel is $\{O, T\}$ by @thm:isog-velu.
:::

The test `TestTwoIsogenyChapter4` checks the case $a = 1$, $b = 1$ of @exr:isog-image-x3-x2-x.

On $y^2 = x^3 + 1$ the division polynomial is $\psi_3 = 3x(x^3 + 4)$, so $x_Q = 0$ gives the subgroup $G = \{O, (0, 1), (0, -1)\}$ of order 3. Here $g = 0$, $v = 0$, $u = 4$ and $w = 4$. So $E'$ is $y^2 = x^3 - 27$, with
$$ \phi(x, y) = \Bigl(x + \frac{4}{x^2}, \ y\Bigl(1 - \frac{8}{x^3}\Bigr)\Bigr) . $$
The rational torsion of $E$ is cyclic of order 6, generated by $P = (2, 3)$, with $2P = (0, 1)$, $3P = (-1, 0)$ and $4P = (0, -1)$. The coset $P + G = \{(2, 3), (-1, 0), (2, -3)\}$ goes to the point $(3, 0)$ of order 2 on $E'$ (@fig:isog-velu). The test `TestThreeIsogenyQ` checks the curve.

::: figure fig:isog-velu {fig=t4-isog-velu width=0.95}
The 3-isogeny $\phi(x, y) = (x + 4/x^2, \ y(1 - 8/x^3))$ from $y^2 = x^3 + 1$ (left) to $y^2 = x^3 - 27$ (right), with kernel $G = \{O, (0, 1), (0, -1)\}$. The two open circles are the points of $G$ other than $O$; they go to $O'$. The three filled dots are the coset $\{(2, 3), (-1, 0), (2, -3)\}$, and the three arrows take them to the single point $(3, 0)$.
:::

Over a finite field the subgroup need not consist of rational points. Take $y^2 = x^3 + x + 1$ over $\mathbb{F}_5$, with 9 points. Modulo 5,
$$ \psi_3 = 3(x - 1)(x - 2)(x^2 + 3x + 4) , $$
and the quadratic factor has discriminant $9 - 16 \equiv 3$, a nonsquare, so its roots lie in $\mathbb{F}_{25}$. Two subgroups of order 3 are defined over $\mathbb{F}_5$.

1. For $x_Q = 2$ the points $(2, \pm1)$ are rational. Here $v = 1$ and $w = 1$, so $E'$ is $y^2 = x^3 + x + 4$, with 9 points. The image of $E(\mathbb{F}_5)$ has $9/3 = 3$ points.
2. For $x_Q = 1$ we need $y^2 = 3$, which has no root in $\mathbb{F}_5$. The subgroup is still defined over $\mathbb{F}_5$. Here $v = 3$ and $w = 0$, so $E'$ is the curve $E$ itself. Vélu's isogeny is an endomorphism of degree 3, and it is a bijection on $E(\mathbb{F}_5)$.

Section 9.5 finds both maps inside the endomorphism ring of $E$. The test `TestThreeIsogenyFp` checks them, and the same subgroups over $\mathbb{F}_{101}$ of @exr:isog-velu-compute.

## The graph of 2-isogenies

Over $\mathbb{F}_p$ a curve $y^2 = f(x)$ has a 2-isogeny defined over $\mathbb{F}_p$ for each root of $f$ in $\mathbb{F}_p$, so 0, 1 or 3 of them. Joining $j(E)$ to $j(E/G)$ for each of these gives a graph on the j-invariants. Over $\mathbb{F}_p$ a j-invariant fixes a curve only up to a quadratic twist, so the graph forgets which twist we started from.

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

```go file=examples/T4/isogeny/graph.go region=graph
```

For $y^2 = x^3 + 2x + 3$ over $\mathbb{F}_{101}$, with $j = 74$ and 96 points, the cubic has the single root $100$. The algorithm finds 12 vertices (@fig:isog-graph). Three of them, 28, 30 and 65, form a triangle. Each of these has one more neighbour, and each of those has two leaves below it. Our curve is one of the leaves. Every edge is found from both ends, as the dual isogeny of @sec:isog-dual predicts. Isogenous curves over $\mathbb{F}_q$ have the same number of points (@exr:isog-isogenous-count), so every curve the algorithm builds has 96 points. The test `TestVolcano101` checks the vertices and the degrees.

::: figure fig:isog-graph {fig=t4-isog-graph width=0.85}
The component of $y^2 = x^3 + 2x + 3$ in the graph of 2-isogenies over $\mathbb{F}_{101}$, with its 12 vertices labelled by j-invariants. The top three, 28, 30 and 65, form a triangle. Below them hang 27, 98 and 60, one under each, and below those hang the six leaves 45, 68, 22, 74, 39 and 62, two under each. The curve $y^2 = x^3 + 2x + 3$ is the leaf 74.
:::

A graph of this shape is called a *volcano*: a cycle at the top, the crater, with trees hanging below it. The depth and the size of the crater come from the endomorphism rings of the curves, which we do not treat. Here the trace is $a = 6$, and $a^2 - 4p = -368 = -16 \cdot 23$. Isogeny graphs of this kind are the ground of the cryptography based on isogenies that C9 describes.

::: check chk:isog-velu
1. Apply @alg:isog-velu to $y^2 = x^3 + x$ and $G = \{O, (0, 0)\}$. Which curve do you get?
2. In @thm:isog-velu with $G = E[2]$, what is $\deg \phi$, and how does $\phi$ compare with $[2]$?
3. Why does a curve over $\mathbb{F}_p$ with $\#E(\mathbb{F}_p)$ odd have no 2-isogeny defined over $\mathbb{F}_p$ of the kind found by @alg:isog-graph?
:::
