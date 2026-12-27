---
title: Exercises
---

::: exercise exr:rhpr-index-rational {level=1}
Let $G(t) = \frac{(t - 2)(2t - 1)}{t^3}$.

1. Find the index of $G$ on the unit circle.
2. Find the index of $G$ on the circle $|t| = 3$.
3. Can the index on the circle $|t| = r$ jump at a value of $r$ where $G$ has no zero on the circle?
:::

::: exercise exr:rhpr-t-squared {level=1}
Let $\Gamma$ be the unit circle.

1. Compare Fourier coefficients to find all solutions of $\Phi^+ = t^2 \, \Phi^-$ that are bounded at $\infty$.
2. Which of them satisfy $\Phi(\infty) = 0$ and $\Phi(0) = 1$?
:::

::: exercise exr:rhpr-additive {level=1}
Find the solution of $\Phi^+(t) - \Phi^-(t) = \frac{1}{t - 3}$ with $\Phi(\infty) = 0$

1. on the unit circle;
2. on the circle $|t| = 4$.
:::

::: exercise exr:rhpr-zero {level=2}
Let $\Gamma$ be the unit circle and $G(t) = t - 1$. This coefficient has a zero on $\Gamma$.

1. Find all solutions of $\Phi^+ = G\Phi^-$ that are bounded at $\infty$. *Hint: Consider the function that is $\Phi$ inside and $(z - 1)\Phi$ outside.*
2. Compare the dimension with the one for the coefficients $t - (1 - \varepsilon)$ and $t - (1 + \varepsilon)$ with a small $\varepsilon > 0$.
3. Let $g(t) = \big( 1 - \frac1t \big)^{1/2}$ with the principal root for $t \ne 1$ and $g(1) = 0$. This function is in $C^{1/2}(\Gamma)$. Show that $\Phi^+ = G\Phi^- + g$ has no solution of finite degree at $\infty$.
:::

::: exercise exr:rhpr-rational-factor {level=2}
Let $0 \in D$, and let $G$ be a rational function without zeros and poles on $\Gamma$. We write
$$ G(t) = c \, \frac{\prod_{j=1}^m (t - a_j)}{\prod_{j=1}^n (t - b_j)} \cdot \frac{\prod_{j=1}^p (t - c_j)}{\prod_{j=1}^q (t - d_j)} $$
with $a_j, b_j \in D$, with $c_j, d_j$ outside $\Gamma$, and with $c \ne 0$.

1. Find $\kappa$ and the canonical solution $X$.
2. Let $\Gamma$ be the unit circle and $G(t) = \frac{(3t - 1)(t - 2)}{t (2t + 1)}$. Write down $X$.
3. Solve $\Phi^+ = G\Phi^- + \frac1t$ for this $G$, with $\Phi$ bounded at $\infty$. How many solutions are there?
:::

::: exercise exr:rhpr-conditions {level=2}
Let 0 and $\frac12$ be in the inside $D$ of $\Gamma$, and $G(t) = t^{-3}$.

1. Which conditions on $g$ are necessary and sufficient for a solution of $\Phi^+ = G\Phi^- + g$ that is bounded at $\infty$?
2. Let $g(t) = \frac{1}{t - 1/2} + \frac pt + \frac{q}{t^2}$. For which numbers $p$ and $q$ do they hold? Find the solution.
3. Which condition must be added for a solution with $\Phi(\infty) = 0$? Does it hold in part 2?
:::

::: exercise exr:rhpr-exponential {level=2}
Let $\Gamma$ be the unit circle and $G(t) = e^{t + 1/t}$.

1. Find $\kappa$ and $X$.
2. Solve $\Phi^+ = G\Phi^- + e^t$ with $\Phi$ bounded at $\infty$.
3. Solve $\Phi^+ = G\Phi^- + \frac1t$ with $\Phi(\infty) = 0$.
:::

::: exercise exr:rhpr-real {level=2}
Let $G$ be a real function in $C^\alpha(\Gamma)$ without zeros.

1. Show that $\kappa = 0$.
2. Let $\Gamma$ be the unit circle and $G > 0$, and let $c_0$ be the mean value of $\log G$. Show that $X(z) \, \overline{X(1/\bar z)} = e^{c_0}$ for $|z| < 1$.
3. Conclude that $G = |f|^2$ on the circle, where $f$ is the boundary value of a holomorphic function without zeros in the disc.
:::

::: exercise exr:rhpr-segment {level=2}
Let $\Gamma = [-1, 1]$. We look for functions with $\Phi^+ = -\Phi^-$ on $(-1, 1)$ and $z \Phi(z) \to 1$ for $z \to \infty$.

