---
title: Where convex functions are differentiable
---

A convex function on $\mathbb{R}$ has a derivative at all but countably many points. For $\lvert x_1 \rvert$ on $\mathbb{R}^2$ this fails: the bad points form a line. In infinite dimension we use Baire's theorem, and the good points form a dense $G_\delta$ set, a countable intersection of dense open sets. This section proves this for Gâteaux derivatives on separable spaces, and for Fréchet derivatives when the dual is separable.

In this section $U$ is an open convex subset of a Banach space $X$, and $f \colon U \to \mathbb{R}$ is convex and continuous. We extend $f$ by $+\infty$ off $U$. Then the extension is convex, @thm:lcvf-lipschitz makes $f$ locally Lipschitz on $U$, and @thm:cvsd-max-formula applies at each point of $U$.

## Baire's theorem in an open set

The space $U$ need not be complete, so we use @thm:baire-category in $X$. Let $G_1, G_2, \dots$ be open subsets of $U$, each dense in $U$. Then $G_j \cup (X \setminus \overline{U})$ is open and dense in $X$: an open set that misses $U$ misses $\overline{U}$. The intersection $H$ of these sets is dense in $X$, and $H \cap U = \bigcap_j G_j$. Each open $V$ that meets $U$ meets $H \cap U$, since $V \cap U$ is open and nonempty. So $\bigcap_j G_j$ is a dense $G_\delta$ subset of $U$.

## Mazur's theorem

::: theorem thm:cvsd-mazur (Mazur) {lean="none: Mathlib has no theorem on the generic differentiability of convex functions"}
Let $X$ be a separable Banach space, and let $f \colon U \to \mathbb{R}$ be convex and continuous on an open convex set $U \subseteq X$. Then the set of points where $f$ is Gâteaux differentiable is a dense $G_\delta$ subset of $U$.
:::

::: proof
Let $d_1, d_2, \dots$ be dense in the unit sphere of $X$, and for $k, m \ge 1$ let
$$ G_{k,m} = \{ x \in U : f'(x; d_k) + f'(x; -d_k) < 1/m \} . $$
The sum on the left is at least $f'(x; 0) = 0$, by sublinearity.

Each $G_{k,m}$ is open. Both difference quotients in @eq:cvsd-quotients decrease as $t \downarrow 0$, so the sum of the two limits is the infimum over $t > 0$ of
$$ q_t(x) = \frac{f(x + t d_k) + f(x - t d_k) - 2 f(x)}{t} . $$
So $G_{k,m}$ is the union over $t > 0$ of the sets $\{ x : x \pm t d_k \in U , \ q_t(x) < 1/m \}$, and each of these is open, since $f$ is continuous.

Each $G_{k,m}$ is dense in $U$. Let $x \in U$ and let $\varphi(s) = f(x + s d_k)$ for $\lvert s \rvert < r$, where $B(x, r) \subseteq U$. The one-sided derivatives of the convex function $\varphi$ satisfy $\varphi'_-(s) \le \varphi'_+(s) \le \varphi'_-(s')$ for $s < s'$. So the open intervals $(\varphi'_-(s), \varphi'_+(s))$ are disjoint. Each nonempty one contains a rational number, so $\varphi'_-(s) = \varphi'_+(s)$ for all but countably many $s$. At such an $s$, with $\lvert s \rvert$ as small as we like, $f'(x + s d_k; d_k) + f'(x + s d_k; -d_k) = \varphi'_+(s) - \varphi'_-(s) = 0$.

Let $x \in \bigcap_{k,m} G_{k,m}$, and put $p(d) = f'(x; d)$. If $f$ is $L$-Lipschitz near $x$, then each quotient in @eq:cvsd-quotients is $L$-Lipschitz in $d$ for small $t$, so $\lvert p(d) - p(d') \rvert \le L \lVert d - d' \rVert$. The continuous function $p(d) + p(-d)$ is $0$ at each $d_k$, so it is $0$ on the sphere, and by homogeneity on $X$. Then $p(d + e) \le p(d) + p(e)$ and $-p(d + e) = p(-d - e) \le -p(d) - p(e)$, so $p$ is linear, and $\lvert p(d) \rvert \le L \lVert d \rVert$. So $f$ is Gâteaux differentiable at $x$. Conversely, at a point of Gâteaux differentiability $p$ is linear, so $p(d) + p(-d) = 0$ for all $d$. Thus the set of Gâteaux points is $\bigcap_{k,m} G_{k,m}$, and the paragraph on Baire's theorem ends the proof.
:::

The proof uses Baire's theorem and no measure theory.

## Asplund's theorem

