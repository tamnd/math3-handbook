---
title: Summary
---

- A floating point number has a fixed number of binary digits and an exponent (@def:num-float). Rounding to the nearest one has a relative error at most the unit roundoff $u = 2^{-53}$ (@prop:num-rounding), but differences of close numbers lose digits.
- Bisection finds a root with the bound $(b - a)/2^{n+1}$ after $n$ steps (@prop:bisection-rate). With rounding errors $\eta$ in the values of $f$ and $\lvert f' \rvert \ge \mu$, the attainable accuracy is $\eta/\mu$ (@prop:num-bisection-rounding).
- Convergence of order $q$ means $\lvert e_{n+1} \rvert \le C \lvert e_n \rvert^q$ (@def:order-of-convergence). Linear convergence adds a fixed number of digits per step; quadratic convergence doubles them.
- A contraction of a closed interval has exactly one fixed point, and the iteration converges to it from every start, with a priori and a posteriori error bounds (@thm:contraction-fixed-point). A bound $\lvert g' \rvert \le L < 1$ gives a contraction (@prop:num-derivative-contraction).
- Newton's method $x_{n+1} = x_n - f(x_n)/f'(x_n)$ (@def:newton-iteration) converges quadratically near a simple root, with $\lvert e_{n+1} \rvert \le K e_n^2$ (@thm:newton-quadratic). Far from the root it can cycle or run away, and at a double root it is only linear.
- The trapezoidal rule has the error bound $(b - a) h^2 M_2/12$ (@thm:trapezoidal-error), and Simpson's rule, exact for cubics, has $(b - a) h^4 M_4/180$ (@thm:simpson-error).
- The error of the trapezoidal rule is $\tfrac{h^2}{12}(f'(b) - f'(a)) + O(h^4)$ (@prop:num-trapezoid-expansion). Richardson extrapolation removes it; repeated, it gives Romberg's method (@alg:romberg).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\operatorname{fl}(x)$ | the floating point number nearest to $x$ | @sec:num-floating |
| $T_n(f)$ | the trapezoidal rule with $n$ panels | @sec:num-quadrature |
| $S_n(f)$ | Simpson's rule with $n$ panels, $n$ even | @sec:num-quadrature |
| $R(k, j)$ | the entry in row $k$ and column $j$ of the Romberg table | @sec:num-richardson |
