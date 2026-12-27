---
title: Solutions
---

## Check yourself

::: answer chk:rcfm-opening
1. Division gives $x^2 - 2 = \tfrac{1}{2} x \cdot 2x - 2$, so the chain is $x^2 - 2$, $2x$, $2$. At $0$ the values are $-2, 0, 2$, and after the zero is removed there is $1$ change. At $2$ they are $2, 4, 2$, with no change. So there is $V(0) - V(2) = 1$ root in $(0, 2)$, namely $\sqrt{2}$.
2. No. Here $a = -3$ and $b = 1$, and $256 b^3 = 256 < 2187 = 27 a^4$. Indeed $1 - 3 + 1 = -1 < 0$ at $x = 1$.
3. The values at $1/2$ are $-3/8$, $-9/4$, $0$, $9/4$. Without the zero the signs are $-, -, +$, so $V(1/2) = 1$. Since $V(0) = 2$ and $V(1) = 1$, the middle root lies in $(0, 1/2)$.
:::

::: answer chk:rcfm-formally-real
1. In an ordered field $n \cdot 1 = 1 + \dots + 1 > 0$ for $n \geq 1$, so $n \cdot 1 \neq 0$. In $\mathbb{Q}(i)$ we have $-1 = i^2$, so the field is not formally real, and it has no order.
2. In $\mathbb{F}_7$ we have $3^2 + 2^2 = 13 = -1$. In $\mathbb{Q}$ we have $3 = 1^2 + 1^2 + 1^2$.
3. The leading coefficient of $t^2 - 1000 t$ is $1$, so $t^2 > 1000 t$. Next, $t - (t - 1/t) = 1/t > 0$, so $t - 1/t < t$. The element $t - 1$ lies above each real $r$, since $t - 1 - r$ has the leading coefficient $1$, and below $t$, since $t - (t - 1) = 1 > 0$.
:::

::: answer chk:rcfm-closed
1. For condition 2: $2 > 0$, but neither $2$ nor $-2$ is a square in $\mathbb{Q}$. For condition 4: $x^2 - 2$ is $-1$ at $1$ and $2$ at $2$, and it has no rational root.
2. Here $a = 3$, $b = 4$ and $r = \sqrt{25} = 5$. Then $x = \sqrt{4} = 2$ and $y = \pm 1$, and $2xy = 4$ gives $y = 1$. Indeed $(2 + i)^2 = 4 + 4i - 1 = 3 + 4i$.
3. Let $q \in R[x]$ be irreducible, and let $z$ be a root of $q$ in $R(i)$, which is algebraically closed by condition 3. Then $R(z) \subseteq R(i)$, so $q$ has degree $1$ or $2$. A monic quadratic $x^2 + bx + c = (x + b/2)^2 - (b^2 - 4c)/4$ has a root in $R$ if and only if $(b^2 - 4c)/4$ is a square, and in $R$ the squares are the elements $\geq 0$. So it is irreducible if and only if $b^2 < 4c$.
:::

::: answer chk:rcfm-sturm
1. Division gives $x^2 + bx + c = \left(\tfrac{1}{2} x + \tfrac{1}{4} b\right)(2x + b) + c - \tfrac{1}{4} b^2$. Let $D = b^2 - 4c$. If $D \neq 0$, the chain is $p$, $2x + b$, $D/4$. The leading coefficients give the signs $+, +, \operatorname{sgn} D$ for $V(+\infty)$ and $+, -, \operatorname{sgn} D$ for $V(-\infty)$. For $D > 0$ this is $V(-\infty) - V(+\infty) = 2 - 0 = 2$, and for $D < 0$ it is $1 - 1 = 0$. If $D = 0$, the chain is $p$, $2x + b$, and the count is $1 - 0 = 1$.
2. Here $p = x^3 + x^2 - x - 1$ and $p' = 3x^2 + 2x - 1 = (3x - 1)(x + 1)$. Division gives the remainder $-\tfrac{8}{9}(x + 1)$, so $p_2 = \tfrac{8}{9}(x + 1)$, and $p_2$ divides $p'$. All three members vanish at $-1$, so $V(-1) = 0$. At $-2$ the values are $-3, 7, -8/9$, so $V(-2) = 2$. But $(-2, -1]$ contains only the root $-1$. The theorem needs $p(b) \neq 0$.
3. The chain is $x^4 - 2$, $4x^3$, $2$. At $0$ the values are $-2, 0, 2$, so $V(0) = 1$. At $2$ they are $14, 32, 2$, so $V(2) = 0$. There is $1$ root, $\sqrt[4]{2}$.
:::

