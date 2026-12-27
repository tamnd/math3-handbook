---
title: What the Riemann hypothesis gives
---

If all zeros have $\beta_\rho = \frac12$, then every wave has the size $\frac{\sqrt x}{|\rho|}$. The [[riemann-hypothesis|Riemann hypothesis]] has no refereed proof as of December 2026. A preprint of OpenAI, dated December 11, 2026, claims a proof [@openai2026da]. It is not refereed at the time of writing, and this chapter does not use it. But we can prove what it is worth: it is equivalent to a statement about primes.

::: theorem thm:anxf-rh-error (The Riemann hypothesis and the error term)
The following statements are equivalent.

1. The Riemann hypothesis.
2. $\psi(x) = x + O(\sqrt x \log^2 x)$ for $x \ge 2$.
3. For every $\varepsilon > 0$ we have $\psi(x) = x + O_\varepsilon(x^{1/2 + \varepsilon})$ for $x \ge 2$.

If they hold, then $\pi(x) = \operatorname{li}(x) + O(\sqrt x \log x)$ for $x \ge 2$.
:::

::: proof
*From 1 to 2.* Take $T = x$ and $\eta = \frac12$ in part 1 of @prop:anxf-region-to-error. The statement for $\pi(x)$ follows by @prop:anpt-transfer with $E(x) = \sqrt x \log^2 x$, because $\int_2^x \frac{dt}{\sqrt t} \le 2 \sqrt x$. Statement 2 gives 3, since $\log^2 x = O_\varepsilon(x^\varepsilon)$.

