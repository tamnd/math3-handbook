---
title: Local boundedness and sums
---

Two closed disks in $\mathbb{R}^2$ touch at one point. Each [[normal-cone|normal cone]] operator is maximally monotone. Is their sum maximal? @ex:cvsd-sum-fails showed that the sum rule fails for two sets that touch. This section shows that the sum of two maximal operators can fail to be maximal, and it proves that an interior point repairs this.

## Local boundedness

In this part $X$ is a real Banach space, and monotone operators $X \rightrightarrows X^*$ are as in @sec:mxmn-subdifferential. In a Hilbert space we identify $X^*$ with $X$ as before.

::: theorem thm:mxmn-locally-bounded (Local boundedness) {lean="none: Mathlib has no set-valued monotone operators on a Banach space"}
Let $A \colon X \rightrightarrows X^*$ be monotone, and let $x_0 \in \operatorname{int} \operatorname{dom} A$. Then there are $\delta > 0$ and $K$ with $\lVert x^* \rVert \le K$ for all $x^* \in A x$ and all $x$ with $\lVert x - x_0 \rVert \le \delta$.
:::

::: proof
The operator $x \mapsto A(x + x_0)$ is monotone, so we may take $x_0 = 0$. Choose $\rho > 0$ with $\lVert x \rVert < 2 \rho$ implies $x \in \operatorname{dom} A$. For $x \in X$ put
$$ f(x) = \sup \{ \langle x - a, a^* \rangle : a^* \in A a, \ \lVert a \rVert \le \rho \} . $$
As a supremum of continuous affine functions, $f$ is convex and lower semicontinuous. The point $a = 0$ lies in $\operatorname{dom} A$, so $f(0) \ge 0$ and $f > -\infty$. Let $x \in \operatorname{dom} A$ and $v \in A x$. Monotonicity gives $\langle x - a, a^* \rangle \le \langle x - a, v \rangle \le (\lVert x \rVert + \rho) \lVert v \rVert$, so $f(x) < \infty$. Hence $f$ is finite on the open ball of radius $2 \rho$, and $f \in \Gamma_0(X)$. By @thm:lcvf-core, $f$ is continuous on $\operatorname{int} \operatorname{dom} f$. This step uses the completeness of $X$, through the Baire theorem (@thm:baire-category) in the proof of @thm:lcvf-core. So there is $\delta \in (0, \rho]$ with $f \le M = f(0) + 1$ on the ball of radius $\delta$.

Let $\lVert a \rVert \le \delta/2$ and $a^* \in A a$. For $\lVert z \rVert \le \delta/2$ the point $a + z$ has norm at most $\delta$, so $\langle z, a^* \rangle \le f(a + z) \le M$. The supremum over these $z$ gives $(\delta/2) \lVert a^* \rVert \le M$. So $K = 2M/\delta$ works on the ball of radius $\delta/2$.
:::

At a boundary point the bound fails. On $\mathbb{R}$ the normal cone $N_{[0, 1]}$ is maximally monotone, $0 \in \operatorname{dom} N_{[0, 1]}$, and $N_{[0, 1]}(0) = (-\infty, 0]$ is unbounded.

## Hemicontinuous operators

A map $A \colon X \to X^*$, defined on all of $X$, is *hemicontinuous* when it is continuous from each line into $X^*$ with the weak* topology. That is, $t \mapsto \langle z, A(x + t y) \rangle$ is continuous on $\mathbb{R}$ for all $x, y, z \in X$.

::: proposition prop:mxmn-hemicontinuous (Hemicontinuous monotone maps) {lean="none: Mathlib has no set-valued monotone operators on a Banach space"}
Let $A \colon X \to X^*$ be monotone and hemicontinuous, with $\operatorname{dom} A = X$.

1. If $u \in X$ and $h \in X^*$ satisfy $\langle u - v, h - A v \rangle \ge 0$ for all $v \in X$, then $A u = h$. So $A$ is maximally monotone.
2. If $x_n \to x$ in norm, then $\langle z, A x_n \rangle \to \langle z, A x \rangle$ for every $z \in X$.
:::