::: answer chk:rcfm-real-closure
1. Let $A$ be the field of the real algebraic numbers. The four roots of $x^4 - 10x^2 + 1$ in $A$ are $\pm \sqrt{2} \pm \sqrt{3}$, and the largest is $\sqrt{2} + \sqrt{3}$. By @cor:rcfm-sturm-line the polynomial has $4$ roots in $R$ as well. The map $\varphi$ is a field isomorphism over $\mathbb{Q}$, so it maps the roots in $A$ to the roots in $R$, and it preserves the order. So $\varphi(\sqrt{2} + \sqrt{3}) = \varphi(\sqrt{2}) + \varphi(\sqrt{3})$ is the largest root in $R$.
2. Without them, Zorn's lemma gives a real closed field $R \supseteq K$, but its order need not extend the order of $K$. In $(\mathbb{Q}(\sqrt{2}), <_2)$ the element $-\sqrt{2}$ is positive. The field of the real algebraic numbers is maximal among the formally real algebraic extensions of $\mathbb{Q}(\sqrt{2})$, and in it $-\sqrt{2} < 0$. The square root of $-\sqrt{2}$ in $L$ makes $-\sqrt{2}$ a square in $R$, and so positive.
3. Let $\sigma$ be an automorphism of the field $\mathbb{R}$. By @cor:rcfm-intermediate it preserves the order, and it is the identity on $\mathbb{Q}$. Let $x \in \mathbb{R}$. For rational $r < x < s$ we get $r < \sigma(x) < s$. Since $\mathbb{Q}$ is dense in $\mathbb{R}$, $\sigma(x) = x$.
:::

::: answer chk:rcfm-tarski
1. Since $x^2 + bx + c = (x + b/2)^2 - (b^2 - 4c)/4$, the smallest value is $-(b^2 - 4c)/4$. So the result is $b^2 - 4c > 0$. The formula is $-(x^2 + bx + c) > 0$, an inequality without an equation, so Step 4 handles it.
2. With $A = \mathbb{Z}$ the field $k$ is $\mathbb{Q}$. The solution $\sqrt{2}$ in $\mathfrak{M}$ is not in $k$, so Step 3 can not move it to $\mathfrak{N}$ through $k$. It lies in the real closure $R_0$, which Step 1 puts into both fields.
3. The image is the set of the $z \in R^m$ with $\exists x \, (x \in S \wedge z_1 = F_1(x) \wedge \dots \wedge z_m = F_m(x))$. This is a formula with parameters, so the set is semialgebraic by part 1 of @cor:rcfm-tarski-seidenberg.
:::

::: answer chk:rcfm-definable
1. The set is $x^3 - x = (x + 1) x (x - 1) \geq 0$. The polynomial is negative on $(-\infty, -1)$ and $(0, 1)$, and positive on $(-1, 0)$ and $(1, \infty)$. So the set is $\{-1\} \cup (-1, 0) \cup \{0\} \cup \{1\} \cup (1, \infty)$.
2. $N = 2$ and $c = 2$. For $x \geq 2$ we have $x^3 + 1 \leq 2x^3 \leq x^4$, so $f(x) \leq x^2$.
3. No. For $x \geq N + 1$ we have $x^x \geq x^{N+1} > x^N$, against @prop:rcfm-growth.
:::

::: answer chk:rcfm-hilbert
1. $x^2 - 2xy + 2y^2 = (x - y)^2 + y^2$ and $x^4 + 1 = (x^2 - 1)^2 + (\sqrt{2} \, x)^2$.
2. $M(1, 1) = 1 + 1 - 3 + 1 = 0$. Since $M \geq 0$ everywhere by @prop:rcfm-motzkin, no point has a smaller value.
3. In two places. The order of $K$ restricted to $R$ is the order of $R$, because a real closed field has only one order. And $R \preccurlyeq S$ is part 2 of @cor:rcfm-decidable, which needs that $R$ is a model of $\operatorname{RCF}$.
:::

::: answer chk:rcfm-computing
1. The roots are $-\sqrt{2} < 1 < \sqrt{2}$. On the seven cells from left to right, $x^2 - 2$ has the signs $+, 0, -, -, -, 0, +$, and $x - 1$ has the signs $-, -, -, 0, +, +, +$.
2. Step 4 needs the sign of $p$ at each known point. At a root of $q$ this is the sign of the remainder of $p$ after division by $q$. Without the remainders, the table of $L'$ does not contain these signs, and step 5 can not find the roots of $p$.
3. It has one cell, the line, with the signs of the constants. It decides each formula $\exists x \, \varphi$ in which no polynomial of $\varphi$ contains $x$: then $\exists x \, \varphi$ is equivalent to $\varphi$.
:::

## Exercises

