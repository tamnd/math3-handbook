---
title: The series, an integral, and the value at 1
---

## The definition

::: definition def:hygf-gauss (The hypergeometric function) {lean="none: Mathlib has the function as ordinaryHypergeometric; the tie comes with the Lean file of the volume"}
Let $a, b, c \in \mathbb{C}$, and let $c$ not be in $\{0, -1, -2, \dots\}$. For $|z| < 1$ the **hypergeometric function** with the parameters $a$, $b$, $c$ is
$$ F(a, b; c; z) = \sum_{n=0}^{\infty} \frac{(a)_n (b)_n}{(c)_n \, n!} \, z^n = 1 + \frac{ab}{c} \, z + \frac{a (a + 1) \, b (b + 1)}{c (c + 1) \cdot 2} \, z^2 + \cdots . $$ {#eq:hygf-gauss}
:::

The condition on $c$ says that no denominator is 0. Many books write ${}_2F_1$ in place of $F$, for two parameters above and one below. Let $u_n$ be the coefficient of $z^n$. The quotient $\frac{u_{n+1}}{u_n} = \frac{(n + a)(n + b)}{(n + c)(n + 1)}$ tends to 1. So the radius of convergence is 1, with one exception. If $a$ or $b$ is one of the numbers $0, -1, -2, \dots$, then $u_n = 0$ from some $n$ on, and $F$ is a polynomial in $z$. For example,
$$ F(-2, b; c; z) = 1 - \frac{2b}{c} \, z + \frac{b (b + 1)}{c (c + 1)} \, z^2 . $$

The size of $u_n$ follows from $(a)_n = \Gamma(a + n)/\Gamma(a)$ and @cor:eums-ratio: if neither $a$ nor $b$ is in $\{0, -1, -2, \dots\}$, then
$$ u_n = \frac{\Gamma(c)}{\Gamma(a) \Gamma(b)} \cdot \frac{\Gamma(a + n) \, \Gamma(b + n)}{\Gamma(c + n) \, \Gamma(1 + n)} = \frac{\Gamma(c)}{\Gamma(a) \Gamma(b)} \, n^{a + b - c - 1} \Big( 1 + O \Big( \frac1n \Big) \Big) . $$ {#eq:hygf-coefficient-size}

The functions of @sec:hygf-opening are
$$ \begin{aligned} \operatorname{Log}(1 + z) &= z \, F(1, 1; 2; -z) , & \arcsin z &= z \, F \big( \tfrac12, \tfrac12; \tfrac32; z^2 \big) , \\ (1 - z)^{-a} &= F(a, b; b; z) , & K(k) &= \tfrac\pi2 \, F \big( \tfrac12, \tfrac12; 1; k^2 \big) . \end{aligned} $$ {#eq:hygf-members}
@fig:hygf-members shows these and two more on the interval $(-1, 1)$.

::: figure fig:hygf-members {fig=n23-hygf-members width=1}
Six functions $F(a, b; c; x)$ for $-1 < x < 1$. Left: the parameters $(1, b; b)$, $(1, 1; 2)$ and $(\frac12, \frac12; 1)$. These functions tend to infinity at 1, the first like a power and the other two like a logarithm. Right: $(\frac12, \frac12; \frac32)$, $(-\frac12, b; b)$ and the polynomial $(-2, 3; 1)$. They have a limit at 1.
:::

::: example ex:hygf-arcsin (A value of the inverse sine)
From @eq:hygf-members with $z = \frac12$ we get $F(\frac12, \frac12; \frac32; \frac14) = 2 \arcsin \frac12 = \frac\pi3$. The series is
$$ \frac\pi3 = 1 + \frac{1}{24} + \frac{3}{640} + \frac{5}{7168} + \cdots . $$
These four terms give $1.0470517$, and $\frac\pi3 = 1.0471976$.
:::

## Euler's integral

::: theorem thm:hygf-euler-integral (Euler's integral) {lean="none: Mathlib has the Beta integral, but not this integral"}
Let $\operatorname{Re} c > \operatorname{Re} b > 0$ and $a \in \mathbb{C}$. The function
$$ E(z) = \frac{\Gamma(c)}{\Gamma(b) \, \Gamma(c - b)} \int_0^1 t^{b-1} (1 - t)^{c-b-1} (1 - zt)^{-a} \, dt $$ {#eq:hygf-euler-integral}
is holomorphic on $\mathbb{C} \setminus [1, \infty)$, and $E(z) = F(a, b; c; z)$ for $|z| < 1$.
:::

::: proof
*The integrand.* The power of $1 - zt$ is the principal value. We need that $1 - zt$ is never in $(-\infty, 0]$. If $1 - zt = -r$ with $r \ge 0$ and $0 \le t \le 1$, then $t > 0$ and $z = \frac{1 + r}{t} \ge 1$, and these $z$ are excluded.

*The integral is holomorphic.* Let $K$ be a compact subset of $\mathbb{C} \setminus [1, \infty)$. The set of all $1 - zt$ with $z \in K$ and $0 \le t \le 1$ is a compact subset of the slit plane. So $|(1 - zt)^{-a}| \le C_K$ with a constant $C_K$. The absolute value of the integrand is at most $C_K \, t^{\operatorname{Re} b - 1} (1 - t)^{\operatorname{Re}(c - b) - 1}$, and this function is integrable. By @lem:gmfn-parameter, $E$ is holomorphic.

*The series.* Let $|z| < 1$. By @prop:cps-binomial, $(1 - zt)^{-a} = \sum_n \frac{(a)_n}{n!} z^n t^n$, and the series converges uniformly for $0 \le t \le 1$. We multiply it by the integrable function $t^{b-1} (1 - t)^{c-b-1}$ and integrate each term. By @prop:gz-beta-gamma,
$$ \frac{\Gamma(c)}{\Gamma(b) \Gamma(c - b)} \int_0^1 t^{b + n - 1} (1 - t)^{c - b - 1} \, dt = \frac{\Gamma(c)}{\Gamma(b)} \cdot \frac{\Gamma(b + n)}{\Gamma(c + n)} = \frac{(b)_n}{(c)_n} . $$
So the coefficient of $z^n$ is $\frac{(a)_n (b)_n}{(c)_n \, n!}$.
:::

The integral makes sense far outside the disc of convergence. For example,
$$ F(1, 1; 2; z) = \int_0^1 \frac{dt}{1 - zt} = -\frac{\operatorname{Log}(1 - z)}{z} , \qquad F(1, 1; 2; -9) = \frac{\ln 10}{9} . $$
The half-line $[1, \infty)$ is a true obstacle here. Above and below a point $x > 1$ the values of $\operatorname{Log}(1 - z)$ have limits that differ by $2 \pi i$.

## The continuation

The hypothesis $\operatorname{Re} c > \operatorname{Re} b > 0$ belongs to the integral, not to the function. Two relations between neighboring parameters remove it.

::: theorem thm:hygf-continuation (Continuation to the plane with a cut) {lean="none: Mathlib has the function only as the sum of its series"}
Let $a, b, c \in \mathbb{C}$ with $c \notin \{0, -1, -2, \dots\}$.

1. The function $F(a, b; c; z)$ has exactly one holomorphic continuation from the disc $|z| < 1$ to $\mathbb{C} \setminus [1, \infty)$. We write $F(a, b; c; z)$ for the continuation too.
2. Fix $z \in \mathbb{C} \setminus [1, \infty)$, and let the parameters be holomorphic functions $a(s)$, $b(s)$, $c(s)$ of $s$ in an open set, with $c(s) \notin \{0, -1, -2, \dots\}$. Then $F(a(s), b(s); c(s); z)$ is a holomorphic function of $s$. In particular $F(a, b; c; z)$ is holomorphic in each parameter.
:::

::: proof
There is at most one continuation by the identity theorem (@thm:cif-identity), since the domain is connected. For its existence we start with Euler's integral and enlarge the set of parameters in two steps.

*Two relations.* For $|z| < 1$,
$$ F(a, b; c; z) = F(a, b; c + 1; z) + \frac{ab}{c (c + 1)} \, z \, F(a + 1, b + 1; c + 2; z) , $$ {#eq:hygf-raise-c}
$$ F(a, b; c; z) = F(a, b + 1; c + 1; z) - \frac{a (c - b)}{c (c + 1)} \, z \, F(a + 1, b + 1; c + 2; z) . $$ {#eq:hygf-raise-b}
We compare the coefficients of $z^n$. For $n = 0$ both sides are 1. Let $n \ge 1$. The last term of @eq:hygf-raise-c has the coefficient $\frac{(a)_n (b)_n}{(n - 1)! \, (c)_{n+1}}$. The difference of the first two has the same coefficient, because
$$ \frac{1}{(c)_n} - \frac{1}{(c + 1)_n} = \frac{(c + n) - c}{(c)_{n+1}} = \frac{n}{(c)_{n+1}} . $$
For @eq:hygf-raise-b we use
$$ \frac{(b)_n}{(c)_n} - \frac{(b + 1)_n}{(c + 1)_n} = \frac{(b + 1)_{n-1}}{(c + 1)_{n-1}} \Big( \frac bc - \frac{b + n}{c + n} \Big) = -\frac{(c - b) \, n}{c} \cdot \frac{(b + 1)_{n-1}}{(c + 1)_n} , $$
and multiply by $\frac{(a)_n}{n!}$.

*The start.* Let $\operatorname{Re} b > 0$ and $\operatorname{Re}(c - b) > 0$. Then $E(z)$ is the continuation. For fixed $z$ and parameters that depend on $s$, the integral in @eq:hygf-euler-integral is holomorphic in $s$ by @lem:gmfn-parameter. The gamma factors are holomorphic too, because $1/\Gamma$ is entire.

*First step: small $c$.* We show both claims for $\operatorname{Re} b > 0$ and $\operatorname{Re}(c - b) > -n$, by induction on $n$. The case $n = 0$ is the start. In the step from $n$ to $n + 1$ we look at the two functions on the right of @eq:hygf-raise-c. Their second parameters $b$ and $b + 1$ have positive real parts, and in both functions $c - b + 1$ is in place of $c - b$. Also $c + 1$ and $c + 2$ are not in $\{0, -1, -2, \dots\}$. So the right side has a continuation, and it is holomorphic in $s$. The relation carries this over to the left side.

*Second step: small $b$.* We now know the claims for $\operatorname{Re} b > 0$ and all $c$. We show them for $\operatorname{Re} b > -m$ and all $c$, by induction on $m$. Both functions on the right of @eq:hygf-raise-b have $b + 1$ in place of $b$. So the step works in the same way.
:::

@fig:hygf-cut shows the disc and the larger domain. By the identity theorem the two relations hold for the continuations, and $F(a, b; c; z) = F(b, a; c; z)$ holds there too. Part 2 gives a method that we use many times. Suppose that an identity between values of $F$ holds for all parameters in some open set. Then it holds for all parameters for which both sides are defined. For the proof we apply the identity theorem to one parameter after the other.

::: figure fig:hygf-cut {fig=n23-hygf-cut width=0.7}
The series converges in the disc $|z| < 1$. The continuation is holomorphic in the plane without the cut $[1, \infty)$ (thick line). For $z$ outside the disc, the points $zt$ with $0 \le t \le 1$ form a segment from 0 to $z$. It does not meet the cut, so $1 - zt$ is never in $(-\infty, 0]$.
:::

## The value at 1

::: theorem thm:hygf-gauss (Gauss's theorem) {lean="none: Mathlib does not have this sum"}
Let $c \notin \{0, -1, -2, \dots\}$ and $\operatorname{Re}(c - a - b) > 0$. Then the series @eq:hygf-gauss converges absolutely for $|z| \le 1$, its sum is continuous on this closed disc, and
$$ F(a, b; c; 1) = \frac{\Gamma(c) \, \Gamma(c - a - b)}{\Gamma(c - a) \, \Gamma(c - b)} . $$ {#eq:hygf-value-one}
:::

If $c - a$ or $c - b$ is a pole of $\Gamma$, the right side is 0.

::: proof
We compare the sum for $c$ with the sum for $c + 1$. Then we repeat this step, and the infinite product that arises is known.

*Convergence.* If $a$ or $b$ is in $\{0, -1, -2, \dots\}$, the sum is finite. Otherwise $|u_n| \le C n^{-1 - \operatorname{Re}(c - a - b)}$ by @eq:hygf-coefficient-size. So $\sum |u_n|$ converges. By @thm:weierstrass-m-test the series converges uniformly for $|z| \le 1$, and its sum is continuous there. In all cases $n u_n \to 0$.

*One step.* We fix $a$ and $b$ and write $u_n(c)$ and $S(c) = \sum_n u_n(c)$. The quotient of two terms gives
$$ n u_n - (n + 1) u_{n+1} = u_n \, \frac{n (c + n) - (a + n)(b + n)}{c + n} = u_n \, \frac{(c - a - b) n - ab}{c + n} . $$
The sum of the left side over all $n \ge 0$ is $0$, because $n u_n \to 0$. On the right we use
$$ (c - a - b) \, n - ab = (c - a - b)(c + n) - (c - a)(c - b) , \qquad \frac{u_n(c)}{c + n} = \frac{u_n(c + 1)}{c} . $$
The second formula is $(c)_n (c + n) = c \, (c + 1)_n$. So $0 = (c - a - b) \, S(c) - \frac{(c - a)(c - b)}{c} \, S(c + 1)$, and this is
$$ S(c) = \frac{(c - a)(c - b)}{c \, (c - a - b)} \, S(c + 1) . $$ {#eq:hygf-gauss-step}

*Many steps.* We repeat @eq:hygf-gauss-step $N$ times:
$$ S(c) = S(c + N) \prod_{n=0}^{N-1} \frac{(n + c - a)(n + c - b)}{(n + c)(n + c - a - b)} . $$
The sums $(c - a) + (c - b)$ and $c + (c - a - b)$ are equal, and neither $c$ nor $c - a - b$ is in $\{0, -1, -2, \dots\}$. By @thm:gmfn-rational-product the product tends to the right side of @eq:hygf-value-one.

*The limit of $S(c + N)$ is 1.* Let $\gamma = |a| + |b| + 1$, and let $N$ be so large that $\operatorname{Re} c + N \ge \gamma$. Then $|(c + N)_n| \ge (\gamma)_n$, and so
$$ |u_n(c + N)| \le \frac{(|a|)_n (|b|)_n}{(\gamma)_n \, n!} . $$
The sum of these bounds over $n$ converges by the first part, because $\gamma - |a| - |b| = 1 > 0$. For each $n \ge 1$ we have $u_n(c + N) \to 0$ as $N \to \infty$, and $u_0 = 1$. The bounds do not depend on $N$, so we can take the limit in each term, and $S(c + N) \to 1$.
:::

This is the way of Gauss [@gauss1813b, Sections 17 to 23]. If $\operatorname{Re} c > \operatorname{Re} b > 0$, there is a shorter one: Euler's integral at $z = 1$ is a Beta integral.

::: example ex:hygf-gauss-values (Three values at 1)
1. For $F(\frac12, \frac12; \frac32; 1)$ the theorem gives $\frac{\Gamma(3/2) \, \Gamma(1/2)}{\Gamma(1)^2} = \frac\pi2$. This is $\arcsin 1$.
2. For $F(1, 1; 3; 1)$ it gives $\frac{\Gamma(3) \, \Gamma(1)}{\Gamma(2)^2} = 2$. The terms are $\frac{2}{(n + 1)(n + 2)} = \frac{2}{n + 1} - \frac{2}{n + 2}$, and their sum is 2.
3. For $F(-\frac12, -\frac12; 1; 1)$ it gives $\frac{\Gamma(1) \, \Gamma(2)}{\Gamma(3/2)^2} = \frac4\pi$. We meet this number in @exr:hygf-ellipse.
:::

::: check chk:hygf-series
1. Compute $F(2, 1; 4; 1)$.
2. For which $c$ does the series $F(1, 2; c; z)$ converge absolutely at $z = -1$?
3. Euler's integral does not converge for $b = -\frac12$. Which relation, used once, writes $F(a, -\frac12; 1; z)$ with functions for which it converges?
:::
