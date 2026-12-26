---
title: "Link: numerical methods for equations"
---

This section compares the scheme of Section 5.9 with Euler's method for ordinary equations in C1. Nothing later depends on it.

## Why the noise takes half an order away {#sec:ssde-euler-link link=C1}

C1 Chapter 10 studies one-step methods for $y' = f(t, y)$. Euler's method $y_{n + 1} = y_n + h f(t_n, y_n)$ makes the local error $\frac12 h^2 y''(\xi)$ on each step. About $T/h$ such errors add up to the global error, each carried on by the stable flow of the equation, so the global error is of size $(T/h) \cdot h^2 = T h$. Euler's method has order $1$, and in general a local error of size $h^{p + 1}$ gives the order $p$.

The scheme of Euler and Maruyama makes a local error of a new kind. Over one step, the solution gains $\int_{t_k}^{t_{k + 1}} (\sigma(X_s) - \sigma(X_{t_k})) \, dB_s$ more than the scheme does. In dimension one, this is about $\frac12 \sigma \sigma'(X_{t_k}) ((\Delta B)^2 - h)$, whose root mean square is $\lvert \sigma \sigma' \rvert h/\sqrt 2$. This is of size $h$, not $h^2$, and by the rule for ordinary equations it would give the order $0$. It does not, because these errors have the mean $0$ given the past and are uncorrelated from step to step. They add up like the steps of a random walk: $T/h$ of them have the root mean square $\sqrt{T/h} \cdot h = \sqrt{T h}$. So the strong order is $\frac12$, half of the order of Euler's method.

For geometric Brownian motion $\sigma \sigma'(x) = \sigma^2 x$, and the sum gives the leading term $S_0 \sigma^2 e^{(\mu + \sigma^2/2) T} \sqrt{T h/2}$ of @ex:ssde-em-gbm, with the factor $e^{(\mu + \sigma^2/2)T}$ from the size of $S$ along the way. The scheme of Milstein subtracts exactly this term, and its remaining local errors are of size $h^{3/2}$ with mean $0$, which add up to the order $1$. A mean sees only the means of the local errors. The term of size $h$ has the mean $0$, the remaining means are of size $h^2$, and the weak order of Euler and Maruyama is $1$, as for Euler's method.

C1 also treats methods of higher order, such as the methods of Runge and Kutta, and stiff equations, where explicit steps are unstable unless $h$ is small. Both have analogues for stochastic equations [@kloedenplaten1992]. A scheme of higher strong order must simulate more than the increments $\Delta B$: from order $\frac32$ on it needs the integrals $\int (B_s - B_{t_k}) \, ds$ over the steps, and with several Brownian motions the order $1$ in general needs the iterated integrals $\int (B^i_s - B^i_{t_k}) \, dB^j_s$.
