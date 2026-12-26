---
title: Exercises
---

::: exercise exr:sosc-two-masses {level=1}
Two equal masses $m$ sit between two walls and are joined by three equal springs of stiffness $k$. Find the normal frequencies and the shapes of the modes for motions along the line.
:::

::: exercise exr:sosc-free-chain {level=1}
Three equal masses $m$ on a line are joined by two springs of stiffness $k$, and nothing else holds them. Find the three roots $\lambda$ and their shapes. Which one is a zero mode?
:::

::: exercise exr:sosc-peak {level=1}
For $y'' + 0.1y' + y = \cos\Omega t$ find the amplitude of the periodic solution at $\Omega = 0.9$, $1$, $1.1$ and $2$. Where is the largest amplitude, and how large is it?
:::

::: exercise exr:sosc-well {level=1}
Find the equilibrium of $L = \frac12v^2 - \frac12q^2 - \frac1q$ on $q > 0$. Is it stable? Find the frequency of the small oscillations.
:::

::: exercise exr:sosc-equilibria {level=2}
Prove @prop:sosc-equilibria.
:::

::: exercise exr:sosc-double {level=2}
Start from the two equations @eq:lagm-double-equations. Linearize them at $\theta_1 = \theta_2 = 0$ and find $\nu^2 = 2 \mp \sqrt2$. Then do the same at $\theta_1 = 0$, $\theta_2 = \pi$, and describe the motions of the linearized system there.
:::

::: exercise exr:sosc-beat-period {level=2}
In @ex:sosc-beats both amplitudes in @eq:sosc-beats have the slow factor with the frequency $\frac12(\nu_2 - \nu_1)$. Explain why the period of the beat is $2\pi/(\nu_2 - \nu_1)$ and not twice this time. Show that for a weak spring it is close to $2\pi\sqrt{g/\ell}/\eta$.
:::

::: exercise exr:sosc-co2-modes {level=2}
Derive the roots and the shapes of @ex:sosc-co2 for any ratio $r > 0$. What happens to the three modes as $r \to \infty$?
:::

::: exercise exr:sosc-stiffer {level=2}
Prove @prop:sosc-stiffer. Give an example with $n = 1$ in which part 2 fails without its condition on $U_0$.
:::

::: exercise exr:sosc-two-forms {level=2}
Show that no basis of $\mathbb{R}^2$ makes both $\frac12(x^2 - y^2)$ and $xy$ diagonal.
:::

::: exercise exr:sosc-normal-modes {level=3}
Prove @thm:sosc-normal-modes with the matrix $A$ of @eq:sosc-reduced.
:::

::: exercise exr:sosc-lagrange-dirichlet {level=3}
Prove @thm:sosc-lagrange-dirichlet. Say where you use that the minimum is strict, and why a neighborhood is enough.
:::

::: exercise exr:sosc-chain {level=3}
Prove @prop:sosc-chain. Show also that the $n$ shapes are orthogonal.
:::

::: exercise exr:sosc-interlace {level=3}
Prove @prop:sosc-interlace. Then show that $\lambda_k < \lambda_k' < \lambda_{k+1}$ for all $k$ when the $\lambda_k$ are all different and no shape $s_k$ lies in $H$.
:::

::: exercise exr:sosc-rayleigh1877 {level=4 source=rayleigh1877}
In The Theory of Sound, Rayleigh finds the lowest frequency of a string from a guess of its shape. A string of length $l$, density $\rho$ and tension $F$ has the energies $\frac12\rho\int y_t^2\,dx$ and $\frac12F\int y_x^2\,dx$. Its ends $x = \pm l/2$ are fixed. Take the shape $y = 1 - \lvert 2x/l\rvert^n$ with $n \ge 1$.

1. Show that the quotient of the energies gives $\nu^2 = \frac{2(n + 1)(2n + 1)}{2n - 1}\,\frac{F}{\rho l^2}$.
2. Find the best $n$ and the value of the factor there. Compare with the factors for $n = 1$ and $n = 2$, and with the true factor $\pi^2$.
3. Prove that every shape with $y(\pm l/2) = 0$ gives a factor of at least $\pi^2$. Put $y = \cos(\pi x/l)\,w$.
:::

::: exercise exr:sosc-kapitza1951 {level=4 source=kapitza1951}
Kapitza showed the stable upright pendulum with a rod of $15$ to $30$ cm, driven by the motor of a sewing machine. The motor made $2000$ to $7000$ turns per minute, and the amplitude was a few millimeters. He explained it by splitting the angle into a slow and a fast part. Follow him for $q'' = -\frac1\ell(g - d\,\Omega^2\cos\Omega t)\sin q$.

1. Let $q = \bar{q} + \xi$ with $\xi$ small and fast. Keep only the largest fast terms, $\xi'' = \frac{d\,\Omega^2}{\ell}\cos\Omega t\sin\bar{q}$ with $\bar{q}$ fixed, and find $\xi$.
2. Expand $\sin q$ to first order in $\xi$ and take the mean over one period. Show that $\bar{q}'' = -\frac{g}{\ell}\sin\bar{q} - \frac{d^2\Omega^2}{2\ell^2}\sin\bar{q}\cos\bar{q}$.
3. Write this as $\bar{q}'' = -V'(\bar{q})$. Find all equilibria and their stability. When is the upright position stable, and how far can the rod lean before it falls?
4. Which steps are not proved?
:::

::: exercise exr:sosc-compute {level=2 compute=true}
Use `Inverted` to compute the trace of the inverted pendulum with $d/\ell = 0.1$ and $g/\ell = 1$ for $\Omega = 10, 10.5, \dots, 20$. What is the first of these rates with $\lvert\operatorname{tr}M\rvert < 2$? Compare the values with $2 - 4\pi^2(\frac12\alpha^2 - 1/\Omega^2)$.
:::

::: exercise exr:sosc-lean {level=2 lean=true}
Prove in Lean that a positive definite matrix has positive eigenvalues, and that all $\lambda$ with $U_0x = \lambda T_0x$, $x \ne 0$, are positive when $T_0$ and $U_0$ are positive definite. Useful facts are `Matrix.PosDef.eigenvalues_pos` and `Matrix.PosDef.dotProduct_mulVec_pos`.

```lean
import Mathlib.Analysis.Matrix.PosDef

open Matrix

example {n : Type*} [Fintype n] [DecidableEq n] (A : Matrix n n ℝ) (hA : A.PosDef) (i : n) :
    0 < hA.isHermitian.eigenvalues i := by
  sorry

example {n : Type*} [Fintype n] (T U : Matrix n n ℝ) (hT : T.PosDef) (hU : U.PosDef)
    (x : n → ℝ) (hx : x ≠ 0) (c : ℝ) (h : U *ᵥ x = c • (T *ᵥ x)) : 0 < c := by
  sorry
```
:::

::: lean exr:sosc-lean
:::
