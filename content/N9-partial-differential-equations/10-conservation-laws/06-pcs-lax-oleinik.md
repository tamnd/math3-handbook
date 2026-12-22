---
title: The Lax-Oleinik formula
---

In Chapter 9 we differentiated the equation $U_t + f(U_x) = 0$ and saw that the slope $u = U_x$ satisfies the conservation law with the flux $f$, see @eq:phj-slope. There the solution was smooth. Now we do the same for the Hopf-Lax solution $U$, which can have corners. A corner of $U$ is a jump of $u$.

Let $f \in C^2(\mathbb{R})$ be uniformly convex, $f'' \ge \theta > 0$. Then $f$ is convex and superlinear, so @sec:phj-duality applies. It gives the function $L(q) = \max_p (pq - f(p))$. The derivative $f'$ is a bijection of $\mathbb{R}$, and the maximum is taken at $p = (f')^{-1}(q)$. So $L(q) = pq - f(p)$ with this $p$, and the chain rule gives
$$ L'(q) = (f')^{-1}(q) . $$ {#eq:pcs-l-prime}
The function $L'$ is strictly increasing and Lipschitz with the constant $\frac1\theta$. For $f(u) = \frac12 u^2$ we have $L(q) = \frac12 q^2$ and $L'(q) = q$.

Let $g$ be measurable with $|g| \le B$. Its integral $G(x) = \int_0^x g(y) \, dy$ is Lipschitz with the constant $B$. Let
$$ U(x, t) = \min_{y \in \mathbb{R}} A(y; x, t) , \qquad A(y; x, t) = tL\Big( \frac{x - y}{t} \Big) + G(y) , $$ {#eq:pcs-action}
be the Hopf-Lax solution of $U_t + f(U_x) = 0$ with the data $G$ (@thm:phj-hopf-lax).

::: theorem thm:pcs-lax-oleinik (The Lax-Oleinik formula)
Let $f \in C^2(\mathbb{R})$ with $f'' \ge \theta > 0$, and let $g$ be bounded and measurable.

1. For each $t > 0$ there is a countable set $N_t \subset \mathbb{R}$ such that for each $x \notin N_t$ the function $A(\cdot; x, t)$ has exactly one minimum point $y(x, t)$. The function $y(\cdot, t)$ is nondecreasing outside $N_t$.
2. For $x \notin N_t$ the derivative $U_x(x, t)$ exists, and
$$ u(x, t) = U_x(x, t) = (f')^{-1}\Big( \frac{x - y(x, t)}{t} \Big) . $$ {#eq:pcs-lax-oleinik}
3. If $z > 0$ and $x, x + z \notin N_t$, then
$$ u(x + z, t) - u(x, t) \le \frac{z}{\theta t} . $$ {#eq:pcs-one-sided}
4. The function $u$ is the entropy solution of @eq:pcs-law with the data $g$.
:::

The equation @eq:pcs-lax-oleinik is the **Lax-Oleinik formula**. It says that the value at $(x, t)$ has come along a straight line from the point $y(x, t)$ of the data, and that this point is found by a minimum. At a shock there are two minimum points, and all data between them have disappeared in the shock. @fig:pcs-lax-oleinik shows this for the data $1$ on $[0, 1]$.

::: figure fig:pcs-lax-oleinik {fig=n9-pcs-lax-oleinik width=0.95}
The function $A(y; x, t) = \frac{(x - y)^2}{2t} + G(y)$ for $f(u) = \frac12 u^2$, with $g = 1$ on $[0, 1]$ and $g = 0$ elsewhere, at the time $t = 4$. From left to right $x = 2.4$, $x = 2\sqrt2$ and $x = 3.2$. The minimum jumps from $y = 0$ to $y = x$, and $u = \frac{x - y}{t}$ jumps from $\frac{x}{4}$ to $0$. In the middle panel both points give the value $1$.
:::

::: proof
Parts 1 to 3 follow from the strict convexity of $L$. For part 4 we show first that $u$ is an integral solution (Step 4). Then we smooth $u$. The convexity of $f$ makes an error term nonnegative, and part 3 controls it (Step 5). At last we look at the data (Step 6).

Step 1. Fix $t > 0$. Minimum points exist by @thm:phj-hopf-lax. Let $x < x'$, let $y$ be a minimum point for $x$ and $y'$ one for $x'$. We claim that $y \le y'$. Suppose that $y' < y$. The numbers $x - y'$ and $x' - y$ lie strictly between $x - y$ and $x' - y'$ and have the same sum. Since $L$ is strictly convex,
$$ L\Big( \frac{x - y'}{t} \Big) + L\Big( \frac{x' - y}{t} \Big) < L\Big( \frac{x - y}{t} \Big) + L\Big( \frac{x' - y'}{t} \Big) . $$
We multiply by $t$ and add $G(y) + G(y')$. So $A(y'; x, t) + A(y; x', t) < A(y; x, t) + A(y'; x', t)$, against the choice of $y$ and $y'$.

Let $y_-(x)$ and $y_+(x)$ be the smallest and the largest minimum point for $x$. By the claim the open intervals $(y_-(x), y_+(x))$ for different $x$ are disjoint. So at most countably many are not empty. These $x$ form $N_t$, and part 1 is proved.

Step 2. Let $x \notin N_t$ and $y = y(x, t)$. For $x' \ne x$ let $y'$ be a minimum point for $x'$. We use $y$ for $x'$, and $y'$ for $x$:
$$ t \Big( L\Big( \frac{x' - y'}{t} \Big) - L\Big( \frac{x - y'}{t} \Big) \Big) \le U(x', t) - U(x, t) \le t \Big( L\Big( \frac{x' - y}{t} \Big) - L\Big( \frac{x - y}{t} \Big) \Big) . $$
As $x' \to x$, the points $y'$ stay bounded, and each limit of them is a minimum point for $x$, because $A$ is continuous. So $y' \to y$. We divide by $x' - x$. By the mean value theorem both sides tend to $L'\big( \frac{x - y}{t} \big)$, which is part 2 by @eq:pcs-l-prime.

The function $U(\cdot, t)$ has the Lipschitz constant $B$, so $|u| \le B$. For the points $x \in N_t$ we define $u(x, t)$ as the upper limit of $n\big( U(x + \frac1n, t) - U(x, t) \big)$ as $n \to \infty$, which is $U_x$ where this derivative exists. Then $u$ is measurable on $\mathbb{R} \times (0, \infty)$, since $U$ is continuous.

Step 3. Let $x < x + z$ with the minimum points $y \le y'$. As $L'$ is increasing and has the Lipschitz constant $\frac1\theta$,
$$ u(x + z, t) - u(x, t) = L'\Big( \frac{x + z - y'}{t} \Big) - L'\Big( \frac{x - y}{t} \Big) \le L'\Big( \frac{x + z - y}{t} \Big) - L'\Big( \frac{x - y}{t} \Big) \le \frac{z}{\theta t} . $$

Step 4. The function $U$ is Lipschitz on $\mathbb{R} \times [0, \infty)$, and at almost every point it is differentiable with $U_t = -f(U_x) = -f(u)$ (@thm:phj-hopf-lax, @prop:phj-rademacher). Let $\psi \in C^2$ be a test function on $t > 0$. On each line the Lipschitz function $U$ is the integral of its derivative (@thm:ldiff-ftc), so we may integrate by parts:
$$ \iint \big( u\psi_t + f(u)\psi_x \big) = \iint \big( U_x\psi_t - U_t\psi_x \big) = \iint U(-\psi_{tx} + \psi_{xt}) = 0 . $$

Step 5. Let $\zeta_\varepsilon$ be a smooth mollifier on the plane, $0$ outside the disc of radius $\varepsilon$. For a function $w$ on $t > 0$ let $w_\varepsilon = w * \zeta_\varepsilon$, which is defined and smooth for $t > \varepsilon$. We use Step 4 with $\psi(y, s) = \zeta_\varepsilon(x - y, t - s)$. Its derivatives in $y$ and $s$ are minus those in $x$ and $t$, so $(u_\varepsilon)_t + (f(u)_\varepsilon)_x = 0$, that is
$$ (u_\varepsilon)_t + f(u_\varepsilon)_x = -(r_\varepsilon)_x , \qquad r_\varepsilon = f(u)_\varepsilon - f(u_\varepsilon) . $$
Now $r_\varepsilon \ge 0$ by Jensen's inequality: we have $f(w) \ge f(m) + f'(m)(w - m)$ for all $w$ and $m$. We put $m = u_\varepsilon(x, t)$ and take the mean over the values $w$ of $u$ near $(x, t)$ with the weight $\zeta_\varepsilon$. The linear term has the mean $0$.

Let $\eta \in C^2(\mathbb{R})$ be convex and $q' = \eta'f'$, and let $\psi \ge 0$ be a test function whose support lies in $t \ge 2t_0 > 0$. For $\varepsilon < t_0$ we multiply the equation by $\eta'(u_\varepsilon)\psi$ and integrate by parts:
$$ \iint \big( \eta(u_\varepsilon)\psi_t + q(u_\varepsilon)\psi_x \big) = \iint (r_\varepsilon)_x \eta'(u_\varepsilon)\psi = -\iint r_\varepsilon \big( \eta''(u_\varepsilon)(u_\varepsilon)_x\psi + \eta'(u_\varepsilon)\psi_x \big) . $$ {#eq:pcs-error}
The bound @eq:pcs-one-sided holds for the mean values too, for the times $t - s \ge t_0$. So $(u_\varepsilon)_x \le \frac{1}{\theta t_0}$ on the support of $\psi$. Since $r_\varepsilon$, $\eta''$ and $\psi$ are $\ge 0$, the right side is at least $-C\iint_K r_\varepsilon$, where $K$ is the support of $\psi$ and $C$ does not depend on $\varepsilon$.

On $K$ we have $u_\varepsilon \to u$ and $f(u)_\varepsilon \to f(u)$ in $L^1$ (@prop:lsp-mollify, after we set $u = 0$ far from $K$), and $|f(u_\varepsilon) - f(u)| \le M|u_\varepsilon - u|$. So $\iint_K r_\varepsilon \to 0$. In the same way $\eta(u_\varepsilon) \to \eta(u)$ and $q(u_\varepsilon) \to q(u)$ in $L^1$ on $K$. Hence $\iint (\eta(u)\psi_t + q(u)\psi_x) \ge 0$. We use this for $\eta_\delta$ and $q_\delta$ of @sec:pcs-entropy and let $\delta \to 0$. This is @eq:pcs-entropy.

Step 6. Let $x$ be a Lebesgue point of $g$, let $c = g(x)$ and $q = f'(c)$. For $t > 0$ with $x \notin N_t$ let $p = \frac{x - y(x, t)}{t}$. By @thm:phj-hopf-lax there is an $R$ that does not depend on $t$ with $|p| \le R$. We may take $R \ge |q|$. The point $y = x - tp$ is better than the point $x - tq$, so
$$ t\big( L(p) - L(q) \big) \le G(x - tq) - G(x - tp) = \int_{x - tp}^{x - tq} g(y) \, dy \le ct(p - q) + \int_{x - Rt}^{x + Rt} |g(y) - c| \, dy . $$
Since $x$ is a Lebesgue point, the last integral is $o(t)$ as $t \to 0$. So $L(p) - cp \le L(q) - cq + o(1)$. The function $L(p) - cp$ is continuous and strictly convex, and its derivative is $0$ at $p = q$ by @eq:pcs-l-prime. Its only minimum point is $q$, and so $p \to q$ as $t \to 0$. Hence $u(x, t) = L'(p) \to L'(q) = g(x)$.

Now let $t_j \to 0$ be any sequence. Outside a set of measure $0$, $x$ is a Lebesgue point and lies in no $N_{t_j}$, so $u(x, t_j) \to g(x)$. By dominated convergence $\int_{-R}^R |u(x, t_j) - g(x)| \, dx \to 0$. The sequence was arbitrary, so the limit exists as $t \to 0$. With Step 5, $u$ is an entropy solution, and by @cor:pcs-unique it is the only one.
:::

The bound @eq:pcs-one-sided is stronger than the entropy condition. It says that $u$ can fall as fast as it likes, but its slope upward is at most $\frac{1}{\theta t}$. For the fan of Burgers' equation the slope is exactly $\frac1t$. This is the semiconcavity of $U$ (@prop:phj-semiconcave). The bound does not depend on the data, and @exr:pcs-oleinik1957 shows that it can replace the inequalities @eq:pcs-entropy.

## The formula as a program

For Burgers' equation we get $u(x, t) = \frac{x - y}{t}$, where $y$ minimizes $\frac{(x - y)^2}{2t} + G(y)$. We search for $y$ on a grid. Part 1 of the theorem saves work. If $y$ is known for the middle one of the points $x$, then the points on its left need only the grid points up to $y$, and those on its right only the ones from $y$ on.

::: algorithm alg:pcs-lax-oleinik (The solution by a minimum)
1. input: the values $G_j$ of $G$ at the grid points $y_j$, the time $t$, and points $x_0 < x_1 < \dots$
2. for the middle point $x$ of the list, find the $y_j$ in the current range with the smallest $\frac{(x - y_j)^2}{2t} + G_j$
3. set $u(x, t) = \frac{x - y_j}{t}$
4. do steps 2 and 3 for the left half of the list with the range up to $y_j$, and for the right half with the range from $y_j$ on
:::

```go file=examples/N9/conservation/conservation.go region=search
var solve func(lo, hi, first, last int)
solve = func(lo, hi, first, last int) {
    if lo > hi {
        return
    }
    mid, best, at := (lo+hi)/2, math.Inf(1), first
    for j := first; j <= last; j++ {
        d := x[mid] - (y0 + float64(j)*h)
        if a := d*d/(2*t) + G[j]; a < best {
            best, at = a, j
        }
    }
    u[mid] = (x[mid] - (y0 + float64(at)*h)) / t
    solve(lo, mid-1, first, at)
    solve(mid+1, hi, at, last)
}
solve(0, len(x)-1, 0, len(G)-1)
```

With $N$ grid points and $N$ points $x$, each level of the recursion takes at most $3N$ steps, and there are about $\log_2 N$ levels. For the data $1$ on $[0, 1]$ at the time $t = 4$ the program finds the shock at $x = 2\sqrt2$ to within two cells. Away from the shock the error for $h = \frac{1}{100}$ is $0.00125 = \frac{h}{2t}$, because the best $y$ can be half a cell away from the grid.

::: check chk:pcs-lax-oleinik
1. Compute $y(x, t)$ and $u$ for $f(u) = \frac12 u^2$ and $g(x) = x$. How large is $u_x$?
2. Find $U$ and its minimum points for $g = 1$ for $x < 0$ and $g = 0$ for $x > 0$. Where are there two minimum points?
3. Where does Step 5 use that $f$ is convex, and where that $u$ does not rise fast?
:::
