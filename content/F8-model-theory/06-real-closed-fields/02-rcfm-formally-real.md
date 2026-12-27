---
title: Fields that have an order
---

The real numbers have one order. Other fields have none, one or many. This section finds a test that does not mention the order: a field has an order if and only if $-1$ is not a sum of squares. The proof also tells us which elements are positive in each order.

## Orders and cones

An *order* of a field $K$ is a linear order $<$ on $K$ with the axioms of an [[ordered-field|ordered field]] of N1 (@def:reals-ordered-field): from $x < y$ follows $x + z < y + z$, and from $0 < x$ and $0 < y$ follows $0 < xy$. The rules of @prop:reals-order-rules use only these axioms, so they hold in each ordered field. In particular $x^2 \geq 0$ for each $x$, and so a sum of squares is $\geq 0$. Since $-1 < 0$, the element $-1$ is not a sum of squares. Also $1 + 1 + \dots + 1 > 0$, so an ordered field has characteristic $0$.

::: definition def:rcfm-formally-real (Formally real field)
A field $K$ is **formally real** if $-1$ is not a sum of squares in $K$.
:::

So a field with an order is formally real. The fields $\mathbb{Q}$ and $\mathbb{R}$ are formally real. The field $\mathbb{C}$ is not, since $-1 = i^2$. A finite field is not, because its characteristic is a prime and $-1 = 1 + \dots + 1$ is a sum of squares $1^2$.

To prove the converse we must build an order from nothing. We first build the set of elements $\geq 0$, step by step. A *cone* of a field $K$ is a subset $P \subseteq K$ with these properties.

1. $P + P \subseteq P$ and $P P \subseteq P$.
2. $x^2 \in P$ for each $x \in K$.
3. $-1 \notin P$.

If $K$ is formally real, then the set of all sums of squares is a cone, and it is contained in every cone. If $<$ is an order of $K$, then the set $\{x : x \geq 0\}$ is a cone.

::: lemma lem:rcfm-cone-step (One more element)
Let $P$ be a cone of a field $K$, and let $a \in K$ with $a \notin P$. Then $P - aP = \{x - ay : x, y \in P\}$ is a cone. It contains $P$ and $-a$.
:::

::: proof
Take $y = 0$ to see $P \subseteq P - aP$, and take $x = 0$, $y = 1$ to see $-a \in P - aP$. Here $1 = 1^2 \in P$. Squares lie in $P$, so they lie in $P - aP$. The sum of $x - ay$ and $x' - ay'$ is $(x + x') - a(y + y')$. The product is
$$ (x - ay)(x' - ay') = (x x' + a^2 y y') - a (x y' + x' y) , $$
and $a^2 y y' \in P$, since $a^2 \in P$. So $P - aP$ is closed under sums and products.

It remains to show $-1 \notin P - aP$. Suppose that $-1 = x - ay$ with $x, y \in P$. If $y = 0$, then $-1 = x \in P$, which is false. If $y \neq 0$, then $ay = x + 1$, and so
$$ a = (x + 1) \, y \, \left(\frac{1}{y}\right)^2 . $$
Each factor lies in $P$, so $a \in P$, against the hypothesis. This step divides by $y$, so it uses that $K$ is a field.
:::

::: lemma lem:rcfm-maximal-cone (Maximal cones are orders)
Let $P_0$ be a cone of a field $K$. Then there is an order $<$ of $K$ such that $x \geq 0$ for each $x \in P_0$.
:::

::: proof
Let $\mathcal{C}$ be the set of the cones that contain $P_0$, ordered by inclusion. The union of a nonempty chain in $\mathcal{C}$ is again a cone, since each of the three properties concerns at most two elements at a time. So each chain has an upper bound, and by Zorn's lemma (@thm:cho-zorn) there is a maximal $P \in \mathcal{C}$.

Let $a \in K$. If $a \notin P$, then $P - aP$ is a cone in $\mathcal{C}$ by @lem:rcfm-cone-step, so it equals $P$ by maximality, and $-a \in P$. Thus $a \in P$ or $-a \in P$. If both hold and $a \neq 0$, then $-1 = (-a) \cdot a \cdot (1/a)^2 \in P$, which is false. So $P \cap (-P) = \{0\}$.

Define $x < y$ if $y - x \in P$ and $y \neq x$. This is a linear order by the last paragraph, and it satisfies $x < y \Rightarrow x + z < y + z$. If $0 < x$ and $0 < y$, then $xy \in P$, and $xy \neq 0$ in a field. So $<$ is an order, and its elements $\geq 0$ form the set $P \supseteq P_0$.
:::

## The theorem of Artin and Schreier

::: theorem thm:rcfm-orderable (Artin and Schreier)
A field has an order if and only if it is formally real.
:::

::: proof
An ordered field is formally real, as shown at the start. Conversely, if $K$ is formally real, the sums of squares form a cone, and @lem:rcfm-maximal-cone gives an order.
:::

The same lemmas tell us which elements are $\geq 0$ in every order.

::: corollary cor:rcfm-positive (Sums of squares are the totally positive elements)
Let $K$ be a field of characteristic different from $2$, and let $a \in K$. Then $a$ is a sum of squares in $K$ if and only if $a \geq 0$ in each order of $K$.
:::

::: proof
A sum of squares is $\geq 0$ in each order. For the converse we take two cases.

Suppose first that $K$ is not formally real. Then $K$ has no order, and we must show that $a$ is a sum of squares. Write $-1 = s_1^2 + \dots + s_k^2$. Since $2 \neq 0$ in $K$,
$$ a = \left(\frac{a + 1}{2}\right)^2 - \left(\frac{a - 1}{2}\right)^2 = \left(\frac{a + 1}{2}\right)^2 + \sum_{j=1}^{k} \left(\frac{s_j (a - 1)}{2}\right)^2 . $$

