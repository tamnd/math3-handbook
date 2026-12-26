---
title: Summary
---

- The Bernoulli polynomials satisfy $B_n' = n B_{n-1}$, $B_n(x + 1) - B_n(x) = n x^{n-1}$ and $B_n(1 - x) = (-1)^n B_n(x)$ (@prop:eums-bernoulli-rules). The function $B_{2m}(x) - B_{2m}$ does not change its sign on $[0, 1]$ (@lem:eums-sign).
- For integers $a < b$, $\sum_{k=a}^{b} f(k) = \int_a^b f \, dx + \frac{f(a) + f(b)}{2} + \sum_{j=1}^{m} \frac{B_{2j}}{(2j)!} (f^{(2j-1)}(b) - f^{(2j-1)}(a)) + E_m$ (@thm:eums-euler-maclaurin). The error $E_m$ is an integral of $B_{2m+2} - \tilde B_{2m+2}$ times $f^{(2m+2)}$ (@cor:eums-remainder).
- If $f^{(2m+2)}$ and $f^{(2m+4)}$ are both $\ge 0$ or both $\le 0$, then $E_m$ lies between 0 and the first omitted term (@thm:eums-sign-of-error).
- A sum with the upper limit $n$ is a constant plus terms that depend only on $n$ (@prop:eums-constant). Ten terms give $\gamma$ to twelve decimals (@ex:eums-gamma).
- The formula gives $\zeta(s)$ for $\operatorname{Re} s > 1 - 2m$, and $\zeta(1 - n) = -B_n/n$ for $n \ge 2$ (@thm:eums-zeta). For complex $s$ the error is at most the next term times $\frac{|s + 2m + 1|}{\sigma + 2m + 1}$ (@prop:eums-zeta-error).
- $\operatorname{Log} \Gamma(z) = (z - \frac12) \operatorname{Log} z - z + \frac12 \ln 2\pi + \frac{1}{12z} - \cdots$ in the slit plane. The error is at most the first omitted term times $\sec^{2m}(\theta/2)$ (@thm:eums-stirling). Without any term the error is Binet's function, a Laplace transform for $\operatorname{Re} z > 0$ (@prop:eums-binet).
- $\frac{\Gamma(z + a)}{\Gamma(z + b)} = z^{a-b} (1 + O(\frac1z))$ in each sector away from the negative axis (@cor:eums-ratio), and $|\Gamma(\sigma + it)|$ is about $\sqrt{2\pi} \, |t|^{\sigma - 1/2} e^{-\pi |t|/2}$ for large $|t|$ (@cor:eums-vertical).
- The Stirling series diverges for every $z$. Its least term at $x > 0$ is near $j = \pi x$, and its size is about $\frac{e^{-2\pi x}}{\pi \sqrt x}$ (@prop:eums-divergence). A larger argument gives more digits, and more terms do not.
- For a function that is holomorphic for $|\operatorname{Im} z| < a$, the error of the trapezoidal rule is at most $\frac{2M}{e^{2\pi a n} - 1}$ in the periodic case and $\frac{2M}{e^{2\pi a/h} - 1}$ on the line (@thm:eums-trapezoid-periodic, @thm:eums-trapezoid-line).
- $\sum_{n \ge 0} f(n) = \int_0^\infty f \, dx + \frac{f(0)}{2} + i \int_0^\infty \frac{f(iy) - f(-iy)}{e^{2\pi y} - 1} \, dy$ under a bound on the growth of $f$ (@thm:eums-abel-plana).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $B_n(x)$ | the Bernoulli polynomial of degree $n$ | @sec:eums-bernoulli-polynomials |
| $\tilde B_n(x)$ | the periodic Bernoulli function $B_n(x - \lfloor x \rfloor)$ | @sec:eums-bernoulli-polynomials |
| $T_j$ | the correction with the Bernoulli number $B_{2j}$ | @sec:eums-formula |
| $E_m$ | the error after the correction $T_m$ | @sec:eums-formula |
| $Q_n(f)$ | the trapezoidal sum of $f$ with $n$ intervals | @sec:eums-formula |
| $(s)_n$ | the product $s(s + 1) \cdots (s + n - 1)$ | @sec:eums-constants |
| $\operatorname{Log} \Gamma$ | the holomorphic logarithm of $\Gamma$ on the slit plane that is real on $(0, \infty)$ | @sec:eums-stirling |
| $R_m(z)$ | the error of Stirling's formula after $m - 1$ terms of the series | @sec:eums-stirling |
| $\mu(z)$ | Binet's function, equal to $R_1(z)$ | @sec:eums-stirling |
| $Z_m(s)$ | the approximation of $\zeta(s)$ with $m$ corrections | @sec:eums-computing |
