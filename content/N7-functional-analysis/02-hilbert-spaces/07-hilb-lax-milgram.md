---
title: The Lax-Milgram theorem
---

The boundary value problem
$$ -u'' + u = f \quad \text{on } (0, 1) , \qquad u(0) = u(1) = 0 $$
has, for $f = 1$, the solution $u(x) = 1 - \cosh(x - \frac12) / \cosh \frac12$. Indeed $u'' = -\cosh(x - \frac12)/\cosh \frac12$, so $-u'' + u = 1$, and $u(0) = u(1) = 0$. Its top value is $u(\frac12) = 1 - 1/\cosh \frac12 \approx 0.11318$. For a general $f \in L^2[0, 1]$ there is no such formula. This section proves that the problem has exactly one solution in a weak sense, and computes it by the Galerkin method.

## The weak form

Suppose $u$ has two continuous derivatives and solves the problem. Multiply the equation by $v \in H_0^1$ and integrate. Since $v(0) = v(1) = 0$, an integration by parts turns $-\int u'' v$ into $\int u' v'$, and
$$ \int_0^1 (u' v' + u v) = \int_0^1 f v \qquad \text{for all } v \in H_0^1 . $$
This form of the problem needs only one derivative of $u$, in $L^2$. Its left side is a bilinear form in $u$ and $v$, and its right side is a bounded functional of $v$.

::: definition def:hilb-coercive (Bounded and coercive bilinear forms)
Let $H$ be a real Hilbert space and $a : H \times H \to \mathbb{R}$ a [[bilinear-form|bilinear form]]. The form $a$ is bounded if there is a $C$ with $|a(u, v)| \le C \lVert u \rVert \lVert v \rVert$ for all $u, v$. A bounded form $a$ is a **coercive bilinear form** if there is an $\alpha > 0$ with $a(u, u) \ge \alpha \lVert u \rVert^2$ for all $u \in H$.
:::

::: lean def:hilb-coercive
:::

The form need not be symmetric. An inner product is a symmetric coercive form with $\alpha = C = 1$.

::: example ex:hilb-coercive-form (A coercive form on $H_0^1$)
On $H_0^1$ let $a(u, v) = \int_0^1 (u' v' + u v)$. Then $a(u, u) = \lVert u \rVert^2 + \int u^2 \ge \lVert u \rVert^2$, so $\alpha = 1$ works. By Cauchy-Schwarz in $L^2$ and part 2 of @prop:hilb-h01,
$$ \Big| \int_0^1 u v \Big| \le \Big( \int u^2 \Big)^{1/2} \Big( \int v^2 \Big)^{1/2} \le \frac16 \lVert u \rVert \lVert v \rVert , $$
so $|a(u, v)| \le \frac76 \lVert u \rVert \lVert v \rVert$, and $C = \frac76$ works. The form $b(u, v) = a(u, v) + \int_0^1 u' v$ of the equation $-u'' + u' + u = f$ is not symmetric. It is coercive with the same $\alpha$, since $\int u' u = \frac12 (u(1)^2 - u(0)^2) = 0$.
:::

A form can be bounded and fail to be coercive. Let $a(u, v) = \int_0^1 (u' v' - \pi^2 u v)$, the form of $-u'' - \pi^2 u = f$. For $u = \sin \pi x$ we get $a(u, u) = 0$, and $u$ solves $-u'' - \pi^2 u = 0$ with $u(0) = u(1) = 0$, so the solution is not unique. @exr:hilb-lax-milgram-second shows that $\int (u' v' - c u v)$ is coercive for each $c < \pi^2$.

::: definition def:hilb-weak-solution (Weak solution)
Let $f \in L^2[0, 1]$. A weak solution of $-u'' + u = f$ with $u(0) = u(1) = 0$ is a function $u \in H_0^1$ with $a(u, v) = \int_0^1 f v$ for all $v \in H_0^1$, where $a$ is the form of @ex:hilb-coercive-form.
:::

