---
title: "Link: Poisson's formula in Fourier analysis"
---

This section is for the readers of N8 Fourier Analysis. The later chapters do not depend on it.

## Poisson's formula in Fourier analysis {#sec:anzf-n8-link link=N8}

N8, Chapter 7 is about Poisson's formula itself. It uses the same integral $\hat f(\xi) = \int f(x) \, e^{-2\pi i \xi x} \, dx$ as this chapter, and it calls the sum of the shifts the periodization of $f$. Two things are different.

First, the hypotheses are weaker. @thm:psum-poisson asks that $f$ is continuous and that both $f$ and $\hat f$ are at most $C (1 + |x|)^{-1 - \delta}$ for some $\delta > 0$. No derivative is needed. The decay of $\hat f$ takes the place of the second derivative in Step 3 of our proof. The rest of the proof is the same as here: the coefficients of the periodization are the numbers $\hat f(k)$, and a continuous function with summable coefficients is the sum of its Fourier series. N8 has this last fact from the general theory of Fourier series, where @lem:anzf-fourier-sum is a direct proof for one case.

Second, the formula works in more dimensions. For a lattice $L$ in $\mathbb{R}^n$, @thm:psum-lattice says that the sum of $f$ over $L$ is the sum of $\hat f$ over the dual lattice $L^*$, divided by the volume of a cell of $L$. For $L = c\mathbb{Z}$ this is the second question of the check in Section 2.2. The theta functions of lattices satisfy a rule like $\theta(\frac1t) = \sqrt t \, \theta(t)$, and it is the start of the theory of modular forms.

The proof of the functional equation in N5 can now be read in one line. The Gaussian is its own Fourier transform, Poisson's formula turns this into the rule for $\theta$, and the integral of $\theta$ against $t^{s/2 - 1}$ turns the rule into $\xi(s) = \xi(1 - s)$. Chapter 4 does the same for a character $\chi$ modulo $q$. There the shift $a = \frac kq$ in @cor:anzf-theta-shift appears, and the Gauss sum comes from adding over $k$ with the weights $\chi(k)$.
