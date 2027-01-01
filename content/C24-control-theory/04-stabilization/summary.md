---
title: Summary
---

- A law $u = Kx$ that uses the four states of the cart and the broom gives the closed loop any characteristic polynomial. A law that uses only the angle and its rate does not hold the cart (@sec:stbz-opening).
- For a controllable pair with one input, exactly one $K$ gives a prescribed polynomial $p$, and @thm:stbz-ackermann gives it as $K = -e_n^{\mathsf T} \mathcal{C}(A, b)^{-1} p(A)$.
- Heymann's lemma reduces many inputs to one (@lem:stbz-heymann). Every real monic $p$ of degree $n$ is the polynomial of some $A + BK$ if and only if $(A, B)$ is controllable (@thm:stbz-pole-placement).
- These three conditions are equivalent to stabilizability: the Hautus rank holds for $\operatorname{Re} \lambda \ge 0$, $A_{22}$ is Hurwitz, and each start can be steered to $0$ (@thm:stbz-stabilizable). For a controllable pair the gain $-B^{\mathsf T} V_T^{-1}$ works for each $T > 0$ (@prop:stbz-kleinman-bass).
- An observer with $A - LC$ Hurwitz exists exactly for detectable pairs (@prop:stbz-observer). With the law $u = K \hat x$ the closed loop has the eigenvalues of $A + BK$ and of $A - LC$ (@thm:stbz-separation). A dynamic controller exists if and only if the plant is stabilizable and detectable (@thm:stbz-output-feedback).
- No continuous static law $u = g(x)$ makes the double integrator asymptotically stable (@prop:stbz-static-fails). For one input and one output, the stabilizing static gains form finitely many open intervals (@prop:stbz-intervals).
- A Hurwitz linear part gives local asymptotic stability, and an uncontrollable eigenvalue with positive real part makes each $C^1$ law fail (@thm:stbz-linearization). Integral action removes a constant error when the rank condition @eq:stbz-integral-rank holds (@thm:stbz-integral-action).
- The stabilizing gains need not form a convex set, but the pairs $(P, Y)$ of @eq:stbz-lmi do (@prop:stbz-lmi). One solution for the corners of a polytope of plants gives one gain for all plants in the hull, even when the plant changes with time (@prop:stbz-polytope).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $K$ | the gain of the state feedback $u = Kx$ | @sec:stbz-opening |
| $V_T$ | the Gramian of $(-A, B)$ on $[0, T]$ in the gain $-B^{\mathsf T} V_T^{-1}$ | @sec:stbz-stabilizable |
| $\hat x$ | the state of the observer | @sec:stbz-observer |
| $L$ | the gain of the observer, with the error matrix $A - LC$ | @sec:stbz-observer |
| $M$ | the matrix of the closed loop with an observer | @sec:stbz-observer |
| $N$ | the matrix of the closed loop with a dynamic controller | @sec:stbz-observer |
| $J$ | the gain of the static law $u = Jy$ | @sec:stbz-static |
| $S$ | the set of stabilizing static gains of one loop | @sec:stbz-static |
| $\bar A$ | the matrix of the plant with the integral $z$ of the error added to the state, with the input matrix $\bar B$ | @sec:stbz-nonlinear |
| $P$ | the positive definite unknown of the matrix inequality, with $K = Y P^{-1}$ | @sec:stbz-lmi |
| $Y$ | the unknown $Y = KP$ of the matrix inequality | @sec:stbz-lmi |
