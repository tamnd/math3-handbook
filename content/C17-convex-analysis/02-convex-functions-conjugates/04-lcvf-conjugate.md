---
title: The conjugate on a dual pair
---

On a Banach space $X$ the slopes are the elements of $X^*$, so a conjugate lives on $X^*$, and its conjugate lives on $X^{**}$. How do we come back to $X$ when $X$ is not reflexive? We use only the pairing of $X$ and $X^*$, so a dual pair (@def:csep-dual-pair) is the right setting.

In this section $(X, Y)$ is a dual pair of real vector spaces, with $\sigma(X, Y)$ on $X$ and $\sigma(Y, X)$ on $Y$. By @thm:csep-dual-pair the continuous linear functionals on $X$ are the maps $x \mapsto \langle x, y \rangle$ with $y \in Y$. So @sec:lcvf-lsc applies with $Y$ in place of $X^*$. A locally convex topology on $X$ with the dual $Y$ has the same closed convex sets as $\sigma(X, Y)$ (@cor:csep-mazur), so it has the same $\Gamma_0(X)$. For a normed $X$ and $Y = X^*$ the norm topology is one of them, and $\sigma(X^*, X)$ is the [[weak-star-topology|weak-star topology]].

## Definition and first properties

::: definition def:lcvf-conjugate (Conjugate on a dual pair) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
The conjugate of $f \colon X \to \overline{\mathbb{R}}$ is the function $f^* \colon Y \to \overline{\mathbb{R}}$ with
$$ f^*(y) = \sup_{x \in X} \big( \langle x, y \rangle - f(x) \big) . $$ {#eq:lcvf-conjugate}
Here $t - (+\infty) = -\infty$ and $t - (-\infty) = +\infty$ for real $t$, and $\sup \emptyset = -\infty$. The conjugate of $g \colon Y \to \overline{\mathbb{R}}$ is $g^*(x) = \sup_{y \in Y} (\langle x, y \rangle - g(y))$, and the biconjugate of $f$ is $f^{**} = (f^*)^*$, a function on $X$.
:::

On $\mathbb{R}^n$ this is the [[convex-conjugate|convex conjugate]] of C4. Five facts follow at once.

1. $f^*$ is convex and $\sigma(Y, X)$-lower semicontinuous, as a supremum of functions $y \mapsto \langle x, y \rangle - f(x)$ that are continuous affine or constant.
2. If $f \equiv +\infty$, then $f^* \equiv -\infty$. If $f(x_0) = -\infty$ for one $x_0$, then $f^* \equiv +\infty$. If $f$ is proper, then $f^* > -\infty$ everywhere.
3. The [[fenchel-young-inequality|Fenchel-Young inequality]]: for proper $f$, $f(x) + f^*(y) \ge \langle x, y \rangle$ for all $x$ and $y$.
4. If $f \le g$, then $f^* \ge g^*$.
5. $f^{**} \le f$. If $f(x) = -\infty$, then $f^* \equiv +\infty$ and $f^{**} \equiv -\infty$. If $f(x)$ is finite, the definition gives $\langle x, y \rangle - f^*(y) \le f(x)$ for every $y$.

A continuous affine function $x \mapsto \langle x, y \rangle - c$ lies below $f$ exactly when $c \ge \langle x, y \rangle - f(x)$ for all $x$, that is, when $c \ge f^*(y)$. So $-f^*(y)$ is the highest intercept of a minorant with the slope $y$, and
$$ f^{**}(x) = \sup \{ a(x) : a \text{ continuous affine}, \ a \le f \} . $$ {#eq:lcvf-biconjugate-sup}

::: proposition prop:lcvf-conjugate-rules (Rules for conjugates) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f \colon X \to \overline{\mathbb{R}}$, $a \in X$, $b \in Y$, $c \in \mathbb{R}$ and $\lambda > 0$.

1. If $g(x) = f(x - a)$, then $g^*(y) = f^*(y) + \langle a, y \rangle$.
2. If $g(x) = f(x) + \langle x, b \rangle + c$, then $g^*(y) = f^*(y - b) - c$.
3. If $g(x) = \lambda f(x)$, then $g^*(y) = \lambda f^*(y / \lambda)$.
4. If $g(x) = f(\lambda x)$, then $g^*(y) = f^*(y / \lambda)$.
5. Let $A \colon X \to X$ and $A^\top \colon Y \to Y$ be linear bijections with $\langle A x, y \rangle = \langle x, A^\top y \rangle$ for all $x, y$. If $g = f \circ A$, then $g^* = f^* \circ (A^\top)^{-1}$.
:::

::: proof
Each rule is a change of variables in @eq:lcvf-conjugate: $u = x - a$ in (1), $u = \lambda x$ in (4), and $u = A x$ in (5), where $\langle x, y \rangle = \langle A^{-1} u, A^\top w \rangle = \langle u, w \rangle$ for $w = (A^\top)^{-1} y$. In (2) the term $\langle x, b \rangle$ moves into $\langle x, y - b \rangle$, and in (3) $\lambda$ comes out of the supremum.
:::

## The Fenchel-Moreau theorem

The **Fenchel-Moreau theorem** tells which functions equal their biconjugate.

::: theorem thm:lcvf-fenchel-moreau (Fenchel-Moreau theorem) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
Let $f \colon X \to \overline{\mathbb{R}}$. Then $f = f^{**}$ if and only if $f \in \Gamma_0(X)$, or $f \equiv +\infty$, or $f \equiv -\infty$. In particular $f \mapsto f^*$ is a bijection from $\Gamma_0(X)$ onto $\Gamma_0(Y)$, with the inverse $g \mapsto g^*$.
:::

::: proof
First we show that every conjugate $h = g^*$ of a function $g \colon Y \to \overline{\mathbb{R}}$ is in $\Gamma_0(X)$ or constant $\pm \infty$. By fact 1, $h$ is convex and lower semicontinuous. If $g$ takes the value $-\infty$, then $h \equiv +\infty$. If $g \equiv +\infty$, then $h \equiv -\infty$. Otherwise $g$ is proper, and $h > -\infty$ everywhere by fact 2. Then $h$ is either in $\Gamma_0(X)$ or the constant $+\infty$. Applied to $g = f^*$, this proves that $f = f^{**}$ forces one of the three cases.

Conversely, if $f \equiv +\infty$, then $f^* \equiv -\infty$ and $f^{**} \equiv +\infty$. If $f \equiv -\infty$, then $f^* \equiv +\infty$ and $f^{**} \equiv -\infty$. Let $f \in \Gamma_0(X)$. By @thm:lcvf-affine, $f$ is the supremum of its continuous affine minorants, and by @eq:lcvf-biconjugate-sup this supremum is $f^{**}$.

For the last claim, $f \in \Gamma_0(X)$ has a continuous affine minorant $\langle \cdot, y_0 \rangle - c$, so $f^*(y_0) \le c$. Together with fact 2, $f^*$ is proper, so $f^* \in \Gamma_0(Y)$. The same holds with the roles of $X$ and $Y$ exchanged, and $f^{**} = f$ shows that the two maps are inverse to each other.
:::

::: example ex:lcvf-fenchel-moreau-fails (Two functions with the same conjugate)
On $\mathbb{R}$ let $f = \iota_{(0, 1)}$ and $g = \iota_{[0, 1]}$. Both have the conjugate $\max(y, 0)$, so $f^{**} = g^{**} = g$. The function $f$ is convex and proper but not lower semicontinuous, and $f \ne f^{**}$. The function $h(x) = -x^2$ is lower semicontinuous and not convex: here $h^* \equiv +\infty$, so $h^{**} \equiv -\infty \ne h$.
:::

## The closed convex hull

What is $f^{**}$ when $f$ is not in $\Gamma_0(X)$? The closed convex hull $\overline{\operatorname{co}} f$ of $f \colon X \to \overline{\mathbb{R}}$ is the supremum of all the lower semicontinuous convex functions $g \le f$. Its epigraph is the intersection of the sets $\operatorname{epi} g$, so it is the largest lower semicontinuous convex function below $f$.

::: corollary cor:lcvf-closed-hull (Biconjugate and closed convex hull) {lean="none: Mathlib has no convex conjugate in the version that this library uses"}
If $f \colon X \to \overline{\mathbb{R}}$ has a continuous affine minorant, then $f^{**} = \overline{\operatorname{co}} f$.
:::

::: proof
Let $h = \overline{\operatorname{co}} f$. If $f \equiv +\infty$, then $h \equiv +\infty = f^{**}$. Otherwise let $a$ be a continuous affine minorant of $f$. It is lower semicontinuous and convex, so $a \le h \le f$, and $h$ is proper. So $h \in \Gamma_0(X)$, and $h = h^{**}$ by @thm:lcvf-fenchel-moreau. From $h \le f$ we get $h^* \ge f^*$ and $h^{**} \le f^{**}$. On the other side $f^{**}$ is lower semicontinuous and convex, and $f^{**} \le f$, so $f^{**} \le h$. Together, $h = h^{**} \le f^{**} \le h$.
:::

The hypothesis cannot be dropped. Let $f(0) = -\infty$ and $f(x) = +\infty$ for $x \ne 0$ on $\mathbb{R}$. Then $f$ is lower semicontinuous and convex, so $\overline{\operatorname{co}} f = f$. But $f^* \equiv +\infty$ and $f^{**} \equiv -\infty$.

::: example ex:lcvf-two-wells (Two wells)
Let $f(x) = \min(q_1(x), q_2(x))$ with $q_1(x) = (x + 1)^2$ and $q_2(x) = (x - 2)^2 + 1$. The conjugate of a minimum is the maximum of the conjugates, and rules 1 and 2 give $q_1^*(y) = \frac14 y^2 - y$ and $q_2^*(y) = \frac14 y^2 + 2y - 1$. So $f^*(y) = \frac14 y^2 + \max(-y, 2y - 1)$, with a corner where $-y = 2y - 1$, at $y = \frac13$. The line of slope $\frac13$ touches $q_1$ at $x = -1 + \frac16 = -\frac56$ and $q_2$ at $x = 2 + \frac16 = \frac{13}{6}$. Between these points $f^{**}$ is this line, and elsewhere $f^{**} = f$ (@fig:lcvf-biconjugate).
:::

::: figure fig:lcvf-biconjugate {fig=c17-lcvf-biconjugate width=0.95}
(a) The function $f(x) = \min((x + 1)^2, (x - 2)^2 + 1)$ with two wells, and its closed convex hull $f^{**}$. Between $x = -\frac56$ and $x = \frac{13}{6}$ the hull is the common tangent of slope $\frac13$. (b) The conjugate $f^*(y) = \frac14 y^2 + \max(-y, 2y - 1)$ is the maximum of the conjugates of the two wells. It has a corner at $y = \frac13$, the slope of the bridge in (a).
:::

## A table of conjugates

In the table $X$ is a real normed space with the dual norm $\lVert y \rVert_* = \sup_{\lVert x \rVert \le 1} \langle x, y \rangle$ on $X^*$, and $B_*$ is the closed unit ball of $X^*$. The exponents satisfy $1 < p < \infty$ and $\frac1p + \frac1q = 1$. In the fourth row $H$ is a real Hilbert space, and $A$ is a bounded self-adjoint operator with $\langle A x, x \rangle \ge \alpha \lVert x \rVert^2$ for some $\alpha > 0$.

| $f(x)$ | $f^*(y)$ | where |
| --- | --- | --- |
| $\iota_C(x)$ | $\sigma_C(y) = \sup_{x \in C} \langle x, y \rangle$ | $C \subseteq X$ any set |
| $\lVert x \rVert$ | $\iota_{B_*}(y)$ | $X$ normed |
| $\frac1p \lVert x \rVert^p$ | $\frac1q \lVert y \rVert_*^q$ | $X$ normed |
| $\frac12 \langle A x, x \rangle$ | $\frac12 \langle A^{-1} y, y \rangle$ | $X = H$ |
| $x \log x$, with $0 \log 0 = 0$ and $+\infty$ for $x < 0$ | $e^{y - 1}$ | $X = \mathbb{R}$ |

1. $\iota_C^* = \sigma_C$ by the definition. For nonempty, closed and convex $C$, $\sigma_C^* = \iota_C$ by @thm:lcvf-fenchel-moreau.
2. If $\lVert y \rVert_* \le 1$, then $\langle x, y \rangle - \lVert x \rVert \le 0$, with equality at $x = 0$. If $\lVert y \rVert_* > 1$, there is $x$ with $\langle x, y \rangle > \lVert x \rVert$, and $tx$ gives $t(\langle x, y \rangle - \lVert x \rVert) \to \infty$.
3. On the sphere $\lVert x \rVert = t$ the supremum of $\langle x, y \rangle$ is $t \lVert y \rVert_*$. So $f^*(y) = \sup_{t \ge 0} (t \lVert y \rVert_* - \frac1p t^p)$, which is reached at $t^{p - 1} = \lVert y \rVert_*$ and equals $\frac1q \lVert y \rVert_*^q$.
4. The operator $A$ is invertible by the Lax-Milgram theorem (@thm:hilb-lax-milgram). Expanding $\frac12 \langle A (x - A^{-1} y), x - A^{-1} y \rangle \ge 0$ gives $\langle x, y \rangle - \frac12 \langle A x, x \rangle \le \frac12 \langle A^{-1} y, y \rangle$, with equality at $x = A^{-1} y$.
5. The function $xy - x \log x$ on $x > 0$ is largest where $y - \log x - 1 = 0$, at $x = e^{y - 1}$, with the value $e^{y - 1}$. The point $x = 0$ gives $0$.

For the closed unit ball $B$ of $X$ we get $\sigma_B = \lVert \cdot \rVert_*$. In the third row with $p = 2$ on a Hilbert space, $\frac12 \lVert x \rVert^2$ is its own conjugate. @exr:lcvf-self-conjugate shows that it is the only such function.

::: check chk:lcvf-conjugate
(a) Use the rules to find the conjugate of $f(x) = 3 (x - 1)^2 + 2x$ on $\mathbb{R}$. (b) For $C = [-1, 2] \subseteq \mathbb{R}$ find $\sigma_C$, and check that $\sigma_C^* = \iota_C$ at the points $x = 0$ and $x = 3$.
:::
