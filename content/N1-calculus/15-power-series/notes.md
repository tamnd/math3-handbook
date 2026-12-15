---
title: Notes
---

## History

Madhava of Sangamagrama, in Kerala around 1400, found the series for $\sin$, $\cos$ and $\arctan$, and with the last one he computed $\pi$ [@oconnor2000m]. In Europe James Gregory found the arctangent series again, and he sent the general Taylor series to John Collins in a letter of 15 February 1671, long before Brook Taylor published it in 1715 [@oconnor2000g]. Isaac Newton found the binomial series for fractional exponents in 1665, and he described it in letters of 1676 [@hairer2008, Chapter I].

John Machin found the formula @eq:ps-machin, and William Jones published it in 1706 in his *Synopsis palmariorum matheseos*, with $\pi$ to more than 100 decimal places [@oconnor2003m].

The questions of this chapter came with the rigour of the nineteenth century. Augustin-Louis Cauchy, in his *Cours d'analyse* of 1821, used the root test to find where a power series converges [@cauchy1821; @bradley2009]. The formula @eq:ps-cauchy-hadamard was forgotten, and Jacques Hadamard found it again in his thesis of 1892 [@hadamard1892]. Niels Henrik Abel proved the binomial series for all real exponents in 1826, and in the same paper @thm:abel [@abel1826]. Alfred Tauber proved the partial converse of @exr:ps-tauber in 1897 [@tauber1897].

## Where it goes

Chapter 16 defines $\exp$, $\sin$ and $\cos$ by the series of @ex:ps-exp-sin-cos, proves their laws with @thm:power-series-differentiable and @thm:cauchy-product, defines $\ln$ and $\arctan$, and proves the formula @eq:ps-machin. Chapter 17 solves differential equations by power series, as in @exr:ps-ode. The opening question, why the series for $1/(1 + x^2)$ stops at $|x| = 1$, has its answer in complex analysis (N5). The radius is the distance from the centre to the nearest point where the function cannot be extended, and $1/(1 + z^2)$ has its poles at $z = \pm i$, at the distance 1 from 0. The flat function of @ex:ps-flat has no analytic extension to complex numbers.

## Other books

[@abbott2015, Sections 6.5 and 6.6] treats power series and Taylor series with uniform convergence, and proves Abel's theorem. [@rudin1976, Chapters 3 and 8] gives the root test with the upper limit and builds the exponential function from its series. [@spivak2008] has chapters on uniform convergence and power series. [@knopp1990] has double series and the summation methods that Abel's theorem starts. [@hairer2008, Chapter I] shows how Newton and Euler computed with series.
