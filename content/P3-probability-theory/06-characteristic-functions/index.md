---
title: Characteristic functions and Lévy's continuity theorem
---

Draw $10\,000$ values of the standard Cauchy law, with the density $1/(\pi(1 + x^2))$. @ex:slaw-cauchy-means showed that their running means do not settle. With seed $1$ the Go program of this chapter gives the means $-0.4853$, $1.5999$ and $1.0232$ after $100$, $1000$ and $10\,000$ values. The moment generating function does not help either: $\mathbb{E}[e^{tX}] = \infty$ for each $t \ne 0$. Now replace the real exponential $e^{tx}$ by the complex exponential $e^{itx} = \cos tx + i \sin tx$, which has the modulus $1$. Its mean over the sample is a complex number for each $t$, and it is close to $e^{-\lvert t \rvert}$. At $t = 1$ the program gives $0.3568 - 0.0027i$, against $e^{-1} = 0.3679$. @fig:chf-opening draws the whole curve.

::: figure fig:chf-opening {fig=p3-chf-opening width=1.0 panels=2}
The mean of $e^{itx}$ over $10\,000$ standard Cauchy values, at $81$ points $t$ of $[-5, 5]$. (a) The real part (dots), against $e^{-\lvert t \rvert}$. (b) The imaginary part (dots), whose exact value is $0$, with a band of the width $1/\sqrt{10\,000} = 0.01$ on each side (shaded). The values come from the generator of numpy with seed $1$.
:::

The function $\varphi_X(t) = \mathbb{E}[e^{itX}]$ is the characteristic function of $X$. It exists for each law and each real $t$, it fixes the law, and it turns sums of independent variables into products. These three facts make it the main tool for the limit laws of probability. This chapter proves them. The inversion formula recovers the law from $\varphi_X$. The derivatives of $\varphi_X$ at $0$ give the moments, with a Taylor bound for $e^{ix}$ that controls the error. Lévy's continuity theorem says that laws converge weakly if and only if their characteristic functions converge, provided the limit is continuous at $0$. With these tools we prove the theorems that P1 used without proof: the uniqueness and continuity theorems for moment generating functions, and the central limit theorem for each law with a finite variance. The last section extends the theory to random vectors with the device of Cramér and Wold, and shows which functions are characteristic functions.

The Go examples compute the empirical characteristic functions of seeded samples and invert characteristic functions to densities. They name a seed $s$ for the generator `rand.New(rand.NewPCG(s, 2026))` of Go. The figure programs use the generator of numpy, so their samples differ from those of the Go examples.

## Goals

After this chapter you can:

- compute with complex random variables and their means, and use $\lvert \mathbb{E}[Z] \rvert \le \mathbb{E}\lvert Z \rvert$;
- find the characteristic functions of the common laws, and those of sums of independent variables;
- recover a law, a density or an atom from its characteristic function with the inversion formula;
- get the moments from the derivatives of a characteristic function, and bound the error of its Taylor expansion;
- prove Lévy's continuity theorem, and use the tail bound to show that a family of laws is tight;
- prove the uniqueness and continuity theorems for moment generating functions, and the central limit theorem;
- use the Cramér-Wold device for random vectors, and apply Pólya's criterion to show that a function is a characteristic function.

## Prerequisites

From P1 you need moment generating functions (Chapter 9) and the central limit theorem with its proof by moment generating functions (Chapter 11). From N1 you need Taylor's theorem (Chapter 9). From N6 you need the convergence theorems and the integrals that depend on a parameter (Chapter 6), with Fubini's theorem (Chapter 7). From Chapters 2, 3 and 5 you need expectations, independence, tightness and Prokhorov's theorem.
