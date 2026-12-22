---
title: Summary
---

- If $u(x, t)$ solves $u_t = \Delta u$, so does $u(\lambda x, \lambda^2 t)$. The heat kernel $K_t$ is the similarity solution with the integral $1$ (@def:pht-similarity, @prop:pht-kernel). Its mean square distance is $2nt$.
- For data with $|g| \le Ae^{a|x|^2}$ the function $K_t * g$ is a smooth solution for $0 < t < \frac{1}{4a}$, and for all $t > 0$ if $g$ is bounded. It tends to $g$ locally uniformly if $g$ is continuous (@thm:pht-cauchy).
- A start that is $0$ outside a bounded set acts at once everywhere, but its effect is tiny at distances much larger than $\sqrt t$ (@def:pht-infinite-speed). For integrable data only the total amount matters in the end (@prop:pht-decay).
- A source $f$ adds the integral over $s$ of the solutions that start with $f(\cdot, s)$ at the time $s$. This is a solution if $f$ and its first derivatives in $x$ are continuous and bounded (@thm:pht-duhamel).
- On a half-line one uses the odd or the even extension. A wall at a fixed temperature gives $\operatorname{erf}\big( \frac{x}{\sqrt{4kt}} \big)$ (@prop:pht-half-line), and a periodic surface temperature gives a damped wave that is late (@prop:pht-cellar).
- On a bounded set the largest value of a solution lies on the parabolic boundary (@thm:pht-maximum). So the solution is unique, it depends continuously on the data, and solutions can be compared (@cor:pht-uniqueness-bounded).
- On $\mathbb{R}^n$ the same holds for functions with $u \le Ae^{a|x|^2}$ (@thm:pht-growth). In the class of solutions with such a bound for $|u|$, the Cauchy problem is well posed (@cor:pht-well-posed). Without a bound it has infinitely many solutions (@thm:pht-tychonoff).
- Each solution is smooth in $(x, t)$ and analytic in $x$ in the interior (@prop:pht-interior). So most data have no solution backward in time.
- The explicit scheme is stable for $\tau \le \frac{h^2}{2}$ in one space dimension (@prop:pht-explicit), and the implicit scheme for all $\tau$ (@prop:pht-implicit). For smooth solutions both have an error of the order $\tau + h^2$ in the maximum norm.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K_t$ | the heat kernel on $\mathbb{R}^n$ at the time t | @sec:pht-opening |
| $T_a$ | the time 1/(4a) up to which data with the growth constant a have a solution | @sec:pht-cauchy |
| $\operatorname{erf}$ | the error function | @sec:pht-cauchy |
| $U_T$ | the space-time cylinder U × (0, T] | @sec:pht-maximum |
| $\Gamma_T$ | the parabolic boundary of the cylinder | @sec:pht-maximum |
| $\Phi_S$ | the comparison function that becomes infinite at the time S | @sec:pht-growth |
| $\mathcal{E}_T$ | the solutions on [0, T] with a bound of the form B exp(b\|x\|²) | @sec:pht-growth |
| $\varphi$ | the flat function exp(-1/t²) for t > 0, and 0 for t ≤ 0 | @sec:pht-tychonoff |
| $\lambda$ | the ratio of the step in time to the square of the step in space | @sec:pht-schemes |
| $U_j^k$ | the computed value at x = jh at the time k times the step in time | @sec:pht-schemes |
