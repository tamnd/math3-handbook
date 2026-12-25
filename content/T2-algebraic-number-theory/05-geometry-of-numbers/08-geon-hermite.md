---
title: Hermite's theorem
---

How many number fields have a given discriminant? By @eq:nrmd-quadratic at most one quadratic field has it. The three cubic fields $\mathbb{Q}(\theta)$, $\mathbb{Q}(\zeta_3\theta)$ and $\mathbb{Q}(\zeta_3^2\theta)$ with $\theta = \sqrt[3]2$ are different subfields of $\mathbb{C}$, and all have the discriminant $-108$. But the number is always finite, even when the degree is not given. This is **Hermite's theorem on discriminants**.

## Finitely many fields

::: theorem thm:geon-hermite (Hermite's theorem)
Let $X > 0$. There are only finitely many number fields $K \subset \mathbb{C}$ with $\lvert d_K \rvert \leq X$.
:::

::: lean thm:geon-hermite
:::

The idea is to find an integer $\alpha$ that generates $K$ and has bounded conjugates. There are only finitely many such integers. A generator must be different from its conjugates, and we force this with a body that is long in one direction and thin in all others.

::: proof
By @eq:geon-lower a field of degree $n$ with $\lvert d_K \rvert \leq X$ has $\pi^n \leq 4X$. So $n$ has finitely many values. The field $\mathbb{Q}$ is one field, so let $n \geq 2$, and fix the signature $(r_1, r_2)$. We construct $\alpha \in \mathcal{O}_K$ such that $K = \mathbb{Q}(\alpha)$ and all conjugates of $\alpha$ have an absolute value at most $R$, where $R$ depends only on $r_1$, $r_2$ and $X$.

*First case, $r_1 \geq 1$.* Apply @prop:geon-box to $\mathfrak{a} = \mathcal{O}_K$ with $c_i = \frac12$ for $i \geq 2$ and $c_1 = 2^{n-1}(\frac2\pi)^{r_2}\sqrt X$. The product in the proposition is $c_1 \cdot 2^{-(n-1)} = (\frac2\pi)^{r_2}\sqrt X$, so the condition holds. We get $\alpha \neq 0$ in $\mathcal{O}_K$ with $\lvert\sigma_1(\alpha)\rvert \leq c_1$ and $\lvert\sigma(\alpha)\rvert \leq \frac12$ for every embedding $\sigma \neq \sigma_1$. The product of all $\lvert\sigma(\alpha)\rvert$ is $\lvert\operatorname{N}(\alpha)\rvert \geq 1$. So $\lvert\sigma_1(\alpha)\rvert > 1$, and $\sigma_1(\alpha)$ is different from all other $\sigma(\alpha)$.

*Second case, $r_1 = 0$.* Now $\sigma_1$ is complex, and $\lvert\bar\sigma_1(\alpha)\rvert = \lvert\sigma_1(\alpha)\rvert$ for every $\alpha$. So a bound on absolute values cannot separate the two. Instead we take a thin rectangle in the first coordinate. For $c > 0$ let $C$ be the set of the points $(z_1, \dots, z_{r_2})$ with
$$ \lvert\operatorname{Re}z_1\rvert \leq \tfrac12, \qquad \lvert\operatorname{Im}z_1\rvert \leq c, \qquad \lvert z_k \rvert \leq \tfrac12 \quad (k = 2, \dots, r_2) . $$
It is compact, convex and symmetric, with the volume $2c(\frac\pi4)^{r_2-1}$. Choose $c$ such that this is $2^{n-r_2}\sqrt X$. This is at least $2^n\operatorname{covol}(j_K(\mathcal{O}_K))$ by @thm:geon-covolume, so by @cor:geon-compact there is $\alpha \neq 0$ in $\mathcal{O}_K$ with $j_K(\alpha) \in C$. As before the norm shows that $\lvert\sigma_1(\alpha)\rvert \geq 1$. For $\sigma \neq \sigma_1, \bar\sigma_1$ we have $\lvert\sigma(\alpha)\rvert \leq \frac12$, so $\sigma_1(\alpha)$ is different from these $\sigma(\alpha)$. Its real part is at most $\frac12$ in absolute value, so its imaginary part is not $0$. So $\sigma_1(\alpha) \neq \bar\sigma_1(\alpha)$ too.

In both cases the number $\sigma_1(\alpha)$ occurs only once among the numbers $\sigma(\alpha)$. By @eq:nfld-char-poly each conjugate of $\alpha$ occurs $n/d$ times among them, where $d$ is the degree of $\alpha$. So $d = n$ and $K = \mathbb{Q}(\alpha)$.

By @thm:nfld-bounded there are only finitely many algebraic integers of degree at most $n$ whose conjugates have absolute value at most $R$. Each of them generates one field. So there are finitely many fields $K$ for each of the finitely many $n$ and $(r_1, r_2)$.
:::

The proof is also a method. It lists finitely many polynomials that contain a generator of every field with $\lvert d_K \rvert \leq X$. The lists are long, and tables of number fields are made with better bounds.

::: example ex:geon-hermite-quadratic (Quadratic fields in Hermite's proof)
Let $n = 2$ and $X = 8$. In the first case $c_1 = 2\sqrt8 = 5.65\ldots$, so $\alpha$ is a root of $x^2 + bx + c$ with one root in $[-\frac12, \frac12]$ and the other in $[-c_1, c_1]$. The real quadratic fields with $d_K \leq 8$ are $\mathbb{Q}(\sqrt5)$ and $\mathbb{Q}(\sqrt2)$. For $\sqrt2 - 1$ and its conjugate $-\sqrt2 - 1$ the polynomial is $x^2 + 2x - 1$. For $\mathbb{Q}(\sqrt5)$ the integer $\sqrt5 - 2$ with $x^2 + 4x - 1$ has the bounds.
:::

## The smallest discriminants

How good is the lower bound @eq:geon-lower? The next table compares it with the truth for the degrees $2$, $3$ and $4$. The smallest values are stated without proof. They are in [@odlyzko1990, Table 1], together with values for larger degrees.

| $(r_1, r_2)$ | lower bound for $\lvert d_K \rvert$ | smallest $\lvert d_K \rvert$ | $d_K$ | a polynomial |
| --- | --- | --- | --- | --- |
| $(2, 0)$ | $4$ | $5$ | $5$ | $x^2 - x - 1$ |
| $(0, 1)$ | $2.47$ | $3$ | $-3$ | $x^2 + x + 1$ |
| $(3, 0)$ | $20.25$ | $49$ | $49$ | $x^3 + x^2 - 2x - 1$ |
| $(1, 1)$ | $12.49$ | $23$ | $-23$ | $x^3 - x - 1$ |
| $(4, 0)$ | $113.78$ | $725$ | $725$ | $x^4 - x^3 - 3x^2 + x + 1$ |
| $(2, 1)$ | $70.18$ | $275$ | $-275$ | $x^4 - x^3 + 2x - 1$ |
| $(0, 2)$ | $43.29$ | $117$ | $117$ | $x^4 - x^3 - x^2 + x + 1$ |

The last two columns can be checked with the bound itself. The number $d_K$ is the discriminant of the polynomial divided by a square $m^2$ (@thm:nrmd-index). The polynomial in the row $(2, 1)$ is irreducible and has the discriminant $-275 = -5^2 \cdot 11$. If $m$ were $5$, then $\lvert d_K \rvert$ would be $11$, and this is less than $70.18$. So $m = 1$. The other rows are similar.

The true values grow much faster than our bound (@fig:geon-discriminants). Analytic methods with the zeta function of $K$, which Chapter 10 introduces, give better bounds for large degrees [@odlyzko1990].

::: figure fig:geon-discriminants {fig=t2-geon-discriminants width=0.88}
The lower bound of @eq:geon-lower (hollow dots) and the smallest $\lvert d_K \rvert$ (full dots) for each signature of degree $2$, $3$ and $4$, on a logarithmic scale. The number of real embeddings grows from left to right in each degree.
:::

::: check chk:geon-hermite
1. For which degrees $n$ can a field with $\lvert d_K \rvert \leq 100$ exist, by the bound $\pi^n/4$?
2. In the first case of the proof, why is it not enough to know $\alpha \notin \mathbb{Q}$?
3. Where does the first case fail for $r_1 = 0$? Give an $\alpha$ in $\mathbb{Q}(\zeta_5)$ with $\lvert\sigma_1(\alpha)\rvert > 1$ and $\lvert\sigma_2(\alpha)\rvert < 1$ that does not generate the field.
:::