::: solution exr:rcfm-cubic-chain
Division gives $x^3 + x + 1 = \tfrac{1}{3} x (3x^2 + 1) + \tfrac{2}{3} x + 1$, so $p_2 = -\tfrac{2}{3} x - 1$. The remainder of $3x^2 + 1$ after division by $p_2$ is its value $31/4$ at the root $-3/2$ of $p_2$. So the chain is
$$ x^3 + x + 1 , \quad 3x^2 + 1 , \quad -\tfrac{2}{3} x - 1 , \quad -\tfrac{31}{4} . $$
The leading coefficients have the signs $+, +, -, -$, so $V(+\infty) = 1$. With the degrees $3, 2, 1, 0$ the signs for $-\infty$ are $-, +, +, -$, so $V(-\infty) = 2$. There is exactly one real root. It lies in $(-1, 0)$, since $p(-1) = -1$ and $p(0) = 1$.
:::

::: solution exr:rcfm-finite-fields
1. Let $q$ be odd. Then $a \neq -a$ for $a \neq 0$. Each square $s \neq 0$ has exactly the two roots $\pm a$, since $x^2 - s$ has at most two roots. So there are $(q - 1)/2$ squares $\neq 0$, and with $0$ there are $(q + 1)/2$ squares.
2. If $q$ is even, $-1 = 1 = 1^2 + 0^2$. Let $q$ be odd. The set $X = \{a^2\}$ has $(q + 1)/2$ elements, and so has $Y = \{-1 - b^2\}$, the image of $X$ under the bijection $u \mapsto -1 - u$. Together they have more than $q$ elements, so they meet: $a^2 = -1 - b^2$, and $-1 = a^2 + b^2$.
:::

::: solution exr:rcfm-orders-q
The usual order is an order. Let $<$ be any order of $\mathbb{Q}$. Since $1 = 1^2 > 0$, induction gives $n \cdot 1 > 0$ for each integer $n \geq 1$. So an integer $m$ is positive in $<$ if and only if $m \geq 1$. Let $n \geq 1$. Since $(m/n) \cdot n^2 = mn$ and $n^2 > 0$, the number $m/n$ is positive in $<$ if and only if $mn \geq 1$, that is, if and only if $m \geq 1$. So $<$ has the same positive elements as the usual order, and it is the usual order.
:::

::: solution exr:rcfm-disc-square
The formula is
$$ \forall x \, \forall y \, \bigl( x^2 + y^2 \leq r^2 \rightarrow (-s \leq x \wedge x \leq s \wedge -s \leq y \wedge y \leq s) \bigr) . $$
It is equivalent to $0 \leq s \wedge r^2 \leq s^2$.

Suppose that the formula holds. The point $(0, 0)$ lies in the disc, so $0 \leq s$. The point $(\lvert r \rvert, 0)$ lies in the disc, so $\lvert r \rvert \leq s$, and $r^2 \leq s^2$, since both sides are $\geq 0$. Conversely let $0 \leq s$ and $r^2 \leq s^2$, and let $x^2 + y^2 \leq r^2$. Then $x^2 \leq s^2$. If $\lvert x \rvert > s \geq 0$, then $x^2 > s^2$. So $\lvert x \rvert \leq s$, and in the same way $\lvert y \rvert \leq s$. The proof uses only the axioms of ordered fields.
:::

::: solution exr:rcfm-fourth-root
1. Let $S$ be a real closure of $(K, <)$ (@thm:rcfm-real-closure). The elements of $S$ that are algebraic over $\mathbb{Q}$ form a real closure $\mathbb{Q}^{\mathrm{a}}$ of $\mathbb{Q}$ (@cor:rcfm-algebraic-part), and $K \subseteq \mathbb{Q}^{\mathrm{a}}$, since $K$ is algebraic over $\mathbb{Q}$. The field $A$ of the real algebraic numbers is also a real closure of $\mathbb{Q}$. Part 2 of @thm:rcfm-real-closure gives an isomorphism $\mathbb{Q}^{\mathrm{a}} \to A$ that preserves the order. Its restriction to $K$ is the embedding.
2. An embedding $\sigma : K \to \mathbb{R}$ is determined by $\sigma(\alpha)$, which is a real root of $x^4 - 2 = (x^2 - \sqrt{2})(x^2 + \sqrt{2})$. So $\sigma(\alpha) = \sqrt[4]{2}$ or $\sigma(\alpha) = -\sqrt[4]{2}$. Both choices give embeddings, since $K \cong \mathbb{Q}[x] / (x^4 - 2)$. Each embedding $\sigma$ gives the order $x <_\sigma y$ if $\sigma(x) < \sigma(y)$. By part 1 each order is one of these two. They are different, since $\alpha > 0$ in the first one and $\alpha < 0$ in the second.
:::

::: solution exr:rcfm-infinite-element
Take the order of $\mathbb{R}(t)$ of @ex:rcfm-infinite and a real closure $R$ of it. Then $t - n > 0$ in $\mathbb{R}(t)$ for each integer $n$, and the order of $R$ extends this order.

