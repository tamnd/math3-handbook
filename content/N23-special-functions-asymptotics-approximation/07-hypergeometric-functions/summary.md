---
title: Summary
---

- A series is hypergeometric if the quotient of two neighboring terms is a rational function of $n$. The quotient $\frac{(n + a)(n + b)}{(n + c)(n + 1)} z$ belongs to $F(a, b; c; z)$ (@def:hygf-gauss). The logarithm, the inverse sine, all powers and the elliptic integral $K$ are cases.
- For $\operatorname{Re} c > \operatorname{Re} b > 0$ the function is Euler's integral (@thm:hygf-euler-integral). For all $a$, $b$ and all $c \notin \{0, -1, -2, \dots\}$ it has a continuation to $\mathbb{C} \setminus [1, \infty)$, which is holomorphic in the parameters too (@thm:hygf-continuation). So an identity that holds for an open set of parameters holds for all parameters.
- If $\operatorname{Re}(c - a - b) > 0$, then $F(a, b; c; 1) = \frac{\Gamma(c) \Gamma(c - a - b)}{\Gamma(c - a) \Gamma(c - b)}$ (@thm:hygf-gauss). For $a = -n$ this is Vandermonde's sum $\frac{(c - b)_n}{(c)_n}$ (@cor:hygf-vandermonde).
- The transformations of Pfaff and Euler are $F(a, b; c; z) = (1 - z)^{-a} F(a, c - b; c; \frac{z}{z - 1}) = (1 - z)^{c-a-b} F(c - a, c - b; c; z)$ (@thm:hygf-pfaff-euler).
- $F$ solves $z(1 - z) w'' + (c - (a + b + 1) z) w' - ab w = 0$, and $z^{1-c} F(a - c + 1, b - c + 1; 2 - c; z)$ is a second solution (@prop:hygf-ode). Any two neighbors of $F$ have a linear relation with $F$ (@prop:hygf-contiguous).
- If $c - a - b$ is not an integer, $F$ is a combination of the two solutions with a simple behavior at 1 (@thm:hygf-connection-one). If $a - b$ is not an integer, there is a formula of the same kind at $\infty$ (@thm:hygf-connection-infinity). For $c = a + b$ a logarithm appears (@prop:hygf-logarithm), and $K(k) = \ln \frac{4}{k'} + o(1)$ as $k \to 1^-$.
- A quadratic transformation connects $\frac{4z}{(1 + z)^2}$ and $z^2$ for $c = 2b$ (@thm:hygf-quadratic). For $K$ it is Landen's transformation, and it gives $K(k) = \frac{\pi}{2 M(1, k')}$ (@cor:hygf-landen). With theta functions, $K(k) = \frac\pi2 \vartheta_3(q)^2$ for $k = \vartheta_2(q)^2/\vartheta_3(q)^2$ (@prop:hygf-theta).
- The confluent functions $M$ and $U$ (@def:hygf-confluent) solve $z w'' + (c - z) w' - a w = 0$, and $M(a, c, z) = e^z M(c - a, c, -z)$ (@prop:hygf-kummer). Watson's lemma also holds with a complex exponent (@lem:hygf-watson). It gives $U \sim z^{-a} \sum \frac{(a)_n (a - c + 1)_n}{n!} (-z)^{-n}$ for $\operatorname{Re} a > 0$ and $|\arg z| \le \frac{3\pi}2 - \delta$, and $M \sim \frac{\Gamma(c)}{\Gamma(a)} e^z z^{a-c}(1 + \cdots)$ in the right half-plane (@thm:hygf-confluent-asymptotic).
- $\frac{\Gamma(a) \Gamma(b)}{\Gamma(c)} F(a, b; c; z)$ is the integral of $\frac{\Gamma(a + s) \Gamma(b + s) \Gamma(-s)}{\Gamma(c + s)} (-z)^s$ over a path that separates the poles, divided by $2\pi i$ (@thm:hygf-barnes). The integral of a product of four gamma functions has a closed form (@thm:hygf-barnes-lemma).
- The series ${}_pF_q$ has $p$ parameters above and $q$ below (@def:hygf-general). The sum of Pfaff and Saalschütz evaluates a finite ${}_3F_2$ at 1 if the lower parameters add up to 1 plus the sum of the upper ones (@thm:hygf-saalschutz).
- For the computation take, of the six arguments $z$, $1 - z$, $\frac1z$, $\frac{z}{z - 1}$, $\frac{1}{1 - z}$, $1 - \frac1z$, the one with the least absolute value (@alg:hygf-choice). Near $e^{\pm i\pi/3}$ none of them is small. If a parameter difference is almost an integer, digits are lost (@pit:hygf-near-integer).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K(k)$ | the complete elliptic integral of the first kind with the modulus $k$ | @sec:hygf-opening |
| $T_0$ | the period of small swings of a pendulum | @sec:hygf-opening |
| $F(a, b; c; z)$ | the hypergeometric function and its continuation to $\mathbb{C} \setminus [1, \infty)$ | @sec:hygf-series |
| $u_n$ | the coefficient of $z^n$ in a hypergeometric series | @sec:hygf-series |
| $\theta$ | the operator $z \frac{d}{dz}$ | @sec:hygf-ode |
| $D$ | the plane without $(-\infty, 0]$ and $[1, \infty)$ | @sec:hygf-ode |
| $F(a + 1)$ | the function $F$ with one changed parameter, here $a + 1$ for $a$ | @sec:hygf-ode |
| $G_1$, $G_2$ | the two solutions with a simple behavior at 1 | @sec:hygf-connection |
| $C_1$, $C_2$ | the coefficients of $G_1$ and $G_2$ in $F$ | @sec:hygf-connection |
| $k'$ | the number $\sqrt{1 - k^2}$ | @sec:hygf-connection |
| $M(\alpha, \beta)$ | the arithmetic-geometric mean of two positive numbers | @sec:hygf-quadratic |
| $\vartheta_2$, $\vartheta_3$, $\vartheta_4$ | the theta functions of $q$ | @sec:hygf-quadratic |
| $M(a, c, z)$ | Kummer's confluent function, with three arguments | @sec:hygf-confluent |
| $U(a, c, z)$ | Tricomi's confluent function | @sec:hygf-confluent |
| $\Phi(s)$ | the product of gamma functions and a power under the integral of Barnes | @sec:hygf-barnes |
| $L$ | a path from $-i\infty$ to $i\infty$ that separates the poles of $\Phi$ | @sec:hygf-barnes |
| ${}_pF_q$ | the generalized hypergeometric series | @sec:hygf-saalschutz |