1. Find all such functions in the four classes of @def:rhpr-class.
2. Compute $\varphi = \Phi^+ - \Phi^-$ and $\int_{-1}^1 \varphi \, dx$.
3. Show by an example that there are more solutions if we make no assumption at the ends.
:::

::: exercise exr:rhpr-hilbert-negative {level=2}
Consider Hilbert's problem for $\lambda(e^{i\theta}) = e^{-i\theta}$ and a real function $c \in C^\alpha(\Gamma)$.

1. When is there a solution? Write it with the Fourier coefficients of $c$.
2. Find $F$ for $c(e^{i\theta}) = \cos\theta + 2\sin 3\theta$.
3. Find the harmonic functions $u$ in the disc whose normal derivative on the circle is the function $c$ of part 2.
:::

::: exercise exr:rhpr-minus-one {level=2}
Let $\kappa = \operatorname{wind} G = -1$.

1. Show that for each $g \in C^\alpha(\Gamma)$ the problem $\Phi^+ = G\Phi^- + g$ has exactly one solution that is bounded at $\infty$, and that $\Phi(\infty) = -\frac{\mu_0}{2\pi i}$ with the moment $\mu_0$ of @eq:rhpr-moments.
2. Let $\Gamma$ be the unit circle, $G(t) = \frac1t$ and $g(t) = \frac{1}{t - 3} + \frac{1}{3t - 1}$. Find the solution and check $\Phi(\infty)$.
3. A program must solve the problem $\Phi^+ = G\Phi^- + g$ with $\Phi(\infty) = 0$ and $\kappa = -1$. The data $g$ have small errors. What do you expect?
:::

::: exercise exr:rhpr-null-space {level=2}
Let $0 \in D$ and $a + b = 1$ on $\Gamma$, and let $p = a - b$ be a polynomial without zeros on $\Gamma$. Let $a_1, \ldots, a_m$ be its zeros in $D$, repeated by their order, and $p_i(t) = \prod_{j=1}^m (t - a_j)$.

1. Show that the kernel of $aI + bS$ in $C^\alpha(\Gamma)$ consists of the functions $\frac{b \, Q}{p_i}$ with polynomials $Q$ of degree at most $m - 1$.
2. Write down $a$, $b$ and the kernel for $p(t) = 4t^2 - 1$ on the unit circle. Check one function of the kernel in the equation.
:::

::: exercise exr:rhpr-point {level=3}
In @eq:rhpr-canonical the point 0 has a special role.

1. Let $z_0 \in D$. Show that $\log \big( (\tau - z_0)^{-\kappa} G(\tau) \big)$ in place of $\log \big( \tau^{-\kappa} G(\tau) \big)$ and $(z - z_0)^{-\kappa}$ in place of $z^{-\kappa}$ give the same function $X$.
2. Why must $z_0$ be in $D$?
3. We now allow that $\Phi$ has finitely many poles off $\Gamma$. Show that these solutions of $\Phi^+ = G\Phi^-$ are the functions $XR$ with a rational function $R$ without poles on $\Gamma$.
4. Let $z_1 \in D$ and $\kappa \ge -1$. How many independent solutions are bounded at $\infty$ and have at most a simple pole at $z_1$ and no other pole?
:::

::: exercise exr:rhpr-transposed {level=3}
Let $a$, $b$, $\kappa$, $Z$ and $A = aI + bS$ be as in @thm:rhpr-dominant, and $A'\psi = a\psi - S(b\psi)$ for $\psi \in C^\alpha(\Gamma)$.

