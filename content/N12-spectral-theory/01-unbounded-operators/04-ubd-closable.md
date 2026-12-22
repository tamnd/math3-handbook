---
title: Closable operators and cores
---

The operator $A_c$ is not closed, but it has the closed extensions $A_0$ and $A_{max}$. Most operators of physics are first written down on a small domain of smooth functions, where the formulas make sense, and the closed operator is found afterwards. This section asks when that is possible, and how small the first domain may be.

## Closable operators

::: definition def:ubd-closable (Closable operator)
An operator $A$ in $\mathcal{H}$ is a **closable operator** if it has a closed extension: a closed operator $B$ with $A \subset B$.
:::

::: proposition prop:ubd-closable-criterion (When an operator is closable)
For an operator $A$ in $\mathcal{H}$ the following are equivalent.

1. $A$ is closable.
2. If $x_n \in D(A)$, $x_n \to 0$ and $A x_n \to y$, then $y = 0$.
3. The closure $\overline{\Gamma(A)}$ in $\mathcal{H} \oplus \mathcal{H}$ is the graph of an operator.

Then the operator of part 3 is a closed extension of $A$, and it is contained in every closed extension of $A$.
:::

::: proof
1 implies 2. Let $B$ be closed with $A \subset B$, and let $x_n \in D(A)$ with $x_n \to 0$ and $A x_n \to y$. Then $B x_n = A x_n \to y$, so by @eq:ubd-closed-sequences for $B$, $0 \in D(B)$ and $y = B 0 = 0$.

