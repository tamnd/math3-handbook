---
title: The lines of hydrogen
---

In 1885 Balmer found that the four visible lines of hydrogen have wavelengths $B n^2/(n^2 - 4)$ for $n = 3, 4, 5, 6$, with one constant $B$ [@balmer1885]. Their frequencies are proportional to
$$ \frac14 - \frac1{n^2} , \qquad n = 3, 4, 5, \ldots $$ {#eq:schr-balmer}
Let $H = -\Delta - 1/|x|$ on $L^2(\mathbb{R}^3)$. @sec:schr-hydrogen proves that its negative eigenvalues are $E_n = -1/(4n^2)$. Then
$$ E_n - E_2 = \frac14 \Big( \frac14 - \frac1{n^2} \Big) , $$
so the differences of the eigenvalues are Balmer's numbers. In quantum mechanics a state of energy $E_n$ falls to the state of energy $E_2$ and emits light of frequency proportional to $E_n - E_2$.

Chapter 9 showed that $H$ has infinitely many negative eigenvalues (@thm:mmax-coulomb-infinite), and Chapter 8 that $\sigma_{ess}(H) = [0, \infty)$ (@ex:essp-hydrogen). This chapter proves that the numbers $-1/(4n^2)$ are all the negative eigenvalues, and that the multiplicity of $E_n$ is $n^2$. The proof reduces $H$ to operators on the half-line with spherical harmonics, and solves the radial equation by a power series that must end. We first solve the simpler oscillator, where operators of first order do the work.

::: check chk:schr-opening
1. Show that the frequencies of @eq:schr-balmer increase with $n$ and tend to $\frac14$.
2. The Lyman lines are the transitions down to $n = 1$. Which numbers replace $\frac14 - \frac1{n^2}$?
:::
