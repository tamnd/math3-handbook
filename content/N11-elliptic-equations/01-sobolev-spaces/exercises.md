---
title: Exercises
---

$U$ is a nonempty open subset of $\mathbb{R}^n$, and $1 \le p < \infty$, if nothing else is said.

::: exercise exr:esb-positive-part {level=1}
Find the weak derivative of $\max(x, 0)$ on $\mathbb{R}$ from the definition. Show that the step function $\mathbf{1}_{(0, \infty)}$ has no weak derivative.
:::

::: exercise exr:esb-power-line {level=1}
For which real $a$ is $|x|^a$ in $H^1(-1, 1)$?
:::

::: exercise exr:esb-hat {level=1}
Let $u(x) = \max(1 - \frac{|x|}{h}, 0)$ on $\mathbb{R}$, with $h > 0$. Compute $\int u^2 \, dx$ and $\int u'^2 \, dx$. What happens to the two parts of the norm of $H^1$ as $h \to 0$?
:::

::: exercise exr:esb-direction {level=1}
Let $n \ge 2$ and $v(x) = \frac{x}{|x|}$ on $B_1$. Show that $|\nabla v|^2 = \frac{n - 1}{|x|^2}$ for $x \ne 0$, where $|\nabla v|^2$ is the sum of all $(\partial_i v_j)^2$. Show that the components of $v$ are in $W^{1,p}(B_1)$ exactly for $p < n$.
:::

::: exercise exr:esb-constant {level=2}
Complete the proof of @prop:esb-constant. Show that a function that is constant almost everywhere on each ball $B \Subset U$ is constant almost everywhere on $U$, if $U$ is connected.
:::

::: exercise exr:esb-product {level=2}
1. Prove $\lVert u \rVert_{L^\infty(\mathbb{R})} \le \lVert u \rVert_{H^1(\mathbb{R})}$ for $u \in H^1(\mathbb{R})$. Conclude that the product of two functions of $H^1(\mathbb{R})$ is in $H^1(\mathbb{R})$.
2. For the plane let $u = \eta \, \big( \log \frac{e}{|x|} \big)^{1/3}$ with a cutoff function $\eta$ for $\bar B_{1/2}$ with support in $B_1$. Show that $u \in H^1(\mathbb{R}^2)$ and $u^2 \notin H^1(\mathbb{R}^2)$.
:::

::: exercise exr:esb-interval {level=2}
Let $u \in W^{1,p}(a, b)$ on a bounded interval. Show that $u$ agrees almost everywhere with a continuous function $\tilde u$ on $[a, b]$, that $\tilde u$ is absolutely continuous, and that $|\tilde u(x) - \tilde u(y)| \le |x - y|^{1 - 1/p} \, \lVert u' \rVert_{L^p(a, b)}$. Conversely, let $w$ be absolutely continuous on $[a, b]$ with $w' \in L^p(a, b)$. Show that $w \in W^{1,p}(a, b)$.
:::

::: exercise exr:esb-indicator {level=2}
Show that $\mathbf{1}_{B_1}$ is not in $W^{1,1}(B_2)$. Is it in $W^{1,p}(U)$ for $U = B_2 \setminus \partial B_1$?
:::

::: exercise exr:esb-one {level=2}
Let $U$ be bounded. Show that the constant function $1$ is not in $W_0^{1,p}(U)$. Extend it by $0$.
:::

::: exercise exr:esb-lines {level=3}
Let $u \in L^p(U)$. Show that $u \in W^{1,p}(U)$ if and only if $u$ agrees almost everywhere with a function $\tilde u$ with two properties. On almost all lines parallel to each axis $\tilde u$ is absolutely continuous on every compact interval in $U$, and its classical partial derivatives are in $L^p(U)$. Use smooth $u_j$ with $\lVert u_{j+1} - u_j \rVert_{W^{1,p}(U)} \le 2^{-j}$.
:::

::: exercise exr:esb-max {level=3}
1. Let $u, v \in W^{1,p}(U)$. Show that $\max(u, v)$ and $\min(u, v)$ are in $W^{1,p}(U)$, and find their gradients.
2. Let $U$ be a Lipschitz domain. Show that $T(u_+) = (Tu)_+$. Conclude that $(u - v)_+ \in W_0^{1,p}(U)$ if and only if $Tu \le Tv$ almost everywhere on $\partial U$.
:::

