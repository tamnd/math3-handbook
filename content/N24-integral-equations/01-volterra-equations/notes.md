---
title: Notes
---

## History

Vito Volterra published his theory in four notes in 1896. The first one starts from the inversion of an integral with a continuous kernel that is not 0 on the diagonal. It turns the equation of the first kind into one of the second kind, as in @thm:volt-first-kind. Then it solves this equation with the iterated kernels and their sum. The second note treats kernels with the factor $(x - y)^{-\lambda}$, $0 < \lambda < 1$, and the last two let the kernel vanish at a point of the diagonal. A paper of 1897 continues them with integrals whose two limits both depend on the variable [@volterra1897]. Hermann Brunner describes these papers in detail. He also says that the names "first kind" and "second kind" come from Traian Lalesco, in 1908 [@brunner2017].

Gösta Mittag-Leffler presented the function $E_\alpha(x)$ as new in a note of 1903. Einar Hille and Jacob Tamarkin found in 1930 that it solves the equation with the kernel $(t - s)^{\beta - 1}$ [@gorenflomainardi1997].

Raymond Paley and Norbert Wiener treated the Volterra equation in Note VII of their series on Fourier transforms [@paleywiener1933], and then in their book [@paleywiener1934]. Israel Gelfand's theory of normed rings came in 1941 [@gelfand1941], so the proof in @sec:volt-paley-wiener by characters is a later one.

William Feller studied the integral equation of renewal theory in 1941 [@feller1941]. The theorem of David Blackwell for laws without a density is from 1948 [@blackwell1948]. The notes of P4 tell more about it.

## Where it goes

Chapter 2 replaces $\int_0^t$ by an integral over a fixed interval. Then the series of iterated kernels converges for small kernels only, and the resolvent kernel becomes a quotient of two entire functions of $\lambda$. Chapter 4 solves the equation of the first kind with the kernel $(t - s)^{-\alpha}$, the equation of Abel. Chapter 9 takes the convolution on the half-line with a kernel that also looks into the future. The condition of @thm:volt-paley-wiener comes back there, together with a winding number. Chapter 12 studies numerical rules like @alg:volt-trapezoid.

## Other books

[@gripenberg1990] is the standard work. Its Chapters 2 and 3 have the convolution equations with several theorems of the type of Paley and Wiener, and Chapter 9 has general kernels. [@brunner2017] is an introduction with many notes on the history. [@kress2014] puts Volterra equations next to the other equations of this volume, and its Chapter 3 has the Riesz theory that N24 takes from N7. [@gorenflo2020] is a book about the function of Mittag-Leffler. Its Chapter 3 is about $E_\beta$.

In Mathlib [@mathlib2026], the inequality of Grönwall is there in its differential form, with the function `gronwallBound` and the theorem `norm_le_gronwallBound_of_norm_deriv_right_le`. The series behind @prop:volt-convolution-resolvent is `isUnit_one_sub_of_norm_lt_one`, for an element of a complete normed ring. The beta integral is `Complex.betaIntegral`, and @eq:volt-beta-integral follows from `Complex.Gamma_mul_Gamma_eq_betaIntegral`. The convolution on a group is `MeasureTheory.convolution`. Mathlib has no Volterra equations, no function of Mittag-Leffler, no theorem of Paley and Wiener on them and no renewal theory.