::: theorem thm:cvsd-asplund (Asplund) {lean="none: Mathlib has no theorem on the generic differentiability of convex functions"}
Let $X$ be a Banach space with a separable dual $X^*$, and let $f \colon U \to \mathbb{R}$ be convex and continuous on an open convex set $U \subseteq X$. Then the set of points where $f$ is Fréchet differentiable is a dense $G_\delta$ subset of $U$.
:::

The plan of the proof:

1. Measure the failure of Fréchet differentiability at $x$ by a number $\Delta(x, \delta)$ that decreases to $0$ exactly at Fréchet points.
2. The sets $U_n$ where $\Delta(x, \delta) < 1/n$ for some $\delta$ are open, by the Lipschitz bound.
3. To show that $U_n$ is dense, cover a ball by countably many closed sets, one for each point of a dense sequence in $X^*$.
4. By Baire, one of them contains a ball. On that ball $f$ is almost affine, so $\Delta$ is small.

::: proof
For $x \in U$ and $\delta > 0$ with $B(x, \delta) \subseteq U$ let
$$ \Delta(x, \delta) = \sup_{\lVert h \rVert = 1} \frac{f(x + \delta h) + f(x - \delta h) - 2 f(x)}{\delta} . $$
For fixed $h$ the numerator $\psi(\delta)$ is convex in $\delta$ with $\psi(0) = 0$, so $\psi(\delta) / \delta$ is nondecreasing, and so is $\Delta(x, \cdot)$.

Step 1: $f$ is Fréchet differentiable at $x$ if and only if $\Delta(x, \delta) \to 0$ as $\delta \downarrow 0$. If $f$ has the Fréchet derivative $y$, then $f(x \pm \delta h) - f(x) \mp \langle \delta h, y \rangle = o(\delta)$ uniformly in $h$, and the sum of the two gives $\Delta(x, \delta) \to 0$. Conversely, let $y \in \partial f(x)$ and $\rho(h) = f(x + h) - f(x) - \langle h, y \rangle \ge 0$. Then
$$ 0 \le \rho(h) \le \rho(h) + \rho(-h) = f(x + h) + f(x - h) - 2 f(x) \le \lVert h \rVert \, \Delta(x, \lVert h \rVert) , $$
so $\rho(h) / \lVert h \rVert \to 0$, and $y$ is the Fréchet derivative.

Step 2: let $U_n$ be the set of $x \in U$ with $\Delta(x, \delta) < 1/n$ for some $\delta$. By Step 1 and the monotonicity, $\bigcap_n U_n$ is the set of Fréchet points. Let $x \in U_n$. As $\Delta(x, \cdot)$ is nondecreasing, we may shrink $\delta$ so that $f$ is $L$-Lipschitz on $B(x, 3 \delta) \subseteq U$. For $\lVert x' - x \rVert < \delta$ and $\lVert h \rVert = 1$ the four points $x \pm \delta h$, $x' \pm \delta h$ lie in this ball, and the numerators at $x$ and at $x'$ differ by at most $4 L \lVert x' - x \rVert$. So $\lvert \Delta(x', \delta) - \Delta(x, \delta) \rvert \le 4 L \lVert x' - x \rVert / \delta$, and $U_n$ contains a ball about $x$. So $U_n$ is open.

Step 3: let $V \subseteq U$ be open and nonempty. We find a point of $U_n$ in $V$. Shrink $V$ to an open ball on which $f$ is $L$-Lipschitz, and let $D = \overline{B}(c, \rho) \subseteq V$ with $\rho > 0$. For $x \in V$ and $w \in \partial f(x)$, the inequality $\langle h, w \rangle \le f(x + h) - f(x) \le L \lVert h \rVert$ for small $h$ gives $\lVert w \rVert \le L$. Let $y_1, y_2, \dots$ be dense in $X^*$, let $r = 1/(4n)$, and let
$$ E_k = \{ x \in D : \partial f(x) \text{ meets } \overline{B}(y_k, r) \} . $$
Each $x \in D$ has $\partial f(x) \ne \emptyset$, so $D = \bigcup_k E_k$. Each $E_k$ is closed. Let $x_j \to x$ in $D$ with $w_j \in \partial f(x_j) \cap \overline{B}(y_k, r)$. The $w_j$ lie in $L \overline{B}_{X^*}$, which is weak-star compact by @thm:wtop-alaoglu, so a subnet converges weak-star to some $w$. The ball $\overline{B}(y_k, r)$ is weak-star compact, hence weak-star closed, and contains $w$. For $u \in X$,
$$ f(u) \ge f(x_j) + \langle u - x, w_j \rangle + \langle x - x_j, w_j \rangle , \qquad \lvert \langle x - x_j, w_j \rangle \rvert \le L \lVert x - x_j \rVert , $$
and the limit along the subnet gives $f(u) \ge f(x) + \langle u - x, w \rangle$. So $w \in \partial f(x)$, and $x \in E_k$.

Step 4: the closed ball $D$ is a complete metric space. Part 3 of @cor:baire-category gives a $k$ such that $E_k$ has a nonempty interior in $D$. The open ball $B(c, \rho)$ is dense in $D$, so $E_k$ contains an open ball $W$ of $X$. Let $g = f - y_k$ on $W$. For $x, x' \in W$ some $v \in \partial g(x)$ has $\lVert v \rVert \le r$, so $g(x') \ge g(x) - r \lVert x' - x \rVert$. With the roles exchanged, $g$ is $r$-Lipschitz on $W$. Let $x$ be the center of $W$, and $\delta$ less than its radius. The linear part cancels in the numerator of $\Delta$, so
$$ f(x + \delta h) + f(x - \delta h) - 2 f(x) = g(x + \delta h) - g(x) + g(x - \delta h) - g(x) \le 2 r \delta . $$
So $\Delta(x, \delta) \le 2 r = 1/(2n) < 1/n$, and $x \in U_n \cap V$. The paragraph on Baire's theorem ends the proof.
:::