::: exercise exr:esb-second-reflection {level=3}
Let $\mathbb{R}^n_+ = \{ x_n > 0 \}$. For a function $u$ on $\mathbb{R}^n_+$ let $Eu = u$ on $\mathbb{R}^n_+$ and
$$ Eu(x', x_n) = 3 \, u(x', -x_n) - 2 \, u(x', -2x_n) \qquad \text{for } x_n < 0 . $$
Show that $E$ is a bounded map from $W^{2,p}(\mathbb{R}^n_+)$ to $W^{2,p}(\mathbb{R}^n)$. Why does $Eu(x', x_n) = u(x', -x_n)$ not work?
:::

::: exercise exr:esb-point-capacity {level=3}
Let $n \ge 2$ and $0 \in U$. Show that the test functions on $U$ that are $0$ near the point $0$ are dense in $H_0^1(U)$, so $H_0^1(U \setminus \{0\}) = H_0^1(U)$. Use the functions $\min \big( (f - k)_+, 1 \big)$ with $f(x) = \log \log \frac{e}{|x|}$. What happens for $n = 1$?
:::

::: exercise exr:esb-half-cutoff {level=3}
Let $\chi$ be a real function of class $C^1$ on $[0, \infty)$ with $\chi(0) = 1$, such that $A = \int_0^\infty \chi^2 \, ds$ and $B = \int_0^\infty \chi'^2 \, ds$ are finite. In part 2 of @prop:esb-half-trace take $\hat u(\xi, t) = \hat g(\xi) \, \chi(t \, m(\xi))$.

1. Show that $\lVert u \rVert_{H^1(\mathbb{R}^n_+)}^2 \le (4\pi^2 A + B) \, \lVert g \rVert_{H^{1/2}(\mathbb{R}^{n-1})}^2$. Assume that $\hat g$ is bounded with compact support, and that $\chi$ has compact support.
2. Show that $4\pi^2 A + B \ge 2\pi$ for each $\chi$, and find a $\chi$ with equality.
:::

::: exercise exr:esb-gagliardo {level=4 source=gagliardo1957}
Here $\mathbb{R}^2_+$ is the half-plane $\{ (x, t) : t > 0 \}$.

1. Let $1 < p < \infty$, let $u \in C_c^\infty(\mathbb{R}^2)$ and $g(x) = u(x, 0)$. Prove with a constant $C$ that depends only on $p$
$$ \int_{\mathbb{R}} \int_{\mathbb{R}} \frac{|g(x) - g(y)|^p}{|x - y|^p} \, dx \, dy \le C \int_{\mathbb{R}^2_+} |\nabla u|^p \, dx \, dt . $$
Go from $(x, 0)$ up to $(x, h)$, then to $(x + h, h)$, and down to $(x + h, 0)$.
2. Show that each $g \in L^1(\mathbb{R})$ is the trace of a function in $W^{1,1}(\mathbb{R}^2_+)$. Write $g = \sum_j g_j$ with $g_j \in C_c^\infty(\mathbb{R})$, and use the functions $g_j(x) \, (1 - t/h_j)_+$ with small $h_j$.

Gagliardo proves both facts in all dimensions. He also proves the converse of part 1: a function in $L^p$ for which the double integral is finite is a trace.
:::

::: exercise exr:esb-h-equals-w {level=4 source=meyersserrin1964}
Let $u \in W^{k,p}(U)$, and let $v$ be the smooth function in the proof of @thm:esb-meyers-serrin.

1. Show that $v - u \in W_0^{k,p}(U)$.
2. Let $u$ also be continuous in $U$. Show that $v$ can be chosen such that $|v(x) - u(x)| \to 0$ as $x \to \partial U$, and as $|x| \to \infty$ if $U$ is unbounded.
3. Conclude for bounded $U$: if $u \in W^{1,p}(U)$ is continuous on $\bar U$, then there is a $v \in W^{1,p}(U)$ that is smooth in $U$, continuous on $\bar U$, and equal to $u$ on $\partial U$.

The paper of Meyers and Serrin has two pages. Its title states the theorem, with $H$ for the limits of smooth functions and $W$ for the functions with weak derivatives.
:::

::: exercise exr:esb-compute-powers {level=2 compute=true}
Compute the energy of $|x|^{-a}$ in the unit ball of $\mathbb{R}^3$ outside $B_\varepsilon$ for $a = 0.4$, $0.5$, $0.6$ and $\varepsilon = 10^{-2}$, $10^{-4}$, $10^{-6}$. How does it grow in each case? How small must $\varepsilon$ be for $a = 0.4$ if $1$ percent of the energy may be missing?
:::

::: exercise exr:esb-lean-abs {level=2 lean=true}
In Lean with Mathlib, let `φ : ℝ → ℝ` have a continuous derivative, with `φ (-1) = 0` and `φ 1 = 0`. Prove that the integral of `|x| * deriv φ x` over `(-1, 1)` is minus the integral of `SignType.sign x * φ x`. Split the interval at `0` and use `intervalIntegral.integral_mul_deriv_eq_deriv_mul`.
:::

## Talk about it

- Explain to a friend why a function that is differentiable almost everywhere can still hide a jump.
- A trace needs a gradient in $L^p$. What would you say to someone who wants boundary values for every function in $L^2$?
- Which property of a boundary do you need for each theorem of this chapter? Which theorems need none?
- Project: cut a disc from a rubber sheet, and pull its edge into the shape of a corner and into the shape of a steep step. Where does the sheet tear, and what does the energy say?
