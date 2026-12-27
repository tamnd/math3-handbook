---
title: Kernels with a weak singularity, and the alternative
---

The kernels of potential theory are not continuous. On a curve we meet $\log|x - y|$, and on a surface $\frac{1}{|x - y|}$. The equation has no determinant yet, but a theorem counts its solutions. We prove it for intervals, curves and surfaces at the same time.

Throughout the section, $X$ is a compact metric space with a finite Borel measure for which each nonempty open set has positive measure. We write $|x - y|$ for the distance and $dy$ for the measure. We also assume that there are numbers $c, d > 0$ with
$$ \text{measure of } \{ y : |x - y| < \rho \} \le c \, \rho^d \qquad \text{for all } x \in X , \; \rho > 0 . $$ {#eq:fdet-balls}
For an interval $d = 1$. For a smooth closed curve with its arc length $d = 1$, and for a smooth closed surface with its area $d = 2$. By @eq:fdet-balls each point has measure 0.

::: definition def:fdet-weak (Kernels with a weak singularity)
A function $k(x, y)$, defined and continuous for $x \ne y$ in $X$, is a **kernel with a weak singularity** if there are numbers $M$ and $0 \le \alpha < d$ with $|k(x, y)| \le \dfrac{M}{|x - y|^\alpha}$ for $x \ne y$. We call $\alpha$ an exponent of $k$. The **transposed kernel** is $k^{\mathsf T}(x, y) = k(y, x)$. The operators are
$$ (Ku)(x) = \int_X k(x, y) \, u(y) \, dy , \qquad (K^{\mathsf T}u)(x) = \int_X k(y, x) \, u(y) \, dy . $$
:::

A continuous kernel has the exponent $0$, and $k^{\mathsf T}$ has the same exponents as $k$. The logarithm $\log|x - y|$ has each exponent $\alpha > 0$. For Volterra equations @def:volt-weak has the same idea, with the exponent $\alpha = 1 - \beta$ on an interval.

One estimate does most of the work. For $0 \le \alpha < d$ there is a constant $C$ with
$$ \int_{|x - y| < r} \frac{dy}{|x - y|^\alpha} \le C \, r^{d - \alpha} \qquad \text{for all } x \in X , \; r > 0 . $$ {#eq:fdet-ball-integral}
To prove it, cut the ball into the shells $2^{-j-1} r \le |x - y| < 2^{-j} r$, $j \ge 0$. By @eq:fdet-balls the shell $j$ gives at most $(2^{-j-1}r)^{-\alpha} \, c \, (2^{-j} r)^d = 2^\alpha c \, r^{d - \alpha} \, 2^{-j(d - \alpha)}$. The sum over $j$ is a geometric series, and it converges since $\alpha < d$.

::: theorem thm:fdet-weak-compact (Weakly singular kernels give compact operators) {lean="none: the library has no theory of integral operators with weakly singular kernels"}
Let $k$ be a kernel with a weak singularity on $X$. Then $K$ is a compact operator on $C(X)$ and on $L^2(X)$.
:::

::: proof
Let $\varphi(t) = 0$ for $t \le 1$, $\varphi(t) = t - 1$ for $1 \le t \le 2$, and $\varphi(t) = 1$ for $t \ge 2$. Put $k_n(x, y) = \varphi(n|x - y|) \, k(x, y)$ for $x \ne y$ and $k_n(x, x) = 0$. Then $k_n$ is continuous on $X \times X$, since it is 0 near the diagonal. By @eq:fdet-ball-integral
$$ \int_X |k - k_n|(x, y) \, dy \le \int_{|x - y| < 2/n} \frac{M \, dy}{|x - y|^\alpha} \le \varepsilon_n := MC \Big( \frac 2n \Big)^{d - \alpha} \to 0 , $$ {#eq:fdet-cutoff}
for all $x$, and the same bound holds with $x$ and $y$ exchanged.

*The operator $K_n$.* The function $k_n$ is uniformly continuous on the compact space $X \times X$. Let $V$ be the measure of $X$. For $u \in L^2(X)$ the inequality of Cauchy and Schwarz gives
$$ |K_n u(x)| \le \max |k_n| \, V^{1/2} \lVert u \rVert_2 , \qquad |K_n u(x) - K_n u(x')| \le \max_y |k_n(x, y) - k_n(x', y)| \, V^{1/2} \lVert u \rVert_2 . $$
So $K_n$ maps the unit ball of $L^2(X)$ to a bounded and equicontinuous set in $C(X)$. By @thm:asc-arzela-ascoli $K_n : L^2(X) \to C(X)$ is compact. The inclusion $C(X) \to L^2(X)$ is bounded, so $K_n$ is compact on $C(X)$ and on $L^2(X)$.

*The limit.* On $C(X)$ we have $\sup_x |Ku - K_n u| \le \varepsilon_n \sup |u|$ by @eq:fdet-cutoff. So $Ku$ is a uniform limit of continuous functions, and $K_n \to K$ in the norm of the operators on $C(X)$. On $L^2(X)$ Schur's test (@prop:bop-schur, with both weights 1) gives $\lVert K - K_n \rVert \le \varepsilon_n$. By @prop:fred-ideal a limit of compact operators in norm is compact.
:::

## Powers of the operator

The next lemma says that the square of an operator has a better kernel, and that some power has a bounded kernel.

::: lemma lem:fdet-composition (Composition) {lean="none: the library has no theory of integral operators with weakly singular kernels"}
Let $h$ and $k$ be kernels with a weak singularity and with the exponents $\alpha$ and $\beta$. Then $HK$ has the kernel $l(x, y) = \int_X h(x, z) \, k(z, y) \, dz$. It is a kernel with a weak singularity, and it has the exponent
$$ \gamma = \alpha + \beta - d \ \text{ if } \alpha + \beta > d , \qquad \gamma = 0 \ \text{ if } \alpha + \beta < d , \qquad \text{each } \gamma \in (0, d) \ \text{ if } \alpha + \beta = d . $$
:::

::: proof
*The bound.* Let $x \ne y$, $r = |x - y|$, and let $R$ be the diameter of $X$. If $\alpha + \beta = d$, enlarge $\beta$ by a small $\varepsilon$. This is allowed, since $|z - y|^{-\beta} \le R^\varepsilon |z - y|^{-\beta - \varepsilon}$, and it leads to the first case with $\gamma = \varepsilon$. So let $\alpha + \beta \ne d$. We need a bound for $\int |x - z|^{-\alpha} |z - y|^{-\beta} dz$.

- Where $|x - z| < \frac r2$ we have $|z - y| > \frac r2$. By @eq:fdet-ball-integral this part is at most $(\frac r2)^{-\beta} \, C (\frac r2)^{d - \alpha} = C (\frac r2)^{d - \alpha - \beta}$. The part where $|z - y| < \frac r2$ has a bound of the same form.
- Where both distances are at least $\frac r2$ we have $|x - z| \le r + |z - y| \le 3|z - y|$. So the function is at most $3^\beta |x - z|^{-\alpha - \beta}$. For $\alpha + \beta < d$ its integral over $X$ is bounded by @eq:fdet-ball-integral. For $\alpha + \beta > d$ use the shells $2^j \frac r2 \le |x - z| < 2^{j+1} \frac r2$, $j \ge 0$. They give at most $\sum_j (2^j \frac r2)^{-\alpha - \beta} \, c \, (2^{j+1} \frac r2)^d = C' \, r^{d - \alpha - \beta}$, a geometric series with the ratio $2^{d - \alpha - \beta} < 1$.

For $\alpha + \beta < d$ all parts are bounded, since $r \le R$. This is the bound with $\gamma$.

*Continuity.* Let $l_n(x, y) = \int h_n(x, z) \, k_n(z, y) \, dz$ with the kernels $h_n, k_n$ cut off as in the last proof. They are uniformly continuous, so $l_n$ is continuous. Let $|x - y| \ge \delta$ and $\frac 2n < \frac \delta2$. The function $hk - h_n k_n$ is 0 except where $|x - z| < \frac2n$ or $|z - y| < \frac2n$. On the first set $|z - y| > \frac \delta2$, so by @eq:fdet-cutoff its integral is at most a constant times $(\frac\delta2)^{-\beta} (\frac2n)^{d - \alpha}$. The second set is similar. So $l_n \to l$ uniformly for $|x - y| \ge \delta$, and $l$ is continuous off the diagonal.

*The operator.* Let $u \in L^2(X)$. The kernels $|h|, |k|$ give bounded operators on $L^2(X)$, so $\iint |h(x, z)| |k(z, y)| |u(y)| \, dy \, dz < \infty$ for almost all $x$. Fubini's theorem gives $HKu(x) = \int l(x, y) u(y) \, dy$ for these $x$.
:::

::: example ex:fdet-half-power (Exponents that add up to $d$)
On $[0, 1]$ let $k(x, y) = |x - y|^{-1/2}$. Here $\alpha + \beta = 1 = d$. For $x < y$ and $\delta = y - x$, the part of $l$ over $x < z < y$ is $\int_0^\delta \frac{ds}{\sqrt{s(\delta - s)}} = \pi$. The part over $z < x$ is $\int_0^x \frac{ds}{\sqrt{s(s + \delta)}} = 2 \operatorname{arsinh} \sqrt{x/\delta}$, and the part over $z > y$ is similar. So
$$ l(x, y) = \pi + 2 \operatorname{arsinh} \sqrt{\frac{x}{y - x}} + 2 \operatorname{arsinh} \sqrt{\frac{1 - y}{y - x}} \qquad (x < y) . $$
This is not bounded, but it grows only like a logarithm (@fig:fdet-weak). The kernel of $K^3$ is bounded.
:::

::: figure fig:fdet-weak {fig=n24-fdet-weak width=0.8}
The kernel $|x - y|^{-1/2}$ on $[0, 1]$ (dashed) and the kernel $l(x, y)$ of the square of its operator (solid), for $x = 0.4$. Both are infinite at $y = x$. The first one grows like a power, and the second one like $2 \log \frac{1}{|x - y|}$.
:::

::: lemma lem:fdet-regularity (Solutions in $L^2$ are continuous) {lean="none: the library has no theory of integral operators with weakly singular kernels"}
Let $k$ be a kernel with a weak singularity on $X$.

1. There is an $m \geq 1$ for which $K^m$ has a bounded kernel, and $K^m$ maps $L^2(X)$ into $C(X)$.
2. If $u \in L^2(X)$, $g \in C(X)$ and $u - Ku = g$ almost everywhere, then $u$ is equal almost everywhere to a continuous function.
:::

::: proof
Let $\alpha$ be an exponent of $k$. By @lem:fdet-composition, as long as the exponent $\alpha_j$ of $K^j$ is greater than $d - \alpha$, the operator $K^{j+1}$ has the exponent $\alpha_{j+1} = \alpha_j - (d - \alpha)$. The exponent falls by the same positive amount each time. So after some steps it is less than or equal to $d - \alpha$. Equality occurs only if $\alpha = \frac{jd}{j + 1}$ for some integer $j \ge 1$. These numbers go up to $d$, and there are only finitely many below any number less than $d$. So a slightly larger $\alpha < d$ avoids them all. It is again an exponent of $k$, as in the last proof. Then the next power has the exponent 0, and its kernel is bounded.

Let $l$ be this bounded kernel of $K^m$, with $|l| \le M'$, and let $l_n$ be its cut off version. For $u \in L^2(X)$
$$ \Big| \int (l - l_n)(x, y) \, u(y) \, dy \Big| \le M' \int_{|x - y| < 2/n} |u| \, dy \le M' \, c^{1/2} \Big( \frac2n \Big)^{d/2} \lVert u \rVert_2 , $$
by the inequality of Cauchy and Schwarz and @eq:fdet-balls. So $K^m u$ is a uniform limit of continuous functions, and this proves part 1. For part 2 put $u = g + Ku$ into itself $m - 1$ times. This gives $u = g + Kg + \dots + K^{m-1}g + K^m u$. All terms on the right are continuous, by @thm:fdet-weak-compact and part 1.
:::

## The alternative

A matrix $A$ and its transpose have the same rank, and $Ax = b$ is solvable exactly when $b^{\mathsf T} v = 0$ for all $v$ with $A^{\mathsf T}v = 0$. The same is true for integral equations. The pairing is $\int uv$ without a complex conjugate, and by Fubini's theorem
$$ \int_X (Ku) \, v \, dx = \int_X u \, (K^{\mathsf T}v) \, dx \qquad \text{for } u, v \in L^2(X) . $$ {#eq:fdet-transpose}

::: theorem thm:fdet-alternative (Fredholm's alternative with the transposed kernel) {lean="none: the library has the alternative for compact operators but not integral operators and their transposed kernels"}
Let $k$ be a kernel with a weak singularity on $X$.

1. The solutions $u \in C(X)$ of $u = Ku$ and the solutions $v \in C(X)$ of $v = K^{\mathsf T}v$ form spaces of the same finite dimension.
2. For $g \in C(X)$ the equation $u - Ku = g$ has a solution $u \in C(X)$ if and only if $\int_X g v \, dx = 0$ for each $v \in C(X)$ with $v = K^{\mathsf T}v$.
3. If $u = Ku$ has only the solution $0$ in $C(X)$, then $u - Ku = g$ has exactly one solution for each $g \in C(X)$, and $(I - K)^{-1}$ is a bounded operator on $C(X)$.

The three statements are also true with $L^2(X)$ in place of $C(X)$, and the two spaces of part 1 do not change.
:::

::: proof
*In $L^2(X)$.* For $v \in L^2(X)$ let $f_v(u) = \int uv$. By @thm:hilb-riesz-frechet, used with $\bar v$, the linear map $v \mapsto f_v$ is a bijection from $L^2(X)$ to its dual space. The dual operator $K'$ is defined by $(K'f)(u) = f(Ku)$, and @eq:fdet-transpose says that $K' f_v = f_{K^{\mathsf T}v}$. So $f_v = K' f_v$ if and only if $v = K^{\mathsf T}v$. The operator $K$ is compact by @thm:fdet-weak-compact. So @thm:fred-alternative with $z = 1$ gives the equality of the dimensions and part 3, and @prop:fred-solvability gives part 2.

*From $L^2(X)$ to $C(X)$.* The kernels $k$ and $k^{\mathsf T}$ are both weakly singular. By @lem:fdet-regularity with $g = 0$, each solution of $u = Ku$ or $v = K^{\mathsf T}v$ in $L^2(X)$ has a continuous representative. It has only one, since two continuous functions that differ at a point differ on a nonempty open set, and this set has positive measure. A continuous $u$ with $u = Ku$ almost everywhere satisfies it everywhere, for the same reason. So the spaces in $L^2(X)$ and in $C(X)$ are the same, and part 1 follows.

Let $g \in C(X)$. If $u - Ku = g$ has a solution in $L^2(X)$, then it is continuous by @lem:fdet-regularity. So part 2 for $C(X)$ follows from part 2 for $L^2(X)$. Part 3 is @thm:fred-alternative for the compact operator $K$ on $C(X)$.
:::

With $\lambda k$ in place of $k$ we get the theorem for $u - \lambda K u = g$. The transposed equation is then $v = \lambda K^{\mathsf T}v$ with the same $\lambda$, also if $\lambda$ is not real.

::: pitfall pit:fdet-transpose-adjoint (Transposed is not adjoint)
In N7 the condition for a solution in a Hilbert space uses $T^*$ and $\langle h, y \rangle = 0$. The adjoint of $K$ has the kernel $\overline{k(y, x)}$, and the inner product also has a complex conjugate. The two cancel. For complex kernels it is wrong to mix the two forms, as in the kernel $\overline{k(y, x)}$ with the pairing $\int gv$.
:::

::: example ex:fdet-alternative (One condition)
On $[0, 1]$ let $k(x, y) = 2x$. The equation $v = K^{\mathsf T}v$ is $v(x) = \int_0^1 2y \, v(y) \, dy$, so $v$ is a constant, and each constant is a solution. By @thm:fdet-alternative the equation $u(x) - 2x \int_0^1 u(y) \, dy = g(x)$ is solvable exactly when $\int_0^1 g = 0$. The solutions of $u = Ku$ are the multiples of $x$, so for such $g$ the solutions are $g(x) + Cx$ with any constant $C$. The two spaces have the same dimension 1, but not the same functions.
:::

::: check chk:fdet-alternative
1. Let $X$ be the unit sphere in $\mathbb{R}^3$ with its area. A cap $\{ y : |x - y| < \rho \}$ has the area $\pi \rho^2$ for $\rho \le 2$. For which $\alpha$ is $|x - y|^{-\alpha}$ a kernel with a weak singularity? Compute $\int_X \frac{dy}{|x - y|}$.
2. A kernel on a surface ($d = 2$) has the exponent $\alpha = 1.5$. Which exponents do $K^2, K^3, K^4$ have by @lem:fdet-composition?
3. Let $k$ be real with $k(x, y) = k(y, x)$. State the condition for the solvability of $u - Ku = g$ without the word "transposed".
:::
