---
title: Compact support in two or more variables
---

In the plane infinitely many numbers must be 0 before $\bar\partial u = f$ has a solution with compact support. With two variables there are two equations for one function, and you may expect even more conditions. The opposite is true.

## Two variables

Let $f = f_1 \, d\bar z + f_2 \, d\bar w$ be a $(0, 1)$-form on $\mathbb{C}^2$ with compact support and $\bar\partial f = 0$. In coordinates this condition is $\frac{\partial f_2}{\partial \bar z} = \frac{\partial f_1}{\partial \bar w}$. For fixed $z$ we use only the second equation $\frac{\partial u}{\partial \bar w} = f_2$ and take the transform
$$ u(z, w) = \frac1\pi \int_{\mathbb{C}} \frac{f_2(z, \zeta)}{w - \zeta} \, d\lambda(\zeta) . $$ {#eq:hart-two}
Look at a line $z = \text{constant}$ far away. It does not meet the support of $f$, so $f_2(z, \cdot) = 0$ and $u(z, \cdot) = 0$ on this whole line. And $u$ is holomorphic outside the support. So $u$ is 0 on an open set, and then on everything that is connected with it outside the support. @fig:hart-support shows this.

::: figure fig:hart-support {fig=n15-hart-support width=0.65}
The support of $f$ in $\mathbb{C}^2$, drawn with one real direction for $z$ and one for $w$. The vertical lines on the right miss the support, so $u = 0$ on them. Outside the support $u$ is holomorphic, and the value 0 goes on to the whole light region. In the small hole $u$ can be different from 0.
:::

The argument also says something about moments. For each fixed $z$ the function $u(z, \cdot)$ has compact support. So all moments $\int \zeta^j f_2(z, \zeta) \, d\lambda(\zeta)$ are 0, for each $z$ and each $j$. You can also see this directly. By $\frac{\partial f_2}{\partial \bar z} = \frac{\partial f_1}{\partial \bar w}$ the moment is an entire function of $z$, and it is 0 for large $\lvert z \rvert$. The condition $\bar\partial f = 0$ contains all moment conditions.

## The theorem

::: theorem thm:hart-compact (The equation with compact support) {lean="none: not in Mathlib"}
Let $n \ge 2$ and $1 \le k \le \infty$. Let $f = \sum_j f_j \, d\bar z_j$ be a form of type $(0, 1)$ on $\mathbb{C}^n$ with $f_j \in C^k_c(\mathbb{C}^n)$ and $\bar\partial f = 0$. Then there is exactly one function $u \in C^1_c(\mathbb{C}^n)$ with $\bar\partial u = f$. It is of class $C^k$, and it is 0 on the unbounded component of $\mathbb{C}^n \setminus \operatorname{supp} f$.
:::

Here $\operatorname{supp} f$ is the union of the supports of the $f_j$.

::: proof
Write the points as $(z', w)$ with $w = z_n$, and put
$$ u(z', w) = \frac1\pi \int_{\mathbb{C}} \frac{f_n(z', \zeta)}{w - \zeta} \, d\lambda(\zeta) . $$ {#eq:hart-compact}

*The equations.* By @prop:hart-transform with the parameters $z' \in \mathbb{C}^{n-1}$, $u$ is of class $C^k$ and $\bar\partial_n u = f_n$. Let $j < n$. The derivative $\bar\partial_j$ goes to $f_n$, and $\bar\partial_j f_n = \bar\partial_n f_j$ by @eq:hsev-compatible. So
$$ \bar\partial_j u(z', w) = \frac1\pi \int_{\mathbb{C}} \frac{\partial f_j}{\partial \bar\zeta}(z', \zeta) \, \frac{1}{w - \zeta} \, d\lambda(\zeta) = f_j(z', w) $$
by @eq:hart-pompeiu-compact for the function $f_j(z', \cdot)$, which is of class $C^1$ with compact support.

*The support.* Choose $R$ with $\operatorname{supp} f \subseteq \overline{B}(0, R)$. The set $\{ \lvert z \rvert > R \}$ is connected and lies in the complement of $\operatorname{supp} f$. So it lies in one component $U$. Each other component is a subset of $\overline{B}(0, R)$, so $U$ is the only unbounded one. Since $\bar\partial u = 0$ outside $\operatorname{supp} f$, $u$ is holomorphic on the domain $U$. The points with $\lvert z' \rvert > R$ are an open set, not empty because $n \ge 2$, and they lie in $U$. There $f_n(z', \cdot) = 0$, so $u = 0$. By @thm:hsev-identity $u = 0$ on $U$. The complement of $U$ is closed and lies in $\overline{B}(0, R)$, so $u$ has compact support.

*There is one solution.* The difference of two solutions of class $C^1$ with compact support is holomorphic on $\mathbb{C}^n$ and 0 for large $\lvert z \rvert$. By @thm:hsev-identity it is 0.
:::

The condition $n \ge 2$ enters in one place only, where $z'$ leaves the ball. For $n = 1$ there is no $z'$, and the transform of a function with $m_0 \ne 0$ is not 0 near infinity.

If $u$ is known, then $f_j = \bar\partial_j u$, and each transform gives $u$ back. So the special role of the last variable is only in the proof: the transform of $f_1$ in $z_1$ is the same function $u$.

::: example ex:hart-shell-form (A form with a hole in its support)
Let $\chi \in C^\infty_c(\mathbb{C}^2)$ be 1 for $\lvert (z, w) \rvert \le 1$ and 0 for $\lvert (z, w) \rvert \ge 2$, and let $f = \bar\partial \chi$. The support of $f$ lies in the shell $1 \le \lvert (z, w) \rvert \le 2$. The solution with compact support is $\chi$, and it is 1 in the hole. The theorem says $u = 0$ on the unbounded component only.
:::

::: check chk:hart-compact
1. Let $\varphi \in C^\infty_c(\mathbb{C})$ and $f = \varphi(w) \, d\bar w$ on $\mathbb{C}^2$. Is $\bar\partial f = 0$? Why does @thm:hart-compact not give a solution with compact support?
2. In the proof, which step uses $\bar\partial f = 0$, and what is still true for $u$ without this condition?
3. Can the support of $u$ be larger than the support of $f$?
:::
