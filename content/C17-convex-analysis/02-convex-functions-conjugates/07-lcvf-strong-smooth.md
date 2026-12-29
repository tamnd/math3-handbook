---
title: Strong convexity and smooth conjugates
---

The function $f(x) = \lvert x \rvert + \frac12 x^2$ has a corner at $0$, and its conjugate is $f^*(y) = \frac12 ((\lvert y \rvert - 1)_+)^2$. The corner of $f$ became a flat piece of $f^*$, and the curvature of $f$ became a derivative of $f^*$ with the Lipschitz constant $1$. Does this exchange always hold?

Here $H$ is a real Hilbert space, identified with $H^*$ by the Riesz map. So $f^*$ is a function on $H$, and gradients are vectors of $H$. Let $\mu > 0$. A function $f \in \Gamma_0(H)$ is $\mu$-strongly convex if $f - \frac{\mu}{2} \lVert \cdot \rVert^2$ is convex. This is the [[strongly-convex-function|strongly convex function]] of C4.

## The theorem

For $x, z \in H$ and $\lambda \in [0, 1]$,
$$ \lVert (1 - \lambda) x + \lambda z \rVert^2 = (1 - \lambda) \lVert x \rVert^2 + \lambda \lVert z \rVert^2 - \lambda (1 - \lambda) \lVert x - z \rVert^2 . $$ {#eq:lcvf-hilbert-identity}
So if $f$ is $\mu$-strongly convex, then $f((1 - \lambda) x + \lambda z) \le (1 - \lambda) f(x) + \lambda f(z) - \frac{\mu}{2} \lambda (1 - \lambda) \lVert x - z \rVert^2$.

::: theorem thm:lcvf-strong-smooth (Strong convexity and smoothness) {lean="none: the statement is left to a later pass"}
Let $f \in \Gamma_0(H)$ and $\mu > 0$. Then $f$ is $\mu$-strongly convex if and only if $f^*$ is real valued and Fréchet differentiable on $H$ and $\nabla f^*$ has the Lipschitz constant $\frac{1}{\mu}$. In this case, for all $y, y' \in H$,
$$ \langle \nabla f^*(y') - \nabla f^*(y), y' - y \rangle \ge \mu \lVert \nabla f^*(y') - \nabla f^*(y) \rVert^2 . $$ {#eq:lcvf-cocoercive}
:::

::: proof
Plan: for the forward direction, the minimizer of $f - \langle \cdot, y \rangle$ is the gradient of $f^*$ at $y$. For the converse, $f^*$ is the infimum of quadratic functions, and we take conjugates.

Let $f$ be $\mu$-strongly convex, and fix $y$. Put $h_y(x) = f(x) - \langle x, y \rangle$. The convex function $g = f - \frac{\mu}{2} \lVert \cdot \rVert^2$ is lower semicontinuous, so it has an affine minorant $\langle \cdot, a \rangle - c$. Then $h_y(x) \ge \frac{\mu}{2} \lVert x \rVert^2 - (\lVert a \rVert + \lVert y \rVert) \lVert x \rVert - c$, so the sublevel sets of $h_y \in \Gamma_0(H)$ are bounded. The space $H$ is reflexive, and @cor:lcvf-minimizer gives a minimizer $x = x(y)$. For $z \in H$ and $0 < \lambda < 1$, strong convexity and $h_y((1 - \lambda) x + \lambda z) \ge h_y(x)$ give $\lambda (h_y(z) - h_y(x)) \ge \frac{\mu}{2} \lambda (1 - \lambda) \lVert z - x \rVert^2$. Divide by $\lambda$ and let $\lambda \to 0$:
$$ h_y(z) \ge h_y(x(y)) + \frac{\mu}{2} \lVert z - x(y) \rVert^2 \qquad \text{for all } z \in H . $$ {#eq:lcvf-growth}
So the minimizer is unique, and $f^*(y) = -h_y(x(y))$ is finite.

Now let $y' \in H$, and write $x = x(y)$ and $x' = x(y')$. By the definition of $f^*$, $f^*(y') \ge \langle x, y' \rangle - f(x) = f^*(y) + \langle x, y' - y \rangle$. On the other side, @eq:lcvf-growth with $z = x'$ says $f(x') - \langle x', y \rangle \ge f(x) - \langle x, y \rangle + \frac{\mu}{2} \lVert x' - x \rVert^2$. So
$$ f^*(y') = \langle x', y' \rangle - f(x') \le f^*(y) + \langle x, y' - y \rangle + \langle x' - x, y' - y \rangle - \frac{\mu}{2} \lVert x' - x \rVert^2 . $$
Since $\langle x' - x, y' - y \rangle - \frac{\mu}{2} \lVert x' - x \rVert^2 \le \frac{1}{2\mu} \lVert y' - y \rVert^2$, we get
$$ 0 \le f^*(y') - f^*(y) - \langle x(y), y' - y \rangle \le \frac{1}{2\mu} \lVert y' - y \rVert^2 . $$
So $f^*$ is [[frechet-derivative|Fréchet differentiable]] at $y$ with $\nabla f^*(y) = x(y)$. Next, add @eq:lcvf-growth for $h_y$ at $z = x'$ to @eq:lcvf-growth for $h_{y'}$ at $z = x$. The values of $f$ cancel, and what remains is $\langle x' - x, y' - y \rangle \ge \mu \lVert x' - x \rVert^2$. This is @eq:lcvf-cocoercive, and with the Cauchy-Schwarz inequality it gives $\lVert x' - x \rVert \le \frac{1}{\mu} \lVert y' - y \rVert$.

Conversely, let $f^*$ be real valued and differentiable with $\nabla f^*$ Lipschitz with the constant $L = \frac{1}{\mu}$. Fix $y$ and $w$, and let $\varphi(t) = f^*(y + t (w - y))$. Then $\varphi'(t) = \langle \nabla f^*(y + t (w - y)), w - y \rangle$ is continuous, and $\lvert \varphi'(t) - \varphi'(0) \rvert \le L t \lVert w - y \rVert^2$. Integration over $[0, 1]$ gives the [[descent-lemma|descent lemma]]
$$ f^*(w) \le q_y(w) = f^*(y) + \langle \nabla f^*(y), w - y \rangle + \frac{L}{2} \lVert w - y \rVert^2 , $$
with equality at $w = y$. So $f^* = \inf_y q_y$. The conjugate of an infimum is the supremum of the conjugates, since two suprema can be exchanged. With $v = w - y$ and $p = \nabla f^*(y)$ we find
$$ q_y^*(x) = \langle x, y \rangle - f^*(y) + \sup_v \big( \langle x - p, v \rangle - \frac{L}{2} \lVert v \rVert^2 \big) = \langle x, y \rangle - f^*(y) + \frac{\mu}{2} \lVert x - p \rVert^2 . $$
Then $q_y^*(x) - \frac{\mu}{2} \lVert x \rVert^2 = \langle x, y - \mu p \rangle - f^*(y) + \frac{\mu}{2} \lVert p \rVert^2$, which is affine in $x$. By @thm:lcvf-fenchel-moreau, $f = f^{**} = \sup_y q_y^*$. So $f - \frac{\mu}{2} \lVert \cdot \rVert^2$ is a supremum of affine functions, and it is convex.
:::

::: example ex:lcvf-strong-smooth (A corner and a straight piece)
Let $f(x) = \lvert x \rvert + \frac12 x^2$ on $\mathbb{R}$. By @thm:lcvf-inf-conv-conjugate, $(\iota_{[-1, 1]} \mathbin{\square} \frac12 y^2)^* = \lvert x \rvert + \frac12 x^2 = f$. The function $\iota_{[-1, 1]} \mathbin{\square} \frac12 y^2$ is $\frac12 d_{[-1, 1]}(y)^2 = \frac12 ((\lvert y \rvert - 1)_+)^2$. It is continuous and convex, so @thm:lcvf-fenchel-moreau gives $f^* = \frac12 ((\lvert y \rvert - 1)_+)^2$. Its derivative is $\operatorname{sign}(y) (\lvert y \rvert - 1)_+$, with the Lipschitz constant $1$, as the theorem says for $\mu = 1$ (@fig:lcvf-strong-smooth).

For a bounded self-adjoint $A$ with $\langle A x, x \rangle \ge \alpha \lVert x \rVert^2$, the function $\frac12 \langle A x, x \rangle$ is $\alpha$-strongly convex. Its conjugate $\frac12 \langle A^{-1} y, y \rangle$ from the table has the gradient $A^{-1} y$, and $\lVert A^{-1} \rVert \le \frac{1}{\alpha}$.
:::

::: figure fig:lcvf-strong-smooth {fig=c17-lcvf-strong-smooth width=0.95}
(a) The function $f(x) = \lvert x \rvert + \frac12 x^2$, which is $1$-strongly convex and has a corner at $0$. (b) Its conjugate $f^*(y) = \frac12 ((\lvert y \rvert - 1)_+)^2$, which is $0$ on $[-1, 1]$ and has a derivative with the Lipschitz constant $1$. The straight piece of $f^*$ is the set $[-1, 1]$ of slopes at the corner of $f$.
:::

Strict convexity is not enough. The function $\frac14 x^4$ is strictly convex and not strongly convex. Its conjugate $\frac34 \lvert y \rvert^{4/3}$ has the derivative $\operatorname{sign}(y) \lvert y \rvert^{1/3}$, with no Lipschitz constant near $0$.

## The theorem of Baillon and Haddad

::: theorem thm:lcvf-baillon-haddad (Baillon-Haddad theorem) {lean="none: the statement is left to a later pass"}
Let $f \colon H \to \mathbb{R}$ be convex and Fréchet differentiable, and let $\nabla f$ have the Lipschitz constant $L > 0$. Then for all $x, y \in H$,
$$ \langle \nabla f(x) - \nabla f(y), x - y \rangle \ge \frac{1}{L} \lVert \nabla f(x) - \nabla f(y) \rVert^2 . $$
:::

::: proof
Since $f$ is continuous, $f \in \Gamma_0(H)$, so $\varphi = f^* \in \Gamma_0(H)$ and $\varphi^* = f$ by @thm:lcvf-fenchel-moreau. The converse part of @thm:lcvf-strong-smooth, applied to $\varphi$ with $\mu = \frac1L$, shows that $\varphi$ is $\frac1L$-strongly convex. The forward part, applied to $\varphi$, gives @eq:lcvf-cocoercive with $\nabla \varphi^* = \nabla f$ and $\mu = \frac1L$. This is the claim.
:::

Without convexity the inequality fails. The function $f(x) = -\frac12 x^2$ on $\mathbb{R}$ has $\nabla f(x) = -x$, with $L = 1$. But $\langle \nabla f(x) - \nabla f(y), x - y \rangle = -(x - y)^2$, which is less than $(x - y)^2$ for $x \ne y$. The inequality says that $\nabla f$ is cocoercive, which is stronger than the Lipschitz bound.

::: check chk:lcvf-strong-smooth
(a) Let $f(x) = \frac12 x^2$ for $x \ge 0$ and $f(x) = +\infty$ for $x < 0$. Find $f^*$, and check that its derivative has the Lipschitz constant $1$. (b) For $f(x) = \frac12 (x_1^2 + 3 x_2^2)$ on $\mathbb{R}^2$, find the smallest $L$, and check the inequality of @thm:lcvf-baillon-haddad directly.
:::