::: lean def:hilb-weak-solution
:::

A solution with two continuous derivatives is a weak solution, by the integration by parts above. Conversely, let a weak solution $u$ have two continuous derivatives, and let $f$ be continuous. Integrate by parts back. Then $g = -u'' + u - f$ is continuous and $\int g v = 0$ for all $v \in H_0^1$. If $g(x_0) > 0$, a small tent $v$ about $x_0$ gives $\int g v > 0$. So $g = 0$, and $u$ solves the problem.

## The theorem

::: theorem thm:hilb-lax-milgram (Lax-Milgram theorem)
Let $H$ be a real Hilbert space, $a$ a coercive bilinear form on $H$ with the constants $C$ and $\alpha$, and $\ell$ a bounded linear functional on $H$. Then there is exactly one $u \in H$ with
$$ a(u, v) = \ell(v) \qquad \text{for all } v \in H , $$
and $\lVert u \rVert \le \lVert \ell \rVert / \alpha$.
:::

::: proof
By @thm:hilb-riesz-frechet there are a bounded linear map $A$ with $a(u, v) = \langle A u, v \rangle$ and a vector $w$ with $\ell(v) = \langle w, v \rangle$, so the equation reads $A u = w$. Here $\lVert A u \rVert^2 = a(u, A u) \le C \lVert u \rVert \lVert A u \rVert$, so $\lVert A \rVert \le C$. For $\rho > 0$ and $v \in H$,
$$ \lVert v - \rho A v \rVert^2 = \lVert v \rVert^2 - 2 \rho \, a(v, v) + \rho^2 \lVert A v \rVert^2 \le (1 - 2 \rho \alpha + \rho^2 C^2) \lVert v \rVert^2 . $$
Take $\rho = \alpha / C^2$ and $T u = u - \rho (A u - w)$. With $v = u - u'$ this gives $\lVert T u - T u' \rVert^2 \le (1 - \alpha^2 / C^2) \lVert u - u' \rVert^2$. So $T$ is a contraction with exactly one fixed point, by @thm:cmap-banach, and the fixed points of $T$ are the solutions. @exr:hilb-lax-milgram-proof gives the details. For the bound, $\alpha \lVert u \rVert^2 \le a(u, u) = \ell(u) \le \lVert \ell \rVert \lVert u \rVert$.
:::

::: lean thm:hilb-lax-milgram
:::

This is the **Lax-Milgram theorem** [@laxmilgram1954]. For a symmetric $a$, the Riesz-Fréchet theorem for the inner product $a$ gives $u$ at once. The theorem is needed for forms that are not symmetric, such as the form $b$ of @ex:hilb-coercive-form.

::: example ex:hilb-lax-milgram-one (The solution for $f = 1$)
Take the form $a$ of @ex:hilb-coercive-form on $H_0^1$, and $\ell(v) = \int_0^1 f v$ with $f \in L^2[0, 1]$, which is bounded by @prop:hilb-h01. The theorem gives exactly one weak solution $u$ for each $f$.

For $f = 1$, the function $u = 1 - \cosh(x - \frac12)/\cosh \frac12$ of the opening has two continuous derivatives, so it is the weak solution. With $\alpha = 1$ and $C = \frac76$ the contraction factor is $\sqrt{1 - 36/49} = \frac{\sqrt{13}}{7} \approx 0.515$. The norm of $\ell$ is $\frac{1}{\sqrt{12}} \approx 0.2887$, by @sec:hilb-riesz. The norm of the solution is
$$ \lVert u \rVert = \Big( \int_0^1 \frac{\sinh^2 (x - \frac12)}{\cosh^2 \frac12} \, dx \Big)^{1/2} = \Big( \frac{\sinh 1 - 1}{2 \cosh^2 \frac12} \Big)^{1/2} \approx 0.2625 , $$
which is less than $\lVert \ell \rVert / \alpha \approx 0.2887$, as the theorem says.
:::

## The Galerkin method

