---
title: Exercises
---

::: exercise exr:siec-second-kind {level=1}
Let $\Gamma$ be the unit circle.

1. Solve $\varphi + 2S\varphi = \tau$.
2. Solve $\varphi + 2S\varphi = \operatorname{Re} \tau$.
3. For which numbers $b$ is $\varphi + bS\varphi = f$ uniquely solvable in $L^2(\Gamma)$ for each $f$? What is the norm of the inverse for such a $b$?
:::

::: exercise exr:siec-excluded {level=1}
This exercise shows why $a^2 = b^2$ is excluded. Let $\Gamma$ be the unit circle, and consider $\varphi + S\varphi = f$.

1. Find all solutions in $L^2(\Gamma)$ for $f = \tau$.
2. Show that there is no solution for $f = \frac1\tau$.
3. Let $f = \tau + \frac\varepsilon\tau$ with a small $\varepsilon \neq 0$. Solve $(1 + \delta)\varphi + S\varphi = f$ for $\delta > 0$. What happens to the solution if $\delta \to 0$ and $\varepsilon$ is fixed?
:::

::: exercise exr:siec-first-density {level=1}
1. Compute $T \big( \frac{t}{\sqrt{1 - t^2}} \big)$ in two ways: with $\frac{t}{t - x} = 1 + \frac{x}{t - x}$, and with @prop:siec-chebyshev.
2. Compute $T \big( \frac{t^2}{\sqrt{1 - t^2}} \big)$ and $T \big( \frac{t^3}{\sqrt{1 - t^2}} \big)$.
3. Use part 2 to find all solutions of $T\varphi = x^2$ in $\mathcal{L}$.
:::

::: exercise exr:siec-constant-density {level=1}
1. Compute $T1$ on $(-1, 1)$. How does it behave at the ends?
2. Use @eq:siec-hilbert-norm to find $\displaystyle \int_{-1}^1 \Big( \log \frac{1 - x}{1 + x} \Big)^2 \sqrt{1 - x^2} \, dx$.
:::

::: exercise exr:siec-hilbert-kernel {level=2}
In this exercise the integrals are over the circle, with the kernel of @eq:siec-hilbert-kernel.

