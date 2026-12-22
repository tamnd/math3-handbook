---
title: Exercises
---

::: exercise exr:hol-arithmetic {level=1}
Write each number in the form $a + bi$.

1. $(3 - 2i) + (1 + 5i)(2 - i)$.
2. $\dfrac{1 + i}{2 - 3i}$.
3. $i^{2027}$ and $(1 - i)^{10}$.
:::

::: exercise exr:hol-moduli {level=1}
1. Compute $|3 + 4i|$, $|(1 + i)^7|$ and $\left| \dfrac{(2 + i)^3}{(1 - 2i)^2} \right|$ without expanding the powers.
2. Show that $\overline{1/z} = 1/\bar z$ and $|z^n| = |z|^n$ for $z \neq 0$ and every integer $n$.
3. Describe the sets $\{ z : |z - 1| = |z + 1| \}$ and $\{ z : |z - i| < |z + i| \}$.
:::

::: exercise exr:hol-polar-roots {level=1}
1. Write $1 - \sqrt3 i$ and $-5$ in polar form, and give their principal arguments.
2. Compute $(1 - \sqrt3 i)^{6}$ with @eq:hol-de-moivre.
3. Find the three cube roots of $i$ in the form $a + bi$, and the four solutions of $z^4 = -16$.
:::

::: exercise exr:hol-cr-check {level=1}
Write each function as $u + iv$, check the Cauchy-Riemann equations, and decide where it is holomorphic. Compute $f'$ where it exists.

1. $f(z) = z^3 - 2z$.
2. $f(z) = 1/z$ on $\mathbb{C} \setminus \{0\}$.
3. $f(x + iy) = x^2 + iy^2$.
:::

::: exercise exr:hol-parallelogram {level=2}
1. Prove the parallelogram law $|z + w|^2 + |z - w|^2 = 2|z|^2 + 2|w|^2$, and explain the name.
2. Prove that $|z + w| = |z| + |w|$ for $z, w \neq 0$ exactly when $w = tz$ for a real $t > 0$.
3. Let $|z| < 1$ and $|w| < 1$. Show that $|1 - \bar w z|^2 - |z - w|^2 = (1 - |z|^2)(1 - |w|^2)$, and deduce $\left| \dfrac{z - w}{1 - \bar w z} \right| < 1$.
:::

::: exercise exr:hol-inversion-sphere {level=2}
Let $R$ be the rotation of $\mathbb{R}^3$ by the angle $\pi$ about the $X_1$-axis, $R(X_1, X_2, X_3) = (X_1, -X_2, -X_3)$.

1. Show that $R(P(z)) = P(1/z)$ for $z \neq 0$, where $P$ is the stereographic projection, and that $R$ exchanges $P(0)$ and $P(\infty)$.
2. Deduce that $z \mapsto 1/z$, with $0 \mapsto \infty$ and $\infty \mapsto 0$, is an isometry of the chordal distance.
3. Deduce from @thm:hol-stereographic-circles that $1/z$ maps the set of circles and lines of $\mathbb{C}$ onto itself.
:::

::: exercise exr:hol-where-differentiable {level=2}
1. Show that $f(z) = |z|^2$ is complex differentiable at $0$ and nowhere else.
2. Find the points where $f(z) = z \operatorname{Re} z$ is complex differentiable. Is it holomorphic on any open set?
3. Let $f(x + iy) = \sqrt{|xy|}$. Show that $f$ satisfies @eq:hol-cauchy-riemann at $0$, but is not complex differentiable at $0$.
:::

::: exercise exr:hol-harmonic-conjugate {level=2}
1. Show that $u = x^3 - 3xy^2$ is harmonic, and find all $v$ such that $u + iv$ is holomorphic on $\mathbb{C}$. Write $u + iv$ as a function of $z$.
2. Do the same for $u = e^{x} \cos y - 2xy$.
3. Show that $u = x^2 + 2y^2$ is not the real part of any holomorphic function.
:::

::: exercise exr:hol-grid-compute {level=2 compute=true}
Use the package `examples/N5/cplx`, or a program of your own, for the map $f(z) = (z - 1)/(z + 1)$.

1. Draw the images of the lines $x = a$ for $a = 0, \pm\tfrac12, \pm1, \pm2$, and of the lines $y = b$ for the same values, for $|x|, |y| \le 4$. Which lines pass through the pole $-1$, and how does the program treat them?
2. Guess the images of the imaginary axis and of the right half plane, and prove your guess.
3. Compute the defect of the Cauchy-Riemann equations at $z = 2 + i$ with the steps $h = 10^{-2}, 10^{-4}, 10^{-6}$, and explain how it changes with $h$.
:::

::: exercise exr:hol-lean {level=2 lean=true}
In Mathlib a complex number $z$ has the norm `‖z‖`, the modulus of @def:hol-modulus, and the conjugate `conj z`, with the notation of the scope `ComplexConjugate`. Prove in Lean:

1. `‖z * w‖ = ‖z‖ * ‖w‖` and `‖z + w‖ ≤ ‖z‖ + ‖w‖`;
2. `z * conj z = ((‖z‖ ^ 2 : ℝ) : ℂ)`, which is @eq:hol-z-zbar;
3. the parallelogram law of @exr:hol-parallelogram.

