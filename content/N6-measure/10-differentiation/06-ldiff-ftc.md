---
title: The fundamental theorem of calculus
---

For a continuous $f$ the fundamental theorem of calculus says two things: $F(x) = \int_a^x f$ has $F' = f$, and $\int_a^b F' = F(b) - F(a)$ when $F'$ is continuous. For the Lebesgue integral the first holds almost everywhere. The second needs a condition on $F$ that is stronger than continuity.

::: definition def:ldiff-absolutely-continuous (Absolutely continuous function)
Let $F : [a, b] \to \mathbb{R}$ be a function on a closed bounded interval. It is an **absolutely continuous function** if for every $\varepsilon > 0$ there is $\delta > 0$ such that
$$ \sum_{i=1}^{k} |F(b_i) - F(a_i)| < \varepsilon $$
for every finite family of disjoint intervals $(a_i, b_i) \subseteq [a, b]$ with $\sum_i (b_i - a_i) < \delta$.
:::

With $k = 1$ we see that an absolutely continuous function is uniformly continuous. A Lipschitz function with $|F(x) - F(y)| \le L |x - y|$ is absolutely continuous, with $\delta = \varepsilon / L$. For $f \in L^1[a, b]$ the function $F(x) = \int_a^x f$ is absolutely continuous: take $\delta$ from @thm:lint-absolute-continuity for $|f|$ and the union of the intervals. Sums and multiples of absolutely continuous functions are absolutely continuous. The Cantor function $c$ is continuous, but it is not absolutely continuous.

::: proposition prop:ldiff-cantor (The Cantor function)
The Cantor function $c$ is continuous and increasing on $[0, 1]$, and $c' = 0$ almost everywhere. It is not absolutely continuous, and
$$ \int_0^1 c'(x) \, dx = 0 < 1 = c(1) - c(0) . $$
:::

::: proof
Each $x \in [0, 1] \setminus C$ lies in an open interval removed from $[0, 1]$ at some stage, and $c$ is constant there (@prop:bv-cantor-function), so $c'(x) = 0$. The Cantor set $C$ is null (@ex:leb-cantor-null). The stage $C_n$ is a union of $2^n$ disjoint closed intervals $[s_i, t_i]$ of total length $(2/3)^n$. Since $c$ is constant on the gaps between them, $\sum_i (c(t_i) - c(s_i)) = c(1) - c(0) = 1$. The total length tends to $0$ while the sum stays $1$, so no $\delta$ works for $\varepsilon = 1$ (@fig:ldiff-cantor).
:::

::: figure fig:ldiff-cantor {fig=n6-ldiff-cantor width=0.95}
Left: the Cantor function $c$ (ink), with the intervals of $C_3$ on the axis (accent). The function rises only over these intervals. Right: for $n = 0, \dots, 8$, the total length $(2/3)^n$ of the intervals of $C_n$ (accent) and the total rise $1$ of $c$ over them (ink).
:::

::: theorem thm:ldiff-ftc (Fundamental theorem of calculus for the Lebesgue integral)
Let $a < b$.

1. If $f \in L^1[a, b]$ and $F(x) = \int_a^x f$, then $F'(x) = f(x)$ at every Lebesgue point $x \in (a, b)$ of $f$, so almost everywhere.
2. A function $F : [a, b] \to \mathbb{R}$ is absolutely continuous if and only if it is differentiable almost everywhere, $F' \in L^1[a, b]$, and
$$ F(x) = F(a) + \int_a^x F'(t) \, dt \qquad \text{for every } x \in [a, b] . $$ {#eq:ldiff-ftc}
:::

::: proof
For part 1, put $f = 0$ outside $[a, b]$. For $h > 0$,
$$ \Big| \frac{F(x + h) - F(x)}{h} - f(x) \Big| = \Big| \frac1h \int_x^{x + h} (f(y) - f(x)) \, dy \Big| \le \frac{1}{h} \int_{x - h}^{x + h} |f(y) - f(x)| \, dy , $$
which is twice the mean over $B(x, h)$ and tends to $0$. The case $h < 0$ is the same.

