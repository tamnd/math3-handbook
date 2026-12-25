---
title: Stable cones are flat in low dimensions
---

Now the stability inequality and the identity of Simons meet. We test the stability of a cone with $\varphi = \lvert A \rvert \rho$, where $\rho$ is a cutoff function that we choose later.

::: proposition prop:scon-cone-inequality (Stability with the curvature as test function) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Let $M \subset \mathbb{R}^n \setminus \{0\}$ be a stable minimal hypersurface with $\lambda M = M$ for all $\lambda > 0$. Then for every Lipschitz function $\rho$ with compact support in $M$

$$ 2 \int_M \frac{\lvert A \rvert^2 \rho^2}{r^2} \le \int_M \lvert A \rvert^2 \, \lvert \nabla \rho \rvert^2 . $$ {#eq:scon-cone-inequality}
:::

::: proof
The function $\lvert A \rvert$ need not be differentiable where $A = 0$. So we take $h = \sqrt{\lvert A \rvert^2 + \delta}$ with $\delta > 0$, a function of class $C^\infty$, and test with $\varphi = h \rho$. Then

$$ \lvert \nabla \varphi \rvert^2 = \lvert \nabla h \rvert^2 \rho^2 + \frac12 \nabla h^2 \cdot \nabla \rho^2 + h^2 \lvert \nabla \rho \rvert^2 . $$

An integration by parts and @thm:scon-simons-identity, with $h^2 = \lvert A \rvert^2 + \delta$, give

$$ \frac12 \int_M \nabla h^2 \cdot \nabla \rho^2 = - \frac12 \int_M \rho^2 \, \Delta \lvert A \rvert^2 = - \int_M \rho^2 \bigl( \lvert \nabla A \rvert^2 - \lvert A \rvert^4 \bigr) . $$

We put this into $\int \lvert A \rvert^2 h^2 \rho^2 \le \int \lvert \nabla \varphi \rvert^2$. Since $\lvert A \rvert^2 h^2 \ge \lvert A \rvert^4$, the terms of order four drop out:

$$ \int_M \bigl( \lvert \nabla A \rvert^2 - \lvert \nabla h \rvert^2 \bigr) \rho^2 \le \int_M h^2 \lvert \nabla \rho \rvert^2 . $$ {#eq:scon-difference}

Now $\lvert \nabla h \rvert^2 = \frac{1}{4 h^2} \bigl\lvert \nabla \lvert A \rvert^2 \bigr\rvert^2$. By @lem:scon-cone-gradient this is at most $\frac{\lvert A \rvert^2}{h^2} \lvert \nabla A \rvert^2 - \frac{2 \lvert A \rvert^4}{h^2 r^2}$. Since $\lvert A \rvert^2 \le h^2$, the bracket in @eq:scon-difference is at least $\frac{2 \lvert A \rvert^4}{h^2 r^2}$. Let $\delta \to 0$. On the left $\frac{\lvert A \rvert^4}{h^2}$ increases to $\lvert A \rvert^2$, and on the right $h^2$ decreases to $\lvert A \rvert^2$ on the compact support of $\rho$.
:::

The curvature on the two sides is the same, so only the function $\rho$ counts. Its best size is a power of $r$.

::: theorem thm:scon-stable-cones (Simons) {lean="none: Mathlib has no second fundamental form of a hypersurface"}
Let $3 \le n \le 7$, let $\Sigma$ be a nonempty compact hypersurface of $S^{n-1}$ without boundary, and let $M = \{ r \sigma : r > 0, \sigma \in \Sigma \}$. If $M$ is a stable minimal hypersurface, then $M = P \setminus \{0\}$ for a hyperplane $P$ through $0$.
:::

::: proof
*The curvature is zero.* We have $\lvert A \rvert^2 = r^{-2} \alpha(\sigma)$ with a continuous function $\alpha \ge 0$ on $\Sigma$. Suppose that $\alpha_0 = \int_\Sigma \alpha > 0$. Let $\psi \in C_c^1(\mathbb{R})$ and

$$ \rho = r^{(5-n)/2} \, \psi(\log r) . $$

With $s = \log r$ the left side of @eq:scon-cone-inequality is $2 \alpha_0 \int \rho^2 r^{n-6} \, dr = 2 \alpha_0 \int \psi^2 \, ds$. On the right $\rho' = r^{(3-n)/2} \bigl( \psi' + \frac{5-n}{2} \psi \bigr)$, and the mixed term $\int \psi \psi' \, ds$ is $0$. After division by $\alpha_0$

$$ 2 \int_{\mathbb{R}} \psi^2 \, ds \le \int_{\mathbb{R}} \psi'^2 + \Bigl( \frac{n-5}{2} \Bigr)^2 \psi^2 \, ds . $$ {#eq:scon-one-variable}

Replace $\psi(s)$ by $\psi(s/L)$, divide by $L$ and let $L \to \infty$. The term with $\psi'$ tends to $0$, so $2 \le \bigl( \frac{n-5}{2} \bigr)^2$. This is $(n - 5)^2 \ge 8$. But $\lvert n - 5 \rvert \le 2$ for $3 \le n \le 7$, a contradiction. So $\alpha_0 = 0$ and $A = 0$ on $M$.

*The cone is one hyperplane.* Since $A = 0$, the normal $\nu$ is constant on each component $M'$ of $M$, say $\nu = a$. The ray through $x \in M'$ is tangent to $M$ at $x$, so $x \cdot a = 0$. Hence $M'$ is contained in $P \setminus \{0\}$, where $P$ is the hyperplane $\{ x \cdot a = 0 \}$. The set $M'$ is open in $P$, because both have the dimension $n - 1$. It is closed in $\mathbb{R}^n \setminus \{0\}$, because $\Sigma$ is compact. The set $P \setminus \{0\}$ is connected since $\dim P = n - 1 \ge 2$. So $M' = P \setminus \{0\}$. Two different hyperplanes through $0$ in $\mathbb{R}^n$ with $n \ge 3$ meet in a line at least, but different components are disjoint. So there is only one component.
:::

The proof works as long as $(n - 5)^2 < 8$, that is, for

$$ 2.17 = 5 - 2\sqrt2 < n < 5 + 2\sqrt2 = 7.83 . $$ {#eq:scon-range}

This is the same number $5 + 2\sqrt2$ as in the test for the cones over products of spheres (@ex:scon-test). There is a reason. On these cones @lem:scon-cone-gradient is an equality, and $\lvert A \rvert$ is a multiple of $r^{-1}$. So the test function of the theorem is the best one, $r^{(3-n)/2}$ with a cutoff.

::: remark rem:scon-two-powers (Two powers in place of a cutoff)
Another choice is $\rho = r^{a}$ for $r \le 1$ and $\rho = r^{b}$ for $r \ge 1$. The integral $\int \rho^2 r^{n-6} \, dr$ converges at $0$ if $a > \frac{5-n}{2}$ and at $\infty$ if $b < \frac{5-n}{2}$. Then cutoffs near $0$ and $\infty$ change little, and @eq:scon-cone-inequality gives

$$ (2 - a^2) \int_{\{ r < 1 \}} \frac{\lvert A \rvert^2 \rho^2}{r^2} + (2 - b^2) \int_{\{ r > 1 \}} \frac{\lvert A \rvert^2 \rho^2}{r^2} \le 0 . $$

So $A = 0$ if $a^2 < 2$ and $b^2 < 2$. Both exponents can be chosen if and only if $\frac{5-n}{2}$ lies strictly between $-\sqrt2$ and $\sqrt2$, see @fig:scon-powers.
:::

::: figure fig:scon-powers {fig=n20-scon-powers width=0.85}
Pairs of a dimension $n$ and an exponent. The strip is the set of exponents with square less than $2$. The line is $\frac{5-n}{2}$. For whole $n$ from $3$ to $7$ the line lies inside the strip, so there are exponents $a$ above it and $b$ below it.
:::

For $n = 8$ the argument stops, and it must stop: the cone over $S^3 \times S^3$ is stable by @prop:scon-cone-stability and it is not a hyperplane. For $n = 2$ the theorem fails for another reason. A pair of lines through $0$ has $A = 0$, and it consists of four rays that do not meet away from $0$.

::: check chk:scon-stable-cones
1. Where does the proof of @prop:scon-cone-inequality use that $M$ is a cone?
2. Which value of the constant on the left of @eq:scon-cone-inequality would be needed for the proof to work in dimension $8$?
3. Let $n = 7$. Give exponents $a$ and $b$ for the test function with two powers.
:::
