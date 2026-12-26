---
title: The theorem of Siegel and Walfisz
---

## What the better bound buys

Let $\log x = 10^4$ and $q = \log^4 x = 10^{16}$, and suppose that there is a zero $\beta_1$ modulo $q$. Its term is $e^{-(1 - \beta_1) \log x}$ times the share. We leave out all constants and logarithms of $q$. For $1 - \beta_1 = q^{-1/2}$ this exponent is $-0.0001$, and the bad term is as large as the share. For $1 - \beta_1 = q^{-1/16}$ the exponent is $-1000$.

With Siegel's theorem we may choose the exponent $\varepsilon$ after $A$. For $q = (\log x)^A$ and $\varepsilon = \frac{1}{4A}$ the bad term is about $e^{-(\log x)^{3/4}}$, smaller than the error term that we already have.

## The theorem

::: theorem thm:ansg-siegel-walfisz (Siegel and Walfisz)
Let $\kappa$ be the constant of @eq:ansg-kappa, and let $A > 0$. For all $x \ge 3$, $1 \le q \le (\log x)^A$ and $\gcd(a, q) = 1$
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} + O_A\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-siegel-walfisz}
The same holds for $\theta(x; q, a)$, and
$$ \pi(x; q, a) = \frac{\operatorname{li}(x)}{\varphi(q)} + O_A\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-siegel-walfisz-pi}
The constants in the error terms depend only on $A$. For $A \ge 1$ this proof gives no way to compute them.
:::

::: proof
*Large $x$ are enough.* There is an $x_0(A)$ such that $(\log x)^A \le e^{\sqrt{\log x}}$ for all $x \ge x_0(A)$. For $3 \le x < x_0(A)$ both sides of @eq:ansg-siegel-walfisz are bounded, and a large constant is enough. Let $x \ge x_0(A)$. Then we may use @thm:ansg-exceptional.

*Without an exceptional zero* the claim is @eq:ansg-no-exception, and the constant does not even depend on $A$.

*With an exceptional zero $\beta_1$* we have to bound the second term of @eq:ansg-exceptional. Since $\beta_1 > \frac12$, it is at most $2 x^{\beta_1}$. By @cor:ansg-zero with $\varepsilon = \frac{1}{4A}$ there is a $C = C(\varepsilon) > 0$ with
$$ (1 - \beta_1) \log x \ge C q^{-\varepsilon} \log x \ge C (\log x)^{3/4} . $$
Let $u = (\log x)^{1/4}$. The function $\kappa u^2 - C u^3$ of $u > 0$ is largest at $u = \frac{2\kappa}{3C}$, and its value there is $\frac{4 \kappa^3}{27 C^2}$. So
$$ 2 x^{\beta_1} \le 2 x e^{-C (\log x)^{3/4}} \le 2 \exp\Big( \frac{4 \kappa^3}{27 C^2} \Big) \, x e^{-\kappa \sqrt{\log x}} . $$ {#eq:ansg-bad-term-small}

*The functions $\theta$ and $\pi$.* The difference $\psi(x; q, a) - \theta(x; q, a)$ is at most the sum of $\log p$ over the powers $p^k \le x$ with $k \ge 2$. This is $O(\sqrt x \log x)$. For $\pi$ we use partial summation, and there is one difficulty: for small $t$ the modulus $q$ may be larger than $(\log t)^A$, so the first part does not apply. For $t \ge \sqrt x$ it applies with $A + 1$ in place of $A$, and the smaller $t$ add only $O(\sqrt x)$. @exr:ansg-pi-form asks for the details.
:::

This is the **Siegel-Walfisz theorem**. First $A$ is fixed, and then $x$ grows: the theorem says nothing about $q = e^{\sqrt{\log x}}$. The constant $\kappa$ is the same for all $A$, and one can compute it. All that is unknown sits in the constant of $O_A$, since the proof does not say how small $C$ is in @eq:ansg-bad-term-small.

*The effective part.* For $A < 1$ one can use @prop:anzr-effective in place of @cor:ansg-zero. Then $(1 - \beta_1) \log x$ is at least a constant times $\frac{(\log x)^{1 - A/2}}{(\log \log x)^3}$, and this is larger than $\kappa \sqrt{\log x}$ for all large $x$. So for $A < 1$ all constants can be computed. For $1 \le A < 2$ the same argument gives an effective theorem with a larger error, such as $x \exp( -(\log x)^\delta )$ for a fixed $\delta < 1 - \frac A2$.

## The Möbius function in progressions

::: corollary cor:ansg-mobius (The Möbius function with a character)
Let $A > 0$. For all $x \ge 3$, all $q \le (\log x)^A$ and every character $\chi$ modulo $q$, also the principal one,
$$ \sum_{n \le x} \mu(n) \chi(n) = O_A\big( x e^{-\kappa \sqrt{\log x}} \big) . $$ {#eq:ansg-mobius}
For $\gcd(a, q) = 1$ the sum of $\mu(n)$ over $n \le x$ with $n \equiv a \pmod q$ has the same bound. For $A \ge 1$ this proof gives no way to compute the constants.
:::

*The plan.* The second claim follows from the first by orthogonality. Let $\chi \neq \chi_0$, $L = \log x$ and $T = e^{\sqrt L}$. Perron's formula gives an integral of $\frac{x^s}{s \, L(s, \chi)}$, and we move it to $\sigma_1 = 1 - \frac{c}{2 \log(q(T + 2))}$. On the new sides @prop:anzr-bounds-l bounds $\frac{1}{L(s, \chi)}$ by $O(\sqrt L)$, as long as $s$ is not near an exceptional zero $\beta_1$. Here Siegel's theorem enters again: for large $x$ it says $1 - \beta_1 \ge C L^{-1/4}$, and $1 - \sigma_1$ is only of the size $L^{-1/2}$. So $\beta_1$ is far to the left of the new line, and there is no pole to cross. For $\chi_0$ and for $q = 1$ one uses the bound for $M(x)$ from Chapter 7. The details are @exr:ansg-mobius.

::: check chk:ansg-siegel-walfisz
1. What does @thm:ansg-siegel-walfisz say for $q = 1$? Is its constant effective then?
2. Where does the proof break if we use @prop:anzr-effective for $A = 3$?
3. Let $q \le (\log x)^A$. Why is the error in @eq:ansg-siegel-walfisz smaller than each fixed fraction of the share $\frac{x}{\varphi(q)}$, if $x$ is large?
:::
