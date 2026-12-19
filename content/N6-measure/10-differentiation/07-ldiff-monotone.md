---
title: Monotone functions
---

An increasing function can have countably many jumps, and it can rise on a null set, as the Cantor function does. Lebesgue proved that it is still differentiable almost everywhere. We prove it with measures: the derivative of $F$ is the density of the measure $\mu_F$, and the singular part of $\mu_F$ adds nothing to it.

::: proposition prop:ldiff-measure-derivative (Derivatives of measures on the line)
Let $\nu$ be a Borel measure on $\mathbb{R}$ that is finite on bounded sets, with the Lebesgue decomposition $\nu = g \cdot m + \lambda$, where $\lambda \perp m$ (@thm:radn-lebesgue-decomposition, @thm:radn-radon-nikodym). Then for almost every $x$,
$$ \lim_{k \to \infty} \frac{\nu(E_k)}{m(E_k)} = g(x) $$
for every sequence of Borel sets $E_k$ that shrinks nicely to $x$.
:::

::: proof
Here $g \ge 0$ is locally integrable, since $\nu$ is finite on bounded sets. By @prop:ldiff-nicely, $\int_{E_k} g / m(E_k) \to g(x)$ at each Lebesgue point of $g$. If $E_k \subseteq B(x, r_k)$ with $m(E_k) \ge \kappa \, m(B(x, r_k))$, then $\lambda(E_k) / m(E_k) \le \lambda(B(x, r_k)) / (2 \kappa r_k)$. So it is enough to show that $\lambda(B(x, r)) / 2r \to 0$ as $r \to 0$ for almost every $x$.

There is a null set $Z$ with $\lambda(\mathbb{R} \setminus Z) = 0$. Fix $\alpha > 0$ and a bounded open interval $J$, and let $F_\alpha$ be the set of $x \in J \setminus Z$ with $\limsup_{r \to 0} \lambda(B(x, r)) / 2r > \alpha$. Let $\varepsilon > 0$. By @thm:omeas-stieltjes and @thm:omeas-extension, $\lambda = \mu_H$ for an increasing right continuous $H$, and $\lambda(J \setminus Z) = 0$ is the infimum of $\sum_i (H(b_i) - H(a_i))$ over the covers of $J \setminus Z$ by intervals $(a_i, b_i]$. Take such a cover with sum less than $\varepsilon$, and enlarge each $(a_i, b_i]$ to $(a_i, b_i + \eta_i)$ with $H(b_i + \eta_i) - H(b_i) < 2^{-i} \varepsilon$. The union, cut down to $J$, is an open set $U \supseteq J \setminus Z$ with $\lambda(U) < 2\varepsilon$.

Each $x \in F_\alpha$ is the centre of a ball $B(x, r) \subseteq U$ with $r \le 1$ and $\lambda(B(x, r)) > 2 \alpha r$. Part 2 of @thm:ldiff-vitali-lemma gives disjoint balls $B_1, B_2, \dots$ among them, of radii $r_i$, with $F_\alpha \subseteq \bigcup_i 5B_i$. So
$$ m^*(F_\alpha) \le \sum_i 10 r_i \le \frac{5}{\alpha} \sum_i \lambda(B_i) \le \frac{5}{\alpha} \lambda(U) < \frac{10 \varepsilon}{\alpha} . $$
So $F_\alpha$ is null. The union of $Z$ and of the sets $F_\alpha$ for $\alpha = 1, \frac12, \dots$ and $J = (-j, j)$ is null, and off it $\lambda(B(x, r)) / 2r \to 0$.
:::

The proof on $\mathbb{R}^n$ is the same once $\lambda$ is outer regular. Chapter 12 shows that every Borel measure on $\mathbb{R}^n$ that is finite on bounded sets is outer regular.