Suppose now that $K$ is formally real, and that $a$ is not a sum of squares. Let $S$ be the cone of sums of squares. Then $a \notin S$, so $S - aS$ is a cone that contains $-a$, by @lem:rcfm-cone-step. By @lem:rcfm-maximal-cone some order has $-a \geq 0$. Since $0 = 0^2$ is a sum of squares, $a \neq 0$, and so $a < 0$ in this order.
:::

The hypothesis on the characteristic cannot be dropped. In the field $\mathbb{F}_2(t)$ of rational functions over the field with two elements, $-1 = 1 = 1^2$, so there is no order, and the condition on $a$ holds for all $a$. But a sum of squares is a square, since $u^2 + v^2 = (u + v)^2$ in characteristic $2$. The element $t$ is not a square, so it is not a sum of squares.

## Two examples

::: example ex:rcfm-two-orders (The two orders of the field with the square root of 2)
Let $K = \mathbb{Q}(\sqrt{2}) = \{u + v \sqrt{2} : u, v \in \mathbb{Q}\}$. The field $\mathbb{Q}$ has exactly one order (@exr:rcfm-orders-q), so each order of $K$ extends the usual order of $\mathbb{Q}$.

The field $K$ lies in $\mathbb{R}$, and the order of $\mathbb{R}$ gives an order $<_1$ with $\sqrt{2} >_1 0$. The map $\sigma(u + v \sqrt{2}) = u - v \sqrt{2}$ is an automorphism of $K$. So $x <_2 y$ if $\sigma(x) < \sigma(y)$ in $\mathbb{R}$ is a second order, and in it $\sqrt{2} <_2 0$.

There are no other orders. Let $<$ be an order of $K$ with $\sqrt{2} > 0$. For a rational $r \geq 0$ we have $r < \sqrt{2}$ if and only if $r^2 < 2$, since $x \mapsto x^2$ is increasing on the elements $\geq 0$. So the rationals below $\sqrt{2}$ are the same for $<$ and for $<_1$. Now let $v > 0$. Then $u + v \sqrt{2} > 0$ if and only if $\sqrt{2} > -u / v$, and this depends only on the rationals below $\sqrt{2}$. The case $v < 0$ is the same with $-\sqrt{2}$. So $<$ and $<_1$ have the same positive elements. In the same way each order with $\sqrt{2} < 0$ is $<_2$.
:::

@fig:rcfm-orders shows the two orders as two lines.

::: figure fig:rcfm-orders {fig=f8-rcfm-orders width=0.9}
Six elements of $\mathbb{Q}(\sqrt{2})$ on two lines. On the upper line each element $u + v \sqrt{2}$ stands at the real number $u + 1.414 v$, on the lower line at $u - 1.414 v$. The element $1 - \sqrt{2}$ is negative in the first order and positive in the second. The picture shows only a bounded part of each line.
:::

The second example is an order in which some elements are larger than all real numbers.

::: example ex:rcfm-infinite (An infinitely large element)
Let $K = \mathbb{R}(t)$, the field of rational functions in one variable. Call a polynomial $f \neq 0$ *positive* if its leading coefficient is $> 0$. The product of two positive polynomials is positive. So is their sum: if the degrees differ, the leading coefficient of the sum is that of the larger degree, and otherwise it is the sum of the two leading coefficients.

Call a rational function $f / g$ positive if $fg$ is positive. This does not depend on the choice of $f$ and $g$. If $f/g = f_1/g_1$, then $f_1 g = f g_1$, and so $f_1 g_1 \cdot g^2 = f g \cdot g_1^2$. The squares $g^2$ and $g_1^2$ are positive, and the leading coefficient of a product is the product of the leading coefficients. So $f_1 g_1$ is positive if and only if $f g$ is positive. For sums, $(f/g + h/k) \cdot (gk)^2 = fg \, k^2 + hk \, g^2$ is positive if $fg$ and $hk$ are. For products, $fh \cdot gk = fg \cdot hk$. Each element $\neq 0$ is positive or has a positive negative, and not both. So the positive elements define an order.

For each real $r$ the polynomial $t - r$ has the leading coefficient $1$, so $t > r$. Thus $t$ lies above all real numbers, and $1/t$ is positive but smaller than every positive real number.
:::

@fig:rcfm-infinite shows this order on a line.

::: figure fig:rcfm-infinite {fig=f8-rcfm-infinite width=0.9}
The order of $\mathbb{R}(t)$ of @ex:rcfm-infinite. The real numbers form the left part of the line, with $1/t$ above $0$ and below every positive real. The elements $t$, $t + 1$, $2t$ and $t^2$ lie to the right of all real numbers. The gap between the two parts contains no real number, and the picture shows it shorter than it is.
:::

So $\mathbb{R}(t)$ is an ordered field that contains $\mathbb{R}$ and is not archimedean: the integers are bounded by $t$. The completeness axiom of N1 fails in it. The set $\mathbb{N}$ is bounded by $t$, but if $s$ is an upper bound, then so is $s - 1$, since $n + 1 \leq s$ for each $n$. So there is no least upper bound. Its real closure (Section 6.5) is a field that Tarski's theorem covers.

::: check chk:rcfm-formally-real

1. Show that a field with an order has characteristic $0$, and that $\mathbb{Q}(i)$ has no order.
2. Write $-1$ as a sum of squares in $\mathbb{F}_7$, and $3$ as a sum of squares in $\mathbb{Q}$.
3. In $\mathbb{R}(t)$ with the order of @ex:rcfm-infinite, compare $t^2$ with $1000 t$, and $t - 1/t$ with $t$. Find an element that is above all real numbers and below $t$.
:::