::: proof
(1) Let $z \in X$ and $t > 0$, and put $v = u - t z$. Then $\langle t z, h - A(u - t z) \rangle \ge 0$. Divide by $t$ and let $t \downarrow 0$. Hemicontinuity gives $\langle z, h - A u \rangle \ge 0$. The same holds for $-z$, so $\langle z, h - A u \rangle = 0$ for all $z$, and $h = A u$.

(2) Every point is interior to $\operatorname{dom} A = X$, so @thm:mxmn-locally-bounded gives $K$ with $\lVert A x_n \rVert \le K$ for large $n$. Fix $z$ and $t > 0$. Monotonicity on $x_n$ and $x - t z$ gives
$$ t \langle z, A x_n \rangle \ge - K \lVert x_n - x \rVert + \langle x_n - x + t z, A(x - t z) \rangle . $$
Let $n \to \infty$: $\liminf_n \langle z, A x_n \rangle \ge \langle z, A(x - t z) \rangle$. Let $t \downarrow 0$: $\liminf_n \langle z, A x_n \rangle \ge \langle z, A x \rangle$. With $-z$ in place of $z$ we get $\limsup_n \langle z, A x_n \rangle \le \langle z, A x \rangle$.
:::

The full domain cannot be dropped in (1). On $\mathbb{R}$ the identity map restricted to $[0, 1]$ is monotone and continuous, and it is not maximal: the larger graph of $I + N_{[0, 1]}$ is monotone.

## A Lipschitz perturbation

From now on we work in $H$ again.

::: lemma lem:mxmn-lipschitz-sum (Lipschitz perturbations) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ be maximally monotone, and let $C \colon H \to H$ be monotone and $L$-Lipschitz. Then $A + C$ is maximally monotone.
:::

::: proof
The sum is monotone. Fix $y$, and put $t = 1/(1 + L^2)$. The inclusion $y \in x + A x + C x$ is equivalent to $(1 - t) x - t C x + t y \in x + t A x$, that is, to $x = \Phi(x)$ with
$$ \Phi(x) = J_{tA} \bigl( (1 - t) x - t C x + t y \bigr) . $$
For $d = x - x'$, monotonicity of $C$ gives $\lVert (1 - t) d - t (C x - C x') \rVert^2 \le ((1 - t)^2 + t^2 L^2) \lVert d \rVert^2 = \frac{L^2}{1 + L^2} \lVert d \rVert^2$. The resolvent is nonexpansive by @thm:mxmn-resolvent, so $\Phi$ is a contraction of $H$. Banach's fixed point theorem (@thm:cmap-banach) gives a fixed point. So $\operatorname{ran}(I + A + C) = H$, and @thm:mxmn-minty finishes the proof.
:::

## The sum theorem

::: theorem thm:mxmn-sum (Sums of maximally monotone operators) {lean="none: Mathlib has no set-valued monotone operators on a Hilbert space"}
Let $A$ and $B$ be maximally monotone on $H$ with $\operatorname{dom} A \cap \operatorname{int} \operatorname{dom} B \ne \emptyset$. Then $A + B$ is maximally monotone.
:::

The plan of the proof. By @thm:mxmn-minty we must solve $y \in x + A x + B x$. We replace $B$ by its Yosida approximation $B_\lambda$ and solve with @lem:mxmn-lipschitz-sum. The interior point makes the terms $B_\lambda x_\lambda$ bounded. A Cauchy estimate then gives a limit as $\lambda \downarrow 0$, and the closed graph puts it in the right place.

::: proof
*Reduction.* Take $x_0 \in \operatorname{dom} A \cap \operatorname{int} \operatorname{dom} B$ and $a_0 \in A x_0$. The operators $x \mapsto A(x + x_0) - a_0$ and $x \mapsto B(x + x_0)$ are maximally monotone, and their sum is maximal exactly when $A + B$ is. So we may assume $0 \in A 0$ and $0 \in \operatorname{int} \operatorname{dom} B$. By @thm:mxmn-locally-bounded there are $r > 0$ and $M$ such that $\lVert z \rVert \le r$ implies $z \in \operatorname{dom} B$ and $\lVert v \rVert \le M$ for $v \in B z$. Let $b_0 = B^0 0$.