In part 2, the function @eq:ldiff-ftc is absolutely continuous, as we saw. Now let $F$ be absolutely continuous. It has bounded variation (@exr:ldiff-ac-bv), so its variation function $v(x) = V_a^x(F)$ is defined. Take disjoint $(a_i, b_i)$ with total length less than $\delta$, and a partition $P_i$ of each $[a_i, b_i]$. Together the pieces of all $P_i$ are again disjoint intervals of total length less than $\delta$, so $\sum_i V(F, P_i) < \varepsilon$. Taking suprema, $\sum_i (v(b_i) - v(a_i)) \le \varepsilon$. So $v$ is absolutely continuous, and so are the increasing functions $p$ and $n$ of @thm:bv-jordan, with $F = F(a) + p - n$.

Let $G$ be increasing and absolutely continuous on $[a, b]$. Set $G = G(a)$ left of $a$ and $G = G(b)$ right of $b$, and let $\mu_G$ be its Lebesgue-Stieltjes measure (@thm:omeas-stieltjes). Since $G$ is continuous, $\mu_G((s, t)) = G(t) - G(s)$. Let $m(A) = 0$, and take $\delta$ for $\varepsilon$. There are open intervals $I_1, I_2, \dots$ that cover $A$ with total length less than $\delta$ (@def:omeas-lebesgue-outer). For each $N$, $I_1 \cup \dots \cup I_N$ is a disjoint union of open intervals $(c_j, d_j)$ of total length less than $\delta$. Cutting them down to $[a, b]$ does not change the rises $G(d_j) - G(c_j)$, so $\mu_G(I_1 \cup \dots \cup I_N) < \varepsilon$. As $N \to \infty$, $\mu_G(A) \le \varepsilon$. So $\mu_G \ll m$, and @thm:radn-radon-nikodym gives $g \ge 0$ with $\mu_G = g \cdot m$. Then $G(x) - G(a) = \mu_G((a, x]) = \int_a^x g$, with $\int_a^b g = G(b) - G(a)$.

Apply this to $p$ and $n$, with densities $g_p$ and $g_n$. Then $F(x) = F(a) + \int_a^x f$ with $f = g_p - g_n \in L^1[a, b]$. By part 1, $F' = f$ almost everywhere, and @eq:ldiff-ftc follows.
:::

So an absolutely continuous function is the integral of its derivative, and the Cantor function shows that continuity and $F' = 0$ almost everywhere are not enough. Chapter 1 asked for the integral of a bounded derivative.

::: corollary cor:ldiff-bounded-derivative (Bounded derivatives)
Let $F$ be differentiable at every point of $[a, b]$, with one-sided derivatives at $a$ and $b$, and let $|F'| \le K$. Then $F'$ is integrable and $\int_a^b F' = F(b) - F(a)$.
:::

::: proof
By the mean value theorem $|F(x) - F(y)| \le K |x - y|$, so $F$ is Lipschitz, and so absolutely continuous. Part 2 of @thm:ldiff-ftc gives the result. The derivative is measurable, as the limit of the continuous functions $k (F(x + \frac1k) - F(x))$, with $F = F(b)$ right of $b$.
:::

Volterra's function $V$ of @rem:riem-volterra has a bounded derivative on $[0, 1]$, so $\int_0^1 V' = V(1) - V(0)$ for the Lebesgue integral, while the Riemann integral of $V'$ does not exist.

::: check chk:ldiff-ftc
1. Let $f = \mathbf{1}_{[0, 1/2]}$ on $[0, 1]$ and $F(x) = \int_0^x f$. At which points is $F' = f$?
2. Why is a function with a jump not absolutely continuous?
3. Is the Cantor function Lipschitz?
:::