Find the Mathlib lemmas with `exact?` or in the documentation.
:::

::: lean exr:hol-lean
:::

::: exercise exr:hol-cr-polar {level=3}
Let $f$ be complex differentiable at $a = r_0(\cos\theta_0 + i \sin\theta_0) \neq 0$, and write $f(r\cos\theta + i r\sin\theta) = U(r, \theta) + i V(r, \theta)$.

1. Show that $U_r = \frac1r V_\theta$ and $V_r = -\frac1r U_\theta$ at $(r_0, \theta_0)$. Compare the difference quotients of $f$ along the ray and along the circle through $a$.
2. Show that $f'(a) = (\cos\theta_0 - i\sin\theta_0)(U_r + i V_r)$.
3. Use part 1 to show that $f(z) = \ln|z| + i \operatorname{Arg} z$ satisfies the equations on $\mathbb{C} \setminus (-\infty, 0]$, and compute $f'$.
:::

::: exercise exr:hol-line-constant {level=3}
Let $U$ be a region and $f \in H(U)$.

1. Suppose that all values of $f$ lie on a line $\{ c + tw : t \in \mathbb{R} \}$ with $w \neq 0$. Show that $f$ is constant. Apply @prop:hol-modulus-constant to $(f - c)/w$.
2. Suppose that $\operatorname{Re} f$ and $\operatorname{Im} f$ satisfy $a \operatorname{Re} f + b \operatorname{Im} f = 0$ with real $(a, b) \neq (0, 0)$. Show that $f$ is constant.
3. Suppose that $f$ and $\bar f$ are both holomorphic on $U$. Show that $f$ is constant.
:::

::: exercise exr:hol-angles {level=3}
Let $\gamma_1, \gamma_2 \colon (-1, 1) \to U$ be differentiable curves with $\gamma_1(0) = \gamma_2(0) = a$ and nonzero velocities $\gamma_1'(0)$, $\gamma_2'(0)$. The angle from $\gamma_1$ to $\gamma_2$ at $a$ is an argument of $\gamma_2'(0) / \gamma_1'(0)$.

1. Let $f$ be complex differentiable at $a$ with $f'(a) \neq 0$. Show that $(f \circ \gamma_j)'(0) = f'(a) \gamma_j'(0)$, and that $f$ keeps the angle from $\gamma_1$ to $\gamma_2$.
2. Show that $z \mapsto \bar z$ changes the sign of each angle.
3. Show that $f(z) = z^2$ maps two lines through $0$ with the angle $\alpha$ between them to two rays with the angle $2\alpha$. Use this to explain the angle $\pi/4$ at $0$ in @fig:hol-level-curves.
:::

::: exercise exr:hol-looman {level=4 source=looman1923}
The theorem of Looman and Menchoff says: a continuous function on an open set whose four partial derivatives exist at each point and satisfy @eq:hol-cauchy-riemann at each point is holomorphic. This exercise proves the case where the partial derivatives are continuous, and shows that continuity of $f$ cannot be dropped.

1. Deduce the case of continuous partial derivatives from @thm:hol-cr-sufficient, and explain why the general case is harder.
2. Let $g(x + iy) = e^{-x}(\cos y - i \sin y)$, let $f(z) = g(1/z^4)$ for $z \neq 0$, and let $f(0) = 0$. Show that $f$ is holomorphic on $\mathbb{C} \setminus \{0\}$ by @ex:hol-exponential-cr and @prop:hol-rules.
3. Show that $f(t) \to 0$ and $f(it) \to 0$ as $t \to 0$ through real values, and deduce that the four partial derivatives of $f$ exist at $0$ and vanish. So @eq:hol-cauchy-riemann holds everywhere.
4. Show that $|f(z)| = e^{1/t^4}$ for $z = t(1 + i)/\sqrt 2$ with real $t \neq 0$. So $f$ is not continuous at $0$, and not holomorphic on $\mathbb{C}$.
:::

::: exercise exr:hol-no-three {level=4 source=hurwitz1898}
Hurwitz proved that a bilinear product on $\mathbb{R}^n$ with $|xy| = |x||y|$ exists only for $n = 1, 2, 4, 8$. This exercise proves that it does not exist for $n = 3$. Suppose that $\mathbb{R}^3$ has a bilinear product with $|xy| = |x||y|$ for all $x, y$, where $|\cdot|$ is the Euclidean norm.

1. For $x \in \mathbb{R}^3$ let $L_x$ be the linear map $y \mapsto xy$. Show that $L_x^{\mathsf T} L_x = |x|^2 I$.
2. Let $u, v$ be orthonormal. Apply part 1 to $x = u + tv$ for real $t$, and deduce $L_u^{\mathsf T} L_v + L_v^{\mathsf T} L_u = 0$.
3. Show that $A = L_u^{\mathsf T} L_v$ satisfies $A^{\mathsf T} = -A$ and $A^{\mathsf T} A = I$, so $A^2 = -I$.
4. Take determinants in $A^2 = -I$ and reach a contradiction. Why does the argument fail in $\mathbb{R}^2$, where the complex product exists?
:::