*Approximate solutions.* Fix $y \in H$ and $\lambda \in (0, 1]$. By @prop:mxmn-yosida, $B_\lambda$ is monotone and $(1/\lambda)$-Lipschitz, so @lem:mxmn-lipschitz-sum and @thm:mxmn-minty give $x_\lambda$ with $y \in x_\lambda + A x_\lambda + B_\lambda x_\lambda$. Put
$$ w_\lambda = B_\lambda x_\lambda , \qquad p_\lambda = J_{\lambda B} x_\lambda , \qquad a_\lambda = y - x_\lambda - w_\lambda \in A x_\lambda . $$
Then $w_\lambda \in B p_\lambda$ and $x_\lambda - p_\lambda = \lambda w_\lambda$.

*First bound.* Monotonicity of $A$ at $0$ gives $\langle a_\lambda, x_\lambda \rangle \ge 0$. Monotonicity of $B_\lambda$ gives $\langle w_\lambda - B_\lambda 0, x_\lambda \rangle \ge 0$, and $\lVert B_\lambda 0 \rVert \le \lVert b_0 \rVert$. So
$$ \langle y - x_\lambda, x_\lambda \rangle = \langle a_\lambda + w_\lambda, x_\lambda \rangle \ge - \lVert b_0 \rVert \lVert x_\lambda \rVert , $$
and $\lVert x_\lambda \rVert \le K = \lVert y \rVert + \lVert b_0 \rVert$. Also $\lVert p_\lambda - J_{\lambda B} 0 \rVert \le \lVert x_\lambda \rVert$ and $\lVert J_{\lambda B} 0 \rVert = \lambda \lVert B_\lambda 0 \rVert \le \lVert b_0 \rVert$, so $\lVert p_\lambda \rVert \le K + \lVert b_0 \rVert$.

*Second bound: here the interior point is used.* Let $\lVert z \rVert \le r$ and $v \in B z$. Monotonicity of $B$ on $(p_\lambda, w_\lambda)$ and $(z, v)$ gives $\langle w_\lambda, z \rangle \le \langle w_\lambda, p_\lambda \rangle - \langle v, p_\lambda - z \rangle$. Next, $\langle w_\lambda, p_\lambda \rangle = \langle w_\lambda, x_\lambda \rangle - \lambda \lVert w_\lambda \rVert^2 \le \langle w_\lambda, x_\lambda \rangle$, and
$$ \langle w_\lambda, x_\lambda \rangle = \langle y - x_\lambda, x_\lambda \rangle - \langle a_\lambda, x_\lambda \rangle \le \lVert y \rVert K . $$
So $\langle w_\lambda, z \rangle \le \lVert y \rVert K + M (K + \lVert b_0 \rVert + r)$ for all $\lVert z \rVert \le r$. Taking the supremum over $z$ gives $\lVert w_\lambda \rVert \le W$, with $W = (\lVert y \rVert K + M (K + \lVert b_0 \rVert + r))/r$ independent of $\lambda$.

