---
title: Exercises
---

::: exercise exr:abeq-constant {level=1}
Let $0 < \alpha < 1$. Solve Abel's equation @eq:abeq-abel for $f(t) = 1$ and for $f(t) = t$. Check the first solution by putting it into the equation.
:::

::: exercise exr:abeq-half-twice {level=1}
Compute $J^{1/2} 1$ and then $J^{1/2} J^{1/2} 1$ from the definition @eq:abeq-order, without @eq:abeq-semigroup.
:::

::: exercise exr:abeq-ring {level=1}
Let $f(r) = 1$ for $1 \le r \le 2$ and 0 otherwise. Compute the line transform $F(p)$ for all $p \ge 0$. At which $p$ is $F$ largest?
:::

::: exercise exr:abeq-line-time {level=1}
A wire is a straight line with the angle $\vartheta$ to the ground. Compute $S'$ and $T(h)$. For which angle does the bead need twice as long as in a free fall from the same height?
:::

::: exercise exr:abeq-beta-integral {level=2}
Let $0 < \alpha < 1$. The inversion rests on the integral $I = \int_0^1 \tau^{-\alpha} (1 - \tau)^{\alpha - 1} \, d\tau$. In this exercise you compute it without the function $\Gamma$.

1. Show that $I = \int_0^\infty \frac{w^{\alpha - 1}}{1 + w} \, dw$.
2. Integrate $\frac{z^{\alpha - 1}}{1 + z}$ around the positive axis and use the residue at $-1$ (@thm:res-residue-theorem). Show that $I = \frac{\pi}{\sin \pi\alpha}$.
:::

::: exercise exr:abeq-unbounded {level=2}
Let $f$ be continuous on $[0, T]$, and let $u \in L^1(0, T)$ solve @eq:abeq-abel.

1. Show that $f(0) = 0$ if $u$ is bounded. So for $f(0) \ne 0$ the solution is not bounded.
2. Find for each $\alpha$ a function $f$ with $f(0) = 0$ for which the solution is still not bounded.
:::

::: exercise exr:abeq-other-side {level=2}
Let $0 < \alpha < 1$ and $f \in C^1[0, 1]$. Solve
$$ \int_t^1 \frac{u(s)}{(s - t)^\alpha} \, ds = f(t) , \qquad 0 < t < 1 , $$
for $u \in L^1(0, 1)$. Write the answer with $f'$ under the integral. What is $u$ for $f(t) = 1 - t$?
:::

::: exercise exr:abeq-disc-center {level=2}
Let $0 < \varepsilon < b$.

1. Let $f = c$ for $|x| < b$ and $f = 0$ for $|x| > b$. Compute $F_0(q)$ and the right side of @eq:abeq-radon at the center $x = 0$. The function $f$ is not continuous. Does the formula still give $f(0)$?
2. Which part of the value comes from the lines with $q < \frac b2$?
3. Do the same as in 1 for the function that is $c$ for $\varepsilon < |x| < b$ and 0 elsewhere.
:::

::: exercise exr:abeq-moment-test {level=2}
1. Let $f = 1$ on the disc with the center $a$ and the radius $\rho$, and 0 outside. Check @eq:abeq-moments for $m = 0$ and $m = 1$ directly from $Rf$.
2. A scanner gives $Rf(0, p)$ and $Rf(\frac\pi2, p)$ for an object. How do you find its mass and its center of mass?
3. Which of the functions $e^{-\pi p^2} (1 + p \cos \varphi)$ and $e^{-\pi p^2} (1 + p \cos 3\varphi)$ cannot be $Rf$ for a Schwartz function $f$? Both satisfy @eq:abeq-even.
:::

::: exercise exr:abeq-parabola {level=2}
The wire is the parabola $y = \frac{x^2}{4a}$ with $a > 0$.

1. Show that $T(h) = \sqrt{\frac2g} \int_0^{\pi/2} \sqrt{a + h \sin^2 \psi} \, d\psi$.
2. Show that $T(h)$ increases with $h$, and that $T(h) \to \pi \sqrt{\frac{a}{2g}}$ as $h \to 0$. Which cycloid has this time?
3. Expand to the first order in $h$, and compare with the table in @sec:abeq-opening for $h = 0.25$.
:::

::: exercise exr:abeq-cauchy-function {level=2}
Let $f(r) = \frac{1}{1 + r^2}$.

1. Compute the line transform $F(p)$.
2. Check @eq:abeq-radial-inversion for this function with the substitution $p^2 = r^2 + q^2$.
:::

::: exercise exr:abeq-residues {level=2}
Let $k \ge 1$ be an integer and $p \ne 0$.

1. For $k \ge 2$ compute $\int_{-\infty}^\infty \frac{dt}{(p + it)^k}$ with the residue theorem. Which half-plane is the simple choice?
2. For $k = 1$ the integral does not converge absolutely. Compute $\lim_{L \to \infty} \int_{-L}^L \frac{dt}{p + it}$.
3. Let $c$ be a complex number and $k \ge 2$. Over which lines is the integral of $\frac{1}{(z - c)^k}$ equal to 0? Give a function on the plane without 0 and 1 that has the integral 0 over each line that misses these two points.
:::

::: exercise exr:abeq-decay {level=3}
Let $f \in C^1[0, \infty)$ with $\int_0^\infty |f'(r)| \, dr < \infty$, and let $|f(r)| \le \frac{c}{r^{1 + \varepsilon}}$ for $r \ge 1$ with some $c, \varepsilon > 0$.