With compactness: add a constant $c$ to $\mathcal{L}_{\mathrm{or}}$, and take the set $\operatorname{RCF} \cup \{ c > n \cdot 1 : n \geq 1 \}$, where $n \cdot 1$ is the term $1 + \dots + 1$. A finite part names only $n \leq N$ for some $N$. The field $\mathbb{R}$ with $c = N + 1$ satisfies it. So the set has a model, a real closed field with an element $c$ above each integer.
:::

::: solution exr:rcfm-rolle
1. If $p$ is constant, $p' = 0$. Otherwise $u = p - p(a)$ is not constant, and $a$, $b$ are roots of $u$. It has finitely many roots, so there is a smallest root $b' \in (a, b]$. Put $a' = a$. Then $u$ has no root in $(a', b')$. Write $u = (x - a')^m (x - b')^n w$ with $m, n \geq 1$ and $w(a') \neq 0 \neq w(b')$. Then $w$ has no root in $[a', b']$, so it has one sign there (@cor:rcfm-intermediate, part 3). The product rule gives $p' = u' = (x - a')^{m-1} (x - b')^{n-1} h$ with
$$ h = m (x - b') w + n (x - a') w + (x - a')(x - b') w' . $$
So $h(a') = m (a' - b') w(a')$ and $h(b') = n (b' - a') w(b')$. They have opposite signs, so $h$ has a root $t \in (a', b')$ by part 2 of the same corollary, and $p'(t) = 0$.

2. Let $g = (b - a) p - (p(b) - p(a))(x - a)$. Then $g(a) = (b - a) p(a) = g(b)$. By part 1 there is $t \in (a, b)$ with $0 = g'(t) = (b - a) p'(t) - (p(b) - p(a))$.
3. Let $u < v$ in $[a, b]$. By part 2 there is $t \in (u, v) \subseteq (a, b)$ with $p(v) - p(u) = p'(t)(v - u) > 0$.

The choice of two neighboring roots is needed. Without it, $w$ could change its sign between $a'$ and $b'$.
:::

::: solution exr:rcfm-two-roots
The formula is
$$ \exists x \, \exists y \, (0 < x < 1 \wedge 0 < y < 1 \wedge x \neq y \wedge x^2 + px + q = 0 \wedge y^2 + py + q = 0) . $$
It is equivalent to
$$ p^2 - 4q > 0 \wedge q > 0 \wedge 1 + p + q > 0 \wedge -2 < p \wedge p < 0 . $$
Let $f = x^2 + px + q$. If $f$ has two different roots $r_1, r_2$ in $(0, 1)$, then $f = (x - r_1)(x - r_2)$. So $p^2 - 4q = (r_1 - r_2)^2 > 0$, $q = r_1 r_2 > 0$, $f(1) = (1 - r_1)(1 - r_2) > 0$ and $-p = r_1 + r_2 \in (0, 2)$.

Conversely, let the conditions hold. Since $p^2 - 4q > 0$, the field has the two roots $r_{1,2} = (-p \pm \sqrt{p^2 - 4q})/2$. Their product $q$ is positive, so they have the same sign, and their sum $-p$ is positive, so both are positive. In the same way $(1 - r_1)(1 - r_2) = f(1) > 0$ and $(1 - r_1) + (1 - r_2) = 2 + p > 0$, so both are below $1$. The test `TestTwoRootsInUnitInterval` of the package `rcf` checks the result on a grid.
:::

::: solution exr:rcfm-integers
By @cor:rcfm-line a definable subset of $\mathbb{R}$ is a finite union of points and open intervals. An open interval $(c, d)$ with $c < d$ contains numbers that are not rational, since it is uncountable and $\mathbb{Q}$ is countable. So a set that contains no such interval and is a finite union of points and intervals is finite. The sets $\mathbb{Z}$, $\mathbb{N}$ and $\mathbb{Q}$ contain no interval $(c, d)$ with $c < d$, and they are infinite.
:::

::: solution exr:rcfm-components
As in the proof of @cor:rcfm-line there are points $c_1 < \dots < c_s$ such that $S$ is a union of some of the $2s + 1$ pieces $(-\infty, c_1)$, $\{c_1\}$, $(c_1, c_2)$, $\dots$, $(c_s, \infty)$. Take the maximal runs of neighboring pieces in $S$. The union of a run is a point or an interval, so it is connected. Between two runs lies a piece outside $S$, and it contains a point $c \notin S$. Then $S \subseteq (-\infty, c) \cup (c, \infty)$, so no connected subset of $S$ meets both runs. So the components are the unions of the runs, and there are at most $2s + 1$ of them.
:::

::: solution exr:rcfm-distance
1. Let $X$ be the set. By @cor:rcfm-line it is a finite union of points and open intervals. No interval is $(-\infty, d)$, since $X$ has a lower bound. Let $m$ be the smallest of the points and of the left ends of the intervals. Then $m$ is a lower bound. If $m \in X$, it is the greatest one. Otherwise $m$ is the left end of an interval $(m, d) \subseteq X$. Let $v > m$. Then $(m + \min(v, d))/2$ is a point of $X$ below $v$, so $v$ is not a lower bound.
2. Fix $x$. The set $D_x$ of the $t$ with $\exists y \, (y \in S \wedge t \geq 0 \wedge t^2 = \sum_i (x_i - y_i)^2)$ is definable, nonempty, and $0$ is a lower bound. The square roots exist, since $R$ is real closed. By part 1, $d(x)$ exists. The graph of $d$ is the set of the $(x, u)$ with
$$ \forall t \, (t \in D_x \rightarrow u \leq t) \wedge \forall v \, \bigl( \forall t \, (t \in D_x \rightarrow v \leq t) \rightarrow v \leq u \bigr) . $$
This is a formula with parameters, so the graph is semialgebraic by @cor:rcfm-tarski-seidenberg.
:::

::: solution exr:rcfm-one-variable
If $p = 0$, take $g = h = 0$. Otherwise write $p = \kappa \prod_j (x - c_j)^{m_j} \prod_k q_k$ with different $c_j \in R$ and monic irreducible quadratics $q_k$, by @chk:rcfm-closed, part 3.

Each $m_j$ is even. Take an open interval $I$ around $c_j$ that contains no other root of $p$. Then $u = p / (x - c_j)^{m_j}$ has no root in $I$, so it has one sign $\neq 0$ there (@cor:rcfm-intermediate). If $m_j$ were odd, $(x - c_j)^{m_j}$ would have both signs on $I$, and so would $p$. Next, $\kappa > 0$, since $p(x)$ has the sign of $\kappa$ for large $x$ (@lem:rcfm-root-bound).

Now each factor is a sum of two squares: $\kappa = (\sqrt{\kappa})^2 + 0^2$, $(x - c_j)^{m_j} = ((x - c_j)^{m_j/2})^2 + 0^2$, and $x^2 + bx + c = (x + b/2)^2 + \left(\sqrt{c - b^2/4}\right)^2$, where $c - b^2/4 > 0$. By the identity in the hint a product of two sums of two squares is a sum of two squares.
:::

::: solution exr:rcfm-real-algebraic
1. $A$ is a subfield of $\mathbb{R}$ (@thm:fext-algebraic-subfield), so it is formally real. Let $a \in A$. One of $a$ and $-a$ is $\geq 0$, and it has a real square root $b$. Then $b$ is algebraic over $\mathbb{Q}(a)$, hence over $\mathbb{Q}$ (@thm:fext-algebraic-tower), so $b \in A$. A polynomial of odd degree over $A$ has a real root by the intermediate value theorem. This root is algebraic over $A$, hence over $\mathbb{Q}$, so it lies in $A$.
2. Each element of $A$ is a root of a nonzero polynomial in $\mathbb{Q}[x]$, there are countably many of them, and each has finitely many roots. So $A$ is countable. By part 2 of @cor:rcfm-decidable, $A \preccurlyeq \mathbb{R}$.
3. Yes. This is what $A \preccurlyeq \mathbb{R}$ means.
:::

::: solution exr:rcfm-nullstellensatz
1. A product of two elements of $T$ is $(\sigma_1 + h_1 f)(\sigma_2 + h_2 f) = \sigma_1 \sigma_2 + (h_1 \sigma_2 + h_2 \sigma_1 + h_1 h_2 f) f$, and $T$ is closed under sums. If $-g^{2m} = \sigma + hf$, then $g^{2m} + \sigma = (-h) f$, which we excluded.
2. The family contains $T$, and the union of a chain in it is in it, so Zorn's lemma gives $P$. Each such set contains the squares, since $T$ does. Suppose that $a \notin P$ and $-a \notin P$. The sets $P + aP$ and $P - aP$ are closed under sums and products, as in @lem:rcfm-cone-step, and they are larger than $P$. By maximality they contain elements $-g^{2k} = p_1 + a q_1$ and $-g^{2l} = p_2 - a q_2$ with $p_i, q_i \in P$. Then $a q_1 = -(g^{2k} + p_1)$ and $a q_2 = g^{2l} + p_2$, and so
$$ -g^{2(k+l)} = g^{2k} p_2 + g^{2l} p_1 + p_1 p_2 + a^2 q_1 q_2 \in P , $$
which is false.

3. Since $P + P \subseteq P$, also $\mathfrak{p} + \mathfrak{p} \subseteq \mathfrak{p}$. Let $a \in \mathfrak{p}$ and $b \in R[x]$. By step 2, $b \in P$ or $-b \in P$, and in both cases $ab$ and $-ab$ are products of two elements of $P$. So $\mathfrak{p}$ is an ideal. It does not contain $1$, since $-1 = -g^0 \notin P$. Let $ab \in \mathfrak{p}$ with $a, b \notin \mathfrak{p}$. After a change of sign of $a$ and of $b$ we may assume $-a \notin P$ and $-b \notin P$, by step 2. By maximality $P - aP$ contains some $-g^{2k} = p_1 - a q_1$. Then $-g^{2k} b = p_1 b + (-ab) q_1 \in P$. In the same way $-g^{2l} = p_2 - b q_2$, and
$$ -g^{2(k+l)} = g^{2k} p_2 + (-g^{2k} b) \, q_2 \in P , $$
which is false. So $\mathfrak{p}$ is prime. Since $f$ and $-f$ lie in $T$, $f \in \mathfrak{p}$. If $g \in \mathfrak{p}$, then $-g^2 = (-g) g \in P$, which is false.

4. Let $B = R[x] / \mathfrak{p}$, and call $\bar{a} \neq 0$ positive if $a \in P$. This does not depend on $a$, since $P + \mathfrak{p} \subseteq P$. By steps 2 and 3 exactly one of $\bar{a}$ and $-\bar{a}$ is positive. Sums of positive elements are positive: if $a, b \in P$ and $a + b \in \mathfrak{p}$, then $-a = -(a + b) + b \in P$ and $a \in \mathfrak{p}$. Products are positive, and not $0$ since $\mathfrak{p}$ is prime. So $B$ is an ordered domain. The constants in $R$ map injectively into $B$, because an ideal that contains a constant $c \neq 0$ contains $1$. The nonzero squares are positive, so the order on $R$ is the order of $R$. As in Step 1 of the proof of @thm:rcfm-tarski the order extends to the fraction field $k$ of $B$. Let $S$ be a real closure of $k$. The point $\xi = (\bar{x}_1, \dots, \bar{x}_n) \in S^n$ has $f(\xi) = \bar{f} = 0$ and $g(\xi) = \bar{g} \neq 0$. So $\exists y \, (f(y) = 0 \wedge g(y) \neq 0)$ holds in $S$. By part 2 of @cor:rcfm-decidable it holds in $R$, against the hypothesis.

In step 3 the change of the signs comes first, since the set $P - aP$ is larger than $P$ only if $-a \notin P$.
:::

::: solution exr:rcfm-field-language
1. By @thm:rcfm-tarski a formula of $\mathcal{L}_{\mathrm{or}}$ is equivalent in $\mathbb{R}$ to a quantifier-free one. Push the negations to the atomic formulas. In $\mathbb{R}$ we have $f > 0$ if and only if $\exists z \, (f z^2 = 1)$, and $f \neq 0$ if and only if $\exists z \, (fz = 1)$. The negation of $f > 0$ is $f = 0 \vee \exists z \, (-f z^2 = 1)$. Conjunctions and disjunctions of existential formulas are existential, after a change of the names of the variables. So each formula of $\mathcal{L}_{\mathrm{or}}$, in particular of the language of fields, is equivalent in $\mathbb{R}$ to an existential formula of the language of fields. The equivalence is a sentence that is true in $\mathbb{R}$, so it belongs to $T$. By @thm:qelm-robinson-test, $T$ is model complete.
2. The models of $T$ are the real closed fields. These sentences are true in $\mathbb{R}$: "$-1$ is not a sum of $n$ squares", "$x$ or $-x$ is a square", and "each monic polynomial of degree $n$ has a root" for odd $n$. So a model of $T$ satisfies them. By condition 2 of @thm:rcfm-equivalents it is real closed. Conversely a real closed field with its order is a model of $\operatorname{RCF}$, which is complete (@cor:rcfm-decidable), so it satisfies all sentences that are true in $\mathbb{R}$. Now each formally real field has an order (@thm:rcfm-orderable) and a real closure (@thm:rcfm-real-closure), and each real closed field is formally real. With part 1, $T$ is a model companion (@def:qelm-model-companion).
3. The formula $\forall z \, (x + z^2 = 0 \rightarrow z = 0)$. If $x \geq 0$ and $x + z^2 = 0$, then $z^2 = -x \leq 0$, so $z = 0$. If $x < 0$, then $z = \sqrt{-x} \neq 0$ has $x + z^2 = 0$.
4. A quantifier-free formula in $x$ with parameters is a Boolean combination of equations $f(x) = 0$ with $f \in \mathbb{R}[x]$. Each of them defines a finite set or all of $\mathbb{R}$. Boolean combinations of finite and cofinite sets are finite or cofinite, and $[0, \infty)$ is neither.
:::

::: solution exr:rcfm-root-size
1. Let $x$ be a root with $\lvert x \rvert \geq 1 + A$. If $A = 0$, then $x^n = 0$, so $x = 0$, which is false. If $A > 0$, then $\lvert x \rvert > 1$ and
$$ \lvert x \rvert^n = \Bigl\lvert \sum_{j < n} c_j x^j \Bigr\rvert \leq A \sum_{j < n} \lvert x \rvert^j = A \, \frac{\lvert x \rvert^n - 1}{\lvert x \rvert - 1} < A \, \frac{\lvert x \rvert^n}{\lvert x \rvert - 1} . $$
So $\lvert x \rvert - 1 < A$, which is false.

2. A root $x$ is not $0$, and $y = 1/x$ is a root of $y^n + (c_1 / c_0) y^{n-1} + \dots + (c_{n-1} / c_0) y + 1 / c_0$. The largest absolute value of these coefficients is $B / \lvert c_0 \rvert$. By part 1, $\lvert y \rvert < 1 + B / \lvert c_0 \rvert$, and this gives the bound.
3. Let $q = a_n x^n + \dots + a_0$ with $a_n \neq 0$. Then $\lvert a_n \rvert \geq 1$, so the coefficients $a_j / a_n$ of the monic polynomial have absolute values at most $H$, and each root has $\lvert x \rvert < 1 + H$. For a root $x \neq 0$ write $q = x^k q_1$ with $q_1(0) \neq 0$. Then $1/x$ is a root of the polynomial with the coefficients of $q_1$ in the opposite order. It has integer coefficients of absolute value at most $H$, so $\lvert 1/x \rvert < 1 + H$, and $\lvert x \rvert > 1/(1 + H)$.
4. For fixed $n$, the sentence is
$$ \forall c_0 \dots \forall c_{n-1} \, \forall a \, \forall x \, \Bigl( \bigwedge_{j < n} (c_j \leq a \wedge -c_j \leq a) \wedge x^n + c_{n-1} x^{n-1} + \dots + c_0 = 0 \rightarrow (x < 1 + a \wedge -x < 1 + a) \Bigr) . $$
It speaks about each upper bound $a$ of the $\lvert c_j \rvert$, which gives part 1 for the least one. By part 1 of @cor:rcfm-decidable a sentence that is true in $\mathbb{R}$ is true in each real closed field. So a proof over $\mathbb{R}$, with any tools of analysis, is enough there. The proof in part 1 works in each ordered field anyway.
:::

::: solution exr:rcfm-artin-schreier
1. $C$ is finite, so algebraic, over $K$. The minimal polynomial over $K$ of each element of $C$ splits in $C$, since $C$ is algebraically closed. So $C / K$ is normal. In characteristic $0$ it is separable, so it is Galois. In characteristic $p > 0$ the map $x \mapsto x^p$ is an isomorphism of $C$ onto $C^p = C$ that takes $K$ to $K^p$. So $[C : K] = [C : K^p] = [C : K] \, [K : K^p]$, and $K = K^p$. By @thm:sepn-perfect-fields, $K$ is perfect, so again $C / K$ is separable.
2. The group $\operatorname{Gal}(C / K')$ has the order $[C : K'] > 1$. By Cauchy's theorem (@thm:act-cauchy) it has a subgroup $H$ of order $q$, which is cyclic. Let $F$ be its fixed field. By @thm:ftgt-fundamental, $[C : F] = q$, $\operatorname{Gal}(C / F) = H$, and $F \supseteq K'$.

   Suppose that $q$ is the characteristic. By @prop:kumm-artin-schreier, $C = F(\beta)$ with $a = \beta^q - \beta \in F$. Let $\gamma \in C$ be a root of $x^q - x - a \beta^{q-1}$, and write $\gamma = \sum_{j < q} c_j \beta^j$ with $c_j \in F$. Then $\gamma^q = \sum_j c_j^q (\beta + a)^j$. We compare the coefficients of $\beta^{q-1}$ in $\gamma^q - \gamma = a \beta^{q-1}$ and get $c^q - c = a$ for $c = c_{q-1} \in F$. So $x^q - x - a$ has a root in $F$, and by @prop:kumm-artin-schreier all its roots lie in $F$. One of them is $\beta$, against $[C : F] = q$.

   So $q$ is not the characteristic. If $q = 2$, then $-1 \in F$ is a primitive square root of $1$. If $q$ is odd, let $\zeta \in C$ be a primitive $q$-th root of unity. It is a root of $x^{q-1} + \dots + 1$, so $[F(\zeta) : F] \leq q - 1$. This degree divides $[C : F] = q$, so it is $1$, and $\zeta \in F$.
3. Let $\sigma$ generate $\operatorname{Gal}(C / F)$, and let $\zeta \in F$ be a primitive $q$-th root of unity. Its norm is $\zeta^q = 1$, so $\zeta = \beta / \sigma(\beta)$ for some $\beta \in C$, by @thm:kumm-hilbert90. Then $\sigma(\beta) = \zeta^{-1} \beta \neq \beta$ and $\sigma(\beta^q) = \beta^q$. So $\beta \notin F$ and $a = \beta^q \in F$, and $C = F(\beta)$ since $q$ is prime. The minimal polynomial of $\beta$ over $F$ is $x^q - a$, since $[F(\beta) : F] = q$. In the basis $1, \beta, \dots, \beta^{q-1}$ the multiplication by $\beta$ has the companion matrix of $x^q - a$, so $N(\beta) = (-1)^{q+1} a$. This is $a$ for odd $q$ and $-a$ for $q = 2$. The norm is multiplicative (@prop:fext-norm-multiplicative), so $N(\gamma)^q = N(\gamma^q) = N(\beta)$ with $N(\gamma) \in F$. For odd $q$ we get $a = N(\gamma)^q$. For $q = 2$ we get $a = -N(\gamma)^2 = (i N(\gamma))^2$, since $i \in K' \subseteq F$. So $a = \delta^q$ with $\delta \in F$. Then $x^q - a = \prod_j (x - \zeta^j \delta)$ splits over $F$, and $\beta \in F$, against $[C : F] = q$. Hence $C = K(i)$. Since $[C : K] \geq 2$, we have $i \notin K$ and $[C : K] = 2$.
4. Let $a, b \in K$. Since $C$ is algebraically closed, $a + bi = (c + di)^2$ with $c, d \in K$. The map $u + vi \mapsto u - vi$ is an automorphism of $C$ over $K$, and $N(u + vi) = (u + vi)(u - vi) = u^2 + v^2$ is multiplicative. So $a^2 + b^2 = N(a + bi) = N(c + di)^2 = (c^2 + d^2)^2$. By induction each sum of squares in $K$ is a square. Since $i \notin K$, $-1$ is not a square, so it is not a sum of squares, and $K$ is formally real. In characteristic $p > 0$, $-1$ is a sum of $p - 1$ ones, so the characteristic is $0$.
5. $-1$ is not a square in $K$, and $K(i) = C$ is algebraically closed. This is condition 3 of @thm:rcfm-equivalents.
:::

::: solution exr:rcfm-quintic
The function `CountAllRoots` of the package `rcf` counts the real roots by Sturm's theorem, as $V(-\infty) - V(+\infty)$. The test `TestQuintic` runs it for each $a$:
```go file=examples/F8/rcf/rcfm_test.go region=quintic
for a := int64(-10); a <= 10; a++ {
    want := 1
    if a >= 2 {
        want = 3
    }
    if n := CountAllRoots(P(1, -a, 0, 0, 0, 1)); n != want {
        t.Errorf("a = %d: %d roots, want %d", a, n, want)
    }
}
```
The test passes. So the polynomial has $3$ real roots for $a = 2, 3, \dots, 10$ and $1$ for the other values.

By hand, with @exr:rcfm-rolle: let $f = x^5 - ax + 1$, so $f' = 5x^4 - a$. If $a \leq 0$, then $f' > 0$ except possibly at $x = 0$, so $f$ is strictly increasing and has exactly one root. Let $a > 0$ and $t = \sqrt[4]{a/5}$. Then $f$ increases on $(-\infty, -t]$, decreases on $[-t, t]$ and increases on $[t, \infty)$. With $t^4 = a/5$,
$$ f(-t) = 1 + \tfrac{4}{5} a t > 0 , \qquad f(t) = 1 - \tfrac{4}{5} a t . $$
So there is always one root below $-t$, and there are two more if and only if $f(t) < 0$. This means $\tfrac{4}{5} a t > 1$, or after the fourth power, $256 a^5 > 3125$. For $a = 1$ this is false, and for $a \geq 2$ it is true, since $256 \cdot 32 = 8192$. The case $f(t) = 0$ does not occur for an integer $a$.
:::

::: solution exr:rcfm-lean
In each order $a \geq 0$ or $a \leq 0$, and in both cases $a \cdot a \geq 0$. Then $a \cdot a = -1$ would give $0 \leq -1$.

```lean
import Mathlib

theorem mul_self_nonneg' {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (a : K) : 0 ≤ a * a := by
  rcases le_total 0 a with h | h
  · exact mul_nonneg h h
  · exact mul_nonneg_of_nonpos_of_nonpos h h

theorem mul_self_ne_neg_one {K : Type*} [Field K] [LinearOrder K] [IsStrictOrderedRing K]
    (a : K) : a * a ≠ -1 := by
  intro h
  have h0 := mul_self_nonneg' a
  rw [h] at h0
  linarith
```
:::