*Cauchy estimate.* Let $\lambda, \mu \in (0, 1]$, and write $\alpha = \lVert w_\lambda \rVert$ and $\beta = \lVert w_\mu \rVert$. Monotonicity of $A$ on $(x_\lambda, a_\lambda)$ and $(x_\mu, a_\mu)$ gives $\lVert x_\lambda - x_\mu \rVert^2 \le - \langle w_\lambda - w_\mu, x_\lambda - x_\mu \rangle$. Use $x_\lambda = p_\lambda + \lambda w_\lambda$ and the monotonicity of $B$:
$$ \langle w_\lambda - w_\mu, x_\lambda - x_\mu \rangle \ge \langle w_\lambda - w_\mu, \lambda w_\lambda - \mu w_\mu \rangle \ge \lambda \alpha^2 + \mu \beta^2 - (\lambda + \mu) \alpha \beta \ge - \tfrac14 (\lambda \beta^2 + \mu \alpha^2) . $$
The last step adds $\lambda (\alpha - \beta/2)^2 + \mu (\beta - \alpha/2)^2 \ge 0$. Hence
$$ \lVert x_\lambda - x_\mu \rVert^2 \le \tfrac14 (\lambda + \mu) W^2 . $$ {#eq:mxmn-sum-cauchy}

*Limit.* By @eq:mxmn-sum-cauchy, $x_\lambda \to x$ for some $x$ as $\lambda \downarrow 0$. Also $\lVert p_\lambda - x_\lambda \rVert = \lambda \lVert w_\lambda \rVert \le \lambda W$, so $p_\lambda \to x$. Take $\lambda_n \downarrow 0$ with $w_{\lambda_n} \rightharpoonup w$, by @thm:wtop-reflexive-ball. @prop:mxmn-closed-graph applied to $(p_{\lambda_n}, w_{\lambda_n}) \in \operatorname{gra} B$ gives $w \in B x$. Applied to $(x_{\lambda_n}, a_{\lambda_n}) \in \operatorname{gra} A$, with $a_{\lambda_n} \rightharpoonup y - x - w$, it gives $y - x - w \in A x$. So $y \in x + A x + B x$. Hence $\operatorname{ran}(I + A + B) = H$, and @thm:mxmn-minty shows that $A + B$ is maximal.
:::

For $f, g \in \Gamma_0(H)$ with a point of $\operatorname{dom} \partial f$ in $\operatorname{int} \operatorname{dom} \partial g$, the operator $\partial f + \partial g$ is maximal and lies inside $\partial(f + g)$. Both are monotone, so they are equal. This is a form of the sum rule @thm:cvsd-sum-rule in $H$, with a different hypothesis.

::: example ex:mxmn-disks (Two disks)
Let $C_1$ and $C_2$ be the closed disks of radius $1$ with centres $(-1, 0)$ and $(1, 0)$. They meet only at $0$. The outward normal of $C_1$ at $0$ is $(1, 0)$, so $N_{C_1}(0) = \{ (t, 0) : t \ge 0 \}$. In the same way $N_{C_2}(0) = \{ (-t, 0) : t \ge 0 \}$. So $\operatorname{dom}(N_{C_1} + N_{C_2}) = \{ 0 \}$, and
$$ \operatorname{gra}(N_{C_1} + N_{C_2}) = \{ 0 \} \times (\mathbb{R} \times \{ 0 \}) . $$
The intersection is $\{ 0 \}$, and $N_{\{ 0 \}} = \partial(\iota_{C_1} + \iota_{C_2})$ has the graph $\{ 0 \} \times \mathbb{R}^2$. It is monotone and contains the graph of the sum strictly, so the sum is not maximal. The point $(0, 1)$ lies in $N_{\{0\}}(0)$ and not in the sum. Here $0$ is not an interior point of $C_1$ or of $C_2$, so @thm:mxmn-sum does not apply. @fig:mxmn-disks shows the two disks and their normal cones at $0$.
:::

::: figure fig:mxmn-disks {fig=c17-mxmn-disks width=0.7}
The disks $C_1$ and $C_2$ touch at $0$. The normal cones at $0$ are the two horizontal rays. Their sum is the horizontal line, while $N_{\{0\}}(0)$ is the whole plane and contains the vertical vector $(0, 1)$.
:::

## Variational inequalities

Let $C$ be nonempty, closed and convex, and let $F \colon H \to H$. The variational inequality asks for $x \in C$ with
$$ \langle F(x), y - x \rangle \ge 0 \qquad \text{for all } y \in C . $$ {#eq:mxmn-vi}
By the formula for $N_C$ from Chapter 3, @eq:mxmn-vi says $-F(x) \in N_C(x)$, that is $0 \in (F + N_C)(x)$. If $F$ is monotone and Lipschitz, then $F + N_C$ is maximal by @lem:mxmn-lipschitz-sum, and its zeros form a closed convex set by @prop:mxmn-closed-graph. For example, on $\mathbb{R}$ with $C = [0, \infty)$ and $F(x) = x + 1$, the inequality holds only at $x = 0$: there $F(0) = 1$ and $-1 \in N_C(0) = (-\infty, 0]$. @sec:mxmn-splitting gives methods to find such zeros.

::: check chk:mxmn-sums
1. Let $A = N_{[0, 1]}$ and $B = \partial \lvert \cdot \rvert$ on $\mathbb{R}$. Does @thm:mxmn-sum apply? Compute $(A + B)(0)$.
2. In the proof of @thm:mxmn-sum, which bound fails for the disks of @ex:mxmn-disks?
3. Solve @eq:mxmn-vi on $\mathbb{R}$ with $C = [0, 1]$ and $F(x) = x - 2$.
:::
