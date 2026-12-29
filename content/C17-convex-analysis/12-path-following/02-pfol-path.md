---
title: The central path
---

In this section and the next two, $Q$ is a bounded closed convex set in $\mathbb{R}^n$ with nonempty interior, and $\varphi$ is a $\nu$-self-concordant barrier for $Q$ (@def:scbr-barrier). So $\varphi$ is a [[self-concordant-function|self-concordant function]] on $\operatorname{int} Q$, and $\varphi(x_k) \to +\infty$ for every sequence in $\operatorname{int} Q$ that tends to a point of the boundary. We want to minimize $\langle c, x \rangle$ over $Q$ for a vector $c \ne 0$, and we write $c^*$ for the minimum. The program of @sec:pfol-opening is the case $c = (-3, -2)$, with the logarithmic barrier of the five rows and $\nu = 5$.

## Local norms and the decrement

The local norm of $h$ at $x \in \operatorname{int} Q$ is $\lVert h \rVert_x = \langle \varphi''(x) h, h \rangle^{1/2}$ (@def:scbr-local-norm), and the dual norm of a vector $s$ is $\lVert s \rVert_x^* = \langle s, \varphi''(x)^{-1} s \rangle^{1/2}$. The Cauchy-Schwarz inequality for the inner product of $\varphi''(x)$ gives $\lvert \langle s, h \rangle \rvert \le \lVert s \rVert_x^* \lVert h \rVert_x$. In this language the barrier inequality of @def:scbr-barrier says $\lVert \varphi'(x) \rVert_x^* \le \sqrt{\nu}$. For $t \ge 0$ put
$$ f_t(x) = t \langle c, x \rangle + \varphi(x) , \qquad \lambda_t(x) = \lVert t c + \varphi'(x) \rVert_x^* . $$ {#eq:pfol-ft}
The number $\lambda_t(x)$ is the [[newton-decrement|Newton decrement]] of $f_t$ at $x$ (@def:qnwt-decrement). A linear term changes neither the second nor the third derivative, so $f_t$ is self-concordant with the same local norms as $\varphi$, and @thm:scbr-newton applies to it.

These formulas need $\varphi''(x)$ to be invertible. For a bounded $Q$ it always is, and the same argument gives the distance to a minimizer.

::: lemma lem:pfol-distance (Positive Hessian, and the distance to a minimizer) {lean="none: self-concordant barriers are not in Mathlib"}
Let $Q$ and $\varphi$ be as above. (a) $\varphi''(x)$ is positive definite for every $x \in \operatorname{int} Q$. (b) Let $g(x) = \langle d, x \rangle + \varphi(x)$ have a minimizer $x^*$ in $\operatorname{int} Q$. If $\lambda = \lVert d + \varphi'(x) \rVert_x^* < 1$, then $\lVert x - x^* \rVert_x \le \lambda / (1 - \lambda)$.
:::

::: proof
For $x \in \operatorname{int} Q$ and $h \ne 0$ let $J$ be the open interval of the $\tau$ with $x + \tau h \in \operatorname{int} Q$. It is bounded, since $Q$ is. Put $\psi(\tau) = \langle \varphi''(x + \tau h) h, h \rangle$ for $\tau \in J$. Self-concordance (@def:ipm-self-concordant) says $\lvert \psi'(\tau) \rvert \le 2 \psi(\tau)^{3/2}$.

(a) Suppose $\psi(0) = 0$. On a compact interval $[0, T] \subset J$ the continuous function $\psi$ is at most some $M$, so $\psi(\tau) \le \psi(0) + \int_0^\tau 2 M^{1/2} \psi$. Grönwall's inequality (@thm:gronwall) gives $\psi = 0$ on $[0, T]$, and the same holds for $\tau < 0$. So $\tau \mapsto \varphi(x + \tau h)$ is affine on $J$, with slope $\langle \varphi'(x), h \rangle$. The barrier inequality gives $\langle \varphi'(x), h \rangle^2 \le \nu \psi(0) = 0$. So $\varphi$ is constant on the chord $x + J h$. But the ends of the chord lie on the boundary of $Q$, where $\varphi$ tends to $+\infty$. This is a contradiction, so $\psi(0) > 0$.

(b) Take $h = x^* - x$ and $r = \lVert h \rVert_x = \psi(0)^{1/2}$, with $r > 0$ (else there is nothing to prove). By (a), $\psi > 0$ on $[0, 1]$, and $\lvert (\psi^{-1/2})' \rvert = \lvert \psi' \rvert / (2 \psi^{3/2}) \le 1$. So $\psi(\tau)^{-1/2} \le 1/r + \tau$, that is, $\psi(\tau) \ge r^2 / (1 + \tau r)^2$. Since $g'(x^*) = 0$,
$$ - \langle g'(x), h \rangle = \langle g'(x^*) - g'(x), h \rangle = \int_0^1 \psi(\tau) \, d\tau \ge \int_0^1 \frac{r^2}{(1 + \tau r)^2} \, d\tau = \frac{r^2}{1 + r} . $$
The left side is at most $\lVert g'(x) \rVert_x^* \lVert h \rVert_x = \lambda r$. So $r \le \lambda (1 + r)$, which gives $r \le \lambda / (1 - \lambda)$.
:::

## The path

::: definition def:pfol-central-path (Central path) {lean="none: self-concordant barriers are not in Mathlib"}
For $t > 0$ the point $x(t)$ is the minimizer of $f_t$ on $\operatorname{int} Q$. The curve $t \mapsto x(t)$ is the [[central-path|central path]] of the program $\min \{ \langle c, x \rangle : x \in Q \}$ for the barrier $\varphi$. The minimizer $x_F$ of $\varphi$, the analytic centre of $Q$, is its point for $t = 0$.
:::

