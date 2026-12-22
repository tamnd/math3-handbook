---
title: Fourier analysis on finite abelian groups and the fast Fourier transform
---

Which waves live on a clock with eight hours? A wave gives each hour a number of modulus $1$, and it turns the addition of hours into the multiplication of numbers. The value at the hour $1$ decides all the others, and eight steps must lead back to the start. So this value is one of the eight eighth roots of unity, and the clock has exactly eight waves (@fig:fagr-opening).

::: figure fig:fagr-opening {fig=n8-fagr-opening width=1.0}
The eight waves $\chi_k(j) = e^{2\pi i jk/8}$ on the clock $\mathbb{Z}/8\mathbb{Z}$. Each circle shows the values of one wave, with the hours $j$ at the points where they fall, and segments from $\chi_k(j)$ to $\chi_k(j + 1)$. The waves $\chi_k$ and $\chi_{8-k}$ run through the same points in opposite directions.
:::

Every function on the clock is a sum of these eight waves, and no question of convergence arises. The same holds for each finite abelian group. The groups $\mathbb{Z}/N\mathbb{Z}$ give the discrete transform of sound and pictures. The units modulo $q$ give Dirichlet's tool for primes in arithmetic progressions, and the lists of $n$ bits give a transform with the signs $1$ and $-1$ only. On $1024$ points a transform by its definition takes about a million multiplications. The fast Fourier transform needs $5120$ of them, and it also multiplies long numbers.

## Goals

After this chapter you can:

- find all characters of a finite abelian group that is given as a product of cyclic groups;
- expand a function on such a group in its characters, and prove inversion, Plancherel's identity and the convolution rule;
- write the indicator of a residue class as a sum of Dirichlet characters, and say how this leads to primes in progressions;
- diagonalize circulant matrices, compute a Walsh-Hadamard transform, and bound the time a random walk takes to mix;
- derive the radix-2 fast Fourier transform, count its multiplications, and program it by recursion and in place;
- multiply polynomials and integers with three transforms.

## Prerequisites

From A2 you need the discrete Fourier transform (@def:cip-dft, @prop:cip-dft-unitary). From S23 you need the roots of unity (@def:uni-root-of-unity) and the sums of their powers (@prop:uni-power-sums). From F1 you need the residue classes (@def:residue-class), inverses modulo $n$ (@prop:inverse-mod-n), Euler's function $\varphi$ (@def:euler-phi) and the Chinese remainder theorem (@thm:chinese-remainder). The few words about groups that the chapter uses are explained in Section 9.2. Chapters 1 and 3 are the model for the formulas on the circle, but no proof here depends on them.
