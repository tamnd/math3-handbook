---
title: Isolated singularities
---

A function such as $\sin z / z$, $1/z^2$ or $e^{1/z}$ is holomorphic near $0$ but not defined at $0$. The Laurent series on a punctured disc about the point tells how the function behaves there.

## Three types

::: definition def:laur-isolated (Isolated singularity)
Let $f$ be holomorphic on a punctured disc $D'(a, r) = \{ 0 < |z - a| < r \}$ with $r > 0$. Then $a$ is an **isolated singularity** of $f$. The function may be defined at $a$ or not, and its value there does not matter.
:::

::: lean def:laur-isolated
:::

By @thm:laur-laurent with the annulus $A(a; 0, r)$, the function has a Laurent series
$$ f(z) = \sum_{n = -\infty}^{\infty} c_n (z - a)^n \quad (0 < |z - a| < r) . $$ {#eq:laur-punctured}

::: definition def:laur-principal-part (Principal part)
The **principal part** of $f$ at the isolated singularity $a$ is the negative part $\sum_{n \ge 1} c_{-n} (z - a)^{-n}$ of the series @eq:laur-punctured.
:::

::: lean def:laur-principal-part
:::

The negative part of @eq:laur-punctured converges for $|z - a| > 0$, by the discussion after @def:laur-laurent-series with $r = 0$. So the principal part $P(z)$ is holomorphic on $\mathbb{C} \setminus \{a\}$, and $f - P$ is the sum of a power series on $D'(a, r)$. With the value $c_0$ at $a$, the function $f - P$ is holomorphic on the whole disc $D(a, r)$. The principal part carries all the bad behaviour of $f$ at $a$, and the three types below differ only in it.

::: definition def:laur-removable (Removable singularity)
The isolated singularity $a$ of $f$ is a **removable singularity** when there is a function $g$, holomorphic on $D(a, r)$, with $g = f$ on $D'(a, r)$.
:::

::: lean def:laur-removable
:::

::: definition def:laur-pole (Pole)
The isolated singularity $a$ of $f$ is a **pole** when the principal part of $f$ at $a$ has at least one and only finitely many nonzero terms.
:::

::: lean def:laur-pole
:::

::: definition def:laur-essential (Essential singularity)
The isolated singularity $a$ of $f$ is an **essential singularity** when the principal part of $f$ at $a$ has infinitely many nonzero terms.
:::

::: lean def:laur-essential
:::

A singularity is removable exactly when its principal part is $0$. If the principal part is $0$, then $g = f - P$ with $g(a) = c_0$ is the extension. If an extension $g$ exists, its Taylor series about $a$ converges to $f$ on $D'(a, r)$, so by @prop:laur-uniqueness it is the Laurent series, and it has no negative powers. So each isolated singularity has exactly one of the three types.

::: example ex:laur-types (Three types at $0$)
1. For $z \neq 0$, the sine series gives $\frac{\sin z}{z} = 1 - \frac{z^2}{3!} + \frac{z^4}{5!} - \cdots$. The principal part is $0$, so $0$ is a removable singularity. The extension has the value $1$ at $0$.
2. The function $\frac{1 + z}{z^2} = z^{-2} + z^{-1}$ has the principal part $z^{-2} + z^{-1}$ at $0$, so $0$ is a pole.
3. The function $e^{1/z}$ has the principal part $\sum_{n \ge 1} z^{-n}/n!$ at $0$, with infinitely many terms. So $0$ is an essential singularity.
:::

@fig:laur-removable shows the first function on the real axis. Its graph has a hole at $0$, and the extension fills it.

::: figure fig:laur-removable {fig=n5-laur-removable width=0.6}
The graph of $\sin x / x$ for $-12 \le x \le 12$. The function is not defined at $0$, but it tends to $1$ there, and the point $(0, 1)$ fills the hole. The zeros are at $x = k\pi$, $k \neq 0$.
:::

## Riemann's theorem

How can we see that a singularity is removable without computing a Laurent series? It is enough that $f$ is bounded near the point.

::: theorem thm:laur-riemann-removable (Riemann's theorem on removable singularities)
Let $a$ be an isolated singularity of $f$. Suppose that $|f(z)| \le M$ for $0 < |z - a| < s$, for some $s > 0$. Then $a$ is a removable singularity of $f$. More generally, the conclusion holds when $(z - a) f(z) \to 0$ as $z \to a$.
:::

::: proof
We prove the general form. Let $M(\rho)$ be the largest value of $|f|$ on $C(a, \rho)$ for small $\rho > 0$. The hypothesis says that $\rho \, M(\rho) \to 0$ as $\rho \to 0$. For $n \ge 1$, @prop:laur-coefficients gives
$$ |c_{-n}| \le M(\rho) \, \rho^{n} = \rho M(\rho) \cdot \rho^{n - 1} \le \rho M(\rho) \quad (\rho \le 1) . $$
The right side tends to $0$, and $c_{-n}$ does not depend on $\rho$. So $c_{-n} = 0$ for each $n \ge 1$, and the principal part is $0$. A bounded function satisfies $|(z - a) f(z)| \le M |z - a| \to 0$.
:::

::: lean thm:laur-riemann-removable
:::

The theorem has a useful form. Let $f$ be holomorphic on $D'(a, r)$ and continuous at $a$, or only bounded near $a$. Then $f$ extends to a holomorphic function on $D(a, r)$, and the extension is analytic at $a$. No condition on derivatives at $a$ is needed.

::: example ex:laur-riemann (A quotient with a removable point)
Let $f(z) = (e^z - 1 - z)/z^2$ for $z \neq 0$. Near $0$, the series gives $|e^z - 1 - z| \le |z|^2 \sum_{n \ge 2} |z|^{n-2}/n! \le |z|^2 e^{|z|}$. So $|f(z)| \le e$ for $0 < |z| < 1$, and @thm:laur-riemann-removable shows that $0$ is removable. The series gives the value $\frac12$ of the extension at $0$.
:::

::: pitfall pit:laur-real-bounded (Bounded on the real axis is not enough)
The function $f(z) = e^{-1/z^2}$ satisfies $0 < f(x) \le 1$ for real $x \ne 0$, and $f(x) \to 0$ as $x \to 0$. But $0$ is an essential singularity, since $e^{-1/z^2} = \sum_n (-1)^n z^{-2n}/n!$. On the imaginary axis $f(iy) = e^{1/y^2} \to \infty$. Riemann's theorem needs a bound on a whole punctured disc.
:::

::: check chk:laur-classification
1. Classify the singularity at $0$ of $\frac{1 - \cos z}{z^2}$, of $\frac{\cos z}{z^3}$ and of $z \sin \frac1z$.
2. Find the principal part of $\frac{e^z}{z^2}$ at $0$.
3. Let $f$ be holomorphic on $D'(0, 1)$ with $|f(z)| \le |z|^{-1/2}$. Show that $0$ is removable, so that $f$ is in fact bounded near $0$.
:::
