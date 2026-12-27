---
title: Summary
---

- A Wiener-Hopf equation is $u(x) - \int_0^\infty k(x - y) \, u(y) \, dy = g(x)$ for $x > 0$, with $k \in L^1(\mathbb{R})$. Its symbol is $\sigma(\omega) = 1 - \int k(x) \, e^{i\omega x} \, dx$, a continuous function on the line with the limit 1 at both ends (@def:whop-operator).
- If $\sigma$ has no zero, then $\frac1\sigma - 1$ is again the transform of an integrable function (@thm:whop-wiener). So the equation on the whole line is solvable for each $g$ in $L^p(\mathbb{R})$ if and only if $\sigma$ has no zero (@prop:whop-line).
- A Wiener-Hopf factorization is $\sigma = \sigma_- \sigma_+$. The factor $\sigma_+$ and its reciprocal are holomorphic in the upper half-plane and belong to functions on $(0, \infty)$, and $\sigma_-$ has the same properties below. The factors are unique (@prop:whop-unique-factors). For an even kernel $\sigma_-(\omega) = \sigma_+(-\omega)$ (@cor:whop-even).
- The winding number $\kappa$ of $\sigma$ counts how often $\sigma(\omega)$ goes around 0 for $\omega$ from $-\infty$ to $\infty$. A symbol without zeros has a factorization exactly for $\kappa = 0$. In general there is the third factor $\big( \frac{\omega - i}{\omega + i} \big)^\kappa$ (@thm:whop-factorization). One finds the factors from zeros and poles, or from the two halves of the function with the transform $\log \sigma$.
- Krein's theorem: for $\kappa = 0$ the operator $W_\sigma$ is bijective on each $L^p(0, \infty)$, $1 \le p \le \infty$, with the inverse $W_{1/\sigma_+} W_{1/\sigma_-}$. For $\kappa < 0$ it is onto with a null space of dimension $|\kappa|$. For $\kappa > 0$ it is injective, and $g$ must satisfy $\kappa$ conditions. The index is $-\kappa$ (@thm:whop-krein).
- The order of the factors matters: $W_\sigma W_\tau = W_{\sigma\tau}$ holds if $\sigma$ belongs to a kernel on $(-\infty, 0)$ or $\tau$ to a kernel on $(0, \infty)$ (@lem:whop-product).
- For $\kappa = 0$ the resolvent kernel is explicit (@cor:whop-resolvent). For $g = 1$ the solution goes from $\frac{1}{\sigma_-(0)}$ at the edge to $\frac{1}{\sigma(0)}$ at $\infty$. For a real even kernel the value at the edge is the square root of the limit (@prop:whop-constant).
- For $k(x) = \lambda e^{-|x|}$ with $\lambda < \frac12$ all formulas are short (@prop:whop-exponential). For $\lambda \ge \frac12$ the symbol has a real zero, and $W_\sigma$ is not a Fredholm operator (@prop:whop-critical). An equation with a rational symbol is a boundary value problem for a differential equation.
- The technique of Wiener and Hopf: two unknown functions on the two halves of a line, one equation between their transforms, a factorization, and Liouville's theorem. For the mixed problem in the half-plane it gives the flux $\sqrt{\frac{2}{\pi x}} \, e^{-x}$ (@thm:whop-mixed-problem). Without a class of solutions the answer is not unique (@pit:whop-energy).
- Milne's equation has a symbol with a double zero at 0. We divide this zero out. In the class $|J| \le c(1 + x)$ there is one solution up to a factor, with $J(0) = \frac{1}{\sqrt3}$ and $J(x) = x + q + o(1)$, where $q = 0.7104\ldots$ is Hopf's constant (@thm:whop-milne).
- For $\kappa = 0$ the equations on $(0, T)$ have unique solutions for all large $T$, and these tend to the solution on the half-line (@thm:whop-finite-section). For $\kappa \ne 0$ this is false (@prop:whop-cut-converse).
- For a random walk the factors of $1 - \zeta\varphi$ are known: $\sigma_+$ belongs to the first point above the start (@prop:whop-walk).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\hat f(\omega)$ | the transform $\int f(x) \, e^{i\omega x} \, dx$ of this chapter | @sec:whop-symbol |
| $W_\sigma$ | the Wiener-Hopf operator with the symbol $\sigma$, on $L^p(0, \infty)$ | @sec:whop-symbol |
| $\sigma(\omega)$ | the symbol $1 - \hat k(\omega)$ | @sec:whop-symbol |
| $C_\sigma$ | the convolution operator $u - k * u$ on the whole line | @sec:whop-symbol |
| $\mathcal{W}$ | the algebra of all functions $\alpha + \hat f$ with $f \in L^1(\mathbb{R})$ | @sec:whop-symbol |
| $\mathcal{W}_+$, $\mathcal{W}_-$ | the functions in $\mathcal{W}$ with $f = 0$ on $(-\infty, 0)$, and with $f = 0$ on $(0, \infty)$ | @sec:whop-factorization |
| $\sigma_+$, $\sigma_-$ | the factors of the symbol | @sec:whop-factorization |
| $t(\omega)$ | the function $\frac{\omega - i}{\omega + i}$, which maps the real line to the unit circle | @sec:whop-factorization |
| $\kappa$ | the winding number of the symbol | @sec:whop-factorization |
| $S$, $S'$ | the operators $W_t$ and $W_{1/t}$, with $S'S = I$ | @sec:whop-krein |
| $N_n$ | the space of the functions $P(x)e^{-x}$ with polynomials $P$ of degree less than $n$ | @sec:whop-krein |
| $\gamma_+$, $\gamma_-$ | the functions on $(0, \infty)$ that belong to $\frac{1}{\sigma_+}$ and $\frac{1}{\sigma_-}$ | @sec:whop-krein |
| $r(x, y)$ | the resolvent kernel | @sec:whop-krein |
| $m(\omega)$ | the square root $\sqrt{\omega^2 + 1}$ | @sec:whop-technique |
| $E_n(x)$ | the exponential integral $\int_1^\infty e^{-xs} s^{-n} \, ds$ | @sec:whop-milne |
| $J(x)$ | the solution of Milne's equation with $J(x) - x \to q$ | @sec:whop-milne |
| $q$ | Hopf's constant $0.7104\ldots$ | @sec:whop-milne |
| $\sigma_1$, $\tau_+$, $\tau_-$ | Milne's symbol without its zero, and its factors | @sec:whop-milne |
| $P_T$ | the cut at $T$: $P_T u = u$ on $(0, T)$ and 0 on $(T, \infty)$ | @sec:whop-finite-section |
| $u_T$ | the solution of the equation on $(0, T)$ | @sec:whop-finite-section |
