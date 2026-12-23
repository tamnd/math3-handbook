---
title: Test functions
---

A distribution acts on smooth functions that vanish outside a compact set. This section builds them and shows that they approximate integrable and continuous functions.

## The bump

An analytic function that vanishes on an interval vanishes everywhere, so a nonzero smooth function with compact support is not analytic. The function $e^{-1/t}$ gives one.

::: proposition prop:lcvx-bump (The bump function)
Let $h(t) = e^{-1/t}$ for $t > 0$ and $h(t) = 0$ for $t \le 0$.

1. The function $h$ has derivatives of all orders on $\mathbb{R}$. For $t > 0$, $h^{(k)}(t) = P_k(1/t) \, e^{-1/t}$ with a polynomial $P_k$ of degree $2 k$, and $h^{(k)}(t) = 0$ for $t \le 0$.
2. The function $\psi(x) = h(1 - |x|^2)$ on $\mathbb{R}^n$ has derivatives of all orders. It is positive for $|x| < 1$, it is $0$ for $|x| \ge 1$, and $\psi(0) = 1/e$.
:::

::: proof
Part 1. Let $P_0 = 1$ and $P_{k+1}(s) = s^2 \big( P_k(s) - P_k'(s) \big)$. With $s = 1/t$ and $ds/dt = -s^2$, the derivative of $P_k(s) e^{-s}$ is $-s^2 (P_k'(s) - P_k(s)) e^{-s} = P_{k+1}(s) e^{-s}$. So the formula holds on $t > 0$ by induction. At $t = 0$, assume that $h^{(k)}(0) = 0$. The right difference quotient is $h^{(k)}(t)/t = s P_k(s) e^{-s} \to 0$ as $s \to \infty$, and the left quotient is $0$. So $h^{(k+1)}(0) = 0$.

Part 2 follows from the chain rule, and from $h(t) > 0$ exactly for $t > 0$.
:::

::: lean prop:lcvx-bump
:::

On $\mathbb{R}$, $\psi(x) = e^{-1/(1 - x^2)}$ for $|x| < 1$. Near $0$, $\psi(x) = e^{-1} e^{-x^2 - x^4 - \cdots}$, so $\psi'(0) = 0$ and $\psi''(0) = -2/e$. @fig:lcvx-bump shows $\psi$ and its first two derivatives.

::: figure fig:lcvx-bump {fig=n7-lcvx-bump width=0.95}
The bump $\psi$ on $\mathbb{R}$, its first derivative and its second derivative, on $[-1.2, 1.2]$. All three vanish outside $[-1, 1]$.
:::

The function $\psi((x - a)/r)$ is positive exactly on the ball $B(a, r)$.

## The space of test functions

The support $\operatorname{supp} f$ of a continuous function $f$ on $\Omega$ is the closure in $\Omega$ of the set where $f \ne 0$, as in G1.

