---
title: Fubini's theorem on a box
---

To find the volume of a loaf of bread, cut it into thin slices and add the areas of the slices, each times its thickness. @fig:mult-fubini-slices shows this for the solid under a graph over a rectangle. The slice at a fixed $x$ is the region under the curve $y \mapsto f(x, y)$, so its area is the integral $A(x) = \int_c^d f(x, y) \, dy$ in one variable. The volume should be $\int_a^b A(x) \, dx$, again an integral in one variable. Fubini's theorem says that this is right.

::: figure fig:mult-fubini-slices {fig=n2-fubini-slices width=0.95}
(a) The solid under the graph of $f(x, y) = 1.2 + 0.4x - 0.6y^2$ over $[0, 2] \times [0, 1]$, with its slice at $x = 1.2$. (b) The area of the slice at $x$ is $A(x) = \int_0^1 f(x, y) \, dy = 1 + 0.4x$. The volume of the solid is $\int_0^2 A(x) \, dx = 2.8$, the area under the line in (b).
:::

We write a point of $\mathbb{R}^{m+k}$ as $(\mathbf{x}, \mathbf{y})$ with $\mathbf{x}$ in $\mathbb{R}^m$ and $\mathbf{y}$ in $\mathbb{R}^k$. If $A$ is a box in $\mathbb{R}^m$ and $B$ is a box in $\mathbb{R}^k$, then $A \times B$ is a box in $\mathbb{R}^{m+k}$, and $v(A \times B) = v(A) \, v(B)$. A partition $P_A$ of $A$ and a partition $P_B$ of $B$ together form a partition $P$ of $A \times B$. Its sub-boxes are the products $S \times T$ of a sub-box $S$ of $P_A$ and a sub-box $T$ of $P_B$. Each partition of $A \times B$ is of this form.

