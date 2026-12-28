---
title: The interval
---

We go back to the wing. An interval has ends, and there the formula $S^2 = I$ fails. The density can grow at the ends, and we saw in Section 7.1 that it must be allowed to grow. Chebyshev polynomials solve the equation completely.

## The finite Hilbert transform

A function $\varphi$ on $(-1, 1)$ is *locally Hölder continuous* if on each interval $[-r, r]$ with $r < 1$ it satisfies a Hölder condition, with an exponent and a constant that may depend on $r$. If such a function is also integrable, the **finite Hilbert transform** of $\varphi$ is
$$ (T\varphi)(x) = \frac1\pi \operatorname{PV} \int_{-1}^1 \frac{\varphi(t)}{t - x} \, dt \qquad (-1 < x < 1) . $$ {#eq:siec-finite-hilbert}
The principal value exists. Near $x$ we have $|\varphi(t) - \varphi(x)| \le M|t - x|^\alpha$, so the difference can be integrated, and the integral of $\frac{1}{t - x}$ over $\varepsilon < |t - x| < \delta$ is 0. In the notation of Chapter 6, $T = iS$ for the arc $[-1, 1]$. On the real line the same kernel gives the Hilbert transform with the opposite sign, $T = -H$.

The substitution $t = \cos\theta$ is the natural one, because $\frac{dt}{\sqrt{1 - t^2}}$ becomes $-d\theta$. We attach to $\varphi$ the even function
$$ h(\theta) = \varphi(\cos\theta) \, |\sin\theta| , \qquad -\pi < \theta < \pi . $$ {#eq:siec-even}

::: lemma lem:siec-circle (From the interval to the circle) {lean="none: rests on principal value integrals, which are not in Mathlib"}
Let $\varphi$ be integrable and locally Hölder continuous on $(-1, 1)$. Then for $0 < \theta_0 < \pi$
$$ \sin\theta_0 \, (T\varphi)(\cos\theta_0) = -\frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi h(\theta) \cot \frac{\theta - \theta_0}{2} \, d\theta . $$ {#eq:siec-to-circle}
If $h$ is in $C^\alpha$ with the period $2\pi$, the right side is $-(\mathcal{H}h)(\theta_0)$ with the operator $\mathcal{H}$ of @eq:siec-hilbert-kernel.
:::

::: proof
From $\cos\theta_0 - \cos\theta = 2 \sin\frac{\theta + \theta_0}{2} \sin\frac{\theta - \theta_0}{2}$ and the formula for the sine of a difference,
$$ \cot \frac{\theta - \theta_0}{2} - \cot \frac{\theta + \theta_0}{2} = \frac{\sin\theta_0}{\sin\frac{\theta - \theta_0}{2} \sin\frac{\theta + \theta_0}{2}} = \frac{2\sin\theta_0}{\cos\theta_0 - \cos\theta} . $$ {#eq:siec-cot-difference}
Put $t = \cos\theta$ and $x = \cos\theta_0$ in @eq:siec-finite-hilbert. Then $\varphi(t) \, dt$ becomes $h(\theta) \, d\theta$ on $(0, \pi)$. The symmetric gap around $x$ becomes a gap from $\theta_0 - \varepsilon_1$ to $\theta_0 + \varepsilon_2$ with $\frac{\varepsilon_1}{\varepsilon_2} \to 1$, because the cosine has a derivative that is not 0 at $\theta_0$. As in part 3 of @prop:plem-principal-value the limit is the same as for a symmetric gap. So
$$ \begin{aligned} \sin\theta_0 \, (T\varphi)(\cos\theta_0) &= \frac1\pi \operatorname{PV} \int_0^\pi h(\theta) \, \frac{\sin\theta_0}{\cos\theta - \cos\theta_0} \, d\theta \\ & = -\frac{1}{2\pi} \operatorname{PV} \int_0^\pi h(\theta) \Big( \cot \frac{\theta - \theta_0}{2} - \cot \frac{\theta + \theta_0}{2} \Big) d\theta . \end{aligned} $$
In the second term put $-\theta$ in place of $\theta$. Since $h$ is even and the cotangent is odd, it becomes the integral of $h(\theta) \cot\frac{\theta - \theta_0}{2}$ over $(-\pi, 0)$.
:::

The Chebyshev polynomials of the first kind satisfy $T_n(\cos\theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial). The *polynomials of the second kind* are given by
$$ U_n(\cos\theta) = \frac{\sin (n + 1)\theta}{\sin\theta} \quad (n \ge 0) , \qquad U_{-1} = 0 . $$ {#eq:siec-second-kind-polynomial}
So $U_0 = 1$, $U_1(x) = 2x$, and $\sin(n + 2)\theta + \sin n\theta = 2 \cos\theta \sin(n + 1)\theta$ gives $U_{n+1} = 2xU_n - U_{n-1}$. Hence $U_n$ is a polynomial of degree $n$, for example $U_2(x) = 4x^2 - 1$.

::: proposition prop:siec-chebyshev (The finite Hilbert transform of Chebyshev polynomials) {lean="none: Mathlib has the polynomials T and U, but no principal value integrals"}
For $-1 < x < 1$
$$ \begin{aligned} \frac1\pi \operatorname{PV} \int_{-1}^1 \frac{T_n(t)}{\sqrt{1 - t^2}} \, \frac{dt}{t - x} &= U_{n-1}(x) \quad (n \ge 0) , \\ \frac1\pi \operatorname{PV} \int_{-1}^1 \sqrt{1 - t^2} \, U_{n-1}(t) \, \frac{dt}{t - x} &= -T_n(x) \quad (n \ge 1) . \end{aligned} $$ {#eq:siec-chebyshev}
:::

::: proof
For $\varphi = \frac{T_n}{\sqrt{1 - t^2}}$ we have $h(\theta) = \cos n\theta$. By @lem:siec-circle and @eq:siec-hilbert-fourier $\sin\theta_0 \, (T\varphi)(\cos\theta_0) = \sin n\theta_0$, and this is the first formula. For $\varphi = \sqrt{1 - t^2} \, U_{n-1}$ we have $h(\theta) = \sin n\theta \, \sin\theta = \frac12 \big( \cos (n-1)\theta - \cos (n+1)\theta \big)$. So $\sin\theta_0 \, (T\varphi)(\cos\theta_0) = \frac12 \big( \sin (n - 1)\theta_0 - \sin (n + 1)\theta_0 \big) = -\cos n\theta_0 \, \sin\theta_0$.
:::

For $n = 0$ and $n = 1$ the first formula is @eq:siec-two-integrals. @fig:siec-chebyshev shows $n = 3$.

::: figure fig:siec-chebyshev {fig=n24-siec-chebyshev width=0.95}
Left: the density $\frac{T_3(t)}{\sqrt{1 - t^2}}$. Right: its finite Hilbert transform $U_2(x) = 4x^2 - 1$. The density is not bounded at the ends, and the transform is a polynomial.
:::

## All solutions

Which space of densities is the right one? The functions $\frac{T_n}{\sqrt{1 - t^2}}$ should belong to it, and they are not in $L^2(-1, 1)$. Let $\mathcal{L}$ be the space of measurable functions on $(-1, 1)$ with
$$ \lVert \varphi \rVert_{\mathcal{L}}^2 = \int_{-1}^1 |\varphi(t)|^2 \sqrt{1 - t^2} \, dt = \int_0^\pi |h(\theta)|^2 \, d\theta < \infty . $$ {#eq:siec-weighted}
The second formula is the substitution $t = \cos\theta$. So $\varphi \mapsto h$ is an isometry of $\mathcal{L}$ onto $L^2(0, \pi)$. It maps $\frac{T_n}{\sqrt{1 - t^2}}$ to $\cos n\theta$ and $U_{n-1}$ to $\sin n\theta$. Both the cosines with $n \ge 0$ and the sines with $n \ge 1$ are complete orthogonal systems in $L^2(0, \pi)$, because an even or an odd function on $(-\pi, \pi)$ has such a Fourier series. Hence each $\varphi \in \mathcal{L}$ has two expansions,
$$ \varphi(t) = \frac{1}{\sqrt{1 - t^2}} \sum_{n=0}^\infty a_n T_n(t) = \sum_{n=1}^\infty b_n U_{n-1}(t) , \qquad \lVert \varphi \rVert_{\mathcal{L}}^2 = \pi |a_0|^2 + \frac\pi2 \sum_{n=1}^\infty |a_n|^2 = \frac\pi2 \sum_{n=1}^\infty |b_n|^2 . $$ {#eq:siec-expansions}
The sums converge in $\mathcal{L}$, and
$$ a_0 = \frac1\pi \int_{-1}^1 \varphi(t) \, dt . $$ {#eq:siec-mean}
The space contains $L^2(-1, 1)$, since the weight is at most 1. By the inequality of Cauchy and Schwarz for $h$, $\int_{-1}^1 |\varphi| \, dt \le \sqrt\pi \, \lVert \varphi \rVert_{\mathcal{L}}$. So all functions in $\mathcal{L}$ are integrable.

By @prop:siec-chebyshev the only bounded operator $T$ on $\mathcal{L}$ that agrees with @eq:siec-finite-hilbert on the finite sums is
$$ T \Big( \frac{1}{\sqrt{1 - t^2}} \sum_{n=0}^\infty a_n T_n \Big) = \sum_{n=1}^\infty a_n U_{n-1} . $$ {#eq:siec-extended}
For a general $\varphi \in \mathcal{L}$ we *define* $T\varphi$ by this formula. The next lemma shows that this is the principal value whenever $\varphi$ is Hölder continuous inside.

::: lemma lem:siec-principal-value (The definition is the principal value) {lean="none: rests on principal value integrals, which are not in Mathlib"}
Let $\varphi \in \mathcal{L}$ be locally Hölder continuous on $(-1, 1)$. Then @eq:siec-finite-hilbert is a locally Hölder continuous function of $x$, and it is equal to @eq:siec-extended for almost every $x$.
:::

::: proof
For $\varphi \in \mathcal{L}$ extend $h$ to an even function. The formula
$$ \sin\theta_0 \, (T\varphi)(\cos\theta_0) = -(\mathcal{H}h)(\theta_0) \quad \text{in } L^2(0, \pi) $$ {#eq:siec-extended-circle}
holds for the operator @eq:siec-extended: both sides depend continuously on $\varphi$, and they agree for each $\frac{T_n}{\sqrt{1 - t^2}}$. Now let $0 < r < r_1 < 1$, and let $\eta$ be a Lipschitz function that is 1 on $[-r_1, r_1]$ and 0 near $\pm 1$. We show the claim on $(-r, r)$ for both terms of $\varphi = \eta\varphi + (1 - \eta)\varphi$.

*The term $\eta\varphi$.* Its function $h$ is 0 near 0 and near $\pm\pi$, and it is in $C^\alpha$ with the period $2\pi$ for some $\alpha < 1$. So @lem:siec-circle and @eq:siec-extended-circle have the same right side, and by @thm:plem-privalov it is in $C^\alpha$.

*The term $(1 - \eta)\varphi$.* Let $\mathcal{L}_1$ be the space of all $\chi \in \mathcal{L}$ that are 0 on $(-r_1, r_1)$. For $\chi \in \mathcal{L}_1$ and $|x| < r$ the integral $\frac1\pi \int_{-1}^1 \frac{\chi(t)}{t - x} \, dt$ has no singularity. It has a bounded derivative in $x$, and it is at most $\frac{1}{\pi(r_1 - r)} \int |\chi| \, dt \le M \lVert \chi \rVert_{\mathcal{L}}$. So the integral and the operator @eq:siec-extended are both continuous maps from $\mathcal{L}_1$ to $L^2(-r, r)$. By the first part they agree for Lipschitz functions $\chi$ in $\mathcal{L}_1$ that are 0 near $\pm 1$. These functions are dense in $\mathcal{L}_1$. So the maps are equal.
:::

::: theorem thm:siec-finite-hilbert (The airfoil equation) {lean="none: rests on principal value integrals, which are not in Mathlib"}
1. The operator $T$ maps $\mathcal{L}$ onto $\mathcal{L}$. Its null space is spanned by $\frac{1}{\sqrt{1 - t^2}}$. For $\varphi \in \mathcal{L}$
$$ \lVert T\varphi \rVert_{\mathcal{L}}^2 = \lVert \varphi \rVert_{\mathcal{L}}^2 - \frac1\pi \Big| \int_{-1}^1 \varphi(t) \, dt \Big|^2 . $$ {#eq:siec-hilbert-norm}
2. For $f \in \mathcal{L}$ the solutions of $T\varphi = f$ in $\mathcal{L}$ are
$$ \varphi(x) = \frac{1}{\sqrt{1 - x^2}} \Big( C - T \big( \sqrt{1 - t^2} \, f \big)(x) \Big) , \qquad C = \frac1\pi \int_{-1}^1 \varphi(t) \, dt , $$ {#eq:siec-hilbert-general}
with an arbitrary $C \in \mathbb{C}$.
3. Let $f$ satisfy a Hölder condition on $[-1, 1]$. Then the solutions are locally Hölder continuous, and $T\varphi = f$ holds with the principal value at each $x \in (-1, 1)$. Exactly one solution is bounded near $x = 1$, and it tends to 0 there. It is
$$ \varphi_1(x) = -\sqrt{\frac{1 - x}{1 + x}} \; T \Big( \sqrt{\frac{1 + t}{1 - t}} \, f \Big)(x) , \qquad \int_{-1}^1 \varphi_1 \, dt = -\int_{-1}^1 \sqrt{\frac{1 + t}{1 - t}} \, f(t) \, dt . $$ {#eq:siec-bounded-right}
Exactly one solution is bounded near $x = -1$, and it tends to 0 there. It is
$$ \varphi_2(x) = -\sqrt{\frac{1 + x}{1 - x}} \; T \Big( \sqrt{\frac{1 - t}{1 + t}} \, f \Big)(x) , \qquad \int_{-1}^1 \varphi_2 \, dt = \int_{-1}^1 \sqrt{\frac{1 - t}{1 + t}} \, f(t) \, dt . $$ {#eq:siec-bounded-left}
4. Let $f$ be as in part 3. There is a solution that is bounded near both ends if and only if
$$ \int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0 . $$ {#eq:siec-both-ends}
Then it is $\varphi(x) = -\sqrt{1 - x^2} \; T \Big( \dfrac{f}{\sqrt{1 - t^2}} \Big)(x)$.
:::

::: proof
Parts 1 and 2 are a calculation with the two expansions. For part 3 we move one factor $1 - t$ through the operator $T$.

*Part 1.* If $f = \sum_{n \ge 1} b_n U_{n-1} \in \mathcal{L}$, then the $\varphi$ with $a_n = b_n$ for $n \ge 1$ and any $a_0$ is in $\mathcal{L}$, and $T\varphi = f$. There are no other solutions, by the uniqueness of the coefficients. The norms are in @eq:siec-expansions, and $\pi |a_0|^2 = \frac1\pi |\int\varphi|^2$ by @eq:siec-mean.

*Part 2.* Let $Rf = \frac{1}{\sqrt{1 - t^2}} \sum_{n \ge 1} b_n T_n$ be the solution with $a_0 = 0$. The second formula of @eq:siec-chebyshev says for finite sums $f$
$$ \sqrt{1 - x^2} \, (Rf)(x) = -T \big( \sqrt{1 - t^2} \, f \big)(x) . $$
The multiplication by $\sqrt{1 - t^2}$ is bounded on $\mathcal{L}$, and so are $R$ and $T$. So the formula holds for all $f \in \mathcal{L}$. The general solution is $Rf$ plus $\frac{C}{\sqrt{1 - x^2}}$, and $a_0 = C$.

*Part 3, the interior.* Let $f$ have the Hölder exponent $\alpha < 1$. The function $h$ of the density $\sqrt{1 - t^2} \, f$ is $f(\cos\theta) \sin^2\theta$. It is in $C^\alpha$ with the period $2\pi$. So $T(\sqrt{1 - t^2} f)$ is locally Hölder continuous by @lem:siec-principal-value, and so is $\varphi$ in @eq:siec-hilbert-general. By the same lemma both sides of $T\varphi = f$ are continuous functions, with $T\varphi$ as a principal value. They are equal almost everywhere, so they are equal everywhere.

*Part 3, the end 1.* Let $u(t) = \sqrt{\frac{1 + t}{1 - t}} \, f(t)$. Then $u \in \mathcal{L}$, and $\sqrt{1 - t^2} \, f(t) = (1 - t) \, u(t)$. Since $\frac{1 - t}{t - x} = \frac{1 - x}{t - x} - 1$,
$$ T \big( \sqrt{1 - t^2} \, f \big)(x) = (1 - x) \, (Tu)(x) - \frac1\pi \int_{-1}^1 u(t) \, dt . $$
We put this into @eq:siec-hilbert-general:
$$ \varphi(x) = -\sqrt{\frac{1 - x}{1 + x}} \, (Tu)(x) + \frac{1}{\sqrt{1 - x^2}} \Big( C + \frac1\pi \int_{-1}^1 u(t) \, dt \Big) . $$ {#eq:siec-split-end}
We show that the first term tends to 0 as $x \to 1$. For the density $u$ we have $h(\theta) = (1 + \cos\theta) f(\cos\theta)$, because $\sqrt{\frac{1 + \cos\theta}{1 - \cos\theta}} = \frac{1 + \cos\theta}{\sin\theta}$ on $(0, \pi)$. So $h$ is in $C^\alpha$ with the period $2\pi$, and $\mathcal{H}h$ is in $C^\alpha$ by @thm:plem-privalov. As $h$ is even, $\mathcal{H}h$ is odd, so $|(\mathcal{H}h)(\theta_0)| \le M|\theta_0|^\alpha$. By @lem:siec-circle, for $x = \cos\theta_0$
$$ -\sqrt{\frac{1 - x}{1 + x}} \, (Tu)(x) = \frac{1 - \cos\theta_0}{\sin\theta_0} \cdot \frac{(\mathcal{H}h)(\theta_0)}{\sin\theta_0} = \frac{(\mathcal{H}h)(\theta_0)}{1 + \cos\theta_0} \to 0 \quad (\theta_0 \to 0) . $$ {#eq:siec-end-value}
So $\varphi$ is bounded near 1 exactly when the bracket in @eq:siec-split-end is 0. This gives @eq:siec-bounded-right.

*Part 3, the end $-1$.* If $\varphi$ solves $T\varphi = f$, then $\varphi(-x)$ solves the equation with the right side $-f(-x)$. This exchanges the ends and gives @eq:siec-bounded-left.

*Part 4.* A solution that is bounded near both ends is $\varphi_1$ and $\varphi_2$. The solutions $\varphi_1$ and $\varphi_2$ are equal if and only if their integrals are equal. The difference of the integrals is
$$ \int_{-1}^1 \bigg( \sqrt{\frac{1 - t}{1 + t}} + \sqrt{\frac{1 + t}{1 - t}} \bigg) f(t) \, dt = 2 \int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt . $$
If it is 0, put $v = \frac{f}{\sqrt{1 - t^2}} \in \mathcal{L}$. From $\frac{1 + t}{t - x} = \frac{1 + x}{t - x} + 1$ and $\int v = 0$ we get $Tu = T((1 + t)v) = (1 + x) \, Tv$, and @eq:siec-bounded-right becomes the formula in part 4.
:::

Some right sides have a jump, as for a wing with a flap (@exr:siec-flap). For the end 1 the proof needs the Hölder condition only near this end. Let $f \in \mathcal{L}$ satisfy a Hölder condition on $[1 - \varepsilon, 1]$. Write $f = f_1 + f_2$, where $f_1$ is Hölder on $[-1, 1]$ and $f_2 = 0$ near 1. For $f_2$ the function $u$ is 0 near 1. So $Tu$ is bounded near 1, and the first term in @eq:siec-split-end tends to 0. Hence exactly one solution is bounded near 1, and its integral is again $-\int_{-1}^1 \sqrt{\frac{1 + t}{1 - t}} \, f(t) \, dt$.

The four kinds of behavior at the ends can be seen in @fig:siec-ends.

::: figure fig:siec-ends {fig=n24-siec-ends width=0.95}
Left: three solutions of $T\varphi = 1$. One is bounded at the right end, one at the left end, and one at neither end. No solution is bounded at both ends, since $\int \frac{dt}{\sqrt{1 - t^2}} \ne 0$. Right: for $T\varphi = x$ one solution, $-\sqrt{1 - x^2}$, is bounded at both ends, and all others are bounded at neither end.
:::

So the operator $T$ on $\mathcal{L}$ is a Fredholm operator with the index 1. If we admit only solutions that are bounded at one given end, there is exactly one for each Hölder function $f$, and this is an index of 0. If we ask for a bounded solution at both ends, there is one condition on $f$, as for the index $-1$. The behavior at the ends is a part of the problem and not a detail.

::: pitfall pit:siec-same-equation (Solutions for one end only)
The three formulas in the theorem are not three ways to write one function. A program that uses @eq:siec-bounded-left for the wing gives a correct solution of the integral equation, and a wrong lift: for the flat plate $-2\pi\alpha$ in place of $2\pi\alpha$. A test that puts the result into the integral equation cannot show the error.
:::

## A curved wing

Let the wing be the thin curve $y = w(x)$, $-1 \le x \le 1$, with a small slope. The air follows it, so the vertical velocity at the wing is $U w'(x)$. The stream gives $\alpha U$, and the vortices give $-\frac{1}{2\pi} \operatorname{PV} \int \frac{\gamma(t)}{x - t} \, dt$. In terms of $T$, @eq:siec-airfoil becomes
$$ T\gamma = -2U \big( \alpha - w'(x) \big) . $$ {#eq:siec-wing}
With the condition at the rear edge the solution is $\varphi_1$, and @eq:siec-bounded-right gives the lift without the solution:
$$ C_L = \frac1U \int_{-1}^1 \gamma(t) \, dt = 2 \int_{-1}^1 \sqrt{\frac{1 + t}{1 - t}} \, \big( \alpha - w'(t) \big) \, dt . $$ {#eq:siec-wing-lift}
The weight is large near $t = 1$. So the shape near the rear edge has the greatest effect. This is why pilots change the lift with flaps at the rear edge. @exr:siec-flap computes one.

::: example ex:siec-camber (A cambered wing)
Let $w(x) = \frac\beta2 (1 - x^2)$ with a small $\beta > 0$. The wing is an arc that is highest in the middle, with the slope $w'(x) = -\beta x$. So $T\gamma = -2U(\alpha + \beta x)$. By @prop:siec-chebyshev $T \big( \frac{1 - x}{\sqrt{1 - x^2}} \big) = -1$ and $T(\sqrt{1 - x^2}) = -x$. Both functions tend to 0 at 1. So the solution is
$$ \gamma(x) = 2U \Big( \alpha \sqrt{\frac{1 - x}{1 + x}} + \beta \sqrt{1 - x^2} \Big) , \qquad C_L = 2\pi \Big( \alpha + \frac\beta2 \Big) . $$ {#eq:siec-camber}
The camber gives lift also for $\alpha = 0$. Then the solution is bounded at both edges, and the flow is smooth at the front edge too. For $\alpha = -\frac\beta2$ the lift is 0.
:::

## A program

@prop:siec-chebyshev is also an algorithm. If $f = \sum_{k \ge 0} b_k U_k$, then $\varphi = \frac{1}{\sqrt{1 - x^2}} \sum_k b_k T_{k+1}$ is a solution. Each $T_{k+1}$ is 1 at the end 1. So we subtract $\sum_k b_k$, and the numerator is 0 at this end.

::: algorithm alg:siec-airfoil (The airfoil equation by Chebyshev polynomials)
Input: the function `f` and the number of coefficients `n`. The function `Sines` computes $b_0, \ldots, b_{n-1}$ by $b_{k} = \frac{2}{n+1} \sum_{j=1}^n f(\cos\theta_j) \sin\theta_j \sin (k + 1)\theta_j$ with $\theta_j = \frac{\pi j}{n + 1}$. Output: the coefficients $d_0, \ldots, d_n$ of the solution $\varphi = \frac{1}{\sqrt{1 - x^2}} \sum_k d_k T_k$ of $T\varphi = f$ that is bounded at $x = 1$. The integral of the solution is $\pi d_0$. This is the function `Airfoil` of the package `examples/N24/singular`.

```go file=examples/N24/singular/singular.go region=airfoil
d := make(Density, n+1)
for k, b := range Sines(f, n) {
    d[k+1] = b
    d[0] -= b
}
return d
```
:::

There is no linear system to solve. For a polynomial $f$ of degree less than $n$ the result is exact up to rounding errors. For $f(x) = e^x$ @eq:siec-bounded-right gives the integral $-\int \sqrt{\frac{1 + t}{1 - t}} \, e^t \, dt = -5.7529629497$. A quadrature rule for the principal value in @eq:siec-bounded-right gives $\varphi_1(0.5) = -1.9397615415$. The errors of the program are:

| $n$ | error of the integral | error of $\varphi_1(0.5)$ |
|---|---|---|
| 2 | $5.7 \cdot 10^{-1}$ | $3.9 \cdot 10^{-1}$ |
| 4 | $1.0 \cdot 10^{-2}$ | $2.1 \cdot 10^{-3}$ |
| 6 | $8.1 \cdot 10^{-5}$ | $1.6 \cdot 10^{-5}$ |
| 8 | $3.5 \cdot 10^{-7}$ | $2.5 \cdot 10^{-7}$ |
| 10 | $9.4 \cdot 10^{-10}$ | $1.8 \cdot 10^{-10}$ |

Two more coefficients give about two more digits. The singular factor $\frac{1}{\sqrt{1 - x^2}}$ is a part of the formula, and the polynomials approximate only the smooth numerator.

::: check chk:siec-interval
1. Find all solutions of $T\varphi = U_3$ in $\mathcal{L}$.
2. For which numbers $c$ does $T\varphi = x + c$ have a solution that is bounded at both ends?
3. Why is there no contradiction between $T(\sqrt{1 - t^2}) = -x$ and the null space $\frac{1}{\sqrt{1 - t^2}}$?
:::
