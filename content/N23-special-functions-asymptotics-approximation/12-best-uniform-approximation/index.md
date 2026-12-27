---
title: "Best polynomial approximation and Chebyshev's alternation theorem"
---

Suppose that a program must compute $e^x$ for $-1 \le x \le 1$ with two multiplications. A polynomial of degree 2 needs no more, for example $1 + x + \frac{x^2}{2}$, the beginning of the Taylor series. Its error at $x = 1$ is $0.218$. The polynomial $0.989040 + 1.130184 \, x + 0.554041 \, x^2$ takes the same work, and its error is at most $0.0451$ on the whole interval. No polynomial of degree 2 does better. @fig:chba-exponential shows both errors.

::: figure fig:chba-exponential {fig=n23-chba-exponential width=0.8}
The error $e^x - p(x)$ on $[-1, 1]$ for two polynomials $p$ of degree 2. The dashed curve belongs to $1 + x + \frac{x^2}{2}$ and ends at $0.2183$. The solid curve belongs to the best polynomial. It takes the values $\pm 0.04502$ with alternate signs at the four marked points $-1$, $-0.4370$, $0.5601$ and $1$.
:::

The error of the best polynomial touches two horizontal levels four times, with alternate signs. Chebyshev found this pattern for polynomials, and N3 has a proof. This chapter asks how far it goes. Which spaces of functions have exactly one best approximation for each continuous function? The answer is a condition on the number of zeros, and for such spaces the alternate signs come back.

The pattern does more than describe the best approximation. It gives a lower bound for the error of all other ones, and it gives a method that converges like a geometric series. It explains why a polynomial that is small on $[-1, 1]$ cannot grow faster than a Chebyshev polynomial outside. At the end we replace polynomials by quotients of polynomials. For $|x|$ the error then falls from the size $\frac1n$ to less than $3 e^{-\sqrt n}$.

## Goals

After this chapter you can:

- decide if a space of functions is a Haar space, and say what this means for best approximation;
- show with a few points and signs that an approximation is the best one, or how far it is from the best;
- use strong uniqueness to say how much the best approximation moves when the function moves;
- compute a best approximation with the exchange method, and explain why the method converges;
- bound a polynomial and its derivatives outside $[-1, 1]$ by its size on $[-1, 1]$;
- find the best approximation in the mean by interpolation at the zeros of a Chebyshev polynomial;
- say what the type of a rational function is, and prove Newman's bound for $|x|$.

## Prerequisites

From N3 you need the best uniform approximation by polynomials (@def:sw-best-approximation) and the polynomials $T_n$ with $T_n(\cos \theta) = \cos n\theta$ (@def:sw-chebyshev-polynomial). The [[equioscillation|equioscillation theorem]] (@thm:sw-equioscillation) is a special case of what follows, and our proofs do not use it. You also need compact sets: the extreme value theorem (@thm:mcont-extreme-value), the theorem of Heine and Borel (@thm:cpt-heine-borel) and the properties of finite-dimensional normed spaces (@cor:nsp-finite-dim). From N1 you need the intermediate value theorem (@thm:intermediate-value) and Rolle's theorem (@thm:rolle). From A2 you need Lagrange's interpolation formula (@prop:dual-lagrange). The section on the mean uses dominated convergence from N6 (@thm:mct-dominated).

From this volume you need only the name of the polynomials $U_n$ of @def:opol-classical, with $U_{n-1}(\cos \theta) = \frac{\sin n\theta}{\sin \theta}$. No proof of the text uses Chapters 1 to 11.

All functions in this chapter have real values, except where we say something else. $K$ is a compact metric space with at least one point, and $C(K)$ is the space of the continuous functions $f \colon K \to \mathbb{R}$ with the norm $\lVert f \rVert = \max_K |f|$. The distance from $f$ to a set $V \subseteq C(K)$ is $\operatorname{dist}(f, V) = \inf_{v \in V} \lVert f - v \rVert$. As in A1, $\mathcal{P}_n$ is the space of the real polynomials of degree at most $n$. Its dimension is $n + 1$. We write $E_n(f)$ for the distance from $f \in C[-1, 1]$ to $\mathcal{P}_n$. The number $\operatorname{sgn} t$ is $1$, $0$ or $-1$ for $t > 0$, $t = 0$ or $t < 0$. The *error* of an approximation $v$ of $f$ is the function $f - v$: the function minus the approximation.