::: theorem thm:ldiff-monotone (Lebesgue's theorem on monotone functions)
1. Let $F : [a, b] \to \mathbb{R}$ be increasing. Then $F$ is differentiable almost everywhere, $F' \ge 0$ is integrable, and
$$ \int_a^b F'(x) \, dx \le F(b) - F(a) . $$ {#eq:ldiff-monotone}
2. Each $F \in BV[a, b]$ is differentiable almost everywhere, with $F' \in L^1[a, b]$.
:::

::: proof
First let $F$ be right continuous. Set $F = F(a)$ left of $a$ and $F = F(b)$ right of $b$, and write $\mu_F = g \cdot m + \lambda$ as in @prop:ldiff-measure-derivative. For $h_k \downarrow 0$ the intervals $(x, x + h_k]$ and $(x - h_k, x]$ shrink nicely to $x$ (@sec:ldiff-nicely), and $\mu_F$ gives them the masses $F(x + h_k) - F(x)$ and $F(x) - F(x - h_k)$. So for almost every $x$ both one-sided difference quotients tend to $g(x)$, and $F'(x) = g(x)$. Also $\int_a^b g \le \mu_F((a, b]) = F(b) - F(a)$.

For a general increasing $F$, let $G(x) = F(x^+)$ for $a \le x < b$, and $G(b) = F(b)$. Then $G$ is increasing and right continuous, so $G$ is differentiable almost everywhere. Also $F(y^-) = G(y^-)$ and $F(y) \le G(y)$, so
$$ G(y^-) \le F(y) \le G(y) \qquad (a < y < b) . $$
Let $x$ be a point where $F$ is continuous, so $F(x) = G(x)$, and $G$ is differentiable. All points but a null set are such points, since $F$ has only countably many jumps (@thm:bv-jumps). Given $\varepsilon > 0$, $|G(z) - G(x) - G'(x)(z - x)| \le \varepsilon |z - x|$ for $z$ near $x$, and letting $z \uparrow y$ gives the same bound for $G(y^-)$. So $F(y)$ lies between two numbers within $\varepsilon |y - x|$ of $G(x) + G'(x)(y - x)$, and $F'(x) = G'(x)$. Then $\int_a^b F' \le G(b) - G(a) \le F(b) - F(a)$, since $G(a) \ge F(a)$.

Part 2 follows from part 1 and @thm:bv-jordan, since $F = F(a) + F_+ - F_-$ with $F_+$ and $F_-$ increasing.
:::

The inequality @eq:ldiff-monotone can be strict for two reasons, jumps and a singular continuous part. For the Cantor function, $\int_0^1 c' = 0 < 1$. @fig:ldiff-monotone shows the jumps of @ex:bv-jumps. By @thm:ldiff-ftc, equality holds in @eq:ldiff-monotone on every interval exactly when $F$ is absolutely continuous.

::: figure fig:ldiff-monotone {fig=n6-ldiff-monotone width=0.95}
Left: the increasing function $F(x) = \frac{x}{2} + \sum 2^{-j}$ of @ex:bv-jumps, the sum over the $j \ge 2$ with $\frac1j \le x$ (ink), and the integral $\frac{x}{2}$ of its derivative (accent). Right: the difference quotients $(F(x + h) - F(x)) / h$ for $h = 0.01$. They equal $\frac12$ except on short intervals to the left of the jumps, where they are large (cut off at $6$). So $F' = \frac12$ almost everywhere, and $\int_0^1 F' = \frac12 < 1 = F(1) - F(0)$.
:::

::: check chk:ldiff-monotone
1. Let $F = \mathbf{1}_{[1/2, 1]}$ on $[0, 1]$. Find $F'$ almost everywhere, and compare $\int_0^1 F'$ with $F(1) - F(0)$.
2. Let $F(x) = x + c(x)$ on $[0, 1]$, with the Cantor function $c$. Find $\int_0^1 F'$.
3. In the proof of @prop:ldiff-measure-derivative, why do we use part 2 of @thm:ldiff-vitali-lemma and not part 1?
:::
