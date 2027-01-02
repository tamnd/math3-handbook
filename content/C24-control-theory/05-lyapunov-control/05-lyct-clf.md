---
title: Lyapunov functions that ask for a control
---

Section 5.1 asked whether one function of the state can tell the motor what to do. Here is the simplest case. For $x' = x + u$ on $\mathbb{R}$ take $V = \frac12 x^2$. Then $\dot V = x^2 + xu$, and the control decides the sign: each $u$ with $xu < -x^2$ makes $V$ decrease. The choice $u = -(1 + \sqrt 2) x$ gives $x' = -\sqrt 2 \, x$. This section shows where such a choice comes from, and when it is continuous.

## Control Lyapunov functions

In this section the system is
$$ x' = f(x) + G(x) u , \qquad x \in \mathbb{R}^n , \ u \in \mathbb{R}^m , $$ {#eq:lyct-affine}
where $f \colon \mathbb{R}^n \to \mathbb{R}^n$ and $G \colon \mathbb{R}^n \to \mathbb{R}^{n \times m}$ are of class $C^1$ and $f(0) = 0$. The control enters affinely, and $U = \mathbb{R}^m$. For a function $V$ of class $C^1$ we write
$$ a(x) = \nabla V(x) \cdot f(x) , \qquad b(x) = \nabla V(x)^{\mathsf T} G(x) \in \mathbb{R}^{1 \times m} . $$ {#eq:lyct-ab}
Then $\nabla V(x) \cdot (f(x) + G(x) u) = a(x) + b(x) u$. A law $u = k(x)$ gives the closed loop $x' = f(x) + G(x) k(x)$.

::: definition def:lyct-clf (Control Lyapunov function) {lean="none: a definition in words; no Lean tie is planned"}
1. A function $V \colon \mathbb{R}^n \to \mathbb{R}$ of class $C^2$ is a **control Lyapunov function** for @eq:lyct-affine if it is radially unbounded, $V(0) = 0$, $V(x) > 0$ for $x \ne 0$, and for each $x \ne 0$
$$ b(x) = 0 \quad \Longrightarrow \quad a(x) < 0 . $$
2. Such a $V$ has the **small control property** if for each $\varepsilon > 0$ there is a $\delta > 0$ with this property: each $x$ with $0 < |x| < \delta$ has a $u \in \mathbb{R}^m$ with $|u| < \varepsilon$ and $a(x) + b(x) u < 0$.
:::

The condition of part 1 says that for each $x \ne 0$ some control value makes $V$ decrease. If $b(x) \ne 0$, take $u$ as a large multiple of $-b(x)^{\mathsf T}$. If $b(x) = 0$, no control acts on $V$, and the drift must do the work. Since $V$ has its minimum at $0$, $\nabla V(0) = 0$, so $a(0) = 0$ and $b(0) = 0$.

## Sontag's formula

For real $a$ and $\beta$ put
$$ \phi(a, \beta) = \frac{a + \sqrt{a^2 + \beta^2}}{\beta} \quad (\beta \ne 0) , \qquad \phi(a, 0) = 0 \quad (a < 0) . $$ {#eq:lyct-phi}
For $\beta \ne 0$ we have $(a + \sqrt{a^2 + \beta^2})(\sqrt{a^2 + \beta^2} - a) = \beta^2$. So on the set where $a < 0$,
$$ \phi(a, \beta) = \frac{\beta}{\sqrt{a^2 + \beta^2} - a} , $$ {#eq:lyct-phi-alt}
and this form is also correct at $\beta = 0$. On the open set $D = \{ (a, \beta) : \beta \ne 0 \text{ or } a < 0 \}$ the function $\phi$ is real analytic, by the first formula where $\beta \ne 0$ and by @eq:lyct-phi-alt where $a < 0$. The two formulas agree where both apply.

::: theorem thm:lyct-sontag (Sontag's formula) {lean="none: the scalar identity is the Lean exercise of this chapter; no Lean tie in the text"}
Let $V$ be a control Lyapunov function for @eq:lyct-affine, with $a$ and $b$ as in @eq:lyct-ab. Define $k \colon \mathbb{R}^n \to \mathbb{R}^m$ by $k(0) = 0$ and
$$ k(x) = -\phi\big( a(x), |b(x)|^2 \big) \, b(x)^{\mathsf T} \qquad (x \ne 0) . $$ {#eq:lyct-sontag}

1. The law $k$ is of class $C^1$ on $\mathbb{R}^n \setminus \{ 0 \}$, and for $x \ne 0$
$$ \nabla V(x) \cdot \big( f(x) + G(x) k(x) \big) = -\sqrt{a(x)^2 + |b(x)|^4} < 0 . $$ {#eq:lyct-sontag-decrease}
2. The law $k$ is continuous at $0$ if and only if $V$ has the small control property.
3. Let $V$ have the small control property, and let $F = f + Gk$. For each $x^0$ the equation $x' = F(x)$ has exactly one solution on $[0, \infty)$ with $x(0) = x^0$. The origin is globally asymptotically stable: for each $\varepsilon > 0$ there is a $\delta > 0$ such that $|x^0| < \delta$ gives $|x(t)| < \varepsilon$ for all $t \ge 0$, and each solution tends to $0$.
4. Without the small control property, let $x^0 \ne 0$. The equation $x' = F(x)$ on the open set $\mathbb{R}^n \setminus \{ 0 \}$ has a maximal solution from $x^0$ on $[0, T)$. It stays in $\Omega_{V(x^0)}$, and $x(t) \to 0$ as $t \to T$, where $T$ is finite or infinite.
:::

The law @eq:lyct-sontag is **Sontag's formula**. It needs only the two numbers $a(x)$ and $b(x)$, so one formula serves all control Lyapunov functions. Sontag calls it a universal formula [@sontag1998, Section 5.9, p. 246].

The proof has four steps. Part 1 is a computation with the formula for $\phi$. Part 2 compares $k(x)$ with the small controls that the small control property gives. Part 4 follows the solution in $\mathbb{R}^n \setminus \{ 0 \}$, where the field is $C^1$, and uses the decrease of $V$. Part 3 comes last. It continues this solution by $0$ after it reaches $0$, gets uniqueness from $V$, and gets stability from the sublevel sets of $V$.

::: proof
*Part 1.* The function $V$ is $C^2$ and $f$ and $G$ are $C^1$, so $a$ and $\beta(x) = |b(x)|^2$ are $C^1$. For $x \ne 0$ the point $(a(x), \beta(x))$ lies in $D$, since $\beta(x) = 0$ means $b(x) = 0$, and then $a(x) < 0$. So $x \mapsto \phi(a(x), \beta(x))$ is $C^1$ on $\mathbb{R}^n \setminus \{ 0 \}$, and so is $k$. Let $x \ne 0$. If $b(x) \ne 0$, then
$$ a + bk = a - \phi(a, |b|^2) |b|^2 = a - \big( a + \sqrt{a^2 + |b|^4} \big) = -\sqrt{a^2 + |b|^4} . $$
If $b(x) = 0$, then $k(x) = 0$ and $a + bk = a = -\sqrt{a^2}$, since $a < 0$. In both cases the value is negative, since $a$ and $b$ do not both vanish.

*Part 2.* Let $k$ be continuous at $0$, and let $\varepsilon > 0$. There is a $\delta > 0$ with $|k(x)| < \varepsilon$ for $|x| < \delta$. For $0 < |x| < \delta$ the value $u = k(x)$ has $a + bu < 0$ by part 1. So $V$ has the small control property.

Conversely, let $V$ have the small control property, and let $\varepsilon > 0$. Since $b$ is continuous with $b(0) = 0$, there is a $\delta > 0$ such that $|b(x)| \le \varepsilon$ for $|x| < \delta$, and such that each $x$ with $0 < |x| < \delta$ has a $u$ with $|u| < \varepsilon$ and $a(x) + b(x) u < 0$. Let $0 < |x| < \delta$. If $b(x) = 0$, then $k(x) = 0$. Otherwise $a < -bu \le |b| |u| < \varepsilon |b|$. For $b \ne 0$ we have $|k| = \phi(a, |b|^2) |b| = (a + \sqrt{a^2 + |b|^4}) / |b|$, and $a \mapsto a + \sqrt{a^2 + c}$ increases for $c > 0$. So
$$ |k(x)| < \frac{\varepsilon |b| + \sqrt{\varepsilon^2 |b|^2 + |b|^4}}{|b|} = \varepsilon + \sqrt{\varepsilon^2 + |b|^2} \le (1 + \sqrt 2) \varepsilon . $$
Hence $k(x) \to 0 = k(0)$ as $x \to 0$.

*Part 4.* Let $W = \mathbb{R}^n \setminus \{ 0 \}$. On $W$ the field $F$ is $C^1$, so @thm:exu-maximal gives a unique maximal solution $x$ in $W$ with $x(0) = x^0$, on $[0, T)$. The function $v(t) = V(x(t))$ is $C^1$ with $v' = -\sqrt{a^2 + |b|^4} < 0$ by part 1. So $x(t) \in \Omega_c$ with $c = V(x^0)$, a compact set by @eq:lyct-sublevel. If $T < \infty$, let $\rho > 0$. The set $K_\rho = \{ x \in \Omega_c : |x| \ge \rho \}$ is a compact subset of $W$. By @thm:exu-blowup the solution leaves $K_\rho$ for good, and it stays in $\Omega_c$, so $|x(t)| < \rho$ for all $t$ near $T$. Hence $x(t) \to 0$. If $T = \infty$, then $v$ decreases to a limit $v_\infty \ge 0$. Suppose that $v_\infty > 0$. Then $x(t)$ lies in the set $\{ v_\infty \le V \le c \}$, which is compact and lies in $W$. The continuous function $\sqrt{a^2 + |b|^4}$ has a positive minimum $m$ on it, so $v' \le -m$ for all $t \ge 0$, and $v \to -\infty$, which is impossible. So $v(t) \to 0$, and $x(t) \to 0$ by @lem:lyct-sandwich.

*Part 3.* Now $k$ is continuous on $\mathbb{R}^n$ by part 2, so $F$ is continuous, with $F(0) = 0$. The constant $0$ is a solution from $x^0 = 0$. Let $x^0 \ne 0$, and let $x$ on $[0, T)$ be the solution of part 4. If $T < \infty$, put $x(t) = 0$ for $t \ge T$. This function is continuous, and $x' = F(x)$ holds for $t \ne T$. At $t = T$ the left derivative is the limit of $F(x(t))$ as $t \to T$, which is $F(0) = 0$ by continuity, and the right derivative is $0$. So $x$ is a $C^1$ solution on $[0, \infty)$.

Uniqueness from $0$. Let $y$ be a solution with $y(s) = 0$ for some $s$. The function $w = V \circ y$ has $w(s) = 0$, $w \ge 0$, and $w' \le 0$ by part 1, since $w' = 0$ where $y = 0$. So $w = 0$ and $y = 0$ after $s$. Now let $y$ be any solution from $x^0 \ne 0$. Up to its first zero it is a solution in $W$, so it agrees with $x$ there by @thm:exu-maximal, and it has the same first zero. After that, both are $0$. So the solution from each start is unique.

Stability. Let $\alpha_1$ and $\alpha_2$ be as in @lem:lyct-sandwich, let $\varepsilon > 0$, and put $c = \frac12 \alpha_1(\varepsilon)$ and $\delta = \alpha_2^{-1}(c)$. If $|x^0| < \delta$, then $V(x^0) < c$, and $V$ does not increase along the solution. So $\alpha_1(|x(t)|) \le V(x(t)) < c < \alpha_1(\varepsilon)$, and $|x(t)| < \varepsilon$. Attraction is part 4, with $x = 0$ after a finite $T$.
:::

The existence of the solutions in part 3 does not use Peano's theorem. The solution lives in $W$, where the field is $C^1$, until it reaches $0$, and then it stays there. Sontag sets the same argument as an exercise [@sontag1998, Exercise 5.9.9, p. 247]. The theorem is Sontag's proof of a result of Artstein [@sontag1989, Theorem 1, p. 119]. Sontag works with smooth data and gets a smooth law off $0$. The theorem in the book is [@sontag1998, Proposition 5.9.10, p. 247].

::: example ex:lyct-sontag-linear (A scalar linear system)
For $x' = x + u$ and $V = \frac12 x^2$ we have $a = x^2$ and $b = x$. For $x \ne 0$,
$$ k(x) = -\frac{x^2 + \sqrt{x^4 + x^4}}{x^4} \, x = -(1 + \sqrt 2) x . $$
The closed loop is $x' = -\sqrt 2 \, x$, and $\dot V = -\sqrt 2 \, x^2 = -\sqrt{a^2 + b^4}$. The law is linear, so the small control property holds.
:::

::: example ex:lyct-no-small-control (No small control property)
Take $x' = x + x^2 u$ on $\mathbb{R}$ and $V = \frac12 x^2$. Then $a = x^2$ and $b = x^3$, so $b(x) = 0$ only at $x = 0$, and $V$ is a control Lyapunov function. A value $u$ with $a + bu < 0$ needs $xu < -1$, so $|u| > 1/|x|$. For small $|x|$ no small $u$ works, and $V$ has no small control property. Sontag's formula gives, for $x \ne 0$,
$$ k(x) = -\frac{x^2 + \sqrt{x^4 + x^{12}}}{x^6} \, x^3 = -\frac{1 + \sqrt{1 + x^8}}{x} , $$
which is unbounded near $0$. The closed loop is $x' = x + x^2 k(x) = -x \sqrt{1 + x^8}$, a $C^1$ field, and $x(t) \to 0$ as $t \to \infty$ from each start. So here $T = \infty$ in part 4.

No continuous law $k$ can do this. A continuous $k$ is bounded near $0$, so $1 + x k(x) > 0$ for small $|x|$. Then $x' = x (1 + x k(x))$ has the sign of $x$ near $0$, and solutions move away from $0$.
:::

@fig:lyct-universal compares the two examples.

::: figure fig:lyct-universal {fig=c24-lyct-universal width=0.97}
Sontag's law for two scalar systems with $V = \frac12 x^2$. (a) For $x' = x^3 + u$ the law $k(x) = -x^3 - x \sqrt{1 + x^4}$ (solid) is continuous and close to the law $-x^3 - x$ (dashed), which cancels the drift. (b) For $x' = x + x^2 u$ the law $k(x) = -(1 + \sqrt{1 + x^8})/x$ is unbounded near $0$, because the small control property fails.
:::

## Artstein's theorem

Artstein proved in 1983 that a control Lyapunov function gives a stabilizing law. His proof uses a partition of unity, and Sontag's formula replaces it by an explicit construction [@sontag1989, pp. 118-119]. The converse holds too, and Sontag describes it as follows [@sontag1998, Section 5.10, p. 260]. Let the data be smooth, and let a law $k$ with $k(0) = 0$, smooth on $\mathbb{R}^n \setminus \{ 0 \}$, make the origin globally asymptotically stable. Then the closed loop has a smooth, radially unbounded Lyapunov function, and such a function is a control Lyapunov function [@sontag1989, p. 119]. The theorems at the end of Section 5.3 do not cover this step as they stand, since the closed-loop field need not be continuous at $0$. So for systems of the form @eq:lyct-affine with smooth data, a smooth control Lyapunov function exists if and only if such a law exists. The law can be continuous at $0$ exactly when the function can have the small control property. Artstein's paper treats more: control values in a closed set, and systems that are not affine in $u$, with relaxed controls [@sontag1989, p. 119]. We state these results without proof.

::: check chk:lyct-clf
1. Compute Sontag's law for $x' = -x + u$ with $V = \frac12 x^2$, and the closed loop.
2. Show that $V = \frac12 (x_1^2 + x_2^2)$ is a control Lyapunov function for $x_1' = x_2$, $x_2' = u$ by computing $a$ and $b$, or show that it is not.
3. For $\beta > 0$, show that $\phi(a, \beta) > 0$, and that $\phi(a, \beta) \to 0$ as $a \to -\infty$.
:::
