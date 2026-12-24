---
title: The sharp Sobolev inequality
---

The inequality of Sobolev for $p = 1$ bounds the norm of $u$ in $L^{n/(n-1)}$ by the integral of $|\nabla u|$. N11 proves it with the constant $\frac{1}{2\sqrt n}$. For $u = 1_E$ the two sides are $|E|^{(n-1)/n}$ and $P(E)$. So the best constant for sets is known, and the coarea formula carries it over to functions.

::: theorem thm:isop-sobolev (Sharp Sobolev inequality for $p = 1$)
Let $u \in BV(\mathbb{R}^n)$. Then $u \in L^{n/(n-1)}(\mathbb{R}^n)$ and
$$ \lVert u \rVert_{n/(n-1)} \le \frac{1}{n \omega_n^{1/n}} \, |Du|(\mathbb{R}^n) . $$ {#eq:isop-sobolev}
There is equality for $u = 1_B$ with a ball $B$, so no smaller constant is possible.
:::

::: proof
Let $p = \frac{n}{n-1}$ and $\kappa = \frac{1}{n \omega_n^{1/n}}$.

*Step 1: $u \ge 0$.* Let $g \ge 0$ with $\lVert g \rVert_n = 1$. For a set $A$ of finite measure Hölder's inequality gives $\int_A g \le |A|^{1/p}$. The sets $\{u > t\}$ with $t > 0$ have finite measure. So by Tonelli's theorem, @thm:isop-inequality and @thm:fper-coarea
$$ \int u g \, dx = \int_0^\infty \int_{\{u > t\}} g \, dx \, dt \le \int_0^\infty |\{u > t\}|^{1/p} \, dt \le \kappa \int_0^\infty P(\{u > t\}) \, dt = \kappa \, |Du|(\mathbb{R}^n) . $$ {#eq:isop-layers}
Let $w = \min(u, m)$ with $m > 0$. It is bounded and integrable, so $w \in L^p$. If $w \ne 0$, then take $g = w^{p-1} / \lVert w \rVert_p^{p-1}$. Because $(p - 1) n = p$, it has $\lVert g \rVert_n = 1$. So $\lVert w \rVert_p = \int w g \le \int u g \le \kappa |Du|(\mathbb{R}^n)$. Let $m \to \infty$.

*Step 2: any $u$.* For $t > 0$ the set $\{|u| > t\}$ is the union of $\{u > t\}$ and $\{u < -t\}$. The complement of the second set is $\{u \ge -t\}$. It differs from $\{u > -t\}$ by a null set for all but countably many $t$. By @prop:fper-union and @thm:fper-coarea
$$ |D|u||(\mathbb{R}^n) \le \int_0^\infty P(\{u > t\}) \, dt + \int_0^\infty P(\{u > -t\}) \, dt = |Du|(\mathbb{R}^n) . $$ {#eq:isop-absolute-value}
So @eq:isop-sobolev for $|u|$ gives it for $u$. The case $u = 1_B$ is the case of equality in @thm:isop-inequality.
:::

The two inequalities are equivalent. We proved the one for functions from the one for sets. If we put $u = 1_E$ into @eq:isop-sobolev, then we get the one for sets back. The proof of Section 7.3 made the same step in the other direction: @prop:isop-functions is @eq:isop-sobolev for nonnegative functions in $C_c^1(\mathbb{R}^n)$.

| $n$ | $2$ | $3$ | $4$ |
| --- | --- | --- | --- |
| best constant $\frac{1}{n \omega_n^{1/n}}$ | $0.2821$ | $0.2068$ | $0.1677$ |
| constant $\frac{1}{2 \sqrt n}$ of N11 | $0.3536$ | $0.2887$ | $0.2500$ |

A function in $W^{1,1}(\mathbb{R}^n)$ that is not $0$ never gives equality, because by @exr:isop-extremal only multiples of $1_B$ do. But the constant is best for these functions too. Take $u_\varepsilon(x) = \min \big( 1, \frac1\varepsilon (1 + \varepsilon - |x|)^+ \big)$, which falls from $1$ to $0$ between the radii $1$ and $1 + \varepsilon$. Then $\int |\nabla u_\varepsilon| = \frac{\omega_n}{\varepsilon} \big( (1 + \varepsilon)^n - 1 \big) \to n \omega_n$, and $\lVert u_\varepsilon \rVert_{n/(n-1)} \to \omega_n^{(n-1)/n}$.

For the norm of $\nabla u$ in $L^p$ with $1 < p < n$ the best constant is another one, and there are functions with equality. Talenti found it with the rearrangement of the next section [@talenti1976].

::: check chk:isop-sobolev
1. Which two inequalities in @eq:isop-layers must be equalities if $u$ gives equality in @eq:isop-sobolev?
2. Check @eq:isop-sobolev for $n = 2$ and the cone $u(x) = (1 - |x|)^+$.
3. Let $u = 1_{B} - 1_{B'}$ for two balls with the same radius and disjoint closures. Is there equality in @eq:isop-sobolev?
:::