::: theorem thm:fubini-box (Fubini's theorem on a box)
Let $A \subseteq \mathbb{R}^m$ and $B \subseteq \mathbb{R}^k$ be boxes, and let $f \colon A \times B \to \mathbb{R}$ be integrable. Suppose that for each $\mathbf{x}$ in $A$ the function $\mathbf{y} \mapsto f(\mathbf{x}, \mathbf{y})$ is integrable on $B$, and let
$$ F(\mathbf{x}) = \int_B f(\mathbf{x}, \mathbf{y}) \, d\mathbf{y} . $$
Then $F$ is integrable on $A$, and
$$ \int_{A \times B} f = \int_A F = \int_A \Big( \int_B f(\mathbf{x}, \mathbf{y}) \, d\mathbf{y} \Big) d\mathbf{x} . $$ {#eq:mult-fubini}
If $f$ is continuous, the hypotheses hold, $F$ is continuous, and the same holds with the roles of $\mathbf{x}$ and $\mathbf{y}$ exchanged:
$$ \int_A \Big( \int_B f(\mathbf{x}, \mathbf{y}) \, d\mathbf{y} \Big) d\mathbf{x} = \int_B \Big( \int_A f(\mathbf{x}, \mathbf{y}) \, d\mathbf{x} \Big) d\mathbf{y} . $$
:::

::: proof
Let $P$ be a partition of $A \times B$ formed by $P_A$ and $P_B$. Fix a sub-box $S$ of $P_A$ and a point $\mathbf{x}$ in $S$. For each sub-box $T$ of $P_B$ and each $\mathbf{y}$ in $T$, the point $(\mathbf{x}, \mathbf{y})$ lies in $S \times T$, so $f(\mathbf{x}, \mathbf{y}) \ge m_{S \times T}(f)$. Hence the infimum of $\mathbf{y} \mapsto f(\mathbf{x}, \mathbf{y})$ on $T$ is at least $m_{S \times T}(f)$, and
$$ F(\mathbf{x}) \ge L\big(f(\mathbf{x}, \cdot), P_B\big) \ge \sum_T m_{S \times T}(f) \, v(T) . $$
The right side does not depend on $\mathbf{x}$, so it is also a lower bound for $m_S(F)$. Multiply by $v(S)$ and add over $S$:
$$ L(F, P_A) = \sum_S m_S(F) \, v(S) \ge \sum_S \sum_T m_{S \times T}(f) \, v(S) \, v(T) = L(f, P) . $$
In the same way $U(F, P_A) \le U(f, P)$. Together,
$$ L(f, P) \le L(F, P_A) \le U(F, P_A) \le U(f, P) . $$ {#eq:mult-fubini-chain}
Since $f$ is integrable, for each $\varepsilon > 0$ there is a partition $P$ with $U(f, P) - L(f, P) < \varepsilon$, and then $U(F, P_A) - L(F, P_A) < \varepsilon$. So $F$ is integrable by @prop:mult-riemann-criterion. Both $\int_A F$ and $\int_{A \times B} f$ lie between $L(f, P)$ and $U(f, P)$, so they differ by less than $\varepsilon$, and they are equal.

Now let $f$ be continuous. Then $f$ is integrable on $A \times B$, and each function $\mathbf{y} \mapsto f(\mathbf{x}, \mathbf{y})$ is continuous on $B$, so it is integrable, by @thm:continuous-integrable-box. By @thm:uniform-continuity-rn, for each $\varepsilon > 0$ there is a $\delta > 0$ with $|f(\mathbf{x}, \mathbf{y}) - f(\mathbf{x}', \mathbf{y})| < \varepsilon$ when $\lVert \mathbf{x} - \mathbf{x}' \rVert < \delta$, since the two points are at the distance $\lVert \mathbf{x} - \mathbf{x}' \rVert$. Then $|F(\mathbf{x}) - F(\mathbf{x}')| \le \varepsilon \, v(B)$ by @thm:mult-integral-properties, so $F$ is continuous. The proof for the other order is the same, with the roles of $\mathbf{x}$ and $\mathbf{y}$ exchanged.
:::

::: lean thm:fubini-box
:::

The integrals on the right of @eq:mult-fubini are **iterated integrals**. We often drop the brackets and write $\int_a^b \int_c^d f(x, y) \, dy \, dx$; the inner integral belongs to the inner pair $\int_c^d \dots dy$. Applied again and again, the theorem reduces each integral of a continuous function over a box to $n$ integrals in one variable.

::: corollary cor:mult-iterated (Iterated integrals) {lean="none: the statement has n nested integrals, and this library states Fubini's theorem only for a box split into two factors"}
Let $f$ be continuous on $Q = [a_1, b_1] \times \dots \times [a_n, b_n]$. Then
$$ \int_Q f = \int_{a_1}^{b_1} \Big( \int_{a_2}^{b_2} \cdots \Big( \int_{a_n}^{b_n} f(x_1, \dots, x_n) \, dx_n \Big) \cdots dx_2 \Big) dx_1 , $$
and the $n$ integrals can be taken in any order.
:::

::: proof
By induction on $n$. For $n = 1$ there is nothing to prove. For $n \ge 2$, apply @thm:fubini-box with $\mathbf{x} = (x_1, \dots, x_{n-1})$ and $y = x_n$. The function $F(\mathbf{x}) = \int_{a_n}^{b_n} f(\mathbf{x}, x_n) \, dx_n$ is continuous on a box in $\mathbb{R}^{n-1}$, so the induction hypothesis applies to it. A box, its partitions and its volume do not change when we list the coordinates in another order, so the same argument works for each order.
:::

::: example ex:mult-fubini-exp (The order changes the work)
Let us compute $\iint_Q x e^{xy} \, dA$ over $Q = [0, 2] \times [0, 1]$. With $y$ inside, the inner integral is easy, because $x$ is a constant factor:
$$ \int_0^1 x e^{xy} \, dy = \big[ e^{xy} \big]_{y=0}^{y=1} = e^x - 1 , \qquad \int_0^2 (e^x - 1) \, dx = e^2 - 3 \approx 4.389 . $$
With $x$ inside, the inner integral needs integration by parts, and it gives $\frac{2e^{2y}}{y} - \frac{e^{2y} - 1}{y^2}$ for $y > 0$. This is the derivative of $(e^{2y} - 1)/y$, so the outer integral is $(e^2 - 1) - 2 = e^2 - 3$, the limit at $y = 0$ being 2. Both orders give the same number, as the theorem says, but one order is much shorter.
:::

::: example ex:mult-product (Products)
If $f(x, y) = g(x) h(y)$ with $g$ continuous on $[a, b]$ and $h$ continuous on $[c, d]$, then $g(x)$ is a constant factor in the inner integral, and
$$ \iint_{[a,b] \times [c,d]} g(x) h(y) \, dA = \int_a^b g(x) \Big( \int_c^d h(y) \, dy \Big) dx = \Big( \int_a^b g \Big) \Big( \int_c^d h \Big) . $$
So $\iint_{[0,1]^2} e^{x+y} \, dA = \big( \int_0^1 e^x \, dx \big)^2 = (e - 1)^2$, the value used in @ex:mult-midpoint-sum.
:::

::: pitfall pit:mult-fubini-unbounded
The theorem needs a bounded integrable function, and without it the two iterated integrals can differ. Let
$$ f(x, y) = \frac{x^2 - y^2}{(x^2 + y^2)^2} $$
on the unit square without the origin. The derivative of $y/(x^2 + y^2)$ in $y$ is $f(x, y)$, so for $x > 0$
$$ \int_0^1 f(x, y) \, dy = \frac{1}{1 + x^2} , \qquad \int_0^1 \frac{dx}{1 + x^2} = \arctan 1 = \frac{\pi}{4} . $$
But $f(y, x) = -f(x, y)$, so in the other order the same computation gives $-\pi/4$. @fig:mult-fubini-failure shows why. The function is positive below the diagonal and negative above it, and near the origin it takes huge values of both signs: $f(x, 0) = 1/x^2$. It is not bounded, so it is not integrable on the square, and the theorem says nothing.
:::

::: figure fig:mult-fubini-failure {fig=n2-fubini-failure width=0.95}
(a) The level curves $f = \pm 1, \pm 2, \pm 4, \pm 8$ of $f(x, y) = (x^2 - y^2)/(x^2 + y^2)^2$ in the unit square. They are loops through the origin, and $f$ is unbounded near it. (b) The inner integrals: $\int_0^1 f(t, y) \, dy = 1/(1 + t^2)$ and $\int_0^1 f(x, t) \, dx = -1/(1 + t^2)$. Their integrals over $[0, 1]$ are $\pi/4$ and $-\pi/4$.
:::

::: check chk:mult-fubini
1. Compute $\iint_{[0,1] \times [1,2]} (x^2 + y) \, dA$ in both orders.
2. Compute $\iiint_{[0,1]^3} xyz \, dV$ and $\iiint_{[0,1]^3} (x + yz) \, dV$.
:::
