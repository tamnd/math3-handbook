---
title: Convex functions on $\mathbb{R}^n$
---

The support function of a body is a convex function on $\mathbb{R}^n$. Before we meet it, we prove four facts about convex functions in general. In this section $U \subseteq \mathbb{R}^n$ is an open convex set, and $f : U \to \mathbb{R}$ is convex in the sense of @def:convex-function-rn: $f((1 - \lambda) x + \lambda y) \le (1 - \lambda) f(x) + \lambda f(y)$ for $x, y \in U$ and $0 \le \lambda \le 1$. The values of $f$ are finite numbers.

## Lipschitz on compact sets

Take $U = (-1, 1)$ and $f(x) = -\sqrt{1 - x^2}$, the lower half of the unit circle. Its derivative $x / \sqrt{1 - x^2}$ is bounded on $[-0.6, 0.6]$ by $0.6/0.8 = 0.75$. So $f$ is Lipschitz there with the constant $0.75$. Near $\pm 1$ the slope has no bound, and $f$ is Lipschitz on no interval $[-a, a]$ with a constant that does not depend on $a < 1$. The theorem says that the first half of this example is typical.

::: theorem thm:cbod-lipschitz (Convex functions are locally Lipschitz) {lean="none: Mathlib has it as ConvexOn.locallyLipschitzOn"}
Let $f$ be a convex function on an open convex set $U \subseteq \mathbb{R}^n$, and let $C \subseteq U$ be compact. Then there is a number $L$ with $|f(y) - f(z)| \le L |y - z|$ for all $y, z \in C$. In particular $f$ is continuous on $U$.
:::

::: proof
*Step 1: $f$ is bounded above near each point.* Let $x \in U$, and choose $\delta > 0$ with $Q = x + [-\delta, \delta]^n \subseteq U$. Each point $y$ of the cube $Q$ is a convex combination of its $2^n$ corners. Indeed, write $y_i = x_i + \delta(2\lambda_i - 1)$ with $\lambda_i \in [0, 1]$. Give the corner $x + \delta(2\epsilon - 1)$, with $\epsilon \in \{0, 1\}^n$ and $1 = (1, \dots, 1)$, the weight $\prod_i \lambda_i^{\epsilon_i} (1 - \lambda_i)^{1 - \epsilon_i}$. The weights are nonnegative, their sum is $\prod_i (\lambda_i + 1 - \lambda_i) = 1$, and the combination has the coordinates $y_i$. The inequality of Jensen for finite sums holds for convex functions on $U$ with the proof of @prop:jensen-finite. So $f(y) \le M$ on $Q$, where $M$ is the largest value of $f$ at the corners.

*Step 2: $f$ is bounded below near $x$.* If $y \in Q$, then $2x - y \in Q$, and $x$ is the midpoint of the two points. So $f(x) \le \frac12 f(y) + \frac12 f(2x - y) \le \frac12 f(y) + \frac12 M$, that is $f(y) \ge 2 f(x) - M$. Hence $|f| \le M_x$ on $Q$ for some number $M_x$.

