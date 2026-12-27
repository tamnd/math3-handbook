---
title: Exercises
---

::: exercise exr:nsqz-diagonal {level=1}
Let $0 < \varepsilon < 1$. Find all $a, b > 0$ for which the linear map with the matrix $\operatorname{diag}(a, a, b, b)$ in the coordinates $(q_1, p_1, q_2, p_2)$ has the determinant $1$ and puts $B^4(1)$ into $Z(\varepsilon)$. How long is the longest axis of the image at least? Which of the maps with $ab = 1$ are symplectic?
:::

::: exercise exr:nsqz-sharp {level=1}
Show without @thm:nsqz-gromov that a ball $B(c, r)$ with the center $c$ lies in $Z(R)$ exactly if $r \le R - |c_1|$.
:::

::: exercise exr:nsqz-action {level=1}
Let $n = 1$, $a > 0$, $k \in \mathbb{Z}$ and $x(t) = ae^{-2\pi ikt}$. Compute $\int_x\lambda$, $\lVert x \rVert$, and $\Phi(x)$ for $K = \pi|z|^2$. For which $k$ is $x$ an orbit of $K$? What is the least period of $x$?
:::

::: exercise exr:nsqz-strip {level=1}
Let $n = 1$ and $\varepsilon > 0$. Put the disc $B^2(r)$ into the strip $\{ |q| < \varepsilon \}$ by a linear map that keeps area. Why does this not contradict @thm:nsqz-gromov?
:::

::: exercise exr:nsqz-ellipsoid {level=1}
Show that the ellipsoid $E(a, b)$ of @eq:slin-ellipsoid has a symplectic embedding in $Z(1)$ exactly if $\min(a, b) \le \pi$.
:::

::: exercise exr:nsqz-product {level=2}
Let $n \ge 2$ and $r, R > 0$.

1. Show that $\{ |z_2|^2 + \dots + |z_n|^2 < r^2 \}$ has a symplectic embedding in $Z(R)$ exactly if $r \le R$.
2. Show that $\{ q_1^2 + q_2^2 < r^2 \}$ has no symplectic embedding in $Z(R)$ for any $R$.
:::

::: exercise exr:nsqz-polydisc {level=2}
Let $P = \{ \pi|z_1|^2 < 1, \ \pi|z_2|^2 < 1 \}$ in $\mathbb{R}^4$.

1. Suppose that $P$ has a symplectic embedding in $B^4(r)$. Which bound for $\pi r^2$ comes from the volume, and which from @thm:nsqz-gromov? For which $r$ is $P \subseteq B^4(r)$? Ekeland and Hofer proved that no smaller ball is possible [@ekelandhofer1990].
2. Answer the first two questions for a symplectic embedding of $B^4(r)$ in $P$. Which bound is sharp?
:::

::: exercise exr:nsqz-weights {level=2}
For $s \ge 2$ let $W_s = \sum_{k + l = s}\frac1{kl}$ with $k, l \ge 1$, the first factor in the proof of @lem:nsqz-l4. Show that $W_2 = W_3 = 1$, that $W_{s + 1} < W_s$ for $s \ge 3$, and that $W_s \to 0$.
:::

::: exercise exr:nsqz-slow {level=2}
Let $0 < m < \pi$. Find a smooth function $H$ with compact support in $Z(1)$, with $0 \le H \le m$ and with $H = m$ near $0$, that has no orbit of period $1$ except the constant ones.
:::

::: exercise exr:nsqz-gradient {level=2}
Let $K = (\pi + \varepsilon)|z|^2$ on $\mathbb{R}^{2n}$ with $0 < \varepsilon < \pi$. Compute $\nabla\Phi_N$. For which $k$ is $\Phi_N$ positive on all loops $x_ke^{-2\pi ikt}$ with $x_k \ne 0$, and for which $k$ is it negative on them? Find the dimension of the sum of these spaces in both cases.
:::

::: exercise exr:nsqz-outside-orbits {level=2}
Let $f$ be a smooth function of one variable, and let $q$ be the form @eq:nsqz-q. For $x(0) \ne 0$ put $q_0 = q(x(0))$. Show that the orbit of $f(q)$ through $x(0)$ has the period $1$ exactly if $f'(q_0)\mu_j$ is a multiple of $\pi$ for each $j$ with $x_j(0) \ne 0$. Show that its action is $f'(q_0)q_0 - f(q_0)$. Find all $q_0$ and the actions for $n = 2$, $f(s) = s^2$ and $M = 2$.
:::

