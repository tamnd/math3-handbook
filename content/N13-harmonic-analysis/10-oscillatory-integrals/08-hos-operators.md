---
title: Operators
---

## A phase in two variables

Let $W \subseteq \mathbb{R}^n \times \mathbb{R}^n$ be open, let $\varphi \colon W \to \mathbb{R}$ be smooth, and let $a \in C_c^\infty(W)$. For $\lambda > 0$ let
$$ T_\lambda f(x) = \int_{\mathbb{R}^n} e^{i\lambda\varphi(x, y)} \, a(x, y) \, f(y) \, dy . $$ {#eq:hos-operator}
The kernel is bounded and has compact support, so $T_\lambda$ is bounded on $L^2(\mathbb{R}^n)$ with a norm at most $C = C(a)$. This bound ignores the phase. The phase helps if it changes with $x$ in a different way for different $y$. The matrix that measures this is the *mixed Hessian*
$$ M(x, y) = \Big( \frac{\partial^2 \varphi}{\partial x_j \, \partial y_k}(x, y) \Big)_{j, k = 1}^n . $$ {#eq:hos-mixed}

The model is $\varphi(x, y) = -x \cdot y$ with $M = -1$. Without the amplitude, $T_\lambda f(x) = \hat f(\frac{\lambda x}{2\pi})$, and Plancherel's theorem gives $\lVert T_\lambda f \rVert_2 = (\frac{2\pi}{\lambda})^{n/2} \lVert f \rVert_2$. If $\varphi(x, y) = g(x) + h(y)$, then $M = 0$. In this case $e^{i\lambda g}$ and $e^{i\lambda h}$ do not change any $L^2$ norm, so there is no decay.

::: theorem thm:hos-hormander (Operators with a mixed Hessian) {lean="none: new; Mathlib has no oscillatory integral operators"}
Let $M(x, y)$ be invertible for all $(x, y) \in \operatorname{supp} a$. Then there is a constant $C$ with
$$ \lVert T_\lambda f \rVert_2 \le C \lambda^{-n/2} \, \lVert f \rVert_2 \qquad (f \in L^2(\mathbb{R}^n), \ \lambda > 0) . $$ {#eq:hos-hormander}
:::

The size of the kernel gives no decay, so we cannot apply the Schur test to $T_\lambda$. We apply it to $T_\lambda^* T_\lambda$. The kernel of this operator is an integral over $x$ with the phase $\varphi(x, y) - \varphi(x, y')$, and this phase has no critical point if $y \ne y'$. This way to a bound for $T$ is called the $TT^*$ method.

::: proof
*A small support.* Let $(x_0, y_0) \in \operatorname{supp} a$, let $M_0 = M(x_0, y_0)$, and let $c = \frac{1}{2 \lVert M_0^{-1} \rVert}$. There are open balls $X \ni x_0$ and $Y \ni y_0$ with $X \times Y \subseteq W$ and $\lVert M(x, y) - M_0 \rVert \le c$ on $X \times Y$. For $x \in X$ and $y, y' \in Y$ we integrate along the segment from $y'$ to $y$:
$$ \nabla_x \varphi(x, y) - \nabla_x \varphi(x, y') = \int_0^1 M(x, y' + t(y - y')) \, (y - y') \, dt . $$
As $|M_0 w| \ge 2c |w|$ for all $w$, this gives
$$ |\nabla_x \varphi(x, y) - \nabla_x \varphi(x, y')| \ge 2c |y - y'| - c |y - y'| = c \, |y - y'| . $$ {#eq:hos-gradient-gap}
Now suppose that $\operatorname{supp} a \subset X \times Y$. By Fubini's theorem
$$ \lVert T_\lambda f \rVert_2^2 = \iint k(y, y') \, f(y) \, \overline{f(y')} \, dy \, dy' , \qquad k(y, y') = \int e^{i\lambda(\varphi(x, y) - \varphi(x, y'))} \, a(x, y) \, \overline{a(x, y')} \, dx . $$ {#eq:hos-square}

*The kernel $k$.* Let $r = |y - y'| > 0$, where $y$ and $y'$ are in the projection of $\operatorname{supp} a$ to $Y$. The integral $k(y, y')$ has the phase $\frac1r (\varphi(x, y) - \varphi(x, y'))$ and the parameter $\lambda r$. The gradient of this phase in $x$ is at least $c$ by @eq:hos-gradient-gap. Each derivative in $x$ is bounded by a number that does not depend on $y$ and $y'$, by the mean value theorem in $y$. So @thm:hos-nonstationary with the orders $0$ and $n + 1$ and with uniform constants gives
$$ |k(y, y')| \le C \, (1 + \lambda |y - y'|)^{-n-1} . $$ {#eq:hos-kernel}
For all other $y \ne y'$ we have $k(y, y') = 0$. The integral of the right side over $y$ or over $y'$ is $C\lambda^{-n} \int (1 + |z|)^{-n-1} \, dz$. By the Schur test (@prop:bop-schur with $p = q = 1$) the operator with the kernel $|k|$ has a norm at most $C\lambda^{-n}$ on $L^2$. So $\lVert T_\lambda f \rVert_2^2 \le C\lambda^{-n} \lVert f \rVert_2^2$.

*The general case.* Finitely many of the sets $X \times Y$ cover the compact set $\operatorname{supp} a$. By @eq:hos-partition we write $a$ as a sum of amplitudes with supports in these sets. The norm of $T_\lambda$ is at most the sum of the norms of the pieces.
:::

::: example ex:hos-order (The order is the best one)
Let $a(x_0, y_0) \ne 0$ and let $f(y) = e^{-i\lambda\varphi(x_0, y)}$ for $|y - y_0| \le \frac\varepsilon\lambda$ and $f(y) = 0$ for the other $y$. If $|x - x_0| \le \varepsilon$, then $\varphi(x, y) - \varphi(x_0, y)$ changes on this ball by at most $C\varepsilon \cdot \frac\varepsilon\lambda$. So for small $\varepsilon$ and large $\lambda$ nothing cancels, and $|T_\lambda f(x)| \ge c \, (\frac\varepsilon\lambda)^n$ for $|x - x_0| \le \varepsilon$. As $\lVert f \rVert_2 = \omega_n^{1/2} (\frac\varepsilon\lambda)^{n/2}$, the norm of $T_\lambda$ is at least $c_\varepsilon \lambda^{-n/2}$.
:::

::: corollary cor:hos-hormander-lp (From $L^p$ to $L^{p'}$) {lean="none: new; Mathlib has no oscillatory integral operators"}
In @thm:hos-hormander let $1 \le p \le 2$ and $\frac1p + \frac{1}{p'} = 1$. Then $\lVert T_\lambda f \rVert_{p'} \le C \lambda^{-n/p'} \, \lVert f \rVert_p$ for all $f \in L^p(\mathbb{R}^n)$.
:::

::: proof
For $p = 2$ this is the theorem. For $p = 1$ we have $|T_\lambda f(x)| \le \lVert a \rVert_\infty \lVert f \rVert_1$. For $1 < p < 2$ we use @thm:hip-riesz-thorin with $\frac{1}{p'} = \frac\theta2$. The constant is at most $C\lambda^{-n\theta/2} = C\lambda^{-n/p'}$.
:::

For the phase $-x \cdot y$ this is a local form of the theorem of Hausdorff and Young. Often the mixed Hessian is not invertible, but has a rank $m < n$. An example is $\varphi(x, y) = |x - y|$ for $x \ne y$ with
$$ M(x, y) = -\frac{1}{|x - y|} \big( 1 - u u^{\mathsf T} \big) , \qquad u = \frac{x - y}{|x - y|} , \quad m = n - 1 . $$
Near a point there are $m$ of the variables $x_j$ and $m$ of the variables $y_k$ whose minor is invertible. We fix the other variables, apply the theorem in $\mathbb{R}^m$, and use Minkowski's inequality and the Cauchy-Schwarz inequality for the others. This gives the decay $\lambda^{-m/2}$.

::: check chk:hos-operators
1. For $n = 1$ find the mixed Hessian of $\varphi(x, y) = (x - y)^2$ and of $\varphi(x, y) = (x + y)^3$. Where does @thm:hos-hormander apply?
2. Why does the proof divide the phase by $|y - y'|$?
3. Let $a(x, y)$ be only bounded and measurable in $y$, but smooth in $x$ with uniform bounds. Does the proof still work?
:::