1. Find all solutions of $\displaystyle \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi \varphi(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma = \sin 2s$.
2. Replace the right side by $\sin^2 s$, and then by $\sin^2 s - \frac12$. What changes?
3. Solve $\displaystyle \varphi(s) + \frac{1}{2\pi} \operatorname{PV} \int_{-\pi}^\pi \varphi(\sigma) \cot \frac{\sigma - s}{2} \, d\sigma = \sin 2s$. How many solutions are there?
:::

::: exercise exr:siec-commutator-powers {level=2}
Let $\Gamma$ be a closed curve of class $C^2$ with 0 in its inside.

1. Find the kernel of $[a, S]$ for $a(\tau) = \tau$. Show that $[\tau, S]\varphi$ is a constant, and find it. Compare with @eq:siec-commutator-t.
2. Let $a(\tau) = \tau^m$ with $m \ge 1$. Show that the range of $[a, S]$ has a dimension of at most $m$, and find it for the unit circle.
3. Do part 1 for $a(\tau) = \frac1\tau$.
:::

::: exercise exr:siec-two-regularizers {level=2}
Let $A$ be a bounded operator on a Banach space $X$, and let $B$ be a regularizer of $A$.

1. Show that two regularizers of $A$ differ by a compact operator.
2. Show that $B + K$ is a regularizer of $A$ for each compact $K$.
3. Let $B'$ be a bounded operator for which only $B'A - I$ is compact. Show that $B'$ is a regularizer. *Hint: Compare $B'$ with $B$.*
4. Show that $B$ is a Fredholm operator with $\operatorname{ind} B = -\operatorname{ind} A$, if $\operatorname{ind}(BA) = \operatorname{ind} B + \operatorname{ind} A$ is known. Check this for the two operators in @ex:siec-solvability.
:::

::: exercise exr:siec-one-end {level=2}
1. Find the solution of $T\varphi = 1$ that is bounded near $x = 1$, with @eq:siec-bounded-right.
2. Find the solution that is bounded near $x = -1$, and the one with $\int_{-1}^1 \varphi \, dt = 0$.
3. Find the solution of $T\varphi = x^2$ that is bounded near $x = 1$. *Hint: @exr:siec-first-density.*
4. For which numbers $c$ does $T\varphi = x^2 + c$ have a solution that is bounded near both ends? Find it.
:::

::: exercise exr:siec-lift {level=2}
A wing has the shape $y = w(x)$ and the angle $\alpha$, as in @eq:siec-wing. Let $w'(\cos\theta) = \sum_{n \ge 0} c_n \cos n\theta$ be a finite sum.

1. Show that $C_L = 2\pi \big( \alpha - c_0 - \frac12 c_1 \big)$.
2. Compute the lift for $w(x) = \beta(x - x^3)$. For which $\alpha$ is the solution bounded at the front edge too, and how large is the lift then?
3. The lift acts at the point $x_* = \int x \gamma \, dx \big/ \int \gamma \, dx$. Show that $x_* = -\frac12$ for the flat plate. This is a quarter of the width behind the front edge.
4. Show for each $w$ that $\int \big( x + \frac12 \big) \gamma(x) \, dx$ does not depend on $\alpha$.
:::

::: exercise exr:siec-log-outside {level=2}
1. Show that for $|x| > 1$
$$ -\frac1\pi \int_{-1}^1 \frac{\log|x - t|}{\sqrt{1 - t^2}} \, dt = \log 2 - \log \big( |x| + \sqrt{x^2 - 1} \big) . $$ {#eq:siec-log-outside}
*Hint: Differentiate, and use @eq:plem-inverse-root.*
2. What is the first term at the distance $d = x - 1$ for $d \to 0$? Compare with the behavior of the potential on the strip.
3. At which $x > 1$ is the potential 0? Compute the capacity of the ellipse with the foci $\pm 1$ that goes through this point. Why is the result no accident?
:::

::: exercise exr:siec-capacity {level=2}
By @eq:layr-ellipse-capacity the ellipse with the half axes $a$ and $b$ has the capacity $\frac{a + b}{2}$.

1. Let $a = h$ and $b \to 0$. Which capacity and which exceptional length do you get for the interval?
2. Write the equilibrium density @eq:layr-ellipse-equilibrium as a density over $x = a\cos t$: add the charges on the upper and on the lower half of the ellipse over the same $dx$. What is the result for each $b$?
3. A strip has the length 4 and the thickness $2b$, and we take an ellipse as its cross section. Is $S_0\psi = 1$ solvable? What is the total charge for a small $b$?
:::

::: exercise exr:siec-finite-end {level=2}
The singularity can also be at an end of the interval. For $\varphi$ with a Hölder continuous derivative on $[0, 1]$ we define
$$ \operatorname{FP} \int_0^1 \frac{\varphi(t)}{t^2} \, dt = \lim_{\varepsilon \to 0} \bigg( \int_\varepsilon^1 \frac{\varphi(t)}{t^2} \, dt - \frac{\varphi(0)}{\varepsilon} + \varphi'(0) \log\varepsilon \bigg) . $$ {#eq:siec-finite-end}

1. Show that the limit exists, and compute it for $\varphi = 1$ and for $\varphi(t) = 1 + t$.
2. Put $t = 2u$. For $\varphi = 1$ compare the finite part of the new integral over $[0, \frac12]$ with the old value. It is defined as in @eq:siec-finite-end, with the same two terms and the upper limit $\frac12$. Do the same for $\varphi(t) = t$.
3. Let $\varphi$ be as in @def:siec-finite-part with $x = 0$. Show that the finite part over $(-1, 1)$ is the sum of the finite parts over $(-1, 0)$ and $(0, 1)$. Here the first one is the integral of $\varphi(-t)$ over $(0, 1)$.
:::

::: exercise exr:siec-not-onto {level=3}
The theorem of Section 7.5 needs the space $\mathcal{L}$. Here we look at $T$ on the smaller space $L^2(-1, 1)$.

1. Show that $T$ is a bounded operator on $L^2(-1, 1)$. *Hint: Use @prop:plem-line.*
2. Show that $T$ is one to one on $L^2(-1, 1)$, and that there is no $\varphi \in L^2(-1, 1)$ with $T\varphi = 1$.
3. Show that $T\varphi = f$ has a solution in $L^2(-1, 1)$ for each polynomial $f$ with $\int_{-1}^1 \frac{f(t)}{\sqrt{1 - t^2}} \, dt = 0$.
4. Show that these polynomials are dense in $L^2(-1, 1)$. So the range of $T$ is dense and not closed, and $T$ is not a Fredholm operator on $L^2(-1, 1)$.
:::

::: exercise exr:siec-power {level=3}
Let $0 < |\mu| < 1$ and $\rho(t) = \big( \frac{1 - t}{1 + t} \big)^\mu$ on $(-1, 1)$.

1. Show that
$$ T\rho = \cot(\pi\mu) \, \rho - \frac{1}{\sin \pi\mu} . $$ {#eq:siec-power}
*Hint: Look at $F(z) = \big( \frac{z - 1}{z + 1} \big)^\mu$ off $[-1, 1]$, as in @ex:plem-root.*
2. Let $\lambda \ne 0$ be real. Find a solution of $\varphi + \lambda T\varphi = 1$ of the form $C\rho$ with $|\mu| < \frac12$.
3. Find a second solution with another $\mu$, and from it a solution of $\varphi + \lambda T\varphi = 0$.
4. Which of these functions are in $L^2(-1, 1)$? What happens to the solution in part 2 at the ends?
:::

::: exercise exr:siec-two-intervals {level=3 compute=true}
Let $0 < a < b$. We solve Carleman's equation on two intervals: $\varphi$ is a density on $J = [-b, -a] \cup [a, b]$ with
$$ -\frac1\pi \int_J \log|x - t| \, \varphi(t) \, dt = f(x) \qquad (x \in J) , $$ {#eq:siec-two-pieces}
and it may grow at the four ends like an inverse square root.

1. Write a program: on each of the two intervals use a sum of $n$ Chebyshev polynomials divided by the root, as in @alg:siec-symm. The kernel between the two intervals is smooth. Compute the total charge $Q$ for $f = 1$, for $(a, b) = (1, 2)$, $(\frac12, 1)$ and $(1, 3)$.
2. As for one interval, the capacity is $c = e^{-\pi/Q}$. Guess a formula for $c$ from the numbers.
3. Prove the formula. *Hint: For $f = 1$ the density is even. Put $s = t^2$.*
4. Show that the equation is uniquely solvable for $f = 1$ and for $f(x) = x$ if $b^2 - a^2 \ne 4$. What happens to the two solutions for $b^2 - a^2 = 4$? Test the program near $a = 1$, $b = \sqrt5$. *Hint: Split a density into an even and an odd part.*
:::

::: exercise exr:siec-hilbert-schmidt {level=3}
1. Let $\Gamma$ be a closed curve of class $C^2$ and $a$ a Lipschitz function on $\Gamma$. Show that $[a, S]$ is a Hilbert-Schmidt operator on $L^2(\Gamma)$.
2. Let $\Gamma$ be the unit circle and $a = \sum_k a_k t^k$ with $\sum_k |a_k| < \infty$. Show that the sum of $\lVert [a, S]e_n \rVert^2$ over an orthonormal basis $(e_n)$ is
$$ \lVert [a, S] \rVert_{\mathrm{HS}}^2 = 4 \sum_{k \in \mathbb{Z}} |k| \, |a_k|^2 . $$ {#eq:siec-hs-norm}
3. Find a continuous function $a$ on the unit circle for which $[a, S]$ is compact and not a Hilbert-Schmidt operator.
:::

::: exercise exr:siec-one-zero {level=4}
Let $\Gamma$ be the unit circle, let $a$ and $b$ be continuous, and let $t_0 \in \Gamma$ with $a(t_0)^2 = b(t_0)^2$. Show that $A = aI + bS$ is not a Fredholm operator on $L^2(\Gamma)$. More exactly: if the range of $A$ is closed, then the null space of $A$ and the orthogonal complement of the range both have infinite dimension. You can take these steps.

1. Let $a(t_0) + b(t_0) = 0$. For $\varepsilon > 0$ find $\eta \in L^2(\Gamma)$ with $\lVert \eta \rVert = 1$ that is 0 where $|a + b| \ge \varepsilon$. Let $v_n = t^n\eta$. Show that $Sv_n - v_n \to 0$ in $L^2(\Gamma)$ as $n \to \infty$, and that $\limsup \lVert Av_n \rVert \le \varepsilon$.
2. Suppose that the range is closed and the null space has finite dimension. Show that $\lVert Au \rVert \ge c\lVert u \rVert$ for some $c > 0$ and all $u$ in the orthogonal complement of the null space. Find a contradiction with $v_n$.
3. Do the same for $a(t_0) - b(t_0) = 0$.
4. Show that $A^*$ differs from $\bar a I + \bar b S$ by a compact operator, and finish the proof.
:::

::: exercise exr:siec-flap {level=2 compute=true}
A flat plate has a flap at the rear edge: the slope is $w'(x) = 0$ for $x < c$ and $w'(x) = -\delta$ for $c < x < 1$, with a small angle $\delta$.

1. Let $\theta_c = \arccos c$. Show that $C_L = 2\pi\alpha + 2\delta(\theta_c + \sin\theta_c)$.
2. The flap takes 20 percent of the width. Divide the lift from the flap by the lift that we get if the whole plate turns by the angle $\delta$.
3. Compute the lift with @alg:siec-airfoil for $c = \frac12$, $\alpha = 0$, $\delta = 1$ and $n = 8, 16, \ldots, 256$. At the jump use the mean $w'(c) = -\frac\delta2$ of the two values. Compare the errors with the table after the algorithm, and explain the difference.
:::

::: exercise exr:siec-algebra-lean {level=2 lean=true}
Part 1 of @thm:siec-constant uses only algebra. Let $R$ be a commutative ring, let $\mathcal{A}$ be an algebra over $R$, and let $S \in \mathcal{A}$ with $S^2 = 1$. Let $a, b \in R$, and let $a^2 - b^2$ have an inverse in $R$. Prove in Lean that $a + bS$ has an inverse in $\mathcal{A}$.
:::

## Talk about it

1. A friend says: "The equation of the wing has infinitely many solutions, so the mathematics is useless. An engineer chooses the answer that he wants." What would you answer? What does the mathematics say, and what does the experiment add?
2. We met three equations of the first kind: $S\varphi = f$ on a closed curve, $T\varphi = f$ on an interval, and the equation with the logarithm. Measured values of $f$ have errors. In which of the equations would you trust the solution?
3. A finite part integral of a positive function can be negative. Is it then right to call it an integral? Which rules for integrals does it keep, and which ones does it lose?
