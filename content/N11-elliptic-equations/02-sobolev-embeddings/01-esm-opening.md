---
title: What scaling allows
---

## One test for every inequality

Suppose that somebody claims an inequality
$$ \lVert u \rVert_{L^q(\mathbb{R}^n)} \le C \lVert \nabla u \rVert_{L^p(\mathbb{R}^n)} \qquad\text{for all } u \in C_c^\infty(\mathbb{R}^n) , $$ {#eq:esm-claim}
with one constant $C$. Before we try to prove it, we test it. Let $u$ be a test function that is not $0$, and let $u_r(x) = u(rx)$ for $r > 0$. For $r > 1$ the graph is squeezed towards $0$. The change of variables $y = rx$ gives
$$ \lVert u_r \rVert_{L^q} = r^{-n/q} \lVert u \rVert_{L^q} , \qquad \lVert \nabla u_r \rVert_{L^p} = r^{1 - n/p} \lVert \nabla u \rVert_{L^p} , $$ {#eq:esm-scaling}
because $\nabla u_r(x) = r (\nabla u)(rx)$. The claim must hold for all $u_r$ with the same $C$.

::: proposition prop:esm-scaling (Scaling fixes the exponent)
Let $1 \le p, q < \infty$, and let @eq:esm-claim hold with a constant $C$. Then $p < n$ and
$$ \frac1q = \frac1p - \frac1n . $$ {#eq:esm-exponent-relation}
:::

::: proof
Take a test function $u \ne 0$. Then $\nabla u \ne 0$ too, since $u$ is not constant. The claim for $u_r$ and @eq:esm-scaling give $\lVert u \rVert_{L^q} \le C \, r^{1 - n/p + n/q} \, \lVert \nabla u \rVert_{L^p}$ for all $r > 0$. If the exponent of $r$ is positive, let $r \to 0$. If it is negative, let $r \to \infty$. In both cases $\lVert u \rVert_{L^q} = 0$, which is false. So $1 - \frac np + \frac nq = 0$. This is @eq:esm-exponent-relation, and $\frac1q > 0$ gives $p < n$.
:::

::: definition def:esm-sobolev-exponent (Sobolev exponent)
Let $1 \le p < n$. The **Sobolev exponent** of $p$ in the dimension $n$ is
$$ p^* = \frac{np}{n - p} , \qquad\text{so that}\qquad \frac{1}{p^*} = \frac1p - \frac1n . $$ {#eq:esm-pstar}
:::

One derivative in $L^p$ is worth $\frac1n$ in the scale of the numbers $\frac1q$. The gain $p^* - p = \frac{p^2}{n - p}$ is large for $p$ near $n$ and small in high dimensions. @fig:esm-exponents shows $p^*$ for $n = 2$, $3$ and $4$.

::: figure fig:esm-exponents {fig=n11-esm-exponents width=0.8}
The exponent $p^* = \frac{np}{n-p}$ as a function of $p$ for $n = 2, 3, 4$. Each curve starts at $(1, \frac{n}{n-1})$ and tends to $\infty$ at $p = n$. The marked points belong to $p = 2$: $2^* = 6$ for $n = 3$, and $2^* = 4$ for $n = 4$. For $n = 2$ and $p = 2$ there is no $p^*$. The dashed line is $q = p$.
:::

::: example ex:esm-three (Finite energy in space)
Let $n = 3$ and $p = 2$. Then $2^* = \frac{3 \cdot 2}{3 - 2} = 6$. So the only inequality of this type for the energy is
$$ \Big( \int_{\mathbb{R}^3} u^6 \, dx \Big)^{1/6} \le C \Big( \int_{\mathbb{R}^3} |\nabla u|^2 \, dx \Big)^{1/2} , $$
and the next section proves it. The sixth power is why the equation $-\Delta u = u^5$ is special in space: $u^5$ is the derivative of $\frac16 u^6$.
:::

## No exponent above the Sobolev exponent

Scaling makes a sequence of functions that violates a wrong inequality. One function can do the same.

::: example ex:esm-power-sharp (Powers of $|x|$)
Let $1 \le p < n$ and $q > p^*$. Then $\frac nq < \frac{n}{p^*} = \frac np - 1$, so we can choose $a$ with $\frac nq < a < \frac np - 1$. By @prop:esb-powers the function $u(x) = |x|^{-a}$ is in $W^{1,p}(B_1)$, because $(a + 1) p < n$. But $aq > n$, so $u \notin L^q(B_1)$ by @prop:cvar-power-integrable. For $n = 3$, $p = 2$ and $q = 7$ the power $a = 0.45$ works, since $\frac37 < 0.45 < \frac12$.
:::

If we also allow the norm of $u$ on the right side, then more exponents can occur. Let $\lVert u \rVert_{L^q} \le C ( \lVert u \rVert_{L^p} + \lVert \nabla u \rVert_{L^p} )$ for all test functions. For $u_r$ this reads
$$ r^{-n/q} \lVert u \rVert_{L^q} \le C \big( r^{-n/p} \lVert u \rVert_{L^p} + r^{1 - n/p} \lVert \nabla u \rVert_{L^p} \big) . $$
For $r \to 0$ the first term on the right side is larger, and we need $q \ge p$. For $r \to \infty$ the second is larger, and we need $\frac1q \ge \frac1p - \frac1n$. So the candidates are the numbers $q$ from $p$ up to $p^*$. The condition $q \ge p$ concerns functions that are spread out over a large region. On a bounded set it disappears. The condition $q \le p^*$ concerns thin spikes. It stays on every set.

::: check chk:esm-opening
For which $q$ can $\lVert u \rVert_{L^q} \le C \lVert \nabla u \rVert_{L^1}$ hold for all test functions on $\mathbb{R}^2$? What does @eq:esm-scaling say about $\lVert u \rVert_{L^2} \le C \lVert \nabla u \rVert_{L^2}$ on $\mathbb{R}^n$?
:::
