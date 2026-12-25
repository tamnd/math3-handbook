---
title: Other boundary conditions
---

## Given boundary values

Let $g \in H^1(U)$. We say that $u \in H^1(U)$ has the boundary values of $g$ if $u - g \in H_0^1(U)$. On a Lipschitz domain this means $Tu = Tg$ (@thm:esb-trace-kernel).

::: proposition prop:ewk-dirichlet-data (Dirichlet problem with boundary values)
Let $U$ be bounded and $L$ as in @thm:ewk-fredholm with $N = \{0\}$. For all $\ell \in H^{-1}(U)$ and $g \in H^1(U)$ there is exactly one $u \in H^1(U)$ with $Lu = \ell$ in the weak sense and $u - g \in H_0^1(U)$. We have $\lVert u \rVert_{H^1(U)} \le C \big( \lVert \ell \rVert_{H^{-1}(U)} + \lVert g \rVert_{H^1(U)} \big)$, where $C$ depends only on $U$ and $L$.
:::

::: proof
The function $w = u - g$ must be in $H_0^1(U)$ with $a(w, v) = \ell(v) - a(g, v)$ for all $v \in H_0^1(U)$. By @eq:ewk-bounded the right side is in $H^{-1}(U)$, with a norm of at most $\lVert \ell \rVert_{H^{-1}(U)} + M \lVert g \rVert_{H^1(U)}$. Use claims 1 and 4 of @thm:ewk-fredholm.
:::

So the boundary values must be the trace of a function in $H^1(U)$. Continuity is not enough: Hadamard's function of @prop:pne-hadamard is continuous on the circle, and it is not such a trace (@ex:esb-three-data).

## The Neumann problem