Step 3 is the only use of the separable dual: it covers $D$ by countably many sets.

## The norm of $\ell^1$

::: example ex:cvsd-ell-one (The norm of $\ell^1$)
Let $f = \lVert \cdot \rVert_1$ on $\ell^1$. By @thm:refl-l1-dual for the counting measure, $(\ell^1)^* = \ell^\infty$. For $x \ne 0$, @eq:cvsd-norm asks for $\lVert y \rVert_\infty = 1$ and $\sum x_n y_n = \sum \lvert x_n \rvert$. As $x_n y_n \le \lvert x_n \rvert$ for each $n$, this holds exactly when $x_n y_n = \lvert x_n \rvert$ for each $n$. So
$$ \partial f(x) = \{ y \in \ell^\infty : y_n = \operatorname{sign} x_n \text{ if } x_n \ne 0 , \ \lvert y_n \rvert \le 1 \text{ if } x_n = 0 \} , $$
and at $x = 0$ it is the unit ball of $\ell^\infty$. By @cor:cvsd-gateaux the norm is Gâteaux differentiable at $x$ exactly when no coordinate of $x$ is $0$, with the derivative $y = (\operatorname{sign} x_n)$.

It is Fréchet differentiable at no point. At points with a coordinate $0$ there is not even a Gâteaux derivative. Let all $x_n \ne 0$, and let $h = -2 x_k e_k$. Then
$$ \lVert x + h \rVert_1 - \lVert x \rVert_1 - \langle h, y \rangle = 0 + 2 \lvert x_k \rvert = \lVert h \rVert_1 . $$
As $k \to \infty$, $\lVert h \rVert_1 \to 0$, but the remainder is not $o(\lVert h \rVert_1)$. For $x = (2^{-n})$ the derivative is $(1, 1, 1, \dots)$, and $h = -2^{1-k} e_k$ gives the remainder $2^{1-k} = \lVert h \rVert_1$.
:::

The space $\ell^1$ is separable, and its Gâteaux points $\bigcap_n \{ x : x_n \ne 0 \}$ form a dense $G_\delta$ set, as @thm:cvsd-mazur says. Its dual $\ell^\infty$ is not separable, and the conclusion of @thm:cvsd-asplund fails for it.

## Asplund spaces

::: definition def:cvsd-asplund-space (Asplund space) {lean="none: Mathlib has no Asplund spaces"}
A Banach space $X$ is an **Asplund space** when for each open convex $U \subseteq X$, each convex continuous $f \colon U \to \mathbb{R}$ is Fréchet differentiable on a dense $G_\delta$ subset of $U$.
:::

By @thm:cvsd-asplund each Banach space with a separable dual is an Asplund space, and by @ex:cvsd-ell-one the space $\ell^1$ is not. The next theorem is stated and not proved here. Yost gives a proof with the same definition of an Asplund space [@yost1993, Theorem 6].

::: theorem thm:cvsd-asplund-subspaces (Separable subspaces) {lean="none: stated without proof"}
A Banach space is an Asplund space if and only if each of its separable closed subspaces has a separable dual.
:::

So each reflexive space is an Asplund space, since a closed subspace of a reflexive space is reflexive by @thm:refl-subspace, and a separable reflexive space has a separable dual by @lem:refl-separable.

::: check chk:cvsd-differentiability
1. Where is $f(x) = \lvert x_1 \rvert + \lvert x_2 \rvert$ on $\mathbb{R}^2$ differentiable? Is the set a dense $G_\delta$?
2. Is the norm of $\ell^1$ Gâteaux differentiable at $(1, 0, \frac14, \frac19, \dots)$?
3. Compute $\Delta(0, \delta)$ for $f(t) = \lvert t \rvert$ on $\mathbb{R}$.
:::
