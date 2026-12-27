---
title: Holomorphic functions and Cauchy's formula
---

Let $\Omega \subseteq \mathbb{C}^n$ be open. We define holomorphic functions with a derivative at each point, as for one variable.

::: definition def:hsev-holomorphic (Holomorphic function of several variables) {lean="none: Mathlib has it as DifferentiableOn over the complex numbers"}
A function $f \colon \Omega \to \mathbb{C}$ is *complex differentiable* at $a \in \Omega$ if there is a map $L \colon \mathbb{C}^n \to \mathbb{C}$, linear over $\mathbb{C}$, with
$$ f(a + h) = f(a) + L(h) + o(\lvert h \rvert) \qquad \text{as } h \to 0 . $$ {#eq:hsev-derivative}
If this holds at each point of $\Omega$, then $f$ is a **holomorphic function of several variables** on $\Omega$, and we write $f \in \mathcal{O}(\Omega)$.
:::

The map $L$ is also the real derivative $df_a$. By @lem:hsev-real-linear, $f$ is complex differentiable at $a$ exactly if it is real differentiable there and
$$ \bar\partial_j f(a) = 0 \qquad \text{for } j = 1, \ldots, n . $$ {#eq:hsev-cr}
Then $L(h) = \sum_j \partial_j f(a) h_j$. Sums and products of holomorphic functions are holomorphic, and so are quotients where the denominator is not 0. The proofs are those of @prop:hol-rules. In particular polynomials in $z_1, \ldots, z_n$ are holomorphic on $\mathbb{C}^n$.

Now fix all coordinates except $z_j$. The points $z \in \Omega$ with these fixed values give an open set of numbers $z_j$. We call $f$ *holomorphic in each variable* on $\Omega$ if, for each $j$ and all fixed values, $f$ is a holomorphic function of $z_j$ on this open set. A holomorphic function has this property: put $h = \tau e_j$ in @eq:hsev-derivative. It is also continuous.

## Cauchy's formula

For a continuous function $g$ on the torus $\mathbb{T}(a, r)$ we define
$$ \int_{\mathbb{T}(a, r)} g(\zeta) \, d\zeta_1 \cdots d\zeta_n = \int_{[0, 2\pi]^n} g(\zeta(\theta)) \prod_{j=1}^n i r_j e^{i\theta_j} \, d\theta , \qquad \zeta_j(\theta) = a_j + r_j e^{i\theta_j} . $$ {#eq:hsev-torus-integral}
The integrand on the right is continuous on a compact box. So by @thm:fub-fubini we may integrate over the $n$ circles one after another, in any order.

::: theorem thm:hsev-cauchy (Cauchy's formula on a polydisc) {lean="none: Mathlib has the torus integral, but not this formula"}
Let $P = P(a, r)$ be a polydisc in $\mathbb{C}^n$. Let $f$ be continuous on $\overline{P}$ and holomorphic in each variable on $P$. Then for each $z \in P$
$$ f(z) = \frac{1}{(2\pi i)^n} \int_{\mathbb{T}(a, r)} \frac{f(\zeta)}{(\zeta_1 - z_1) \cdots (\zeta_n - z_n)} \, d\zeta_1 \cdots d\zeta_n . $$ {#eq:hsev-cauchy}
:::

::: proof
First we use smaller radii, where the formula for one variable applies $n$ times. Then we let the radii grow.

*Smaller radii.* Fix $z \in P$ and radii $s < r$ with $\lvert z_j - a_j \rvert < s_j$ for each $j$. The function $z_1 \mapsto f(z_1, z_2, \ldots, z_n)$ is holomorphic on the disc $D(a_1, r_1)$, which contains the closed disc with radius $s_1$. By @thm:cif-integral-formula,
$$ f(z) = \frac{1}{2\pi i} \int_{\lvert \zeta_1 - a_1 \rvert = s_1} \frac{f(\zeta_1, z_2, \ldots, z_n)}{\zeta_1 - z_1} \, d\zeta_1 . $$
For each $\zeta_1$ on this circle, $z_2 \mapsto f(\zeta_1, z_2, z_3, \ldots, z_n)$ is holomorphic on $D(a_2, r_2)$. So we can write its value in the same way as an integral over $\zeta_2$. After $n$ steps $f(z)$ is an integral over $n$ circles, one after another. All points in the integrals lie in $P$. By Fubini this is @eq:hsev-cauchy with $s$ in place of $r$.

*The limit.* Put $s_j = t r_j$ with $t < 1$ and let $t \to 1$. In @eq:hsev-torus-integral the point $\zeta(\theta)$ for the radii $s$ has the distance at most $(1 - t) \lvert r \rvert$ from the point for the radii $r$. The function $f$ is uniformly continuous on the compact set $\overline{P}$, by @thm:mcont-heine-cantor. So the values $f(\zeta(\theta))$ converge uniformly in $\theta$. The factors $s_j e^{i\theta_j}$ converge uniformly too. The numbers $\lvert \zeta_j - z_j \rvert$ are at least $s_j - \lvert z_j - a_j \rvert$, and for $t$ close to 1 this is larger than a positive number that does not depend on $t$. So the whole integrand converges uniformly, and the integrals converge to the integral for $r$.
:::

The limit is needed. If $\zeta_2$ lies on its circle and $z_1$ inside its disc, then $(\zeta_1, \zeta_2)$ is a point of the boundary. Nothing in the assumption says that $f$ is holomorphic in $z_1$ there.

The formula uses only the values on the torus. For $n = 2$ the boundary of the bidisc has dimension 3, and a surface in it of dimension 2 determines $f$ inside.

## Four ways to say it

We need one fact on series. A power series $\sum_\nu c_\nu (z - a)^\nu$ is a sum over all multi-indices, and we always ask for absolute convergence.

::: lemma lem:hsev-termwise (Derivatives of a power series) {lean="none: Mathlib has it for power series in a normed space, not for series over multi-indices"}
Suppose that $\sum_\nu c_\nu (z - a)^\nu$ converges absolutely at each point of $P(a, r)$, with the sum $g(z)$. Then $g$ is of class $C^1$ and holomorphic on $P(a, r)$, and
$$ \partial_j g(z) = \sum_\nu \nu_j c_\nu (z - a)^{\nu - e_j} . $$ {#eq:hsev-termwise}
This series again converges absolutely at each point of $P(a, r)$.
:::

::: proof
Fix radii $s < t < r$. The series converges absolutely at $a + t$, so $A = \sum_\nu \lvert c_\nu \rvert t^\nu$ is finite. Let $q < 1$ be the largest of the numbers $s_j / t_j$. For $z \in P(a, s)$ a term with $\nu_j \ge 1$ in @eq:hsev-termwise has
$$ \lvert \nu_j c_\nu (z - a)^{\nu - e_j} \rvert \le \nu_j q^{\nu_j - 1} \, \frac{\lvert c_\nu \rvert t^\nu}{t_j} \le C \lvert c_\nu \rvert t^\nu , $$
where $C$ is the maximum of $k q^{k-1} / t_i$ over all $k \ge 1$ and all $i$. It is finite, since $k q^{k-1} \to 0$. So the series for $g$ and the series @eq:hsev-termwise converge absolutely and uniformly on $P(a, s)$.

Each partial sum of $g$ is a polynomial $p$ with $\partial p / \partial x_j = \partial_j p$ and $\partial p / \partial y_j = i \partial_j p$. These derivatives converge uniformly. By @prop:nsp-derivative-limit on each segment parallel to an axis, $g$ has the partial derivatives $\partial g / \partial x_j = g_j$ and $\partial g / \partial y_j = i g_j$, where $g_j$ is the sum in @eq:hsev-termwise. They are continuous, so $g$ is of class $C^1$, and $\bar\partial_j g = \frac12 (g_j + i \cdot i g_j) = 0$. By @thm:c1-implies-differentiable and @eq:hsev-cr, $g$ is holomorphic. The radii $s$ can be as close to $r$ as we like.
:::

::: theorem thm:hsev-equivalent (Four descriptions of holomorphic functions) {lean="none: Mathlib does not have the equivalence for several variables"}
Let $\Omega \subseteq \mathbb{C}^n$ be open and $f \colon \Omega \to \mathbb{C}$. The following are equivalent:

1. $f$ is holomorphic on $\Omega$;
2. $f$ is continuous on $\Omega$ and holomorphic in each variable;
3. for each $a \in \Omega$ there are a polydisc $P(a, r) \subseteq \Omega$ and numbers $c_\nu$ such that $\sum_\nu c_\nu (z - a)^\nu$ converges absolutely to $f(z)$ for each $z \in P(a, r)$;
4. $f$ is of class $C^1$ on $\Omega$, and $\bar\partial_j f = 0$ for $j = 1, \ldots, n$.

If they hold, then $f$ is of class $C^\infty$, and all $\partial_j f$ are holomorphic on $\Omega$.
:::

::: proof
We saw above that 1 gives 2, right after the definition.

*From 2 to 3.* Let $a \in \Omega$, and take $r$ with $\overline{P}(a, r) \subseteq \Omega$. Let $z \in P(a, r)$ and put $q_j = \lvert z_j - a_j \rvert / r_j < 1$. For $\zeta \in \mathbb{T}(a, r)$ the geometric series @eq:hsev-geometric gives
$$ \prod_{j=1}^n \frac{1}{\zeta_j - z_j} = \prod_{j=1}^n \frac{1}{\zeta_j - a_j} \cdot \frac{1}{1 - \frac{z_j - a_j}{\zeta_j - a_j}} = \sum_\nu \frac{(z - a)^\nu}{(\zeta - a)^{\nu + 1}} . $$ {#eq:hsev-kernel}
The term of $\nu$ has at most the size $q^\nu / (r_1 \cdots r_n)$. So the series converges uniformly in $\zeta$, and $f$ is bounded on the torus. We insert the series in @eq:hsev-cauchy and integrate term by term. This gives $f(z) = \sum_\nu c_\nu (z - a)^\nu$ with
$$ c_\nu = \frac{1}{(2\pi i)^n} \int_{\mathbb{T}(a, r)} \frac{f(\zeta)}{(\zeta - a)^{\nu + 1}} \, d\zeta_1 \cdots d\zeta_n , $$ {#eq:hsev-coefficient}
and the sum converges absolutely, since $\sum_\nu q^\nu$ is finite. The numbers $c_\nu$ do not depend on $z$.

*From 3 to 4.* This is @lem:hsev-termwise on each polydisc.

*From 4 to 1.* A function of class $C^1$ is real differentiable at each point by @thm:c1-implies-differentiable, and @eq:hsev-cr holds.

For the last part, @lem:hsev-termwise says that $\partial_j f$ is a power series near each point, so it has property 3. Hence $\partial_j f$ is holomorphic and of class $C^1$. Also $\partial f / \partial x_j = \partial_j f$ and $\partial f / \partial y_j = i \partial_j f$. So $f$ is of class $C^2$, and by induction of class $C^k$ for each $k$.
:::

Is the word "continuous" in property 2 needed? It is not: Section 4.3 proves this. Here we remove it for bounded functions.

::: proposition prop:hsev-osgood (Bounded functions, Osgood's lemma) {lean="none: not in Mathlib"}
Let $\Omega \subseteq \mathbb{C}^n$ be open, and let $f \colon \Omega \to \mathbb{C}$ be holomorphic in each variable.

1. If $P(a, r) \subseteq \Omega$ and $\lvert f \rvert \le M$ on $P(a, r)$, then for all $z, w \in P(a, \frac12 r)$
$$ \lvert f(z) - f(w) \rvert \le 4M \sum_{j=1}^n \frac{\lvert z_j - w_j \rvert}{r_j} . $$ {#eq:hsev-osgood}
2. If each point of $\Omega$ has a neighborhood on which $f$ is bounded, then $f$ is holomorphic on $\Omega$.
:::

::: proof
*One variable.* Let $h$ be holomorphic on $D(b, \rho) \subseteq \mathbb{C}$ with $\lvert h \rvert \le M$. We claim that
$$ \lvert h(\zeta) - h(b) \rvert \le \frac{2M}{\rho} \lvert \zeta - b \rvert \qquad \text{for } \lvert \zeta - b \rvert < \rho . $$ {#eq:hsev-schwarz}
Let $M' > M$. The function $\tau \mapsto (h(b + \rho\tau) - h(b)) / (2M')$ maps the unit disc into itself, and 0 to 0. By @thm:conf-schwarz-lemma its absolute value is at most $\lvert \tau \rvert$. Now let $M' \to M$.

*Part 1.* Go from $w$ to $z$ in $n$ steps, and change one coordinate at a time:
$$ f(z) - f(w) = \sum_{j=1}^n \bigl( f(z_1, \ldots, z_j, w_{j+1}, \ldots, w_n) - f(z_1, \ldots, z_{j-1}, w_j, \ldots, w_n) \bigr) . $$ {#eq:hsev-telescope}
All these points lie in $P(a, \frac12 r)$. In the $j$-th difference only the $j$-th coordinate moves, from $w_j$ to $z_j$. The function of this coordinate is holomorphic with the bound $M$ on $D(a_j, r_j)$. This disc contains $D(w_j, \frac12 r_j)$, because $\lvert w_j - a_j \rvert < \frac12 r_j$. If $\lvert z_j - w_j \rvert < \frac12 r_j$, then @eq:hsev-schwarz with $\rho = \frac12 r_j$ gives the bound $4M \lvert z_j - w_j \rvert / r_j$. If not, the difference is at most $2M$, and this is at most $4M \lvert z_j - w_j \rvert / r_j$. Add the $n$ bounds.

*Part 2.* Each $a \in \Omega$ is the center of a polydisc on which $f$ is bounded. By @eq:hsev-osgood $f$ is continuous near $a$. So $f$ is continuous and holomorphic in each variable, and @thm:hsev-equivalent applies.
:::

## Cauchy's formula on a computer

Replace each circle by $N$ points with equal distances, and take the mean. For $a = 0$ and radii $r$ this gives
$$ f(z) \approx \frac{1}{N^n} \sum_{\zeta} f(\zeta) \prod_{j=1}^n \frac{\zeta_j}{\zeta_j - z_j} , \qquad \zeta_j \in \{ r_j e^{2\pi i k / N} : 0 \le k < N \} , $$ {#eq:hsev-grid}
because $d\zeta_j = i \zeta_j \, d\theta_j$ cancels the factor $i$. For $n = 2$ the program needs two loops.

```go file=examples/N15/torus/torus.go region=cauchy
// Value returns the sum for Cauchy's integral of f at (z, w).
// The torus has the radii r1 and r2 and carries N*N points.
func Value(f Func, r1, r2 float64, N int, z, w complex128) complex128 {
	var sum complex128
	for _, a := range Circle(r1, N) {
		for _, b := range Circle(r2, N) {
			sum += f(a, b) * a / (a - z) * b / (b - w)
		}
	}
	return sum / complex(float64(N*N), 0)
}
```

::: example ex:hsev-grid (Sixteen points on each circle)
Let $f(z, w) = \frac{1}{3 - z - w}$, and take the unit torus and the point $(\frac12, \frac12)$, where $f = \frac12$. The errors for $N = 4, 8, 16, 32$ are 0.1059, 0.00480, $1.6 \cdot 10^{-5}$ and $2.3 \cdot 10^{-10}$. When $N$ becomes twice as large, the error is roughly squared.
:::

::: figure fig:hsev-torus {fig=n15-hsev-torus width=1.0 panels=2}
Left: the torus as a square of the two angles, with opposite sides glued, and the grid for $N = 8$. Each dot is one value of $f$ in the sum. Right: the error at $(\frac12, \frac12)$ for even $N$ from 4 to 32 on a logarithmic scale. The dots approach the line $2^{-N}$.
:::

@fig:hsev-torus shows the rule behind the numbers. As in @prop:cif-trapezoid-error, the sum over $N$ points cannot tell $\zeta^m$ from $\zeta^{m + N}$. The error has two sources. The series @eq:hsev-kernel of the kernel has the ratio $\lvert z_j \rvert / r_j$, here $\frac12$. The function $f$ is holomorphic in $\zeta_j$ up to some radius $R_j > r_j$, if the other variables stay on their closed discs. Its coefficients fall with the ratio $r_j / R_j$. The error is about $q^N$, where $q$ is the largest of these ratios. Here each $R_j < 2$ is allowed, so $q$ is as close to $\frac12$ as we like. @exr:hsev-torus proves the rule.

::: check chk:hsev-cauchy
1. Where does the proof of @thm:hsev-cauchy use that $f$ is continuous on the closed polydisc, and not only on $P$?
2. Is $f(z, w) = \bar z w$ holomorphic in one of its variables on $\mathbb{C}^2$? Is it holomorphic at any point in the sense of @eq:hsev-cr?
3. Compute $\frac{1}{(2\pi i)^2} \int \frac{1}{\zeta_1 \zeta_2} \, d\zeta_1 \, d\zeta_2$ over the unit torus. Which function and which point does this use in Cauchy's formula?
:::
