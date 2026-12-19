---
title: Averages over balls
---

In $\mathbb{R}^n$ with the Euclidean norm $|x|$, let $B(x, r) = \{ y : |y - x| < r \}$ be the open ball of radius $r > 0$ around $x$. By @prop:omeas-dilation, $m(B(x, r)) = r^n m(B(0, 1))$. On $\mathbb{R}$ the ball is the interval $(x - r, x + r)$ of length $2r$. To average $f$ over every ball, $f$ must be integrable on bounded sets, but not on all of $\mathbb{R}^n$.

::: definition def:ldiff-locally-integrable (Locally integrable function)
A measurable function $f : \mathbb{R}^n \to \mathbb{R}$ is **locally integrable** if $\int_K |f| \, dm < \infty$ for every compact set $K \subseteq \mathbb{R}^n$. These functions form the space $L^1_{\mathrm{loc}}(\mathbb{R}^n)$.
:::

Continuous functions are locally integrable, and so is each $f \in L^p(\mathbb{R}^n)$ with $1 \le p \le \infty$, by Hölder's inequality on $K$ (@thm:lsp-holder). The function $1 / |x|$ on $\mathbb{R}$ is not, since its integral over $[-1, 1]$ is infinite. For $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$, $x \in \mathbb{R}^n$ and $r > 0$, the average of $f$ over $B(x, r)$ is
$$ A_r f(x) = \frac{1}{m(B(x, r))} \int_{B(x, r)} f \, dm . $$ {#eq:ldiff-average}
On $\mathbb{R}$ it is the window average $A_h f$ of Chapter 1 with $h = r$, since the two ends of the window form a null set. @fig:ldiff-averages shows it as the height of a rectangle.

::: figure fig:ldiff-averages {fig=n6-ldiff-averages width=0.95}
Left: the continuous function $f(x) = 1 + \frac12 \sin 3x + \frac{x}{4}$ (ink), and the rectangle over the window $(x_0 - r, x_0 + r)$ with $x_0 = 1$ and $r = 0.6$ that has the same area as the region under $f$. Its height is $A_r f(x_0) \approx 1.288$. Right: $A_r f(x_0)$ against $r$ (accent). It tends to $f(x_0) \approx 1.321$, and it stays between the dashed curves $f(x_0) \pm \omega(r)$, where $\omega(r)$ is the largest value of $|f(y) - f(x_0)|$ on the window.
:::

::: proposition prop:ldiff-continuous-averages (Averages of continuous functions)
Let $f \in L^1_{\mathrm{loc}}(\mathbb{R}^n)$.

1. For each $r > 0$ the function $x \mapsto A_r f(x)$ is continuous on $\mathbb{R}^n$.
2. If $f$ is continuous at $x$, then $A_r f(x) \to f(x)$ as $r \to 0$.
3. If $f$ is uniformly continuous, then $A_r f \to f$ uniformly on $\mathbb{R}^n$ as $r \to 0$.
:::

::: proof
Since $\int_{B(x, r)} f(x) \, dy = f(x) \, m(B(x, r))$,
$$ |A_r f(x) - f(x)| \le \frac{1}{m(B(x, r))} \int_{B(x, r)} |f(y) - f(x)| \, dy \le \sup_{|y - x| < r} |f(y) - f(x)| . $$ {#eq:ldiff-average-error}
The supremum tends to $0$ when $f$ is continuous at $x$, and uniformly in $x$ when $f$ is uniformly continuous. This proves parts 2 and 3.

For part 1, let $x_k \to x$. The sphere $\{ y : |y - x| = r \}$ lies in $B(x, r + \delta) \setminus B(x, r - \delta)$ for each small $\delta > 0$, a set of measure $((r + \delta)^n - (r - \delta)^n) \, m(B(0, 1))$. So the sphere is null, and for $y$ off it $\mathbf{1}_{B(x_k, r)}(y) \to \mathbf{1}_{B(x, r)}(y)$. When $|x_k - x| < 1$, the functions $f \mathbf{1}_{B(x_k, r)}$ are bounded by $|f| \mathbf{1}_{B(x, r + 1)}$, which is integrable. Dominated convergence (@thm:mct-dominated) gives $\int_{B(x_k, r)} f \to \int_{B(x, r)} f$, and $m(B(x_k, r)) = m(B(x, r))$.
:::

For a function with a jump the limit can differ from $f(x)$: for $f = \mathbf{1}_{[0, 1]}$, $A_r f(0) = \frac12$ for $r \le 1$ (@fig:riem-milestone). The averages also do not see null sets. For $f = \mathbf{1}_{\mathbb{Q}}$ every average is $0$, so the limit is $0 \ne f(x)$ at each rational $x$. The best we can hope for is a limit equal to $f(x)$ at almost every $x$.

::: check chk:ldiff-averages
1. Find $A_r f(x)$ for $f(x) = x^2$ on $\mathbb{R}$.
2. In $\mathbb{R}^2$, let $f$ be the indicator of the half plane $\{ (y_1, y_2) : y_1 \ge 0 \}$. Find $A_r f(0)$.
3. Is $|x|^{-1/2}$ locally integrable on $\mathbb{R}$?
:::