::: exercise exr:nsqz-reverse {level=2}
For a loop $x$ let $y(t) = x(-t)$ and $w(t) = \overline{x(-t)}$. What do the maps $x \mapsto y$ and $x \mapsto w$ do with $E_N^+$, with the norm @eq:nsqz-norm and with $\int_x\lambda$? Which equation does $w$ satisfy, if $x' = X_K(x)$?
:::

::: exercise exr:nsqz-translate {level=2}
Let $\varphi$ be a symplectic embedding of an open neighborhood of the *closed* ball $|z| \le r$ in $\mathbb{R}^{2n}$, and let $\varphi(\{ |z| \le r \}) \subset Z(R)$. Show that $r < R$.
:::

::: exercise exr:nsqz-planes {level=3}
Let $n \ge 2$ and $u, v \in \mathbb{R}^{2n}$, and let $T(x) = (\langle u, x\rangle, \langle v, x\rangle) \in \mathbb{R}^2$.

1. Let $u$ and $v$ be the unit vectors of $q_1$ and $q_2$, and let $\varepsilon > 0$. Find a linear symplectic map $A$ such that $T(A(B^{2n}(1)))$ has an area less than $\varepsilon$.
2. Show that the area of $T(A(B^{2n}(1)))$ is at least $\pi|\omega_0(u, v)|$ for all $u$, $v$ and each linear symplectic map $A$.
:::

::: exercise exr:nsqz-winding {level=3}
This is the linking argument for @fig:nsqz-linking. In $\mathbb{R}^3$ with the coordinates $(y, s, u)$ let $\Gamma = \{ y = 0, \ s^2 + u^2 = 1 \}$ and $\Sigma = \{ u = 0, \ |y| \le 2, \ 0 \le s \le 2 \}$. Let $\psi_\sigma \colon \Sigma \to \mathbb{R}^3$ be continuous in $(\sigma, x)$ for $0 \le \sigma \le 1$, and let $\psi_0(x) = x$. Suppose that $\psi_\sigma(\partial\Sigma)$ does not meet $\Gamma$, for each $\sigma$. Show that $\psi_1(\Sigma)$ meets $\Gamma$. Use only the degree of loops in the circle (@def:fgrp-loop-degree). Give an example that fails without the condition on $\partial\Sigma$.
:::

::: exercise exr:nsqz-sphere-cylinder {level=4 source=gromov1985}
Let $n \ge 2$, and let $S^2$ be the round sphere with the area $a$ and its area form. Show that $B^{2n}(r)$ has a symplectic embedding in $S^2 \times \mathbb{R}^{2n - 2}$ exactly if $\pi r^2 \le a$. You may use the stated @thm:jhol-spheres-exist. Why does @thm:nsqz-gromov not give the result at once?
:::

::: exercise exr:nsqz-compute {level=3 compute=true}
Let $n = 1$ and $h(t) = \frac{\chi(t)}{\chi(t) + \chi(1 - t)}$, with $\chi(t) = e^{-1/t}$ for $t > 0$ and $\chi = 0$ for $t \le 0$. For $c \in [0, \frac15]$ let $w = |z|^2(1 + cq)$, and let $H = 4\bigl(1 - h(\frac{w - .1}{.6})\bigr)$ for $|z| < 1$ and $H = 0$ elsewhere. Put $K = 4 - H$. Find a critical point of $\Phi_8$ with a positive value for $c = \frac15$. Begin with the largest value of $\Phi(se)$ for $c = 0$, and go to $c = \frac15$ in six steps with Newton's method. Compute the integrals with $64$ samples. Check the result with a numerical solution of $x' = X_K(x)$.
:::

::: exercise exr:nsqz-lean {level=2 lean=true}
Prove the weighted inequality @eq:nsqz-weighted-cs in Lean for real numbers. The index $k$ of the text is `p.1 + 1`.

```lean
open Finset in
example (s : ℕ) (a : ℕ → ℝ) :
    (∑ p ∈ antidiagonal s, a p.1 * a p.2) ^ 2 ≤
      (∑ p ∈ antidiagonal s, 1 / (((p.1 : ℝ) + 1) * (p.2 + 1))) *
        ∑ p ∈ antidiagonal s,
          ((p.1 : ℝ) + 1) * (p.2 + 1) * (a p.1 ^ 2 * a p.2 ^ 2) := by
  sorry
```
:::
