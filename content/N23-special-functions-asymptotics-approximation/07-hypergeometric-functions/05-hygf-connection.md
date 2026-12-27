---
title: From 0 to 1 and to infinity
---

## The connection between 0 and 1

At $z = 0.99$ the series of $F$ converges, but it needs hundreds of terms. Near 1 we would like to have a series in $1 - z$. The equation gives one. In this section we again write $D = \mathbb{C} \setminus \big( (-\infty, 0] \cup [1, \infty) \big)$. If $z \in D$, then $1 - z \in D$.

With the variable $v = 1 - z$ the equation @eq:hygf-ode keeps its form. The parameters $a$ and $b$ stay, and $c$ becomes $c' = a + b - c + 1$. So @prop:hygf-ode gives two solutions with a simple behavior at 1:
$$ \begin{aligned} G_1(z) &= F(a, b; a + b - c + 1; 1 - z) , \\ G_2(z) &= (1 - z)^{c - a - b} F(c - a, c - b; c - a - b + 1; 1 - z) . \end{aligned} $$ {#eq:hygf-solutions-one}
@fig:hygf-connection shows the four solutions for one choice of the parameters. The space of solutions has dimension 2, so $F$ is a combination of $G_1$ and $G_2$. A formula that writes a solution belonging to one singular point as a combination of solutions belonging to another one is a **connection formula**.

::: figure fig:hygf-connection {fig=n23-hygf-connection width=1}
Solutions of @eq:hygf-ode on $(0, 1)$ for $a = \frac13$, $b = \frac14$, $c = \frac56$. Left: the two solutions with a simple behavior at 0, $F$ and $z^{1/6} F(\frac12, \frac{5}{12}; \frac76; z)$. Right: $G_1$ and $G_2$, with a simple behavior at 1. The thick curve $F$ is in both pictures, and it is $C_1 G_1 + C_2 G_2$ with $C_1 = 1.5104$ and $C_2 = -0.5697$.
:::

::: theorem thm:hygf-connection-one (Connection between 0 and 1) {lean="none: Mathlib has no connection formulas"}
Let $c \notin \{0, -1, -2, \dots\}$ and $c - a - b \notin \mathbb{Z}$. For $z \in D$,
$$ F(a, b; c; z) = C_1 \, F(a, b; a + b - c + 1; 1 - z) + C_2 \, (1 - z)^{c - a - b} F(c - a, c - b; c - a - b + 1; 1 - z) $$ {#eq:hygf-connection-one}
with
$$ C_1 = \frac{\Gamma(c) \, \Gamma(c - a - b)}{\Gamma(c - a) \, \Gamma(c - b)} , \qquad C_2 = \frac{\Gamma(c) \, \Gamma(a + b - c)}{\Gamma(a) \, \Gamma(b)} . $$ {#eq:hygf-connection-coefficients}
:::

::: proof
The coefficients exist by the dimension. We find $C_1$ from the limit at 1 if $\operatorname{Re}(c - a - b) > 0$, and $C_2$ from the growth at 1 if $\operatorname{Re}(c - a - b) < 0$. Then the identity theorem extends both results.

*Existence.* Since $c' = a + b - c + 1$ is not an integer, $G_1$ and $G_2$ form a basis of the solutions on $D$ (part 3 of @prop:hygf-ode, with $1 - z$ in place of $z$). So there are unique numbers $A_1$ and $A_2$ with $F = A_1 G_1 + A_2 G_2$.

*The case $\operatorname{Re}(c - a - b) > 0$.* We let $z \to 1$ along $(0, 1)$. Then $G_1(z) \to 1$ and $G_2(z) \to 0$, and $F(a, b; c; z)$ tends to the value of @thm:hygf-gauss. So $A_1 = C_1$.

*The case $\operatorname{Re}(c - a - b) < 0$.* We multiply by $(1 - z)^{a + b - c}$, which tends to 0. Then the term with $G_1$ tends to 0, the term with $G_2$ tends to $A_2$, and the left side tends to $C_2$ by @eq:hygf-growth-one. So $A_2 = C_2$.

*All parameters.* We fix $a$, $b$ and a point $z_0 \in D$. Let $\Omega$ be the set of all $c$ that the theorem allows. It is the plane without a discrete set, so it is connected. For $c \in \Omega$ the numbers $A_1(c)$ and $A_2(c)$ solve the two linear equations
$$ A_1 G_1(z_0) + A_2 G_2(z_0) = F(a, b; c; z_0) , \qquad A_1 G_1'(z_0) + A_2 G_2'(z_0) = F'(a, b; c; z_0) . $$
The determinant is not 0. Otherwise some combination of $G_1$ and $G_2$, not both coefficients 0, vanishes at $z_0$ together with its derivative, and it is 0 on $D$ by the proof of @prop:hygf-ode. The values of the functions at $z_0$ are holomorphic in $c$ by @thm:hygf-continuation. The derivatives are holomorphic in $c$ too, because $z F' = a F(a + 1) - a F$ by @eq:hygf-neighbors. So $A_1$ and $A_2$ are holomorphic on $\Omega$. The functions $C_1$ and $C_2$ of $c$ are also holomorphic on $\Omega$. We know $A_1 = C_1$ on the part of $\Omega$ in a half-plane and $A_2 = C_2$ on the part in another half-plane. By the identity theorem both equations hold on $\Omega$.
:::

If $a$ or $b$ is in $\{0, -1, -2, \dots\}$, then $C_2 = 0$, as it must be for a polynomial.

::: example ex:hygf-arcsin-connection (The two angles of a triangle)
For $a = b = \frac12$ and $c = \frac32$ the coefficients are $C_1 = \frac{\Gamma(3/2) \Gamma(1/2)}{\Gamma(1)^2} = \frac\pi2$ and $C_2 = \frac{\Gamma(3/2) \Gamma(-1/2)}{\Gamma(1/2)^2} = -1$. Here $G_1 = F(\frac12, \frac12; \frac12; 1 - z) = z^{-1/2}$. Euler's transformation gives
$$ G_2 = (1 - z)^{1/2} F \big( 1, 1; \tfrac32; 1 - z \big) = (1 - z)^{1/2} z^{-1/2} F \big( \tfrac12, \tfrac12; \tfrac32; 1 - z \big) = z^{-1/2} \arcsin \sqrt{1 - z} . $$
We multiply by $\sqrt z$ and get $\arcsin \sqrt z = \frac\pi2 - \arcsin \sqrt{1 - z}$. For $z = \sin^2 \alpha$ this says that the two acute angles of a right triangle have the sum $\frac\pi2$.
:::

## The point at infinity

::: theorem thm:hygf-connection-infinity (Connection between 0 and infinity) {lean="none: Mathlib has no connection formulas"}
Let $c \notin \{0, -1, -2, \dots\}$ and $a - b \notin \mathbb{Z}$. For $z \in \mathbb{C} \setminus [0, \infty)$,
$$ \begin{aligned} F(a, b; c; z) = {} & \frac{\Gamma(c) \, \Gamma(b - a)}{\Gamma(b) \, \Gamma(c - a)} \, (-z)^{-a} \, F \Big( a, a - c + 1; a - b + 1; \frac1z \Big) \\ & + \frac{\Gamma(c) \, \Gamma(a - b)}{\Gamma(a) \, \Gamma(c - b)} \, (-z)^{-b} \, F \Big( b, b - c + 1; b - a + 1; \frac1z \Big) . \end{aligned} $$ {#eq:hygf-connection-infinity}
:::

::: proof
Let $w = \frac{z}{z - 1}$ and $u = 1 - w = \frac{1}{1 - z}$. For $z \notin [0, \infty)$ we have $w \in D$, since $w \in (-\infty, 0]$ would give $z \in [0, 1)$. We use Pfaff's transformation and then @thm:hygf-connection-one with the parameters $a$, $c - b$, $c$ at $w$. The condition there is $c - a - (c - b) = b - a \notin \mathbb{Z}$. The result is
$$ \begin{aligned} F(a, b; c; z) = {} & \frac{\Gamma(c) \, \Gamma(b - a)}{\Gamma(b) \, \Gamma(c - a)} \, (1 - z)^{-a} F(a, c - b; a - b + 1; u) \\ & + \frac{\Gamma(c) \, \Gamma(a - b)}{\Gamma(a) \, \Gamma(c - b)} \, (1 - z)^{-b} F(b, c - a; b - a + 1; u) . \end{aligned} $$ {#eq:hygf-connection-pfaff}
Now we apply Pfaff's transformation to the function of $u$ in the first line. We have $\frac{u}{u - 1} = \frac1z$ and $1 - u = \frac{-z}{1 - z}$, so
$$ F(a, c - b; a - b + 1; u) = (1 - u)^{-a} F \Big( a, a - c + 1; a - b + 1; \frac1z \Big) . $$
The function $\operatorname{Log}(1 - z) + \operatorname{Log} \frac{-z}{1 - z} - \operatorname{Log}(-z)$ is holomorphic on $\mathbb{C} \setminus [0, \infty)$ and is 0 for $z < 0$. So it is 0, and $(1 - z)^{-a} (1 - u)^{-a} = (-z)^{-a}$. This is the first line of @eq:hygf-connection-infinity. The second line follows if we exchange $a$ and $b$.
:::

The formula @eq:hygf-connection-pfaff is useful by itself: its variable is $\frac{1}{1 - z}$. For $a = b$ both formulas have a limit that contains a logarithm. This is the reason for the factor $\ln u$ in @ex:hygf-far-left.

::: example ex:hygf-arctan (The inverse tangent)
The series of $\arctan x$ gives $\arctan x = x \, F(\frac12, 1; \frac32; -x^2)$. For $x > 0$ the coefficients in @eq:hygf-connection-infinity are $\frac\pi2$ and $-1$. The first function on the right is $F(\frac12, 0; \frac12; -x^{-2}) = 1$. So the theorem says $\arctan x = \frac\pi2 - \frac1x F(\frac12, 1; \frac32; -\frac{1}{x^2}) = \frac\pi2 - \arctan \frac1x$.
:::

## The logarithmic case

If $c = a + b$, then the two solutions $G_1$ and $G_2$ are equal, and the coefficients $C_1$ and $C_2$ are infinite. The formula has a limit in spite of this.

::: proposition prop:hygf-logarithm (The logarithmic case) {lean="none: Mathlib has no connection formulas"}
Let none of $a$, $b$, $a + b$ be in $\{0, -1, -2, \dots\}$. For $z \in D$ with $|1 - z| < 1$,
$$ F(a, b; a + b; z) = \frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} \sum_{n=0}^{\infty} \frac{(a)_n (b)_n}{(n!)^2} \big( d_n - \operatorname{Log}(1 - z) \big) (1 - z)^n , $$ {#eq:hygf-logarithm}
where $d_n = 2 \psi(n + 1) - \psi(a + n) - \psi(b + n)$. In particular there is a constant $C$, which depends only on $a$ and $b$, such that for $\frac12 \le x < 1$
$$ F(a, b; a + b; x) = -\frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} \big( \ln(1 - x) + \psi(a) + \psi(b) + 2 \gamma \big) + R(x) , \quad |R(x)| \le C (1 - x) |\ln(1 - x)| . $$ {#eq:hygf-logarithm-leading}
:::

::: proof
We take $c = a + b + \varepsilon$ in @thm:hygf-connection-one and let $\varepsilon \to 0$. The two infinite terms combine to a difference quotient.

*The sum for $\varepsilon \ne 0$.* Let $s = 1 - z$. We choose $\rho$ with $0 < \rho < 1$ so small that $a + \varepsilon$, $b + \varepsilon$ and $a + b + \varepsilon$ are not in $\{0, -1, -2, \dots\}$ for $|\varepsilon| \le \rho$. The reflection formula gives
$$ \frac{\Gamma(\varepsilon)}{(1 - \varepsilon)_n} = \frac{\Gamma(\varepsilon) \Gamma(1 - \varepsilon)}{\Gamma(n + 1 - \varepsilon)} = \frac{\pi}{\sin \pi \varepsilon} \cdot \frac{1}{\Gamma(n + 1 - \varepsilon)} , \qquad \frac{\Gamma(-\varepsilon)}{(1 + \varepsilon)_n} = -\frac{\pi}{\sin \pi \varepsilon} \cdot \frac{1}{\Gamma(n + 1 + \varepsilon)} . $$
We put these into the two series in @eq:hygf-connection-one and write all Pochhammer symbols with $\Gamma$. For $0 < |\varepsilon| \le \rho$ this gives
$$ F(a, b; a + b + \varepsilon; z) = \frac{\Gamma(a + b + \varepsilon)}{\Gamma(a) \Gamma(b) \Gamma(a + \varepsilon) \Gamma(b + \varepsilon)} \cdot \frac{\pi}{\sin \pi \varepsilon} \, S(\varepsilon) , \qquad S(\varepsilon) = \sum_{n=0}^{\infty} \frac{h_n(\varepsilon)}{n!} \, s^n , $$
$$ h_n(\varepsilon) = \frac{\Gamma(a + n) \, \Gamma(b + n)}{\Gamma(n + 1 - \varepsilon)} - s^{\varepsilon} \, \frac{\Gamma(a + \varepsilon + n) \, \Gamma(b + \varepsilon + n)}{\Gamma(n + 1 + \varepsilon)} . $$

*The series $S$ is holomorphic.* For $|\varepsilon| \le \rho$ we have $|(a + \varepsilon)_n| \le (|a| + \rho)_n$ and $|(1 \pm \varepsilon)_n| \ge (1 - \rho)_n$. So there is a constant $C'$ with
$$ \frac{|h_n(\varepsilon)|}{n!} \, |s|^n \le C' \, \frac{(|a| + \rho)_n (|b| + \rho)_n}{(1 - \rho)_n \, n!} \, |s|^n . $$
The sum of these bounds converges, because $|s| < 1$. By @thm:cif-weierstrass, $S$ is holomorphic for $|\varepsilon| < \rho$, and we can differentiate each term.

*The limit.* We have $h_n(0) = 0$, so $S(0) = 0$. The logarithmic derivative of $\Gamma$ is $\psi$, and this gives
$$ h_n'(0) = \frac{\Gamma(a + n) \Gamma(b + n)}{n!} \big( \psi(n + 1) - \operatorname{Log} s - \psi(a + n) - \psi(b + n) + \psi(n + 1) \big) . $$
As $\varepsilon \to 0$ we have $\frac{\pi}{\sin \pi \varepsilon} S(\varepsilon) \to S'(0) = \sum_n \frac{h_n'(0)}{n!} s^n$. By @thm:hygf-continuation the left side tends to $F(a, b; a + b; z)$. This is @eq:hygf-logarithm.

*The error.* The term $n = 0$ is the main term in @eq:hygf-logarithm-leading, since $\psi(1) = -\gamma$. Let $\frac12 \le x < 1$ and $s = 1 - x \le \frac12$. Then $|\ln s| \ge \ln 2$, so $|d_n - \ln s| \le \big( \frac{|d_n|}{\ln 2} + 1 \big) |\ln s|$. From $\psi(w + 1) = \psi(w) + \frac1w$ we see that $|d_n| \le C'' (n + 1)$. So the terms with $n \ge 1$ have a sum of absolute value at most
$$ s \, |\ln s| \, \bigg| \frac{\Gamma(a + b)}{\Gamma(a) \Gamma(b)} \bigg| \sum_{n=1}^{\infty} \frac{|(a)_n (b)_n|}{(n!)^2} \Big( \frac{C'' (n + 1)}{\ln 2} + 1 \Big) 2^{1-n} , $$
and this series converges.
:::

For $a = b = \frac12$ we have $\frac{\Gamma(1)}{\Gamma(1/2)^2} = \frac1\pi$ and $\psi(\frac12) = -\gamma - 2 \ln 2$. With $x = k^2$ and $k' = \sqrt{1 - k^2}$ the terms $n = 0$ and $n = 1$ give
$$ K(k) = \ln \frac{4}{k'} + \frac{k'^2}{4} \Big( \ln \frac{4}{k'} - 1 \Big) + O \big( k'^4 |\ln k'| \big) \qquad (k \to 1^-) . $$ {#eq:hygf-k-logarithm}
@fig:hygf-logarithm compares $K$ with the first term.

::: figure fig:hygf-logarithm {fig=n23-hygf-logarithm width=0.85}
The function $K(k)$ (thick), the first term $\ln \frac{4}{k'}$, and the sum of six terms of the series @eq:hygf-k-series. The scale on the horizontal axis is $-\log_{10}(1 - k)$, so $k$ goes from $0.5$ to $0.99999$. In this scale $K$ is almost a line for $k$ near 1.
:::

::: example ex:hygf-k-near-one (The integral K near 1)
Let $k = 0.999$. Then $k'^2 = 0.001999$, and $\ln \frac{4}{k'} = 4.4938485$. The value is $K(0.999) = 4.4955964$, so the first term has the error $-0.00175$. With the second term the error is $-1.9 \cdot 10^{-6}$. The series in $k^2$ needs more than 5000 terms for the same accuracy.

For the pendulum of @sec:hygf-opening, $k' = \cos \frac{\theta_0}{2}$. At $\theta_0 = 175^\circ$ the first term gives $T/T_0 \approx \frac2\pi \ln \frac{4}{k'} = 2.8766$, and the value is $2.8777$. At $179^\circ$ the period is $3.9 \, T_0$. The period tends to infinity as the amplitude approaches $180^\circ$, but only like a logarithm. @fig:hygf-logarithm shows this growth.
:::

If $c - a - b$ is an integer other than 0, the same method works. The result has a finite number of additional terms, and then a series with a logarithm.

::: check chk:hygf-connection
1. The integral $\int_0^{\pi/2} \sqrt{1 - k^2 \sin^2 \varphi} \, d\varphi$ is $\frac\pi2 F(-\frac12, \frac12; 1; k^2)$. What is its value at $k = 1$ by Gauss's theorem, and does @thm:hygf-connection-one apply?
2. How does $F(\frac13, 1; 2; -x)$ behave as $x \to \infty$? Give the leading term.
3. Find the constant term of $F(1, 1; 2; x) + \ln(1 - x)$ as $x \to 1^-$ from @eq:hygf-logarithm-leading, and compare with the closed form.
:::
