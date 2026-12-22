---
title: From H to L
---

Along a characteristic the value of $u$ grows at the rate $p \cdot DH(p) - H(p)$, and the velocity is $q = DH(p)$. For a formula for $u$ we want this rate as a function of the velocity $q$. For $H = \frac12 |p|^2$ it is $\frac12 |q|^2$. In general we look at all $p$ and take the best one.

Let $H \colon \mathbb{R}^n \to \mathbb{R}$ be convex and [superlinear]{.idx}, which means
$$ \frac{H(p)}{|p|} \to \infty \qquad \text{as } |p| \to \infty . $$ {#eq:phj-superlinear}
The function
$$ L(q) = \max_{p \in \mathbb{R}^n} \big( p \cdot q - H(p) \big) $$ {#eq:phj-lagrangian}
is the Lagrangian of $H$. In convex analysis it is called the convex conjugate or the Legendre transform of $H$. The definition gives at once
$$ p \cdot q \le H(p) + L(q) \qquad \text{for all } p, q \in \mathbb{R}^n . $$ {#eq:phj-young}

For $n = 1$ and $q$ fixed, $p \cdot q - H(p)$ is the height of the line of slope $q$ through the origin above the graph of $H$. The largest height is found where the graph has the slope $q$. If we move the line down by $L(q)$, then it touches the graph from below, and it meets the vertical axis at $-L(q)$. @fig:phj-duality shows this.

::: figure fig:phj-duality {fig=n9-phj-duality width=0.65}
The graph of $H(p) = \frac12 p^2 + \frac18 p^4$ and the line of slope $q = \frac32$ through the origin. The largest height of the line above the graph is $L(q) = \frac78$, at $p = 1$. The parallel line that touches the graph there meets the axis at $-L(q)$.
:::

::: example ex:phj-powers (Powers)
Let $H(p) = \frac{|p|^a}{a}$ with $a > 1$, and let $b$ be the number with $\frac1a + \frac1b = 1$. For fixed $|p| = r$ the product $p \cdot q$ is at most $r|q|$, with equality if $p$ points in the direction of $q$. The function $r|q| - \frac{r^a}{a}$ is largest at $r^{a - 1} = |q|$. This gives $L(q) = r^a \big( 1 - \frac1a \big) = \frac{|q|^b}{b}$, since $r^a = |q|^{a/(a - 1)} = |q|^b$. So @eq:phj-young is Young's inequality. For $a = 2$ we have $L = H$.
:::

For $H(p) = |p|$, which is not superlinear, the maximum exists only for $|q| \le 1$, and there it is $0$. For $|q| > 1$ the supremum is $\infty$. This $H$ moves a front with the speed $1$, and no velocity larger than $1$ is allowed.

::: proposition prop:phj-duality (L determines H)
Let $H \colon \mathbb{R}^n \to \mathbb{R}$ be convex and superlinear.

1. The maximum in @eq:phj-lagrangian exists for each $q$, and $L$ is convex and superlinear.
2. For each $p$ there is a $q$ with $H(r) \ge H(p) + q \cdot (r - p)$ for all $r \in \mathbb{R}^n$.
3. $H(p) = \max_{q \in \mathbb{R}^n} \big( p \cdot q - L(q) \big)$ for each $p$.
:::

::: proof
We first note that $H$ is continuous. In fact a convex function on $\mathbb{R}^n$ is Lipschitz on each ball $|p| \le R$. On a cube that contains the ball $|p| \le R + 1$, $H$ is at most its largest value $M$ at the corners. By convexity $H(p) \ge 2H(0) - H(-p) \ge 2H(0) - M$ there. So $|H| \le M'$ on the larger ball. For $|p|, |r| \le R$ with $p \ne r$, extend the segment from $p$ through $r$ by the length $1$. Along this line the difference quotients of $H$ grow, so $\frac{H(r) - H(p)}{|r - p|} \le 2M'$.

Part 1. For fixed $q$, $p \cdot q - H(p) \le |p| \big( |q| - \frac{H(p)}{|p|} \big) \to -\infty$ as $|p| \to \infty$. So the values outside a large ball are smaller than the value at $0$, and the continuous function has a maximum. For $q = (1 - \lambda)q_1 + \lambda q_2$ with $0 \le \lambda \le 1$ and each $p$,
$$ p \cdot q - H(p) = (1 - \lambda)(p \cdot q_1 - H(p)) + \lambda(p \cdot q_2 - H(p)) \le (1 - \lambda)L(q_1) + \lambda L(q_2) , $$
so $L$ is convex. Let $M > 0$ and $q \ne 0$. With $p = M\frac{q}{|q|}$ we get $L(q) \ge M|q| - \max_{|p| = M} H(p)$. So $\liminf_{|q| \to \infty} \frac{L(q)}{|q|} \ge M$, and $M$ was arbitrary.

Part 2. If $H$ is differentiable at $p$, then $q = DH(p)$ works (@prop:ext-convex-tangent). In general let $\varphi$ be a mollifier and
$$ H_\varepsilon(r) = \int_{|y| \le \varepsilon} \varphi_\varepsilon(y) H(r - y) \, dy \qquad (0 < \varepsilon \le 1) . $$
$H_\varepsilon$ is smooth, and it is convex as a mean of convex functions. So $H_\varepsilon(r) \ge H_\varepsilon(p) + q_\varepsilon \cdot (r - p)$ with $q_\varepsilon = DH_\varepsilon(p)$. Near $p$ all $H_\varepsilon$ have the same Lipschitz constant, so the vectors $q_\varepsilon$ are bounded. A sequence of them converges to a vector $q$ (@thm:bolzano-weierstrass-rn). Since $H$ is continuous, $H_\varepsilon(r) \to H(r)$ for each $r$, and the inequality passes to the limit.

Part 3. By @eq:phj-young, $H(p) \ge p \cdot q - L(q)$ for all $q$. Let $q$ be the vector of part 2. Then $q \cdot r - H(r) \le q \cdot p - H(p)$ for all $r$, so $L(q) = q \cdot p - H(p)$. This is $H(p) = p \cdot q - L(q)$.
:::

Part 3 says that $H$ is the Lagrangian of $L$, so the two functions have equal rights. The proof also shows when equality holds in @eq:phj-young. If $H$ is differentiable at $p$, then
$$ H(p) + L(q) = p \cdot q \quad \text{if and only if} \quad q = DH(p) , $$ {#eq:phj-equality}
because $p \cdot q - H(p)$ is a concave function of $p$, whose maxima are its critical points. So $L(DH(p)) = p \cdot DH(p) - H(p)$ is the rate of growth of $u$ in @eq:phj-lines, as we wanted.

Convexity is needed. The maximum in @eq:phj-lagrangian can be formed for each continuous superlinear $H$. But part 3 would return a convex function, the largest one below $H$, and not $H$.

::: check chk:phj-duality
1. Find $L$ for $H(p) = \frac12 |p|^2 + b \cdot p$ with a fixed $b \in \mathbb{R}^n$.
2. Find $L$ for $H(p) = e^p$, $n = 1$, where it exists. Why does it not exist for all $q$?
3. Show that $H \le H_1$ implies $L \ge L_1$.
:::
