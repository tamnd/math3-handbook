---
title: Summary
---

- For a power series $f(x) = \sum a_n x^n$ the difference between $s_N$ and $f(1 - \frac1N)$ is at most $\frac1N \sum_{n \le N} n |a_n| + \sup_{n > N} n |a_n|$ in absolute value. If $n a_n \to 0$ and $f(x) \to s$, then $\sum a_n = s$ (@thm:taub-tauber-first). If $f(x) \to s$, then $\sum a_n = s$ exactly if $\frac1n \sum_{k \le n} k a_k \to 0$ (@thm:taub-tauber-second).
- If $d_n \ge 0$ and $(1 - x) \sum d_n x^n \to A$, then $\frac1N \sum_{n \le N} d_n \to A$ (@thm:taub-karamata). The proof puts a function with a jump between two polynomials.
- If the $a_n$ are real, $n a_n \ge -C$ and $f(x) \to s$ as $x \to 1-$, then $\sum a_n = s$ (@thm:taub-hardy-littlewood). For complex terms the condition is $n |a_n| \le C$ (@cor:taub-littlewood).
- If $\hat g$ is 0 outside $[-A, A]$ and $\hat k$ has no zero on $[-A, A]$, then $g = k * u$ with $u \in L^1(\mathbb{R})$ (@lem:taub-division).
- Let $\hat k$ have no zero and let $h$ be bounded. If $k * h \to c \, \hat k(0)$ at infinity, then $g * h \to c \, \hat g(0)$ for each $g \in L^1(\mathbb{R})$ (@thm:taub-wiener). The same holds for a family of kernels without a common zero (@cor:taub-wiener-family). The translates of $k$ have dense linear combinations in $L^1(\mathbb{R})$ exactly if $\hat k$ has no zero (@thm:taub-closure).
- If $h$ is also slowly decreasing, then $h(x) \to c$ (@thm:taub-pitt).
- The kernel of the Abel means has the transform $\Gamma(1 + 2\pi i \xi)$, which has no zero (@prop:taub-abel-kernel). So Pitt's theorem gives Littlewood's theorem again.
- The mean of $\psi(x)/x$ with the kernel $K$ has a limit, by the size of $\ln \lfloor x \rfloor !$ (@lem:taub-ingham). The transform of $K$ contains the factor $\zeta(1 + 2\pi i \xi)$, and it has no zero (@lem:taub-kernel-transform). This proves $\psi(x) \sim x$ and $\pi(x) \sim \frac{x}{\ln x}$ (@thm:taub-prime-number).
- If $a_n \ge 0$ and $\sum a_n n^{-s} - \frac{c}{s - 1}$ is continuous up to the line $\operatorname{Re} s = 1$, then $\frac1x \sum_{n \le x} a_n \to c$ (@cor:taub-ikehara-dirichlet). This is a form of the theorem of Wiener and Ikehara (@thm:taub-wiener-ikehara).
- These theorems give limits and no rates. From $\psi(x) \sim x$ follows $\sum_{n \le x} \mu(n) = o(x)$ (@prop:taub-mobius).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $s_n$, $s(t)$ | the partial sum of $\sum a_n$ up to the index $n$, or over all $n \le t$ | @sec:taub-opening |
| $k * h$ | the convolution $\int_{\mathbb{R}} k(x - u) h(u) \, du$, a mean of $h$ | @sec:taub-opening |
| $w_n$ | the sum $\sum_{k=1}^{n} k a_k$ | @sec:taub-tauber |
| $F_\lambda$ | the Fejér kernel on the line, with a triangle as transform | @sec:taub-division |
| $V_r$, $V_{r, \xi_0}$ | the kernel $2F_{2r} - F_r$ with a trapezoid as transform, and its shift to $\xi_0$ | @sec:taub-division |
| $\Lambda(n)$ | $\ln p$ for a power $n = p^j$, $j \ge 1$, of a prime $p$, and 0 otherwise | @sec:taub-prime |
| $\psi(x)$ | the sum of $\Lambda(n)$ over $n \le x$ | @sec:taub-prime |
| $\pi(x)$ | the number of primes up to $x$ | @sec:taub-prime |
| $T(x)$ | $\ln \lfloor x \rfloor !$ | @sec:taub-prime |
| $K$ | the kernel $2k(v) - k(v - 1) - k(v - \sqrt2)$ with $k(v) = e^{-v} \lfloor e^v \rfloor$ for $v \ge 0$ | @sec:taub-prime |
| $\mu(n)$, $M(x)$ | the Möbius function and its sum over $n \le x$ | @sec:taub-remainder |