What happens if we test with all $v \in H^1(U)$, and not only with those that vanish on the boundary? Let $U$ be a Lipschitz domain, and let $A$ and $u$ be smooth on $\bar U$. By @cor:esb-green
$$ \int_U A \nabla u \cdot \nabla v \, dx = -\int_U \operatorname{div}(A \nabla u) \, v \, dx + \int_{\partial U} (A \nabla u \cdot \nu) \, v \, dS . $$ {#eq:ewk-green}
Suppose that the left side is $\int_U fv \, dx + \int_{\partial U} hv \, dS$ for all $v \in H^1(U)$. First take $v \in C_c^\infty(U)$. We get $-\operatorname{div}(A \nabla u) = f$ in $U$. Now the integrals over $U$ cancel, and the integrals over $\partial U$ are equal for all $v$. So $A \nabla u \cdot \nu = h$ on $\partial U$. This boundary condition is not written anywhere. It follows from the choice of the test functions, and it is called a **natural boundary condition**. The condition $u = 0$ is different: it must be built into the space.

::: definition def:ewk-neumann (Weak Neumann problem)
Let $U$ be a Lipschitz domain, $f \in L^2(U)$ and $h \in L^2(\partial U)$. A function $u \in H^1(U)$ is a weak solution of
$$ -\operatorname{div}(A \nabla u) = f \text{ in } U , \qquad A \nabla u \cdot \nu = h \text{ on } \partial U $$ {#eq:ewk-neumann}
if $\int_U A \nabla u \cdot \nabla v \, dx = \int_U f v \, dx + \int_{\partial U} h v \, dS$ for all $v \in H^1(U)$.
:::

The equation cannot have a solution for all data. A body without a heat exchange that is heated from inside never comes to rest.

::: theorem thm:ewk-neumann (Neumann problem)
Let $U$ be a connected Lipschitz domain, and let $A$ satisfy @eq:ewk-elliptic. Problem @eq:ewk-neumann has a weak solution if and only if
$$ \int_U f \, dx + \int_{\partial U} h \, dS = 0 . $$ {#eq:ewk-compatibility}
In this case the solution is unique up to a constant. The solution with $\int_U u \, dx = 0$ satisfies $\lVert u \rVert_{H^1(U)} \le C \big( \lVert f \rVert + \lVert h \rVert_{L^2(\partial U)} \big)$, where $C$ depends only on $U$ and $a_0$.
:::

::: proof
*The condition is necessary*: take $v = 1$.

*Functions with mean $0$.* Let $H = \{ v \in H^1(U) : \int_U v \, dx = 0 \}$. This is a closed subspace of $H^1(U)$. By the Poincaré-Wirtinger inequality (@thm:esm-poincare-wirtinger) there is a constant $C_1$ with $\lVert v \rVert \le C_1 \lVert \nabla v \rVert$ for $v \in H$. So
$$ \int_U A \nabla v \cdot \nabla v \, dx \ge a_0 \lVert \nabla v \rVert^2 \ge \frac{a_0}{1 + C_1^2} \lVert v \rVert_{H^1(U)}^2 , \qquad v \in H . $$
The functional $\ell(v) = \int_U f v \, dx + \int_{\partial U} h v \, dS$ is bounded on $H^1(U)$ by @thm:esb-trace, and its norm is at most $C_2 (\lVert f \rVert + \lVert h \rVert_{L^2(\partial U)})$. By @thm:hilb-lax-milgram there is exactly one $u \in H$ with $\int_U A \nabla u \cdot \nabla v \, dx = \ell(v)$ for all $v \in H$, and $u$ satisfies the estimate.

*All test functions.* Each $v \in H^1(U)$ is $v_0 + t$ with $v_0 \in H$ and a constant $t$. For the constant the left side is $0$, and $\ell(t) = 0$ by @eq:ewk-compatibility. So $u$ is a weak solution.

*Uniqueness.* Let $w$ be the difference of two solutions. The test function $v = w$ gives $a_0 \lVert \nabla w \rVert^2 \le 0$. So $w$ is constant, because $U$ is connected (@prop:esb-constant).
:::

This is the Fredholm alternative again. $N$ and $N^*$ are the constants, and @eq:ewk-compatibility says that the data vanish on $N^*$. @fig:ewk-neumann shows an example.

::: figure fig:ewk-neumann {fig=n11-ewk-neumann width=0.9}
The Neumann problem $-u'' = f$ on $(0, 1)$, $u'(0) = u'(1) = 0$, with $f = x - \frac12$. (a) The source $f$. The two areas are equal, so @eq:ewk-compatibility holds. (b) The solutions $u = \frac{x^2}{4} - \frac{x^3}{6} + t$ differ by constants. The solution with mean $0$ has $t = -\frac{1}{24}$.
:::

## The Robin problem

A wall loses heat to the air in proportion to the difference of the temperatures. If the air has the temperature $0$, the condition is $A \nabla u \cdot \nu + \kappa u = h$ on $\partial U$, with a coefficient $\kappa \ge 0$ and $h = 0$.

::: proposition prop:ewk-robin (Robin problem)
Let $U$ be a Lipschitz domain, let $A$ satisfy @eq:ewk-elliptic, and let $\kappa \in L^\infty(\partial U)$ with $\kappa \ge \kappa_0 > 0$. For $f \in L^2(U)$ and $h \in L^2(\partial U)$ there is exactly one $u \in H^1(U)$ with
$$ \int_U A \nabla u \cdot \nabla v \, dx + \int_{\partial U} \kappa u v \, dS = \int_U f v \, dx + \int_{\partial U} h v \, dS \qquad \text{for all } v \in H^1(U) . $$ {#eq:ewk-robin}
:::

::: proof
The left side is a bounded form on $H^1(U)$ by @thm:esb-trace. We show that it is coercive. Let $U \subset B_R$ and $u \in H^1(U)$. For smooth $u$ the divergence theorem for the field $u^2 x$ gives
$$ n \lVert u \rVert^2 + 2 \int_U u \, x \cdot \nabla u \, dx = \int_{\partial U} u^2 \, x \cdot \nu \, dS \le R \int_{\partial U} u^2 \, dS , $$
and by density this holds for all $u \in H^1(U)$ (@thm:esb-density-boundary). By @eq:ewk-young the second term is at least $-\frac n2 \lVert u \rVert^2 - \frac{2R^2}{n} \lVert \nabla u \rVert^2$. So
$$ \lVert u \rVert^2 \le \frac{2R}{n} \int_{\partial U} u^2 \, dS + \frac{4R^2}{n^2} \lVert \nabla u \rVert^2 . $$ {#eq:ewk-boundary-poincare}
Hence $\lVert u \rVert_{H^1(U)}^2$ is at most a constant times $a_0 \lVert \nabla u \rVert^2 + \kappa_0 \int_{\partial U} u^2 \, dS$. Now use @thm:hilb-lax-milgram.
:::

The space and the form decide which condition we get.

| Condition | Space of $u$ and $v$ | Extra term in the form | Data |
| --- | --- | --- | --- |
| Dirichlet, $u = 0$ | $H_0^1(U)$ | none | $\ell \in H^{-1}(U)$ |
| Neumann, $A \nabla u \cdot \nu = h$ | $H^1(U)$, mean $0$ | none | $f$ and $h$ with @eq:ewk-compatibility |
| Robin, $A \nabla u \cdot \nu + \kappa u = h$ | $H^1(U)$ | $\int_{\partial U} \kappa u v \, dS$ | $f$ and $h$ |
| mixed: $u = 0$ on $\Gamma_0$, Neumann on the rest | $v \in H^1(U)$ with $Tv = 0$ on $\Gamma_0$ | none | $f$ and $h$ (@exr:ewk-mixed) |

::: pitfall pit:ewk-normal-derivative (The normal derivative of a weak solution)
For $u \in H^1(U)$ the gradient is only in $L^2(U)$, and it has no trace. So $A \nabla u \cdot \nu = h$ cannot be checked at the points of $\partial U$. For weak solutions the sentence "$u$ satisfies the Neumann condition" has only the meaning of @def:ewk-neumann.
:::

::: check chk:ewk-conditions
1. Let $h = 1$ on the boundary of the ball $B_R \subset \mathbb{R}^n$, and let $f$ be constant. For which $f$ has the Neumann problem for $-\Delta$ a solution? Find it.
2. A room with a constant source $f = 1$ in $(0, 1)$ loses heat at both ends with $\kappa$. Solve $-u'' = 1$ with $-u'(0) + \kappa u(0) = 0$ and $u'(1) + \kappa u(1) = 0$. What happens for $\kappa \to 0$ and for $\kappa \to \infty$?
3. Let $U$ be the union of two disjoint balls at a positive distance. What is the condition on $f$ for the Neumann problem with $h = 0$?
:::