The theorem gives no formula for $u$. The Galerkin method replaces $H$ by a subspace $V$ of finite dimension and solves the same equation there.

::: proposition prop:hilb-galerkin (The Galerkin method)
Let $H$, $a$ and $\ell$ be as in @thm:hilb-lax-milgram, with the solution $u$, and let $V \subseteq H$ be a subspace of finite dimension.

1. There is exactly one $u_V \in V$ with $a(u_V, v) = \ell(v)$ for all $v \in V$.
2. $a(u - u_V, v) = 0$ for all $v \in V$.
3. $\lVert u - u_V \rVert \le \frac{C}{\alpha} \, \operatorname{dist}(u, V)$.
:::

::: proof
1. $V$ is closed, so it is a Hilbert space, and $a$ and $\ell$ restricted to $V$ satisfy the hypotheses of the theorem.
2. Subtract $a(u_V, v) = \ell(v)$ from $a(u, v) = \ell(v)$ for $v \in V$.
3. Let $v \in V$. Then $u_V - v \in V$, and part 2 gives $a(u - u_V, u_V - v) = 0$. So
$$ \alpha \lVert u - u_V \rVert^2 \le a(u - u_V, u - u_V) = a(u - u_V, u - v) \le C \lVert u - u_V \rVert \lVert u - v \rVert . $$
Divide by $\alpha \lVert u - u_V \rVert$, and take the infimum over $v \in V$.
:::

::: lean prop:hilb-galerkin
:::

Part 3 is Céa's lemma. For a symmetric $a$, part 2 says that $u_V$ is the orthogonal projection of $u$ on $V$ for the inner product $a$.

On $H_0^1$ take the hats. Let $h = 1/(n + 1)$ and $x_i = i h$. The hat $\varphi_i$ is $1$ at $x_i$, $0$ at the other nodes and outside $(x_{i-1}, x_{i+1})$, and linear between the nodes. Let $V_n$ be the span of $\varphi_1, \dots, \varphi_n$, the broken lines with the corners at the nodes. Write $u_n = \sum_j c_j \varphi_j$. Then part 1 is the linear system $\sum_j a(\varphi_j, \varphi_i) c_j = \ell(\varphi_i)$. For the form of @ex:hilb-coercive-form,
$$ a(\varphi_i, \varphi_i) = \frac2h + \frac{2h}{3} , \qquad a(\varphi_i, \varphi_{i \pm 1}) = -\frac1h + \frac{h}{6} , $$
and $a(\varphi_i, \varphi_j) = 0$ for $|i - j| \ge 2$. So the matrix is tridiagonal. The value $u_n(x_i)$ is $c_i$.

::: example ex:hilb-galerkin-one (One hat and four hats)
Take $f = 1$ and $n = 1$, so $h = \frac12$ and $\varphi_1$ is the tent with the top $1$ at $\frac12$. Then $a(\varphi_1, \varphi_1) = 4 + \frac13 = \frac{13}{3}$ and $\ell(\varphi_1) = \int_0^1 \varphi_1 = \frac12$, so $c_1 = \frac{3}{26} \approx 0.11538$. The true value is $u(\frac12) \approx 0.11318$.

With $n = 4$ hats, $h = \frac15$, and the system gives the node values $0.073197$, $0.109073$, $0.109073$, $0.073197$. The true values $u(\frac15) \approx 0.072974$ and $u(\frac25) \approx 0.108743$ differ from them by less than $4 \cdot 10^{-4}$. @fig:hilb-galerkin shows $u$, $u_1$ and $u_4$.
:::

::: figure fig:hilb-galerkin {fig=n7-hilb-galerkin width=0.95}
Left: the solution $u$ of $-u'' + u = 1$, $u(0) = u(1) = 0$ (black), with its Galerkin solutions $u_1$ (one hat) and $u_4$ (four hats), which are broken lines. Right: the error $\lVert u - u_n \rVert$ in the norm of $H_0^1$ against the step $h = 1/(n + 1)$, for $n = 1, 2, 4, 9, 19$. The points lie close to the line $0.267 \, h$.
:::

