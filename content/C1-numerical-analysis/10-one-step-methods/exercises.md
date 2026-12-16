---
title: Exercises
---

::: exercise exr:osm-by-hand {level=1}
Let $y' = t - y$, $y(0) = 1$, with the solution $y = t - 1 + 2 e^{-t}$.

1. Make two steps of Euler's method with $h = 0.5$, and compare $y_2$ with $y(1)$.
2. Make one step of the classical Runge-Kutta method with $h = 1$. Give $k_1, \dots, k_4$ and the error of $y_1$.
:::

::: exercise exr:osm-heun-tableau {level=1}
1. Write the Butcher tableau of Heun's method (@alg:heun-method), and check the conditions of order 2 in @eq:osm-order-conditions. Which condition of order 3 fails?
2. Show that its increment function is Lipschitz in $y$ with $\Lambda = L (1 + \frac{1}{2} h L)$ if $f$ is Lipschitz with the constant $L$.
:::

::: exercise exr:osm-midpoint-lte {level=1}
Compute the local truncation error of the midpoint method $y_{n + 1} = y_n + h f(t_n + \frac{1}{2} h, y_n + \frac{1}{2} h f(t_n, y_n))$:

1. for $y' = \lambda y$, up to terms of order $h^{4}$;
2. for $y' = 3 t^{2}$ and $t_n = 0$, exactly.

Are the results consistent with order 2?
:::

::: exercise exr:osm-pendulum-system {level=1}
Write the pendulum equation $u'' = -\sin u$, $u(0) = 1$, $u'(0) = 0$ as a first order system with its start value. Show that the right side is Lipschitz with $L = 1$ in the max norm, and that $E = \frac{1}{2} y_2^{2} - \cos y_1$ is constant along solutions.
:::

::: exercise exr:osm-two-stage-order {level=2}
Find the order of the method with $c = (0, \frac{2}{3})$, $a_{21} = \frac{2}{3}$ and $b = (\frac{1}{4}, \frac{3}{4})$. Which conditions of order 3 hold, and which fails? Check your answer on $y' = y$.
:::

::: exercise exr:osm-two-stage-family {level=2}
Find all explicit Runge-Kutta methods with 2 stages and order 2. Show that none of them has order 3. Which members are Heun's method and the midpoint method?
:::

::: exercise exr:osm-taylor-two {level=2}
For $y' = t + y^{2}$, $y(0) = 0$:

1. Write the Taylor method of order 2.
2. Make one step with $h = 0.1$.
3. The solution has the expansion $y = \frac{1}{2} t^{2} + \frac{1}{20} t^{5} + \dots$. Compare, and explain why the error is smaller than $h^{3}$.
:::

::: exercise exr:osm-implicit-newton {level=2}
Let $y' = -y^{2}$, $y(0) = 1$, with the solution $1/(1 + t)$.

1. Write the equation of one implicit Euler step with $h = 0.1$, and solve it exactly.
2. Make two iterations of Newton's method from $z^{(0)} = 1$, and compare.
3. Show that the increment function of the implicit Euler method is Lipschitz with $\Lambda = L / (1 - hL)$ when $hL < 1$.
:::

::: exercise exr:osm-discrete-gronwall {level=2}
A program with step size control uses the steps $h_0, h_1, \dots$ with $t_{n + 1} = t_n + h_n$. Let $a_{n + 1} \le (1 + h_n \Lambda) a_n + \delta_n$, with all numbers $\ge 0$. Show that
$$ a_n \le e^{\Lambda (t_n - t_0)} \Big( a_0 + \sum_{j = 0}^{n - 1} \delta_j \Big) . $$
What does this give for a fixed step and $\delta_j = C h^{p + 1}$, compared with @lem:osm-discrete-gronwall?
:::

::: exercise exr:osm-half-steps {level=2}
Let a method of order $p$ have the local error $C(t_n) h^{p + 1} + O(h^{p + 2})$ with a smooth $C$. Derive the estimate @eq:osm-half-steps for the result $w$ of two half steps. Then show that $w + (w - y_h)/(2^{p} - 1)$ has a local error $O(h^{p + 2})$.
:::

::: exercise exr:osm-arenstorf-work {level=2 compute=true}
Solve the Arenstorf problem @eq:osm-arenstorf over one period with the Go package `examples/C1/ode`, and measure the error $\lvert y(T) - y(0) \rvert$ in the max norm.