1. Show that $\int_\Gamma (A\varphi) \, \psi \, d\tau = \int_\Gamma \varphi \, (A'\psi) \, d\tau$.
2. Let $A'\psi = 0$. Show that $\Theta = C(b\psi)$ satisfies $\Theta^+ = \frac12(a + b)\psi$ and $\Theta^- = \frac12 (a - b) \psi$. Which Riemann-Hilbert problem does $\Theta$ solve?
3. Show that the kernel of $A'$ consists of the functions $\frac QZ$ with polynomials $Q$ of degree at most $-\kappa - 1$, and only of 0 if $\kappa \ge 0$.
4. Conclude that $A\varphi = f$ has a solution if and only if $\int_\Gamma f \psi \, d\tau = 0$ for all $\psi$ with $A'\psi = 0$.
5. Show in the same way: $\Phi^+ = G\Phi^- + g$ has a solution with $\Phi(\infty) = 0$ if and only if $\int_\Gamma g \, \Theta^+ \, d\tau = 0$ for all solutions $\Theta$ of $\Theta^+ = G^{-1} \Theta^-$ with $\Theta(\infty) = 0$.
:::

::: exercise exr:rhpr-jump {level=3}
Let $\Gamma$ be the unit circle, $0 < \beta < 1$ and $G(e^{i\theta}) = e^{i\beta\theta}$ for $0 < \theta < 2\pi$. At $t = 1$ the coefficient jumps from $e^{2\pi i\beta}$ to 1.

1. Show that the function $X_0(z) = e^{i\pi\beta} (1 - z)^\beta$ inside and $X_0(z) = \big( 1 - \frac1z \big)^\beta$ outside, with principal powers, satisfies $X_0^+ = GX_0^-$ for $t \ne 1$. *Hint: Write $1 - e^{i\theta}$ with $\sin \frac\theta2$.*
2. Find all solutions of $\Phi^+ = G\Phi^-$ for $t \ne 1$ that are bounded at $\infty$ and almost bounded at 1. What is the index of this class?
3. Do the same for the solutions with $|\Phi(z)| \le M|z - 1|^{-\delta}$ near 1 with some $\delta < 1$.
4. What happens for $\beta \to 1$ and for $\beta \to 0$? Compare with $G = t$ and $G = 1$.
:::

::: exercise exr:rhpr-determinant {level=3}
Let $\Gamma$ be the unit circle.

1. Let $G$ have the form @eq:rhpr-birkhoff. Show that $\kappa_1 + \dots + \kappa_N = \operatorname{wind} \det G$. *Hint: For $0 \le r \le 1$ consider $\det X^+(rt)$.*
2. Let $p \in C^\alpha(\Gamma)$ and $G(t) = \begin{pmatrix} t & 0 \\ p(t) & \frac1t \end{pmatrix}$. Find the partial indices. They depend on one Fourier coefficient of $p$ only.
:::

::: exercise exr:rhpr-near-identity {level=4}
Let $\Gamma$ be the unit circle, and let $G$ be an $N \times N$ matrix with entries in $C^\alpha(\Gamma)$, $0 < \alpha < 1$.

1. Let $G = I + \Delta$ with $|\Delta(t)| \le \delta < 1$ for all $t$, in the operator norm. Show that $G$ is invertible and that all partial indices of $G$ are 0. *Hint: What does @prop:rhpr-partial-indices say for $m = -1$ if one of them is positive? Then use that $\Phi^+$ and $\Phi^-$ are orthogonal in $L^2$.*
2. Show that the solution of @thm:rhpr-small-norm for this $G$ is Hölder continuous up to the circle from both sides.
3. Let $c > 0$ with $\operatorname{Re} \langle G(t)v, v \rangle \ge c|v|^2$ for all $v \in \mathbb{C}^N$ and all $t$. Show that all partial indices of $G$ are 0, also if $G$ is not near $I$.
:::

::: exercise exr:rhpr-fft {level=2 compute=true}
Write a program for @alg:rhpr-canonical, or use the package `examples/N24/rhp`.

1. Let $G(t) = \frac{t}{5/4 - \cos\theta}$ for $t = e^{i\theta}$. Find $X$ in closed form. *Hint: Factor $\frac54 - \cos\theta$ into $\big( 1 - \frac t2 \big) \big( 1 - \frac{1}{2t} \big)$.*
2. Compute $X^+$ and $X^-$ with $n = 8, 16, 32, 64$ points, and give the largest errors on the circle.
3. Do the same with 1.01 in place of $\frac54$, and give relative errors of $X^+$ for $n = 16, \ldots, 256$. Explain the difference by the Fourier coefficients of $\log(t^{-1}G)$.
:::

::: exercise exr:rhpr-lean {level=2 lean=true}
Prove in Lean:

1. An entire function $f$ with $|f(z)| \le C(1 + |z|)^n$ for all $z$ is a polynomial of degree at most $n$.
2. If $f$ and $g$ are entire and $f(t) = t^n g(\frac1t)$ for $|t| = 1$, then $f$ is a polynomial of degree at most $n$.
3. If $f$ and $g$ are entire and $t^n f(t) = g(\frac1t)$ for $|t| = 1$ with $n \ge 1$, then $f = 0$.

Then explain on paper why parts 2 and 3 are the count of @thm:rhpr-homogeneous for the unit circle, $G(t) = t^\kappa$ and solutions that are bounded at $\infty$.
:::

## Talk about it

1. A friend says: "A linear problem has either one solution, or none, or infinitely many. So it makes no sense to count further." What does the index add to this? Use a problem with $\kappa = 3$ and one with $\kappa = -3$.
2. We chose three classes at $\infty$ and four classes at the ends of an arc. Is the choice of a class a part of the mathematics or a part of the problem from physics? What decides it for the wing?
3. A computer gives the partial indices 0 and 0 for a matrix whose entries were measured. How much do you trust this answer? And what if it gives the index of a single function?
