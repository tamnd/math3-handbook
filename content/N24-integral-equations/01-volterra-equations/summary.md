---
title: Summary
---

- A Volterra equation of the second kind is $u = g + Ku$ with $(Ku)(t) = \int_0^t k(t, s) u(s) \, ds$ (@def:volt-equation). A linear initial value problem of the second order is such an equation (@prop:volt-from-ode).
- For a continuous kernel with $|k| \le M$ the iterated kernels satisfy $|k_n(t, s)| \le M^n (t - s)^{n-1} / (n-1)!$. Their sum $r$ is the resolvent kernel, and $u = g + Rg$ is the only solution in $C[0, T]$ and in $L^1(0, T)$ (@thm:volt-resolvent).
- Uniqueness can fail among functions that are not integrable (@pit:volt-not-integrable).
- For a kernel $m(t, s)(t - s)^{\beta - 1}$ with $0 < \beta < 1$ the same is true, and $k_n$ is continuous if $n\beta \ge 1$ (@thm:volt-weak-resolvent). For $m = \lambda/\Gamma(\beta)$ and $g = 1$ the solution is $E_\beta(\lambda t^\beta)$ (@prop:volt-mittag-leffler).
- If $k \ge 0$ and $v \le g + Kv$, then $v \le g + Rg$ (@thm:volt-comparison). This gives two inequalities of Grönwall's type (@cor:volt-gronwall) and a bound for the change of $u$ when $g$ and $k$ change (@cor:volt-stability).
- If $k$ and $\partial_1 k$ are continuous and $k(t, t) \ne 0$, then $Ku = f$ has a solution in $L^1(0, T)$ if and only if $f$ is absolutely continuous with $f(0) = 0$. The solution is unique, and it solves an equation of the second kind (@thm:volt-first-kind).
- Each $a \in L^1_{\mathrm{loc}}$ has a resolvent $r = a + a * r$ in $L^1_{\mathrm{loc}}$. If $e^{-ct} a(t)$ is integrable for some $c$, then $\hat r = \hat a / (1 - \hat a)$ for large $\operatorname{Re} z$ (@prop:volt-convolution-resolvent).
- For $a \in L^1(0, \infty)$ the resolvent is in $L^1(0, \infty)$ if and only if $1 - \hat a$ has no zero in the closed half-plane $\operatorname{Re} z \ge 0$ (@thm:volt-paley-wiener). The proof uses all characters of the algebra $\mathbb{C}\delta \oplus L^1(0, \infty)$ (@lem:volt-characters). Then bounded data give bounded solutions (@cor:volt-bounded).
- For a life with the density $f$ and the mean $\mu < \infty$, the renewal density is $h = p + \int_0^t p$ with $p \in L^1$ and $\int_0^\infty p = \frac1\mu$. So $\int_t^{t + \ell} h \to \frac\ell\mu$. If $f$ is bounded and tends to 0, then $h(t) \to \frac1\mu$ (@thm:volt-renewal).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\Delta$ | the triangle of all $(t, s)$ with $0 \le s \le t \le T$ | @sec:volt-memory |
| $K$ | the operator with the Volterra kernel $k$, $(Ku)(t) = \int_0^t k(t, s) u(s) \, ds$ | @sec:volt-memory |
| $a \circ b$ | the composition of kernels, $\int_s^t a(t, x) b(x, s) \, dx$ | @sec:volt-resolvent |
| $k_n$ | the iterated kernels, $k_1 = k$ and $k_{n+1} = k \circ k_n$ | @sec:volt-resolvent |
| $r$, $R$ | the resolvent kernel $\sum k_n$, and its operator | @sec:volt-resolvent |
| $E_\beta(z)$ | the function of Mittag-Leffler, $\sum z^n / \Gamma(n\beta + 1)$ | @sec:volt-weak |
| $\partial_1 k$ | the derivative of $k(t, s)$ in $t$ | @sec:volt-first-kind |
| $L^1_{\mathrm{loc}}$ | the functions on $(0, \infty)$ that are integrable on $(0, T)$ for each $T$ | @sec:volt-convolution |
| $a * b$ | the convolution on the half-line, $\int_0^t a(t - s) b(s) \, ds$ | @sec:volt-convolution |
| $\hat a(z)$ | the Laplace transform, $\int_0^\infty e^{-zt} a(t) \, dt$ | @sec:volt-convolution |
| $\delta$ | the unit of the algebra $\mathbb{C}\delta \oplus L^1(0, \infty)$ | @sec:volt-paley-wiener |
| $f$, $\mu$ | the density of a life and its mean | @sec:volt-renewal |
| $G(t)$ | the probability $\int_t^\infty f(s) \, ds$ of a life longer than $t$ | @sec:volt-renewal |
| $h$ | the renewal density, the resolvent of $f$ | @sec:volt-renewal |