1. Use RK4 with $20{,}000$ and $40{,}000$ fixed steps. From the two errors and the order 4, estimate the number of evaluations of $f$ for an error of $10^{-6}$.
2. Use `DoPri` with $\mathrm{tol} = 10^{-8}, 10^{-10}, 10^{-11}$, and record the evaluations and the errors.
3. Compare the costs for six correct digits.
:::

::: exercise exr:osm-order-three {level=3}
Find all explicit Runge-Kutta methods with 3 stages, order 3, $c_2 = \frac{1}{2}$ and $c_3 = 1$. Show that for $f$ independent of $y$ the method is Simpson's rule.
:::

::: exercise exr:osm-stage-barrier {level=3}
Prove the first statement of @prop:osm-butcher-barrier: an explicit Runge-Kutta method with $s$ stages has order at most $s$. In particular no explicit method with 3 stages has order 4. Then show that a method with $s$ stages and order $s$ gives $y_{n + 1} = (1 + h + \dots + h^{s}/s!) \, y_n$ on $y' = y$.
:::

::: exercise exr:osm-trapezoid-energy {level=3}
Let $A$ be a real matrix with $A^{\mathsf T} = -A$, so the solutions of $y' = A y$ have constant Euclidean norm.

1. Show that the trapezoidal method keeps $\lvert y_n \rvert_2$ exactly, for every $h > 0$.
2. More generally, let $Q(y) = y^{\mathsf T} S y$ with a symmetric $S$ and $S A + A^{\mathsf T} S = 0$. Show that the trapezoidal method keeps $Q$.
3. Show that Euler's method and RK4 do not keep $\lvert y_n \rvert_2$ for the oscillator.
:::

::: exercise exr:osm-step-formula {level=3}
Derive the step size formula @eq:osm-step-formula from the model $\mathrm{err} \approx C h^{q + 1}$ with a constant $C$. If the model holds exactly, what is $\mathrm{err}$ for the next step, and why is it good that this is less than 1? What changes in the formula if a program controls the error per unit step, $\mathrm{err}/h$, instead of the error per step?
:::

::: exercise exr:osm-rooted-trees {level=4 source=butcher1963}
A rooted tree is a tree with one vertex marked as the root. For a tree $\mathsf t$ with $\lvert \mathsf t \rvert$ vertices, define the density $\gamma(\mathsf t)$ by $\gamma(\bullet) = 1$ and $\gamma(\mathsf t) = \lvert \mathsf t \rvert \, \gamma(\mathsf t_1) \cdots \gamma(\mathsf t_m)$, where $\mathsf t_1, \dots, \mathsf t_m$ are the subtrees above the root. Butcher's theorem says that the method has order $p$ if and only if $\Phi(\mathsf t) = 1/\gamma(\mathsf t)$ for every tree with at most $p$ vertices, with an elementary weight $\Phi(\mathsf t)$ built from $b$ and $A$.

1. Draw the 8 rooted trees with at most 4 vertices and compute their densities.
2. Find the rule that builds $\Phi(\mathsf t)$, and check that the eight equations are @eq:osm-order-conditions.
3. Count the trees with 5 vertices.
:::

::: exercise exr:osm-dormand-prince {level=4 source=dormand1980}
Verify with exact rational arithmetic that the weights $b$ of @eq:osm-dopri satisfy the eight conditions of @eq:osm-order-conditions, and that $\hat b$ does too. Then read how Dormand and Prince chose the coefficients, and explain why their pair is designed for local extrapolation, unlike the older pair of Fehlberg.
:::

## Talk about it

- Euler's method on the pendulum adds energy, and so it is wrong in a qualitative way, even though its error is $O(h)$. Find another problem where a first order method gives a qualitatively wrong picture.
- A user asks for $\mathrm{tol} = 10^{-6}$ and expects six correct digits in the answer. Explain to the user what the tolerance controls and what it does not.
- When would you choose a Taylor method computed by automatic differentiation over a Runge-Kutta pair?
- Small project: write a program that plots the step sizes of `DoPri` on the Kepler problem with eccentricities $0.5$, $0.9$ and $0.99$, and relate the smallest step to the distance at the perihelion.
