---
title: Summary
---

- The heavy ball method adds the momentum $\beta (x_k - x_{k-1})$ to a gradient step. On a quadratic with eigenvalues in $[\mu, L]$ the errors follow a linear recurrence in pairs, and the rate is the spectral radius of a $2n \times 2n$ matrix. With $\alpha = 4/(\sqrt{L} + \sqrt{\mu})^2$ and $\beta = ((\sqrt{L} - \sqrt{\mu})/(\sqrt{L} + \sqrt{\mu}))^2$ every eigenvalue has the modulus $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$. On a strongly convex function that is not quadratic the same parameters can make the method cycle (@def:nest-heavy-ball, @alg:nest-heavy-ball, @thm:nest-heavy-ball-quadratic, @prop:nest-heavy-ball-fails).
- A first-order method puts $x_k$ in $x_0$ plus the span of the gradients it has seen. On Nesterov's tridiagonal worst function each gradient reveals one more coordinate, so $x_k$ has zeros past coordinate $k$. No first-order method can beat $3L \lVert x_0 - x^* \rVert^2 / (32 (k + 1)^2)$ on convex $L$-smooth functions, nor the factor $((\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1))^{2k}$ on strongly convex ones (@def:nest-first-order-model, @prop:nest-worst-function, @alg:nest-worst, @prop:nest-krylov-zeros, @thm:nest-lower-convex, @thm:nest-lower-strong).
- Nesterov's method takes the gradient step at the point that the momentum reaches, with the momentum $(t_k - 1)/t_{k+1}$ and $t_{k+1} = (1 + \sqrt{1 + 4 t_k^2})/2$. Its rate $2L \lVert x_0 - x^* \rVert^2 / (k + 1)^2$ matches the lower bound up to a constant. The proof shows that an energy does not increase, by the identity $t_{k+1}^2 - t_{k+1} = t_k^2$. The values $f(x_k)$ need not decrease (@def:nest-accelerated, @prop:nest-t-sequence, @alg:nest-agd, @thm:nest-convex-rate, @prop:nest-lyapunov, @prop:nest-not-monotone).
- For a $\mu$-strongly convex function the constant momentum $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ gives the rate $(1 - 1/\sqrt{\kappa})^k$, about $\sqrt{\kappa} \log(1/\varepsilon)$ steps instead of $\kappa \log(1/\varepsilon)$. (@alg:nest-agd-strong, @thm:nest-strong-rate).
- Restarting the momentum when $f$ rises removes the ripples of the method. A restart every $K$ steps with $K + 1 \ge \sqrt{8 \kappa}$ halves the gap in each cycle, so the convex method becomes linear. Acceleration is sensitive to errors in the gradient, and as the step tends to zero the method follows $\ddot x + (3/t) \dot x + \nabla f(x) = 0$ (@def:nest-restart, @alg:nest-restart, @prop:nest-restart-linear, @prop:nest-ode).
- On a quadratic every first-order method applies a polynomial in the matrix to the first error. The scaled Chebyshev polynomial gives the factor $(\sqrt{\kappa} - 1)/(\sqrt{\kappa} + 1)$ per step, Chebyshev iteration is a heavy ball with varying parameters, and conjugate gradients reach this rate without knowing $\kappa$, but only on quadratics.

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\beta$ | the momentum coefficient of the heavy ball method and of Nesterov's method with constant momentum | @sec:nest-heavy-ball |
| $t_k$ | the sequence of Nesterov's method, $t_0 = 1$ and $t_{k+1} = (1 + \sqrt{1 + 4 t_k^2})/2$ | @sec:nest-method |