*From 3 to 1.* For $\sigma > 1$ the integral formula @eq:ands-integral-formula for $\psi(x)$ and $\int_1^\infty x^{-s} dx = \frac{1}{s - 1}$ give
$$ - \frac{\zeta'(s)}{s \, \zeta(s)} - \frac{1}{s - 1} = \int_1^\infty \big( \psi(x) - x \big) x^{-s - 1} \, dx . $$ {#eq:anxf-difference-integral}
By 3 the integral converges absolutely and uniformly on $\sigma \ge \frac12 + 2\varepsilon$ for each $\varepsilon > 0$. So the right side is holomorphic for $\sigma > \frac12$ (@prop:cif-integral-holomorphic, @thm:cif-weierstrass). By @thm:cif-identity the left side has no pole there. But it has a pole at every zero of $\zeta(s)$. So $\zeta(s)$ has no zero with $\sigma > \frac12$, and by symmetry none with $0 < \sigma < \frac12$.
:::

Under the hypothesis one can also give constants. Schoenfeld proved that it implies $|\psi(x) - x| \le \frac{1}{8\pi} \sqrt x \log^2 x$ for $x \ge 73.2$ [@schoenfeld1976]. At $x = 10^6$ this bound is $7594$, and the true error is $413$.

## The error is not smaller

Can the error be smaller than $\sqrt x$? No, and this needs no hypothesis.

::: theorem thm:anxf-oscillation (The difference is not smaller than the square root)
Let $\rho_1 = \frac12 + i \gamma_1$ with $\gamma_1 = 14.1347\ldots$ be the first zero, and let $m \ge 1$ be its order. Then
$$ \limsup_{x \to \infty} \frac{\psi(x) - x}{\sqrt x} \ge \frac{m}{|\rho_1|} , \qquad \liminf_{x \to \infty} \frac{\psi(x) - x}{\sqrt x} \le - \frac{m}{|\rho_1|} , \qquad \frac{1}{|\rho_1|} = 0.0707\ldots $$ {#eq:anxf-oscillation}
:::

::: proof
We prove the first statement. If it is false, then there are numbers $c < \frac{m}{|\rho_1|}$ and $x_0$ such that $A(x) = c \sqrt x - (\psi(x) - x) \ge 0$ for all $x \ge x_0$. The plan is to use Landau's lemma for $A$ and to look at the point $\rho_1$. By @eq:anxf-difference-integral, for $\sigma > 1$
$$ I(s) = \int_1^\infty A(x) \, x^{-s - 1} \, dx = \frac{c}{s - \frac12} + \frac{\zeta'(s)}{s \, \zeta(s)} + \frac{1}{s - 1} . $$ {#eq:anxf-landau-integral}

*Step 1: the integral converges for $\sigma > \frac12$.* The right side is holomorphic at every real $s > \frac12$. At $s = 1$ the two poles cancel, and $\zeta(s)$ has no zero on $(\frac12, 1)$ by @eq:anzf-negative. By @cor:ands-landau-integral the abscissa of convergence of $I$ would be a singularity. So it is at most $\frac12$. Then $I$ is holomorphic for $\sigma > \frac12$, and @eq:anxf-landau-integral holds there.

*Step 2: the point $\rho_1$.* Since $A(x) \ge 0$ for $x \ge x_0$, we have $|I(\sigma + i\gamma_1)| \le I(\sigma) + K$ for $\frac12 < \sigma \le 1$, where $K = 2 \int_1^{x_0} |A(x)| \, x^{-3/2} dx$. Multiply by $\sigma - \frac12$ and let $\sigma \to \frac12$. On the right side only the pole at $\frac12$ gives something, since $\zeta(\frac12) \neq 0$, and the limit is $c$. On the left side the function $\frac{\zeta'}{\zeta}$ has the residue $m$ at $\rho_1$, and the limit is $\frac{m}{|\rho_1|}$. So $\frac{m}{|\rho_1|} \le c$, a contradiction.

For the second statement use $A(x) = c \sqrt x + (\psi(x) - x)$. The last two terms of @eq:anxf-landau-integral change their signs, and the rest is the same.
:::

If the Riemann hypothesis is false, then step 1 is already a contradiction, since $I$ would have a pole with $\sigma > \frac12$. Step 2 is needed if it is true.

For $10 \le x \le 10^6$ the quotient in @fig:anxf-oscillation stays between $-0.956$ and $0.711$. For integers in $[10, 1100]$ its largest size is $0.7049$, at $x = 222$. This is no bound for all $x$. In 1914 Littlewood proved that there are arbitrarily large $x$ with $\psi(x) - x > c \sqrt x \log\log\log x$, and also such $x$ with $\psi(x) - x < -c \sqrt x \log\log\log x$, for a constant $c > 0$ [@littlewood1914], [@ingham1932, Chapter 5]. We do not prove this.

::: figure fig:anxf-oscillation {fig=t3-anxf-oscillation width=0.95}
The quotient $\frac{\psi(x) - x}{\sqrt x}$ for $10 \le x \le 10^6$ on a logarithmic axis. The dashed lines are at $\pm \frac{1}{|\rho_1|} = \pm 0.0707$. By the theorem the curve comes back to every neighborhood of these lines, or goes past them, on both sides for ever.
:::

For the number of primes there is a second effect. The sum $\psi(x)$ also counts the squares of primes, and $\pi(x)$ does not. This lowers $\pi(x)$ by about $\frac{\sqrt x}{\log x}$ against $\operatorname{li}(x)$. The waves, divided by $\log x$, have the same order, but for small $x$ they are smaller. So $\pi(x) < \operatorname{li}(x)$ in all tables from $x = 8$ on. Littlewood's theorem says that $\pi(x) - \operatorname{li}(x)$ is also larger than $c \frac{\sqrt x}{\log x} \log\log\log x$ for arbitrarily large $x$, and smaller than the negative of this for other arbitrarily large $x$. So the sign changes infinitely often.

## Progressions

Under the [[generalized-riemann-hypothesis|generalized Riemann hypothesis]] the primes are also well distributed in progressions, for all $q$ at once.

::: corollary cor:anxf-grh-progressions (Primes in progressions under the generalized hypothesis)
Suppose that the generalized Riemann hypothesis holds (@def:anzr-grh). Then with an absolute constant, for $x \ge 2$, $1 \le q \le x$ and $\gcd(a, q) = 1$,
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} + O(\sqrt x \log^2 x) . $$ {#eq:anxf-grh-progressions}
:::

::: proof
The orthogonality of the characters gives $\psi(x; q, a) = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \, \psi(x, \chi)$. By part 3 of @thm:anxf-explicit-l and @thm:anxf-rh-error the character $\chi_0$ gives $\frac{1}{\varphi(q)} \big( x + O(\sqrt x \log^2 x) \big)$. For $\chi \neq \chi_0$ take $T = x$ in part 2 of @thm:anxf-explicit-l. All zeros have $\beta_\rho = \frac12$, so by @eq:anxf-unit-interval-l
$$ |\psi(x, \chi)| \le \sqrt x \sum_{|\gamma_\rho| \le x} \frac{1}{|\rho|} + O(\log^2 qx + \sqrt x \log q) = O(\sqrt x \log^2 qx) . $$
Here $\log qx \le 2 \log x$. The mean over the $\varphi(q)$ characters has the same bound.
:::

The main term is larger than the error only if $q$ is smaller than about $\frac{\sqrt x}{\log^2 x}$. Chapter 11 proves without a hypothesis that it is larger for most $q$ up to $\frac{\sqrt x}{\log^B x}$, with a constant $B$.

::: check chk:anxf-riemann
1. Suppose that $\psi(x) = x + O(x^{0.6})$. What follows for the zeros?
2. Where does the proof of @thm:anxf-oscillation use that $\zeta(s) \neq 0$ for $\frac12 \le s < 1$?
3. What does @cor:anxf-grh-progressions say for $q = x$?
:::
