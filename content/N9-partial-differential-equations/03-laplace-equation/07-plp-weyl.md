---
title: Weyl's lemma
---

## An equation without derivatives of $u$

Let $C_c^\infty(U)$ be the set of functions $\varphi$ on $U$ that have continuous derivatives of all orders and are $0$ outside a compact subset of $U$. Let $u$ be of class $C^2$ on $U$. Two integrations by parts in each variable move the derivatives:
$$ \int_U \Delta u \, \varphi \, dx = \int_U u \, \Delta \varphi \, dx \qquad \text{for all } \varphi \in C_c^\infty(U) . $$ {#eq:plp-parts}
There are no boundary terms, because $\varphi$ is $0$ near $\partial U$. (Extend $\varphi u$ and the other products by $0$ to $\mathbb{R}^n$ and integrate over lines.) So a harmonic $u$ has $\int_U u \, \Delta\varphi \, dx = 0$ for all $\varphi$.

The right side needs no derivatives of $u$. It makes sense for each [[locally-integrable-function]] $u$. Could a function with jumps or kinks satisfy the identity? For other equations this happens. For the wave equation $u_{tt} = u_{xx}$ the function $F(x - t)$ satisfies the matching identity for each locally integrable $F$. For the Laplace equation there are no such solutions.

::: theorem thm:plp-weyl (Weyl's lemma for the Laplacian) {lean="none: Mathlib has no Weyl lemma for weakly harmonic functions or distributions"}
Let $u$ be locally integrable on the open set $U \subseteq \mathbb{R}^n$, and let
$$ \int_U u \, \Delta \varphi \, dx = 0 \qquad \text{for all } \varphi \in C_c^\infty(U) . $$ {#eq:plp-weyl}
Then there is exactly one harmonic function $v$ on $U$ with $u = v$ almost everywhere.
:::

::: proof
The plan has four steps. Cut $u$ off and mollify it. Show that the smooth functions are harmonic on a smaller set. Show that they converge uniformly. Then join the limits.

*Step 1.* Let $V$ be open with compact closure $\bar V \subset U$. Choose $\delta > 0$ such that the compact set $W = \{ x : \operatorname{dist}(x, \bar V) \le \delta \}$ lies in $U$. Let $g = u$ on $W$ and $g = 0$ elsewhere. Then $g \in L^1(\mathbb{R}^n)$, because $u$ is integrable on the compact set $W$. Let $\varphi$ be a [[mollifier]]. By @prop:lsp-mollify, $g_\varepsilon = g * \varphi_\varepsilon$ converges to $g$ in $L^1(\mathbb{R}^n)$ as $\varepsilon \to 0$. By the text after that proposition in @sec:lsp-convolution, $g_\varepsilon$ has continuous derivatives of all orders, and the derivatives fall on $\varphi_\varepsilon$.

*Step 2.* Let $x \in V$ and $0 < \varepsilon < \delta$. The function $\psi(y) = \varphi_\varepsilon(x - y)$ is $0$ for $|x - y| \ge \varepsilon$. So it is $0$ outside a compact subset of $W$, and $\psi \in C_c^\infty(U)$. On $W$ we have $g = u$. Second derivatives in $x$ and in $y$ agree for a function of $x - y$. Hence
$$ \Delta g_\varepsilon(x) = \int g(y) \, \Delta_x \varphi_\varepsilon(x - y) \, dy = \int_U u(y) \, \Delta \psi(y) \, dy = 0 . $$ {#eq:plp-weyl-mollified}
So $g_\varepsilon$ is harmonic on $V$ for all $\varepsilon < \delta$.

*Step 3.* Let $K \subset V$ be compact, and let $r > 0$ be such that $\bar B(x, r) \subseteq V$ for all $x \in K$. For $x \in K$ and $\varepsilon, \eta < \delta$, the mean value property for $g_\varepsilon - g_\eta$ gives
$$ |g_\varepsilon(x) - g_\eta(x)| \le \frac{1}{\omega_n r^n} \int_{B(x, r)} |g_\varepsilon - g_\eta| \, dy \le \frac{1}{\omega_n r^n} \, \lVert g_\varepsilon - g_\eta \rVert_1 . $$ {#eq:plp-l1-to-sup}
The right side does not depend on $x$, and it tends to $0$ as $\varepsilon, \eta \to 0$. So for $\varepsilon = \frac1k$, $k \to \infty$, the functions converge uniformly on each compact subset of $V$. By @prop:plp-limits the limit $v_V$ is harmonic on $V$. On a compact $K \subset V$ the functions also converge to $g = u$ in $L^1(K)$. Hence $\int_K |u - v_V| \, dx = 0$, and $u = v_V$ almost everywhere on $K$. Since $V$ is a countable union of compact sets, $u = v_V$ almost everywhere on $V$.

*Step 4.* Let $V_j = \{ x \in U : |x| < j, \ \operatorname{dist}(x, \mathbb{R}^n \setminus U) > \frac1j \}$, without the second condition if $U = \mathbb{R}^n$. These sets are open and increase to $U$, and their closures are compact subsets of $U$. Let $v_j$ be the harmonic function of step 3 for $V_j$. On $V_j$ both $v_j$ and $v_{j+1}$ are equal to $u$ almost everywhere. They are continuous, and two continuous functions that differ at one point differ on a ball, which has positive measure. So $v_{j+1} = v_j$ on $V_j$. Then $v(x) = v_j(x)$ for $x \in V_j$ defines a harmonic function $v$ on $U$, and $u = v$ almost everywhere, since countably many null sets form a null set. The same argument about continuous functions shows that $v$ is unique.
:::

This is **Weyl's lemma for the Laplacian**. Weyl used it to solve boundary problems by orthogonal projection [@weyl1940]. There one first finds a function in a space of integrable functions and then proves that it is smooth. Chapter 7 follows this path for the eigenfunctions of the Laplacian.

The heart of the proof is @eq:plp-l1-to-sup: for harmonic functions, convergence of integrals implies uniform convergence. The mollifier need not be radial here. With a radial one, @eq:plp-mollified says more. A harmonic function does not change at all when it is mollified, as @fig:plp-mollify shows.

::: figure fig:plp-mollify {fig=n9-plp-mollify width=0.95}
Mollified copies with a radial mollifier of radius $\varepsilon = 0.4$ in the plane, on the line $x_2 = 0$. (a) For the harmonic function $e^{x_1} \cos x_2$ the copy (dots) lies on the graph. (b) For $|x_1|$ the copy (dashed) differs from the graph for $|x_1| < \varepsilon$.
:::

::: example ex:plp-weyl-kink (A kink is seen)
Let $u(x) = |x_1|$ on $\mathbb{R}^n$. It is harmonic for $x_1 \ne 0$. Is the identity @eq:plp-weyl true? For $\varphi \in C_c^\infty(\mathbb{R}^n)$ the terms $|x_1| \, \partial_j^2 \varphi$ with $j \ge 2$ have the integral $0$, first over $x_j$. For $j = 1$, two integrations by parts on $x_1 > 0$ and on $x_1 < 0$ give
$$ \int_{-\infty}^\infty |x_1| \, \partial_1^2 \varphi \, dx_1 = 2 \varphi(0, x_2, \dots, x_n) . $$
So $\int u \, \Delta\varphi \, dx = 2 \int_{\mathbb{R}^{n-1}} \varphi(0, x') \, dx'$, which is not $0$ for all $\varphi$. The kink acts like a layer of charge on the plane $x_1 = 0$.
:::

::: check chk:plp-weyl
1. Let $u = 1$ for rational $x_1$ and $u = x_2$ otherwise, on $\mathbb{R}^2$. Does @eq:plp-weyl hold? What is $v$?
2. Harmonic functions $u_k$ on $U$ converge to $u$ in $L^1(K)$ for each compact $K \subset U$. Show that $u$ is harmonic after a change on a null set.
3. Why can we not take $V = U$ in step 1?
:::
