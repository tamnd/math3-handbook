---
title: Summary
---

- If $[X, Y] = 0$, then $\exp X \exp Y = \exp(X + Y)$ (@lem:gexp-commuting). A discrete subgroup of $\mathbb{R}^n$ has a basis of independent vectors (@lem:gexp-discrete). So a connected abelian Lie group is $T^k \times \mathbb{R}^{n - k}$ (@thm:gexp-abelian).
- The left velocity of $\exp X(t)$ is $\beta(\operatorname{ad} X) X'$ with $\beta(z) = (1 - e^{-z})/z$ (@thm:gexp-derivative). So $\exp$ is a local diffeomorphism at $X$ exactly if $\operatorname{ad} X$ has no eigenvalue $2\pi i k$ with an integer $k \ne 0$ (@cor:gexp-regular).
- If $C(|X| + |Y|) < \ln 2$ for a norm with $|[X, Y]| \le C|X||Y|$, then $\exp X \exp Y = \exp(X * Y)$. Here $X * Y$ is an integral (@thm:gexp-bch-integral), and a series of brackets with a bound for the remainder (@thm:gexp-dynkin). It begins with @eq:gexp-low. For a nilpotent Lie algebra it is finite, and it holds for all $X$ and $Y$ (@prop:gexp-nilpotent).
- Two Lie groups are locally isomorphic exactly if their Lie algebras are isomorphic (@cor:gexp-local-group).
- Coordinates of the first and the second kind are charts near $e$ (@prop:gexp-coordinates). In those of the first kind the product, the inverse and all homomorphisms are analytic (@prop:gexp-analytic).
- A continuous homomorphism is smooth (@thm:gexp-continuous-smooth), so the smooth structure of a Lie group is determined by its topology (@cor:gexp-unique-smooth).
- A Lie group has no small subgroups (@prop:gexp-no-small-subgroups). A locally compact group is, on an open subgroup, a limit of Lie groups (@thm:gexp-gleason-yamabe).
- A recursion computes the parts of $X * Y$ (@prop:gexp-recursion). A splitting method has an error of order $h$, and a symmetric one of order $h^2$ (@prop:gexp-splitting).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\exp X$ | the exponential map of $G$ at $X \in \mathfrak{g}$ | @sec:gexp-abelian |
| $g^{-1} g'$ | the left velocity of a curve $g(t)$ in $G$ | @sec:gexp-derivative |
| $\beta(z)$ | the power series of $(1 - e^{-z})/z$ | @sec:gexp-derivative |
| $\ell(w)$ | the power series of $\log w/(w - 1)$ at $1$ | @sec:gexp-bch |
| $X * Y$ | the element $\log(\exp X \exp Y)$ of $\mathfrak{g}$, given by the series | @sec:gexp-bch |
| $Z_n$ | the part of degree $n$ of $X * Y$ | @sec:gexp-bch |
| $\kappa(z)$ | the power series of $\frac{z}{2} \coth \frac{z}{2}$ | @sec:gexp-computing |
