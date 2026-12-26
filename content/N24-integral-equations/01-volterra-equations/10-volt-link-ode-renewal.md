---
title: "Link: differential equations and random times"
---

This section shows two places where a resolvent kernel is already known under another name. Nothing later depends on it.

## Variation of constants {#sec:volt-link-ode link=N4}

Let $A$ be a real $n \times n$ matrix, and let $\mathbf{x}' = A\mathbf{x} + \mathbf{b}(t)$ with $\mathbf{x}(0) = \mathbf{x}_0$. An integration gives
$$ \mathbf{x}(t) = \mathbf{g}(t) + \int_0^t A \, \mathbf{x}(s) \, ds , \qquad \mathbf{g}(t) = \mathbf{x}_0 + \int_0^t \mathbf{b}(s) \, ds . $$
This is a Volterra equation for a vector, with the constant kernel $A$. The computation of @ex:volt-resolvents with $A$ in the place of $\lambda$ gives $k_n(t, s) = A^n \frac{(t - s)^{n-1}}{(n-1)!}$ and the resolvent kernel $r(t, s) = A e^{(t - s)A}$. So
$$ \mathbf{x}(t) = \mathbf{g}(t) + \int_0^t A e^{(t - s)A} \, \mathbf{g}(s) \, ds = e^{tA} \mathbf{x}_0 + \int_0^t e^{(t - s)A} \, \mathbf{b}(s) \, ds . $$
The second form comes from the first by partial integration, since $A e^{(t - s)A}$ is $-\frac{\partial}{\partial s} e^{(t - s)A}$. It is the formula of @thm:lsys-variation-constants. So variation of constants is the resolvent of an equation of the first order. The series of iterated kernels is the series of $e^{tA}$.

If $A$ depends on $t$, the kernel is $k(t, s) = A(s)$, and the iterated kernels are integrals of products $A(s_1) A(s_2) \cdots$ over ordered times. They give the matrix that takes $\mathbf{x}(s)$ to $\mathbf{x}(t)$.

## The renewal function {#sec:volt-link-renewal link=P4}

In P4 the lives $X_1, X_2, \dots$ of the bulbs are independent random variables with the same law. The time of replacement number $n$ is $S_n = X_1 + \dots + X_n$. The renewal function $U(t)$ is the mean number of replacements up to the time $t$ (@def:renw-function), and $U(t) = \sum_{n \ge 1} \mathbb{P}(S_n \le t)$.

Let the law have the density $f$. Then $S_n$ has the density $f^{*n}$, and $\mathbb{P}(S_n \le t) = \int_0^t f^{*n}(s) \, ds$. The sum over $n$ is
$$ U(t) = \int_0^t h(s) \, ds , $$ {#eq:volt-renewal-function}
with the renewal density $h$ of @sec:volt-renewal. This gives the argument of @sec:volt-opening a proof. Integrate @eq:volt-lamps to find the equation for $U$, which is the renewal equation of P4 (@prop:renw-equation) with $z(t) = \mathbb{P}(X_1 \le t)$. Some books count the first bulb as a replacement at the time 0. Their renewal function is $1 + U$.

For the lamps, $U(t) = \int_0^t \frac12 (1 - e^{-2s}) \, ds = \frac t2 - \frac14 + \frac14 e^{-2t}$. P4 finds the same formula by counting the points of a Poisson process (@eq:renw-gamma). Part 2 of @thm:volt-renewal is $U(t + \ell) - U(t) \to \frac\ell\mu$, the statement of Blackwell's theorem. P4 proves it for more laws with random walks, and here the proof is about the zeros of one holomorphic function.
