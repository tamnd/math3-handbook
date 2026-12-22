---
title: Symmetric and self-adjoint operators
---

For a bounded operator, $\langle y, A x \rangle = \langle A y, x \rangle$ for all $x, y$ is the same as $A = A^*$. With domains the two conditions differ, and the difference is the subject of this chapter.

::: definition def:sadj-symmetric (Symmetric operators)
A densely defined operator $A$ is a **symmetric operator** if $\langle y, A x \rangle = \langle A y, x \rangle$ for all $x, y \in D(A)$, that is, if $A \subset A^*$.
:::

::: definition def:sadj-self-adjoint (Self-adjoint operators)
A densely defined operator $A$ is [[self-adjoint-operator|self-adjoint]] if $A = A^*$, that is, if $A$ is symmetric and $D(A^*) = D(A)$.
:::

A self-adjoint operator is closed, because $A^*$ is closed (@prop:sadj-adjoint-graph). A symmetric operator $A$ has the dense domain $D(A^*) \supset D(A)$, so it is closable by @thm:sadj-closable, and $\bar A = A^{**} \subset A^*$ because $A \subset A^*$ gives $A^{**} \subset A^*$. With $(\bar A)^* = A^*$ this reads
$$ A \subset \bar A \subset A^* = (\bar A)^* , $$ {#eq:sadj-symmetric-chain}
so $\bar A$ is symmetric too. The interesting operators lie between $\bar A$ and $A^*$.

::: definition def:sadj-essentially-self-adjoint (Essential self-adjointness)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
A symmetric operator $A$ is **essentially self-adjoint** if its closure $\bar A$ is self-adjoint.
:::

By the theorem of Hellinger and Toeplitz (@thm:omap-hellinger-toeplitz), a symmetric operator with $D(A) = \mathcal{H}$ is bounded. So an unbounded self-adjoint operator always has a smaller domain, and choosing the domain is part of the problem. A symmetric operator cannot be enlarged freely, and a self-adjoint one cannot be enlarged at all.

::: proposition prop:sadj-maximal (Self-adjoint operators are maximal)
Let $A$ be self-adjoint and $B$ symmetric with $A \subset B$. Then $A = B$.
:::

The proof is @exr:sadj-maximal. Taking adjoints reverses inclusions, and this squeezes $B$ between $A$ and $A^*$.

::: example ex:sadj-momentum-theta (Momentum with a phase condition)
Let $A_\theta$ be $-i \frac{d}{dx}$ on @eq:sadj-momentum-theta. Then $A_\theta$ is self-adjoint. From $A_0 \subset A_\theta \subset A_{\max}$ and @ex:sadj-momentum-adjoint, $A_\theta^* \subset A_0^* = A_{\max}$. So every $v \in D(A_\theta^*)$ lies in $H^1(0, 1)$ with $A_\theta^* v = -i v'$, and for $u \in D(A_\theta)$ an integration by parts gives
$$ 0 = \langle v, A_\theta u \rangle - \langle -i v', u \rangle = -i \big( \overline{v(1)} u(1) - \overline{v(0)} u(0) \big) = -i \, u(0) \big( \overline{v(1)} e^{i\theta} - \overline{v(0)} \big) . $$
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
The function $u(x) = 1 + (e^{i\theta} - 1) x$ lies in $D(A_\theta)$ and has $u(0) = 1$. Hence $\overline{v(1)} e^{i\theta} = \overline{v(0)}$, that is $v(1) = e^{i\theta} v(0)$, and $v \in D(A_\theta)$. The minimal operator $A_0$ is symmetric and not essentially self-adjoint. Its closure lies in every $A_\theta$, since $A_\theta$ is closed. If $\bar A_0$ were self-adjoint, @prop:sadj-maximal would give $\bar A_0 = A_\theta$ for every $\theta$, but the operators $A_\theta$ have different eigenvalues.
:::

## The basic criterion

The test for self-adjointness compares $A$ with the numbers $\pm i$. It rests on an identity. Let $A$ be symmetric, $x \in D(A)$ and $z = a + i b$ with $a, b$ real. The number $t = \langle x, (A - a) x \rangle$ is real, so the cross terms in $\lVert (A - a) x - i b x \rVert^2$ are $-i b \, \bar t + i b \, t = 0$, and
$$ \lVert (A - z) x \rVert^2 = \lVert (A - a) x \rVert^2 + b^2 \lVert x \rVert^2 \ge b^2 \lVert x \rVert^2 . $$ {#eq:sadj-norm-identity}
For $z = \pm i$ this is $\lVert (A \pm i) x \rVert^2 = \lVert A x \rVert^2 + \lVert x \rVert^2$. Two consequences: for $b \ne 0$ the operator $A - z$ is injective, and if $A$ is closed then $\operatorname{ran}(A - z)$ is closed. Indeed, if $(A - z) x_n \to y$, then $(x_n)$ is a Cauchy sequence by @eq:sadj-norm-identity, so is $(A x_n)$, and since $A$ is closed the limit $x$ lies in $D(A)$ with $(A - z) x = y$.

::: theorem thm:sadj-basic-criterion (The basic criterion)
Let $A$ be symmetric. The following are equivalent.

1. $A$ is self-adjoint.
2. $A$ is closed, and $\ker(A^* - i) = \ker(A^* + i) = 0$.
3. $\operatorname{ran}(A + i) = \operatorname{ran}(A - i) = \mathcal{H}$.
:::

::: proof
1 implies 2. $A = A^*$ is closed. If $A^* y = i y$, then $y \in D(A)$ and $i \lVert y \rVert^2 = \langle y, A y \rangle$, which is real because $A$ is symmetric. So $y = 0$, and in the same way $\ker(A^* + i) = 0$.

2 implies 3. By @prop:sadj-sum-product, $(A - i)^* = A^* + i$, and by @prop:sadj-kernel-range, $\operatorname{ran}(A - i)^\perp = \ker(A^* + i) = 0$. So $\operatorname{ran}(A - i)$ is dense, and it is closed by @eq:sadj-norm-identity since $A$ is closed. Hence $\operatorname{ran}(A - i) = \mathcal{H}$, and in the same way $\operatorname{ran}(A + i) = \mathcal{H}$.

3 implies 1. Since $A \subset A^*$, we must show $D(A^*) \subset D(A)$. Let $y \in D(A^*)$. As $\operatorname{ran}(A - i) = \mathcal{H}$, there is $x \in D(A)$ with $(A - i) x = (A^* - i) y$. Since $A^* x = A x$, this gives $(A^* - i)(y - x) = 0$. But $\ker(A^* - i) = \operatorname{ran}(A + i)^\perp = 0$, so $y = x \in D(A)$.
:::

The step from 3 to 1 used only that $A$ is symmetric. @fig:sadj-criterion shows what can go wrong: the ranges of $A \pm i$ are closed subspaces for a closed symmetric $A$, and their orthogonal complements are the kernels of $A^* \mp i$.

::: figure fig:sadj-criterion {fig=n12-sadj-criterion width=0.85}
For a closed symmetric $A$, the ranges of $A + i$ and of $A - i$ are closed subspaces of $\mathcal{H}$. Their orthogonal complements are $\ker(A^* - i)$ and $\ker(A^* + i)$. The operator is self-adjoint exactly when both complements are $0$.
:::

::: corollary cor:sadj-essential-criterion (The criterion for essential self-adjointness)
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Let $A$ be symmetric. Then $A$ is essentially self-adjoint if and only if $\ker(A^* - i) = \ker(A^* + i) = 0$, if and only if $\operatorname{ran}(A + i)$ and $\operatorname{ran}(A - i)$ are dense. An essentially self-adjoint operator has exactly one self-adjoint extension, its closure.
:::

::: proof
Apply @thm:sadj-basic-criterion to the closed symmetric operator $\bar A$, whose adjoint is $A^*$ by @thm:sadj-closable. For $x \in D(\bar A)$ choose $x_n \in D(A)$ with $x_n \to x$ and $A x_n \to \bar A x$. Then $(A \pm i) x_n \to (\bar A \pm i) x$. So $\operatorname{ran}(\bar A \pm i)$ lies in the closure of $\operatorname{ran}(A \pm i)$, and it is closed and contains $\operatorname{ran}(A \pm i)$. Hence $\operatorname{ran}(\bar A \pm i)$ is the closure of $\operatorname{ran}(A \pm i)$, and @prop:sadj-kernel-range gives the kernels.

If $B$ is a self-adjoint extension of $A$, then $B$ is closed, so $\bar A \subset B$, and $B = \bar A$ by @prop:sadj-maximal.
:::

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
So to prove that an operator is essentially self-adjoint it is enough to show that the equations $A^* u = \pm i u$ have no solution $u \ne 0$. For $A_0$ on $(0, 1)$ these equations are $-i u' = \pm i u$, with the solutions $e^{\mp x}$, and both lie in $L^2(0, 1)$. This is why $A_0$ has many extensions.

## The spectrum of a self-adjoint operator

::: proposition prop:sadj-resolvent-bound (The spectrum is real)
Let $A$ be self-adjoint. Then $\sigma(A) \subset \mathbb{R}$, and for $z = a + i b$ with $b \ne 0$, $\lVert R(z) \rVert \le \frac{1}{|b|} = \frac{1}{|\operatorname{Im} z|}$.
:::

::: proof
The operator $A' = b^{-1}(A - a)$ is self-adjoint by @prop:sadj-sum-product. By @thm:sadj-basic-criterion, $\operatorname{ran}(A' \mp i) = \mathcal{H}$, so $A - z = b (A' - i)$ maps $D(A)$ onto $\mathcal{H}$. It is injective by @eq:sadj-norm-identity, and its inverse has norm at most $\frac{1}{|b|}$ by the same identity. So $z \in \rho(A)$ (@def:ubd-spectrum), and $R(z) = -(A - z)^{-1}$ has the stated bound.
:::

The bound is sharp: for $M_x$ on $L^2(\mathbb{R})$, $R(z)$ is multiplication by $\frac{1}{z - x}$, whose supremum is $\frac{1}{|b|}$, taken at $x = a$. Real numbers may also lie in the resolvent set, and @prop:sadj-real-point in the next section turns one of them into a test.

::: check chk:sadj-symmetric
1. Show that $\lVert (A + i) x \rVert = \lVert (A - i) x \rVert$ for a symmetric $A$ and $x \in D(A)$.
<!-- mhb:allow W002 the standard name of the property, not a hedge -->
2. Let $A$ be symmetric and let $u = e^{-x}$ satisfy $A^* u = i u$ in $L^2(0, 1)$. Why is $A$ not essentially self-adjoint?
3. Use the eigenbasis of @sec:sadj-opening to find $\lVert R(z) \rVert$ for $A_\theta$ with $\theta = 0$ and $z = \pi + i$. Compare with the bound of @prop:sadj-resolvent-bound.
:::
