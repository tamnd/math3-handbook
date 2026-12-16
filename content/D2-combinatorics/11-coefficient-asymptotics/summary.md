---
title: Summary
---

- We write $a_n \sim b_n$ when $a_n/b_n \to 1$. Most counts have the shape $a_n \sim C K^n n^\beta$. The exponential growth rate $K$ is the largest limit point of $\lvert a_n \rvert^{1/n}$. If the ratios $a_{n+1}/a_n$ tend to $K$, so do the roots, and their approach $K(1 + \beta/n)$ suggests $\beta$.
- The radius of convergence of $\sum a_n z^n$ is $1/K$, and it is the distance from 0 to the nearest singularity of $A(z)$ in the complex plane. For nonnegative coefficients the point $z = R$ is a singularity (Vivanti and Pringsheim).
- For a rational function with a dominant root $\rho$ of the largest multiplicity $m$ on its circle, $a_n \sim \frac{P(\rho)}{Q_1(\rho)(m - 1)!} n^{m-1}\rho^{-n}$. Several dominant roots give oscillations.
- A function with one simple pole $\rho$ nearest to 0 has $a_n = c\rho^{-n} + O(r^{-n})$, where $r$ is less than the distance to the next singularity. The ordered set partitions satisfy $a_n \sim n!/\bigl(2(\log 2)^{n+1}\bigr)$, and $D_n$ is the nearest integer to $n!/e$.
- The saddle point bound: $a_n \le A(r)/r^n$ for nonnegative coefficients and every $r$. The best $r$ solves $rA'(r)/A(r) = n$. It gives $n! \ge (n/e)^n$, bounds for the Bell numbers, and $p(n) \le e^{\pi\sqrt{2n/3}}$.
- The saddle point method: $a_n$ is an integral over a circle, and at the saddle point the integrand is close to a Gaussian, so $a_n \sim A(r_n)/\bigl(r_n^n\sqrt{2\pi b(r_n)}\bigr)$ with $b(r) = r \, \frac{d}{dr}\frac{rA'(r)}{A(r)}$, under Hayman's conditions. It gives Stirling's formula and the asymptotics of the Bell numbers and of the involutions.
- The standard scale: $[z^n](1 - z)^{-\alpha} \sim n^{\alpha - 1}/\Gamma(\alpha)$. A square root singularity gives $n^{-3/2}$, by the transfer theorem of Flajolet and Odlyzko. So $C_n \sim 4^n/(\sqrt\pi n^{3/2})$, $M_n \sim \frac{3\sqrt3}{2\sqrt\pi} 3^n n^{-3/2}$, and the rooted trees satisfy $h_n \sim C\rho^{-n}n^{-3/2}$ with $1/\rho \approx 2.9558$.
- The partition numbers satisfy $2\sqrt n - 2\log n - 6 \le \log p(n) \le \pi\sqrt{2n/3}$, and $\log p(n) \sim \pi\sqrt{2n/3}$. Hardy and Ramanujan proved $p(n) \sim e^{\pi\sqrt{2n/3}}/(4\sqrt3 n)$.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $a_n \sim b_n$ | $a_n/b_n$ tends to 1 as $n \to \infty$ | @sec:acf-exponential-growth |
