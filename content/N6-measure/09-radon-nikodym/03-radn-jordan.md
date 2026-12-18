---
title: The Jordan decomposition
---

A Hahn decomposition $(P, N)$ cuts $\nu$ into two measures. One sees only $P$, and the other sees only $N$.

::: definition def:radn-mutually-singular (Mutually singular measures)
Two measures $\lambda_1$ and $\lambda_2$ on $\mathcal{A}$ are **mutually singular** if there is a set $E \in \mathcal{A}$ with $\lambda_1(E) = 0$ and $\lambda_2(X \setminus E) = 0$. We write $\lambda_1 \perp \lambda_2$.
:::

So $\lambda_1$ lives on $X \setminus E$ and $\lambda_2$ lives on $E$. The relation is symmetric: the set $X \setminus E$ shows that $\lambda_2 \perp \lambda_1$. For instance $m \perp \delta_0$ on $\mathbb{R}$, with $E = \{0\}$, so also $\delta_0 \perp m$.

::: theorem thm:radn-jordan (Jordan decomposition)
Let $\nu$ be a signed measure on $(X, \mathcal{A})$ with a Hahn decomposition $(P, N)$. Then
$$ \nu^+(A) = \nu(A \cap P) , \qquad \nu^-(A) = -\nu(A \cap N) \qquad (A \in \mathcal{A}) $$ {#eq:radn-jordan}
are finite measures with $\nu = \nu^+ - \nu^-$ and $\nu^+ \perp \nu^-$, and they are the only such pair. If $\nu = \lambda_1 - \lambda_2$ for any finite measures $\lambda_1$ and $\lambda_2$, then $\nu^+ \le \lambda_1$ and $\nu^- \le \lambda_2$.
:::

::: proof
The map $A \mapsto \nu(A \cap P)$ is countably additive, and it is $\ge 0$ because $P$ is positive. So $\nu^+$ is a finite measure, and so is $\nu^-$. Since $A$ is the disjoint union of $A \cap P$ and $A \cap N$, $\nu(A) = \nu^+(A) - \nu^-(A)$. Also $\nu^+(N) = 0$ and $\nu^-(P) = 0$, so $\nu^+ \perp \nu^-$. If $\nu = \lambda_1 - \lambda_2$, then
$$ \nu^+(A) = \lambda_1(A \cap P) - \lambda_2(A \cap P) \le \lambda_1(A \cap P) \le \lambda_1(A) , $$
and in the same way $\nu^-(A) \le \lambda_2(A)$. @exr:radn-jordan-proof proves the uniqueness.
:::

The pair $(\nu^+, \nu^-)$ is the **Jordan decomposition of a signed measure** $\nu$. By the uniqueness in @thm:radn-hahn, it does not depend on the choice of $(P, N)$.

::: definition def:radn-total-variation (Total variation)
The **total variation measure** of a signed measure $\nu$ is $|\nu| = \nu^+ + \nu^-$.
:::

Then $|\nu(A)| \le \nu^+(A) + \nu^-(A) = |\nu|(A)$, and a set $A$ is null for $\nu$ exactly when $|\nu|(A) = 0$. The number $|\nu|(X) = \nu(P) - \nu(N)$ is the total variation of $\nu$. When $\nu$ has a density, its parts have densities too.

::: proposition prop:radn-density-parts
Let $f$ be integrable for $\mu$, and $\nu = f \cdot \mu$. Then $\nu^+ = f^+ \cdot \mu$, $\nu^- = f^- \cdot \mu$ and $|\nu| = |f| \cdot \mu$.
:::

::: proof
Take the Hahn decomposition $P = \{f \ge 0\}$ and $N = \{f < 0\}$. Then $\nu^+(A) = \int_{A \cap P} f \, d\mu = \int_A f^+ \, d\mu$ and $\nu^-(A) = -\int_{A \cap N} f \, d\mu = \int_A f^- \, d\mu$. Add them, with $f^+ + f^- = |f|$.
:::

For the measure of @fig:radn-opening, $\nu^+([0, x]) = \int_0^x f^+ \, dm$ and $\nu^-([0, x]) = \int_0^x f^- \, dm$ are drawn in @fig:radn-jordan. With the zero $x_0 \approx 0.551$ of @sec:radn-signed and $\sin \pi x_0 = \sqrt{1 - 1/(4\pi^2)}$, the total masses are $\nu^+(X) = 3 \sin \pi x_0 + \frac32 x_0 \approx 3.788$ and $\nu^-(X) = \nu^+(X) - \frac32 \approx 2.288$. So $|\nu|(X) \approx 6.076$.

::: figure fig:radn-jordan {fig=n6-radn-jordan width=0.95}
The Jordan decomposition of $\nu = f \cdot m$, $f(x) = \pi \cos \pi x + \frac12$ on $[0, 3]$. The curves $x \mapsto \nu^+([0, x])$ and $x \mapsto \nu^-([0, x])$ increase, and each is flat where the other rises. Their difference is $F(x) = \sin \pi x + \frac{x}{2}$, dashed, and their sum is $x \mapsto |\nu|([0, x])$, which ends at $6.076$.
:::

The curves of @fig:radn-jordan are the increasing functions $p$ and $n$ of N3. The next result says this for every signed measure on $\mathbb{R}$.

::: proposition prop:radn-distribution-jordan (Jordan's two decompositions)
Let $\nu$ be a signed measure on $\mathcal{B}(\mathbb{R})$, $F(x) = \nu((-\infty, x])$ and $a < b$. Then $F \in BV[a, b]$, and the functions $v$, $p$ and $n$ of @thm:bv-jordan are $v(x) = |\nu|((a, x])$, $p(x) = \nu^+((a, x])$ and $n(x) = \nu^-((a, x])$.
:::

::: proof
Let $a = t_0 < \dots < t_k = x$, and $I_i = (t_{i-1}, t_i]$. Then
$$ \sum_{i=1}^{k} |F(t_i) - F(t_{i-1})| = \sum_{i=1}^{k} |\nu(I_i)| \le \sum_{i=1}^{k} |\nu|(I_i) = |\nu|((a, x]) . $$
So $F \in BV[a, b]$ and $v(x) \le |\nu|((a, x])$. For the converse, $F$ is right-continuous by continuity from above. The proof of @prop:bv-variation-continuous on the right side then shows that $v$ is right-continuous, and so are $p$ and $n$. By @thm:omeas-stieltjes they are the distribution functions of finite measures $\mu_p$ and $\mu_n$ on $(a, b]$. Since $F(x) - F(a) = p(x) - n(x)$, the finite measures $\nu^+ + \mu_n$ and $\mu_p + \nu^-$ agree on each interval $(s, t] \subseteq (a, b]$. By @thm:salg-uniqueness they agree on all Borel sets of $(a, b]$. So $\nu = \mu_p - \mu_n$ there. The restrictions of $\nu^\pm$ to $(a, b]$ are the Jordan decomposition of the restriction of $\nu$, so @thm:radn-jordan gives $\nu^+ \le \mu_p$ and $\nu^- \le \mu_n$. Hence $|\nu|((a, x]) \le p(x) + n(x) = v(x)$. Then $p$ and $n$ follow from $p - n = F - F(a)$ and $p + n = v$.
:::

::: check chk:radn-jordan
1. Find $\nu^+$, $\nu^-$ and $|\nu|$ for $\nu = \delta_0 - 2\delta_1$.
2. Is $\nu \mapsto |\nu|(X)$ a norm on the signed measures on $\mathcal{A}$?
3. Let $\nu = f \cdot m$ on $[0, 1]$ with $f(x) = 2x - 1$. Find $|\nu|([0, 1])$.
:::