*Step 3: a Lipschitz bound on a smaller ball.* Let $\rho = \delta/2$, so that $B(x, 2\rho) \subseteq Q$. Let $y \ne z$ lie in $B(x, \rho)$. Put $z' = z + \rho (z - y)/|z - y|$. Then $z' \in B(x, 2\rho)$, and
$$ z = (1 - \lambda) y + \lambda z' \quad \text{with} \quad \lambda = \frac{|z - y|}{|z - y| + \rho} . $$
Convexity gives $f(z) - f(y) \le \lambda (f(z') - f(y)) \le \lambda \cdot 2 M_x \le (2 M_x/\rho) |z - y|$. We exchange $y$ and $z$ and get $|f(z) - f(y)| \le L_x |z - y|$ on $B(x, \rho)$ with $L_x = 2 M_x / \rho$.

*Step 4: the compact set.* Write $\rho_x$ for the radius of Step 3. The open balls of radius $\rho_x / 2$ about the points $x \in C$ cover $C$, so finitely many of them cover $C$, say about $x_1, \dots, x_m$. Let $\eta$ be the least of the radii $\rho_{x_j}/2$, let $L'$ be the largest of the $L_{x_j}$, and let $M'$ be the largest of the $M_{x_j}$. Take $y, z \in C$. If $|y - z| < \eta$, then $y$ lies within $\rho_{x_j}/2$ of some $x_j$, so $y$ and $z$ lie in $B(x_j, \rho_{x_j})$, and $|f(y) - f(z)| \le L' |y - z|$. If $|y - z| \ge \eta$, then $|f(y) - f(z)| \le 2M' \le (2M'/\eta) |y - z|$. So $L = \max(L', 2M'/\eta)$ works.
:::

The theorem needs an open set. On the closed interval $[0, 1]$ the function with $f(0) = 1$ and $f(x) = 0$ for $x > 0$ is convex, but it is not continuous at $0$. The function $-\sqrt{x}$ on $[0, 1]$ is convex and continuous, but it is not Lipschitz near $0$. A convex function can misbehave only at the boundary of its domain.

## Directional derivatives

The function $f(x) = |x|$ on $\mathbb{R}^n$ has no derivative at $0$. But $(f(tv) - f(0))/t = |v|$ for $t > 0$, so it has a one-sided derivative $|v|$ in each direction $v$. This one-sided derivative is not linear in $v$, but it is subadditive and positively homogeneous. Such functions are the main objects of this chapter.

::: definition def:cbod-sublinear (Sublinear function) {lean="none: Mathlib has no single name for this pair of conditions on a real function"}
A function $p : \mathbb{R}^n \to \mathbb{R}$ is a **sublinear function on $\mathbb{R}^n$** if $p(\lambda v) = \lambda p(v)$ for all $\lambda \ge 0$ and $p(v + w) \le p(v) + p(w)$ for all $v, w$.
:::

The first condition with $\lambda = 0$ gives $p(0) = 0$. A sublinear function is convex, since $p((1 - \lambda) v + \lambda w) \le p((1 - \lambda) v) + p(\lambda w) = (1 - \lambda) p(v) + \lambda p(w)$. Each sublinear function satisfies $p(v) + p(-v) \ge p(0) = 0$.

::: proposition prop:cbod-directional (Directional derivatives) {lean="none: Mathlib has the one-sided derivative but not this statement for convex functions"}
Let $f$ be convex on the open convex set $U$, let $x \in U$ and $v \in \mathbb{R}^n$. Then:

1. The quotient $(f(x + tv) - f(x))/t$ decreases as $t > 0$ decreases, and the limit
$$ f'(x; v) = \lim_{t \downarrow 0} \frac{f(x + tv) - f(x)}{t} $$
exists as a finite number. In particular $f(x + tv) \ge f(x) + t f'(x; v)$ when $t > 0$ and $x + tv \in U$.
2. The function $v \mapsto f'(x; v)$ is sublinear.
3. If $f$ is Lipschitz with the constant $L$ on a ball about $x$, then $|f'(x; v)| \le L|v|$.
:::

::: proof
1. The function $g(t) = f(x + tv)$ is convex on an open interval $I$ that contains $0$. By the lemma of the three chords (@lem:mvt-three-chords), the slope $(g(t) - g(0))/t$ increases with $t$ on $I \setminus \{0\}$. So for $t > 0$ it decreases as $t \downarrow 0$, and it stays above the slope $(g(0) - g(s))/(0 - s)$ for any fixed $s < 0$ in $I$. A decreasing function that is bounded below has a finite limit. The inequality is the statement that the slope at $t$ is at least the limit.
2. For $\lambda > 0$ we substitute $t = s/\lambda$: $(f(x + t\lambda v) - f(x))/t = \lambda (f(x + s v) - f(x))/s$, and both sides converge as $s \downarrow 0$. For $\lambda = 0$ both sides are $0$. For subadditivity, the point $x + t(v + w)$ is the midpoint of $x + 2tv$ and $x + 2tw$, so
$$ \frac{f(x + t(v + w)) - f(x)}{t} \le \frac{f(x + 2tv) - f(x)}{2t} + \frac{f(x + 2tw) - f(x)}{2t} . $$
As $t \downarrow 0$ this gives $f'(x; v + w) \le f'(x; v) + f'(x; w)$.
3. The quotients have the absolute value at most $L|v|$ for small $t$.
:::

The two numbers $f'(x; e_i)$ and $-f'(x; -e_i)$ are the right and the left partial derivative of $f$ in the direction $e_i$. The partial derivative $\partial_i f(x)$ exists exactly when they are equal.

## Subgradients

::: theorem thm:cbod-subgradient (Subgradients exist) {lean="none: Mathlib has the subgradient of a convex function in no form that this chapter uses"}
Let $f$ be convex on the open convex set $U$ and let $x \in U$. Then there is a vector $a \in \mathbb{R}^n$ with
$$ f(y) \ge f(x) + \langle a, y - x \rangle \quad \text{for all } y \in U . $$ {#eq:cbod-subgradient}
Each such vector satisfies $\langle a, v \rangle \le f'(x; v)$ for all $v$.
:::

A vector $a$ as in @eq:cbod-subgradient is a subgradient of $f$ at $x$: the graph of the affine function $y \mapsto f(x) + \langle a, y - x \rangle$ touches the graph of $f$ at $x$ and stays below it. For $f(x) = |x|$ and $x = 0$ the subgradients are the vectors $a$ with $|a| \le 1$.

::: proof
Let $E = \{(y, s) \in U \times \mathbb{R} : s \ge f(y)\}$, the set above the graph. It is convex. The point $(x, f(x))$ lies in $E$, but the points $(x, f(x) - \epsilon)$ with $\epsilon > 0$ do not, so it is not an interior point. By @thm:cvxh-support there is $(b, \beta) \ne (0, 0)$ in $\mathbb{R}^n \times \mathbb{R}$ with
$$ \langle b, y \rangle + \beta s \le \langle b, x \rangle + \beta f(x) \quad \text{for all } (y, s) \in E . $$
Large $s$ are allowed, so $\beta \le 0$. If $\beta = 0$, then $\langle b, y - x \rangle \le 0$ for all $y$ in the open set $U$, so $b = 0$, which is false. So $\beta < 0$. We take $s = f(y)$ and divide by $-\beta$. With $a = b/(-\beta)$ this is @eq:cbod-subgradient. For the last claim put $y = x + tv$ in @eq:cbod-subgradient, divide by $t > 0$ and let $t \downarrow 0$.
:::

## A derivative almost everywhere

The function $f(x) = \max(|x_1|, |x_2|)$ on $\mathbb{R}^2$ has a derivative off the two diagonals $|x_1| = |x_2|$. At $x = (1, 1)$ we get $f'(x; v) = \max(v_1, v_2)$. This is sublinear and not linear, and $f$ has no partial derivatives at $x$. The diagonals form a null set. The next theorem says that this is the general picture.

::: theorem thm:cbod-differentiable-ae (A derivative almost everywhere) {lean="none: Mathlib does not have this theorem for convex functions"}
Let $f$ be convex on the open convex set $U \subseteq \mathbb{R}^n$.

1. If all $n$ partial derivatives of $f$ exist at $x \in U$, then $f$ has a derivative at $x$.
2. The set of points of $U$ where $f$ has no derivative is a Borel set of Lebesgue measure $0$.
:::

The plan of the proof has four steps.

- The set $N_i$ where $\partial_i f$ does not exist is a Borel set, since the one-sided partial derivatives are limits of continuous functions.
- Each line parallel to $e_i$ meets $N_i$ in a countable set, so $N_i$ is a null set by Tonelli's theorem.
- Where all partial derivatives exist, the sublinear function $f'(x; \cdot)$ is linear on the axes, so it is linear.
- A linear directional derivative is a derivative, by the Lipschitz bound and the compactness of the sphere.

::: proof
*Step 1.* Fix $i$. For $k \ge 1$ let $U_k$ be the set of $x \in U$ with $x \pm e_i/k \in U$. It is open, and $U_k \subseteq U_{k+1}$ with union $U$. On $U_k$ the functions
$$ g_k(x) = k\big(f(x + e_i/k) - f(x)\big), \qquad \hat g_k(x) = k\big(f(x) - f(x - e_i/k)\big) $$
are continuous by @thm:cbod-lipschitz. By @prop:cbod-directional, $g_k(x)$ decreases to $D^+(x) = f'(x; e_i)$ and $\hat g_k(x)$ increases to $D^-(x) = -f'(x; -e_i)$ as $k \to \infty$. So for each number $c$
$$ \{D^+ < c\} = \bigcup_k \{x \in U_k : g_k(x) < c\}, \qquad \{D^- > c\} = \bigcup_k \{x \in U_k : \hat g_k(x) > c\} $$
are open sets, and $D^+$ and $D^-$ are Borel functions. By @prop:cbod-directional, $D^- \le D^+$, since $f'(x; e_i) + f'(x; -e_i) \ge 0$. The set where $\partial_i f$ does not exist is
$$ N_i = \{D^- < D^+\} = \bigcup_{c \in \mathbb{Q}} \big(\{D^- < c\} \cap \{D^+ > c\}\big) , $$
a Borel set.

*Step 2.* Let $\ell$ be a line parallel to $e_i$ that meets $U$. Then $U \cap \ell$ is an open interval, and $g(t) = f(y + t e_i)$ is convex on it. By the lemma of the three chords, $g'_+(s) \le g'_-(t) \le g'_+(t)$ for $s < t$. So the open intervals $(g'_-(t), g'_+(t))$ for different $t$ are disjoint. Each of them that is not empty contains a rational number, so only countably many are not empty. Hence $N_i \cap \ell$ is countable, and it has length $0$. We write the points of $\mathbb{R}^n$ as $(y, t)$ with $t$ the $i$-th coordinate. By Tonelli's theorem (@thm:fub-tonelli) applied to the indicator function of $N_i$, the measure of $N_i$ is the integral over $y$ of the length of the section of $N_i$. All these lengths are $0$, so $N_i$ is a null set.

*Step 3.* Let all partial derivatives exist at $x$, and let $g = (\partial_1 f(x), \dots, \partial_n f(x))$ and $p = f'(x; \cdot)$. Then $p(e_i) = g_i$ and $p(-e_i) = -g_i$, so $p(v_i e_i) = v_i g_i$ for each real $v_i$. Subadditivity gives $p(v) \le \sum_i p(v_i e_i) = \langle g, v \rangle$, and also $p(-v) \le -\langle g, v \rangle$. With $p(v) + p(-v) \ge 0$ we get $p(v) \ge \langle g, v \rangle$. So $p(v) = \langle g, v \rangle$ for all $v$.

*Step 4.* Let $f$ be Lipschitz with the constant $L$ on a ball $B(x, 2r) \subseteq U$ (@thm:cbod-lipschitz). For $0 < t < r$ and $w \in S^{n-1}$ put $q_t(w) = (f(x + tw) - f(x))/t$. Then $|q_t(w) - q_t(w')| \le L |w - w'|$, and $q_t(w) \ge \langle g, w \rangle$ by @prop:cbod-directional and Step 3. Let $\epsilon > 0$. By compactness, finitely many points $w_1, \dots, w_m$ of the sphere lie within $\epsilon / L$ of each point of the sphere. Since $q_t(w_j)$ decreases to $\langle g, w_j \rangle$, there is $t_0 > 0$ with $q_t(w_j) < \langle g, w_j \rangle + \epsilon$ for all $j$ and all $t < t_0$. Let $w \in S^{n-1}$ and choose $j$ with $|w - w_j| < \epsilon/L$. We have $|g| \le L$ by @prop:cbod-directional. So for $t < t_0$
$$ 0 \le q_t(w) - \langle g, w \rangle \le |q_t(w) - q_t(w_j)| + \big(q_t(w_j) - \langle g, w_j \rangle\big) + |\langle g, w_j - w \rangle| < 3\epsilon . $$
With $v = tw$ this says $|f(x + v) - f(x) - \langle g, v \rangle| < 3\epsilon |v|$ for $0 < |v| < t_0$. So $f$ has the derivative $g$ at $x$. This proves part 1.

For part 2, a function with a derivative at $x$ has all partial derivatives there. With part 1 the set of points without a derivative is $N_1 \cup \dots \cup N_n$. It is a Borel null set by Steps 1 and 2.
:::

For $n = 1$ the theorem says that a convex function on an open interval has a derivative outside a countable set, and Step 2 proves this. Exercise @exr:cbod-c1 shows that on an open set where a convex function has a derivative everywhere, the derivative is continuous.

::: check chk:cbod-functions
1. Find a Lipschitz constant for $f(x) = x^4$ on $[-2, 2]$, and show that $f$ is not Lipschitz on $\mathbb{R}$.
2. Compute $f'(x; v)$ for $f(x_1, x_2) = |x_1| + |x_2|$ at $x = (0, 1)$, and find all subgradients there.
3. Where has $f(x_1, x_2) = |x_1| + |x_2|$ no derivative? Check that this set is a null set.
4. Why is the function $p(v) = |v_1| - |v_2|$ on $\mathbb{R}^2$ not sublinear?
:::