The minimizer exists and is unique. The function $f_t$ is continuous on $\operatorname{int} Q$ and tends to $+\infty$ at the boundary, while $t \langle c, x \rangle$ stays bounded on the bounded set $Q$. So a sublevel set $\{ f_t \le f_t(x_0) \}$ is closed and bounded, and $f_t$ attains its minimum on it. By @lem:pfol-distance (a) the function $f_t$ is strictly convex, so the minimizer is unique. It is the solution of
$$ t c + \varphi'(x(t)) = 0 . $$ {#eq:pfol-centrality}
Since $\varphi''(x(t))$ is invertible, the implicit function theorem makes $t \mapsto x(t)$ smooth, with $x'(t) = - \varphi''(x(t))^{-1} c$.

The equation @eq:pfol-centrality and the semiboundedness of $\varphi$ give the gap at once. Take $y \in \operatorname{int} Q$. By @prop:scbr-semiboundedness, $\langle \varphi'(x(t)), y - x(t) \rangle \le \nu$, that is, $- t \langle c, y - x(t) \rangle \le \nu$. So $\langle c, x(t) \rangle \le \langle c, y \rangle + \nu/t$. The interior of $Q$ is dense in $Q$, so the infimum over $y$ is $c^*$:
$$ \langle c, x(t) \rangle - c^* \le \frac{\nu}{t} . $$ {#eq:pfol-path-gap}
For the program of the volume this is the bound $5/t$ of @tbl:pfol-volume.

A method never sits exactly on the path. It only knows that the decrement is small. The next result says that this is almost as good.

::: proposition prop:pfol-gap (Gap near the path) {lean="none: self-concordant barriers are not in Mathlib"}
Let $t > 0$ and $x \in \operatorname{int} Q$ with $\lambda_t(x) \le \beta < 1$. Then
$$ \langle c, x \rangle - c^* \le \frac{1}{t} \Big( \nu + \frac{(\beta + \sqrt{\nu}) \beta}{1 - \beta} \Big) . $$
For $\beta = 1/9$ the bracket is $\nu + (1 + 9 \sqrt{\nu})/72$, which is at most $\frac{41}{36} \nu$.
:::

::: proof
Write $\langle c, x \rangle - c^* = \langle c, x - x(t) \rangle + (\langle c, x(t) \rangle - c^*)$. The second term is at most $\nu/t$ by @eq:pfol-path-gap. For the first, $t c = (t c + \varphi'(x)) - \varphi'(x)$, so $\lVert t c \rVert_x^* \le \lambda_t(x) + \sqrt{\nu} \le \beta + \sqrt{\nu}$ by the barrier inequality. Apply @lem:pfol-distance (b) to $g = f_t$, $d = t c$ and $x^* = x(t)$: it gives $\lVert x - x(t) \rVert_x \le \beta/(1 - \beta)$. Hence
$$ t \langle c, x - x(t) \rangle \le \lVert t c \rVert_x^* \, \lVert x - x(t) \rVert_x \le \frac{(\beta + \sqrt{\nu}) \beta}{1 - \beta} . $$
For $\beta = 1/9$ the last term is $(1/9 + \sqrt{\nu})/8 = (1 + 9\sqrt{\nu})/72$. Since $\nu \ge 1$ for every barrier (@prop:scbr-lower-bound), $1 + 9 \sqrt{\nu} \le 10 \nu$, and $10/72 \le 5/36$.
:::

::: example ex:pfol-disk (The path in a disk)
Minimize $x_1 + x_2$ on the unit disk, with $\varphi(x) = - \log(1 - \lvert x \rvert^2)$. This function is self-concordant, since it is the barrier of the Lorentz cone (@prop:ipm-socp-barrier) on the affine plane of the points $(x, 1)$, and an affine substitution keeps self-concordance (@prop:ipm-self-concordant-calculus). Its parameter is $1$. Put $q = 1 - \lvert x \rvert^2$. Then $\langle \varphi'(x), h \rangle = 2 \langle x, h \rangle / q$ and $\langle \varphi''(x) h, h \rangle = 2 \lvert h \rvert^2 / q + 4 \langle x, h \rangle^2 / q^2 \ge \langle \varphi'(x), h \rangle^2$.

By symmetry $x(t) = -a (1, 1)$ with $a > 0$, and @eq:pfol-centrality says $t = 2a / (1 - 2 a^2)$. So
$$ x(t) = - \frac{\sqrt{1 + 2 t^2} - 1}{2 t} (1, 1) , \qquad \langle c, x(t) \rangle - c^* = \sqrt{2} - \frac{\sqrt{1 + 2 t^2} - 1}{t} . $$
Since $\sqrt{1 + 2 t^2} \ge \sqrt2 \, t$, the gap is at most $1/t = \nu/t$, and for large $t$ it is $1/t - 1/(2\sqrt2 \, t^2) + O(t^{-3})$. So the bound @eq:pfol-path-gap is sharp here up to a term of order $t^{-2}$. At $t = 100$ the gap is $0.009965$.
:::

::: check chk:pfol-path
(a) For $Q = [0, 1]$, $\varphi(x) = - \log x - \log(1 - x)$ and $c = 1$, find $x(t)$ and check that $x(t) \le 2/t$. (b) In @prop:pfol-gap take $\nu = 100$ and $\beta = 1/9$. By what factor is the bound larger than $\nu/t$? (c) On the half plane $x_1 \ge 0$ of $\mathbb{R}^2$ the function $- \log x_1$ is a barrier with $\nu = 1$, but its Hessian is singular. Which step of the proof of @lem:pfol-distance (a) fails?
:::