2 implies 3. The closure $G = \overline{\Gamma(A)}$ is a closed subspace. Let $(x, y)$ and $(x, y')$ lie in $G$. There are $x_n, x_n' \in D(A)$ with $x_n \to x$, $A x_n \to y$, $x_n' \to x$ and $A x_n' \to y'$. Then $x_n - x_n' \to 0$ and $A (x_n - x_n') \to y - y'$, so $y = y'$ by part 2. Hence each $x$ has at most one $y$ with $(x, y) \in G$. Let $D$ be the set of the $x$ that have one, and let $B x$ be that $y$. Since $G$ is a subspace, $D$ is a subspace and $B$ is linear, and $\Gamma(B) = G$.

3 implies 1. Let $\overline{\Gamma(A)} = \Gamma(B)$. The graph of $B$ is closed and contains $\Gamma(A)$, so $B$ is a closed extension of $A$.

For the last claim, let $C$ be closed with $A \subset C$. Then $\Gamma(C)$ is a closed set containing $\Gamma(A)$, so it contains $\overline{\Gamma(A)} = \Gamma(B)$, that is, $B \subset C$.
:::

@exr:ubd-closable-graph proves the same from the graph itself, without sequences.

::: definition def:ubd-closure (Closure of an operator)
Let $A$ be closable. The **closure of an operator** $A$ is the operator $\overline{A}$ with $\Gamma(\overline{A}) = \overline{\Gamma(A)}$, which is the smallest closed extension of $A$ by @prop:ubd-closable-criterion.
:::

Unwinding the graph, $x \in D(\overline{A})$ when there are $x_n \in D(A)$ with $x_n \to x$ and $A x_n$ convergent, and then $\overline{A} x = \lim A x_n$. So $D(\overline{A})$ is the closure of $D(A)$ in the graph norm of $\overline{A}$. A closed operator is closable and equals its closure. Every bounded operator $T$ on $\mathcal{H}$ is closed, so its restriction to any subspace is closable, with the closure $T$ on the closure of that subspace.

::: example ex:ubd-not-closable
Fix $h \in L^2(\mathbb{R})$ with $h \ne 0$, and let $A f = f(0) h$ on $D(A) = C_c(\mathbb{R})$, which is dense in $L^2(\mathbb{R})$ since it contains $C_c^\infty(\mathbb{R})$ (@prop:ftr-schwartz-dense). Let $f_n(x) = \max(0, 1 - n |x|)$, a tent of height $1$ on $[-\frac1n, \frac1n]$. Then
$$ \lVert f_n \rVert_2^2 = 2 \int_0^{1/n} (1 - n x)^2 \, dx = \frac{2}{3n} \to 0 , \qquad A f_n = h \ \text{ for all } n . $$
So $f_n \to 0$ and $A f_n \to h \ne 0$, and $A$ is not closable by @prop:ubd-closable-criterion (@fig:ubd-not-closable). The closure of $\Gamma(A)$ is a subspace that contains $(0, h)$ and every $(f, f(0) h)$, so it contains $(f, c h)$ for all $f \in C_c(\mathbb{R})$ and $c \in \mathbb{C}$. Hence it is all of $L^2(\mathbb{R}) \oplus \mathbb{C} h$.
:::

::: figure fig:ubd-not-closable {fig=n12-ubd-not-closable width=0.95}
Left: the tents $f_n$ for $n = 1, 2, 4, 8$. Right: the graph of $A$ on the line spanned by $f_n$, drawn in the plane with the coordinates $\lVert f \rVert_2$ and the multiple of $h$ in $A f$. It is the line through $0$ with the slope $\sqrt{3n/2}$, and these lines tend to the vertical axis as $n$ grows. The point $(f_n, h)$ on each line tends to $(0, h)$.
:::

The example is no accident. Let $\varphi$ be a linear functional on a subspace $D$ of $\mathcal{H}$ that is not bounded, and let $A x = \varphi(x) h$. There are $x_n \in D$ with $\lVert x_n \rVert < \frac1n$ and $|\varphi(x_n)| \ge 1$, and $y_n = x_n / \varphi(x_n)$ has $y_n \to 0$ and $A y_n = h$. So $A$ is not closable. A bounded $\varphi$, on the other hand, gives a bounded $A$, which is closable.

## Cores

A closed operator is often known only through a small subspace of its domain, on which one can compute.

::: definition def:ubd-core (Core)
Let $A$ be closable. A subspace $D \subset D(A)$ is a **core of an operator** $A$ if the closure of the restriction $A|_D$ is $\overline{A}$.
:::

Since $\overline{A|_D} \subset \overline{A}$ always, $D$ is a core if and only if $D$ is dense in $D(\overline{A})$ for the graph norm of $\overline{A}$. By definition $D(A)$ itself is a core for $\overline{A}$. Operator cores are where one checks a property of a closed operator: if $\lVert A x \rVert \le c \lVert x \rVert$ on a core, the same holds on $D(\overline{A})$.

::: example ex:ubd-core-interval
By @ex:ubd-cc-not-closed and @exr:ubd-closure-cc, $C_c^\infty(0, 1)$ is a core for the operator $A_{00}$, the derivative on the $u \in H^1(0, 1)$ with $u(0) = u(1) = 0$. It is not a core for $A_0$: the graph norm controls $u(1)$ by @eq:ubd-sup-bound, so $u(1) = 0$ survives in the limit. Indeed $u(x) = x$ lies in $D(A_0)$, and for $v \in C_c^\infty(0, 1)$, @eq:ubd-sup-bound gives $1 = |u(1) - v(1)| \le \sqrt 2 \lVert u - v \rVert_{A_0}$.
:::

On $\mathbb{R}^n$ there is no boundary, and the smooth functions with compact support are a core for the Laplacian. Let $-\Delta$ act on
$$ D(-\Delta) = H^2(\mathbb{R}^n) = \{ u \in L^2(\mathbb{R}^n) : (1 + |\xi|^2) \hat u \in L^2 \} . $$ {#eq:ubd-laplacian-domain}
By @prop:tdis-sobolev-integer, $\Delta u \in L^2$ for $u \in H^2(\mathbb{R}^n)$, and by @prop:fpde-laplacian-multiplier, $\widehat{-\Delta u}(\xi) = 4\pi^2 |\xi|^2 \hat u(\xi)$, with the transform of N8.

::: proposition prop:ubd-laplacian-core (A core for the Laplacian)
The operator $-\Delta$ on $H^2(\mathbb{R}^n)$ is closed, its graph norm is equivalent to the norm of $H^2(\mathbb{R}^n)$, and $C_c^\infty(\mathbb{R}^n)$ is a core of it.
:::

::: proof
By the Plancherel theorem (@thm:plch-plancherel),
$$ \lVert u \rVert^2 + \lVert \Delta u \rVert^2 = \int_{\mathbb{R}^n} (1 + 16 \pi^4 |\xi|^4) \, |\hat u(\xi)|^2 \, d\xi . $$
With $t = |\xi|^2$, the quotient $(1 + 16\pi^4 t^2) / (1 + t)^2$ is continuous and positive on $[0, \infty)$ and tends to $16\pi^4$ as $t \to \infty$, so it lies between two constants $c, C > 0$. Hence $c \lVert u \rVert_{H^2}^2 \le \lVert u \rVert_{-\Delta}^2 \le C \lVert u \rVert_{H^2}^2$. The space $H^2(\mathbb{R}^n)$ is complete, so $D(-\Delta)$ is complete in the graph norm, and $-\Delta$ is closed by @prop:ubd-closed-graph-norm.

It remains to show that $C_c^\infty(\mathbb{R}^n)$ is dense in $H^2(\mathbb{R}^n)$. First, $\mathcal{S}(\mathbb{R}^n)$ is dense. Let $u \in H^2$ and $w = (1 + |\xi|^2) \hat u \in L^2$. By @prop:ftr-schwartz-dense there are $\psi_k \in C_c^\infty(\mathbb{R}^n)$ with $\psi_k \to w$ in $L^2$. The function $\psi_k / (1 + |\xi|^2)$ lies in $C_c^\infty \subset \mathcal{S}$, so it is $\hat u_k$ for some $u_k \in \mathcal{S}(\mathbb{R}^n)$, and $\lVert u_k - u \rVert_{H^2} = \lVert \psi_k - w \rVert_2 \to 0$.

Second, each $\varphi \in \mathcal{S}(\mathbb{R}^n)$ is a limit of functions in $C_c^\infty$. Let $\chi \in C_c^\infty(\mathbb{R}^n)$ with $0 \le \chi \le 1$ and $\chi = 1$ on the ball $|x| \le 1$, and let $\varphi_R(x) = \chi(x / R) \varphi(x)$. Then $\varphi_R \to \varphi$ in $L^2$ by dominated convergence (@thm:mct-dominated), and
$$ \Delta \varphi_R - \Delta \varphi = \big( \chi(x/R) - 1 \big) \Delta \varphi + \frac{2}{R} \nabla \chi(x/R) \cdot \nabla \varphi + \frac{1}{R^2} (\Delta \chi)(x/R) \, \varphi . $$ {#eq:ubd-cutoff-laplacian}
Each term tends to $0$ in $L^2$: the first by dominated convergence, the other two because $\nabla \chi$ and $\Delta \chi$ are bounded and $\nabla \varphi, \varphi \in L^2$. So $\varphi_R \to \varphi$ in the graph norm. Together, $C_c^\infty(\mathbb{R}^n)$ is dense in $D(-\Delta)$ for the graph norm, which is the claim.
:::

@fig:ubd-core shows the second step for $\varphi(x) = 1 / (1 + x^2)$ on $\mathbb{R}$, which lies in $H^2(\mathbb{R})$ but not in $\mathcal{S}(\mathbb{R})$. The cut-off step works for it as well: @eq:ubd-cutoff-laplacian holds for every $u \in H^2(\mathbb{R}^n)$, and its terms tend to $0$ since $\nabla u \in L^2$ by @prop:tdis-sobolev-integer. @exr:ubd-graph-norm-h2 finds the best constants $c$ and $C$ of the proof for $n = 1$.

::: figure fig:ubd-core {fig=n12-ubd-core width=0.95}
Left: $\varphi(x) = 1/(1 + x^2)$ and its cut-offs $\chi(x/R) \varphi$ for $R = 2$ and $R = 4$, where $\chi$ is $1$ on $[-1, 1]$ and $0$ outside $[-2, 2]$. Right: the distance $\lVert \chi(\cdot / R) \varphi - \varphi \rVert$ in the graph norm of $-d^2/dx^2$ against $R$, on logarithmic scales. It falls like $R^{-3/2}$, the rate of the $L^2$ norm of $\varphi$ outside $[-R, R]$.
:::

::: pitfall
A dense subspace of $D(A)$ need not be a core. Density must hold in the graph norm, not in the norm of $\mathcal{H}$. The space $C_c^\infty(0, 1)$ is dense in $L^2(0, 1)$, and so dense in $D(A_0)$ in the norm of $L^2$, but it is not a core for $A_0$ (@ex:ubd-core-interval).
:::

::: check chk:ubd-closable
1. Let $A$ be closable. Is $D(\overline{A})$ always larger than $D(A)$?
2. Why does the operator $A f = f(0) h$ of @ex:ubd-not-closable fail @prop:ubd-closable-criterion part 3?
3. Is $C_c^\infty(\mathbb{R})$ a core for $M_x$ on $L^2(\mathbb{R})$?
:::