1. Show that $F(p)$ in @eq:abeq-radial-transform converges absolutely for every $p \ge 0$. Let $H(p) = 2p \int_p^\infty \frac{f'(r)}{\sqrt{r^2 - p^2}} \, dr$. Show that $H$ is integrable on each interval $(p_1, p_2)$ with $0 \le p_1 < p_2$, and that $F(p_2) - F(p_1) = \int_{p_1}^{p_2} H(p) \, dp$. So $F' = H$ almost everywhere.
2. Show that $\int_r^\rho \frac{p \, dp}{\sqrt{(p^2 - r^2)(\rho^2 - p^2)}} = \frac\pi2$ for $0 \le r < \rho$.
3. Prove @eq:abeq-radial-inversion for every $r \ge 0$, without the results of @sec:abeq-inversion.
4. Which functions in @ex:abeq-radial-table and in @exr:abeq-cauchy-function satisfy the hypotheses?
:::

::: exercise exr:abeq-cosine-kernel {level=3}
Let $c > 0$, and consider the equation
$$ \int_0^t \frac{\cos \big( c \sqrt{t^2 - s^2} \big)}{\sqrt{t^2 - s^2}} \, u(s) \, ds = f(t) , \qquad 0 < t < T . $$ {#eq:abeq-cosine-kernel}

1. Bring it to the form @eq:abeq-general with the variables $t^2$ and $s^2$. Show that it has at most one solution $u \in L^1(0, T)$.
2. Show for $0 \le s < x$
$$ \int_s^x \frac{t \, \cosh \big( c \sqrt{x^2 - t^2} \big) \cos \big( c \sqrt{t^2 - s^2} \big)}{\sqrt{x^2 - t^2} \, \sqrt{t^2 - s^2}} \, dt = \frac\pi2 . $$ {#eq:abeq-cosine-identity}
Put $t^2 = s^2 + (x^2 - s^2) \sin^2 \psi$, and look at the function $\cosh z$ on a circle.
3. Deduce a formula for $\int_0^x u(s) \, ds$.
4. Solve the equation for $f = 1$.
:::

::: exercise exr:abeq-three-space {level=3}
Let $f \in C^2(\mathbb{R}^3)$ have compact support. For a unit vector $\omega$ and $p \in \mathbb{R}$ let $P(\omega, p)$ be the integral of $f$ over the plane $x \cdot \omega = p$.

1. Let $f$ be radial, $f(x) = h(|x|)$. Show that $P(\omega, p) = 2\pi \int_{|p|}^\infty h(r) \, r \, dr$. Find $h(r)$ for $r > 0$ and $h(0)$ from $P$, with derivatives and no integral.
2. Now let $f$ be arbitrary. Show that
$$ f(x) = - \frac{1}{8\pi^2} \int_{S^2} \partial_p^2 P(\omega, x \cdot \omega) \, d\sigma(\omega) . $$ {#eq:abeq-three-space}
Here $\sigma$ is the area on the unit sphere.
3. Which planes do you need to find $f(x)$? Compare with @thm:abeq-radon.
:::

::: exercise exr:abeq-step {level=3}
Let $0 < \alpha < 1$, let $k$ be continuous on $0 \le s \le t \le 1$, and let $|k(t, s) - k(t', s)| \le M_1 |t - t'|$ for all $s \le t, t'$. Let
$$ (Au)(t) = \int_0^t \frac{k(t, s)}{(t - s)^\alpha} \, u(s) \, ds . $$
Show with step functions that $A$ is a compact operator on $L^2(0, 1)$, and that $s_n(A) \le C n^{\alpha - 1}$ for all $n$. Give a number $C$ in terms of $\alpha$, $M_1$ and $M = \max |k|$.
:::

::: exercise exr:abeq-convex {level=4}
Let $K$ be a convex compact set in the plane.

1. Show that for each point $x \notin K$ there is a closed disc that contains $K$ but not $x$.
2. Let $f$ be a continuous function with compact support, and let its integral be 0 over each line that does not meet $K$. Show that $f = 0$ outside $K$.
3. Let $f \in L^1(\mathbb{R}^2)$ have compact support, and let $Rf(\varphi, p) = 0$ for almost all $(\varphi, p)$ for which the line does not meet $K$. Show that $f = 0$ almost everywhere outside $K$.
4. Is the result of part 2 true for every compact set $K$?
:::

::: exercise exr:abeq-phantom {level=2 compute=true}
A test object, a *phantom*, is a cylinder with $f = 1$ for $0.9 < r < 1$, $f = 0.4$ for $0.35 < r < 0.9$ and $f = 0.7$ for $r < 0.35$.

1. Write down $F(p)$.
2. Compute $f$ from the $n$ values $F(\frac in)$ with @alg:abeq-rings for $n = 32$, $64$ and $128$. Compare the value on ring $j$ with $f$ at its middle, and give the root of the mean square error and the largest error. How good are the values at the center and near $r = 0.6$?
3. Why does the largest error not tend to 0?
:::

::: exercise exr:abeq-lean {level=2 lean=true}
Let $0 < \alpha < 1$. Prove in Lean that $\int_0^1 \tau^{-\alpha} (1 - \tau)^{\alpha - 1} \, d\tau = \frac{\pi}{\sin \pi\alpha}$.
:::

## Talk about it

1. Abel's equation has an exact formula. Why do we still need numerical methods for it?
2. A doctor wants a picture of a small region of the body and wants to use as few rays as possible. What do @ex:abeq-interior and @thm:abeq-support say about this wish?
3. In @thm:abeq-support two conditions are easy to forget: that $f$ is continuous and that it has compact support. Which of the two is more important, and how would you explain this to somebody who builds scanners?