The errors in the figure fall in proportion to $h$. Céa's lemma explains why they tend to $0$. Let $I_n u \in V_n$ be the broken line with $I_n u(x_i) = u(x_i)$. On the cell $(x_i, x_{i+1})$ its slope is $(u(x_{i+1}) - u(x_i)) / h$, which is the mean value of $u'$ on the cell. So $(I_n u)' = E_h u'$, where $E_h g$ takes the mean value of $g$ on each cell. By Cauchy-Schwarz, the square of the mean value of $g$ on a cell is at most the mean value of $|g|^2$, so $\lVert E_h g \rVert_2 \le \lVert g \rVert_2$. For a continuous $g$, let $\omega_g(h)$ be the largest $|g(s) - g(t)|$ with $|s - t| \le h$. Then $|g - E_h g| \le \omega_g(h)$ at each point, so $\lVert g - E_h g \rVert_2 \le \omega_g(h)$. Thus
$$ \lVert u' - E_h u' \rVert_2 \le \lVert u' - g \rVert_2 + \lVert g - E_h g \rVert_2 + \lVert E_h (g - u') \rVert_2 \le 2 \lVert u' - g \rVert_2 + \omega_g(h) . $$
By @thm:lsp-dense, $\lVert u' - g \rVert_2$ can be made small, and then $\omega_g(h) \to 0$ as $h \to 0$, since $g$ is uniformly continuous. So $\operatorname{dist}(u, V_n) \le \lVert u - I_n u \rVert = \lVert u' - E_h u' \rVert_2 \to 0$, and $u_n \to u$ in $H_0^1$ by Céa's lemma. By part 2 of @prop:hilb-h01 the convergence is also uniform.

::: algorithm alg:hilb-galerkin (Galerkin with hats)
1. given $n$ and $f$; let $h = 1/(n + 1)$, $d = 2/h + 2h/3$ and $e = -1/h + h/6$
2. for $i = 1, \dots, n$, let $b_i = h f(i h)$
3. let $e_1' = e / d$ and $c_1 = b_1 / d$
4. for $i = 2, \dots, n$
5. | let $m = d - e \, e_{i-1}'$
6. | let $e_i' = e / m$ and $c_i = (b_i - e \, c_{i-1}) / m$
7. for $i = n - 1, \dots, 1$, let $c_i = c_i - e_i' c_{i+1}$
8. return $c_1, \dots, c_n$, the values of $u_n$ at the nodes
:::

Step 2 replaces $\ell(\varphi_i) = \int f \varphi_i$ by $h f(x_i)$, since $\int \varphi_i = h$. Steps 3 to 7 are Gaussian elimination for a tridiagonal matrix, which costs $O(n)$ operations.

```go file=examples/N7/hilbert/hilbert.go region=galerkin
d, e := 2/h+2*h/3, -1/h+h/6 // the diagonal and the entries next to it
cp := make([]float64, n)    // the new upper entries
c := make([]float64, n)     // first the new right side, then the solution
for i := 0; i < n; i++ {
    b := h * f(float64(i+1)*h)
    if i == 0 {
        cp[i], c[i] = e/d, b/d
        continue
    }
    m := d - e*cp[i-1]
    cp[i], c[i] = e/m, (b-e*c[i-1])/m
}
for i := n - 2; i >= 0; i-- {
    c[i] -= cp[i] * c[i+1]
}
return c
```

::: check chk:hilb-lax-milgram
1. Is $a(u, v) = \int_0^1 (u' v' + 2 u' v + u v)$ coercive on $H_0^1$? Is it symmetric?
2. Write the weak form of $-u'' = 1$, $u(0) = u(1) = 0$. Which $\alpha$ and $C$ work, and what is the weak solution?
3. Solve $-u'' = 1$ by the Galerkin method with one hat. Compare $c_1$ with the true value $u(\frac12)$.
:::