::: definition def:lcvx-test-function (Test functions)
A **smooth function with compact support** on $\Omega$ is a function $\varphi \in C^\infty(\Omega)$ whose support is a compact subset of $\Omega$. These functions form the space $C_c^\infty(\Omega)$. For a compact set $K \subseteq \Omega$, $\mathcal{D}_K$ is the subspace of the $\varphi$ with $\operatorname{supp} \varphi \subseteq K$, with the norms
$$ p_m(\varphi) = \max_{|\alpha| \le m} \sup_{x \in \Omega} |\partial^\alpha \varphi(x)| \qquad (m = 0, 1, 2, \ldots) . $$ {#eq:lcvx-pm}
The **space of test functions** $\mathcal{D}(\Omega)$ is $C_c^\infty(\Omega)$ with the following convergence. A sequence $\varphi_j \to \varphi$ in $\mathcal{D}(\Omega)$ if there is one compact set $K \subseteq \Omega$ with $\operatorname{supp} \varphi_j \subseteq K$ for all $j$, and $\partial^\alpha \varphi_j \to \partial^\alpha \varphi$ uniformly for each multi-index $\alpha$.
:::

::: lean def:lcvx-test-function
:::

So $\varphi_j \to \varphi$ in $\mathcal{D}(\Omega)$ exactly when all $\varphi_j$ and $\varphi$ lie in one $\mathcal{D}_K$ and converge in its topology. Each $\mathcal{D}_K$ is a Fréchet space, by the proof of @exr:lcvx-smooth-complete with partial derivatives.

For example, $\frac1j \psi \to 0$ in $\mathcal{D}(\mathbb{R})$. The functions $\theta_j(x) = \psi(x - j)$ tend to $0$ at each $x$, but they do not converge in $\mathcal{D}(\mathbb{R})$, since the supports $[j - 1, j + 1]$ lie in no compact set.

## No norm gives the convergence

The second example shows why $\mathcal{D}(\Omega)$ has no norm. Let $\lVert \cdot \rVert$ be any norm on $C_c^\infty(\Omega)$. Choose points $x_k \in \Omega$ that leave every compact subset of $\Omega$, and radii $r_k > 0$ with $\overline{B}(x_k, r_k) \subseteq \Omega$. Let $\psi_k(x) = \psi((x - x_k)/r_k)$, and let
$$ \theta_k = \frac{1}{k \, \lVert \psi_k \rVert} \, \psi_k . $$
Then $\lVert \theta_k \rVert = 1/k \to 0$. But $\theta_k(x_k) > 0$, so the supports of the $\theta_k$ lie in no compact subset of $\Omega$, and $\theta_k$ does not converge to $0$ in $\mathcal{D}(\Omega)$. So the convergence in $\mathcal{D}(\Omega)$ is not the convergence of any norm.

Schwartz gave $\mathcal{D}(\Omega)$ a locally convex topology whose convergent sequences are those of @def:lcvx-test-function, and that topology is not given by any metric [@rudin1991]. This chapter uses only sequences.

## Mollifiers

Let $\rho = \psi / \int \psi$ on $\mathbb{R}^n$, and $\rho_\varepsilon(x) = \varepsilon^{-n} \rho(x/\varepsilon)$. Then $\rho_\varepsilon \ge 0$, $\rho_\varepsilon = 0$ for $|x| \ge \varepsilon$, and $\int \rho_\varepsilon = 1$. This is the mollifier of N6 (@def:lsp-mollifier), written $\rho_\varepsilon$ here since $\varphi$ is a test function. For a set $A$ let $A_\varepsilon$ be the set of the points at distance at most $\varepsilon$ from $A$.

::: theorem thm:lcvx-mollifier-density (Mollifiers and density)
1. Let $g$ be integrable on each compact subset of $\mathbb{R}^n$. Then $g * \rho_\varepsilon \in C^\infty(\mathbb{R}^n)$ and $\partial^\alpha (g * \rho_\varepsilon) = g * \partial^\alpha \rho_\varepsilon$. If $g = 0$ almost everywhere outside a set $A$, then $g * \rho_\varepsilon = 0$ outside $A_\varepsilon$.
2. Let $\varphi$ be continuous with compact support in $\mathbb{R}^n$. Then $\varphi * \rho_\varepsilon \to \varphi$ uniformly as $\varepsilon \to 0$. If $\varphi \in C_c^\infty(\mathbb{R}^n)$, then $\partial^\alpha (\varphi * \rho_\varepsilon) \to \partial^\alpha \varphi$ uniformly for each $\alpha$, so $\varphi * \rho_\varepsilon \to \varphi$ in $\mathcal{D}(\mathbb{R}^n)$.
3. Let $1 \le p < \infty$. Then $C_c^\infty(\Omega)$ is dense in $L^p(\Omega)$. Each continuous function with compact support in $\Omega$ is a uniform limit of functions in $C_c^\infty(\Omega)$ with supports in one compact subset of $\Omega$.
:::

::: proof
Part 1. Differentiate $\int g(y) \, \rho_\varepsilon(x - y) \, dy$ under the integral sign (@thm:mct-parameter-derivative), as after @prop:lsp-mollify. Near $x_0$ the bound is $|g(y)| \sup |\partial_j \rho_\varepsilon|$ on $|y - x_0| \le \varepsilon + 1$. If $x \notin A_\varepsilon$, then $\rho_\varepsilon(x - y) = 0$ for $y \in A$.

Part 2. Since $\int \rho_\varepsilon = 1$,
$$ |\varphi * \rho_\varepsilon(x) - \varphi(x)| \le \int |\varphi(x - y) - \varphi(x)| \, \rho_\varepsilon(y) \, dy \le \sup_{|y| \le \varepsilon, \ z \in \mathbb{R}^n} |\varphi(z - y) - \varphi(z)| , $$
which tends to $0$ because $\varphi$ is uniformly continuous. For smooth $\varphi$, differentiating $\int \varphi(x - y) \, \rho_\varepsilon(y) \, dy$ gives $\partial^\alpha (\varphi * \rho_\varepsilon) = (\partial^\alpha \varphi) * \rho_\varepsilon \to \partial^\alpha \varphi$ uniformly. For $\varepsilon \le 1$ all supports lie in $(\operatorname{supp} \varphi)_1$.

Part 3. N6 proved the density for $\Omega = \mathbb{R}^n$ with @thm:lsp-dense. For general $\Omega$, let $K_j$ be the set of the $x \in \Omega$ with $|x| \le j$ and distance at least $1/j$ from $\mathbb{R}^n \setminus \Omega$; for $\Omega = \mathbb{R}^n$, $K_j$ is the ball $|x| \le j$. The $K_j$ are compact, they increase, and their union is $\Omega$. Let $f \in L^p(\Omega)$ and $\eta > 0$. By dominated convergence, $g = f \mathbf{1}_{K_j}$ has $\lVert f - g \rVert_p < \eta$ for some $j$. By part 1 and @prop:lsp-mollify, for small $\varepsilon < 1/(2 j)$ the function $g * \rho_\varepsilon$ is smooth with support in $(K_j)_\varepsilon \subseteq \Omega$, and $\lVert g * \rho_\varepsilon - g \rVert_p < \eta$. For continuous $\varphi$ with compact support $K \subseteq \Omega$, take $\varepsilon$ less than half the distance from $K$ to $\mathbb{R}^n \setminus \Omega$ (any $\varepsilon$ if $\Omega = \mathbb{R}^n$), and use part 2.
:::

::: lean thm:lcvx-mollifier-density
:::

@fig:lcvx-mollifier shows part 1 for a step function with three jumps. Each mollified function differs from the step function only within $\varepsilon$ of the jumps.

::: figure fig:lcvx-mollifier {fig=n7-lcvx-mollifier width=0.95}
The step function that is $1$ on $[-1, 0)$, $2$ on $[0, 1)$ and $0$ elsewhere, and its mollified versions $g * \rho_\varepsilon$ for $\varepsilon = 0.5$, $0.2$ and $0.05$.
:::

On a computer, a function is a list of samples on a grid, and the mollifier becomes a list of weights with sum $1$.

::: algorithm alg:lcvx-mollify (Mollify a sampled function)
1. given samples $g_i$ of a function at the points $a + i h$ for $0 \le i < N$, and a width $\varepsilon \ge h$
2. let $M = \lfloor \varepsilon / h \rfloor$, and set $w_m = \psi(m h / \varepsilon)$ for $|m| \le M$
3. divide each $w_m$ by $\sum_m w_m$, so that the weights have sum $1$
4. for each $i$, set $s_i = \sum_{|m| \le M} w_m \, g_{i - m}$, where $g_{i - m} = 0$ outside the grid
5. return the samples $s_i$
:::

```go file=examples/N7/distrib/distrib.go region=mollify
m := int(eps / h)
w := make([]float64, 2*m+1)
sum := 0.0
for k := -m; k <= m; k++ {
    w[k+m] = Bump(float64(k) * h / eps)
    sum += w[k+m]
}
s := make([]float64, len(g))
for i := range g {
    for k := -m; k <= m; k++ {
        if j := i - k; j >= 0 && j < len(g) {
            s[i] += w[k+m] / sum * g[j]
        }
    }
}
return s
```

Step 3 is the discrete form of $\int \rho_\varepsilon = 1$.

::: check chk:lcvx-test-functions
1. Compute $P_1$ and $P_2$ in @prop:lcvx-bump.
2. Does $\varphi_j(x) = \psi(x) \sin(j x)/j$ converge in $\mathcal{D}(\mathbb{R})$? Does $\varphi_j(x) = \psi(x) \sin(j x)/j^5$?
3. Give a test function on $\mathbb{R}$ that is positive exactly on $(0, 1) \cup (2, 3)$.
:::
