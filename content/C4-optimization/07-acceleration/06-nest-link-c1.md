---
title: "Link: Chebyshev polynomials and conjugate gradients"
---

On a quadratic function, every method of this chapter applies a polynomial of the matrix to the first error. C1 and C3 find the best such polynomial, and this gives a second view of acceleration. The later chapters do not depend on this section.

## Methods as polynomials {#sec:nest-link-cg link=C1,C3}

Let $f(x) = \frac12 x^{\mathsf T} A x - b^{\mathsf T} x$, where $A$ is symmetric with its eigenvalues in $[\mu, L]$ and $0 < \mu < L$. Then $\nabla f(x) = A(x - x^*)$. Take a method of the model @def:nest-first-order-model and put $e_0 = x_0 - x^*$. By induction on $k$, the gradients $\nabla f(y_j)$ with $j < k$ lie in the [[krylov-subspace|Krylov subspace]] spanned by $A e_0, \dots, A^k e_0$, so @eq:nest-krylov gives
$$ x_k - x^* = p_k(A) \, e_0 , \qquad \deg p_k \le k , \quad p_k(0) = 1 . $$ {#eq:nest-poly}
This is the first step of the proof of @thm:itm-cg-chebyshev. Gradient descent with the step $1/L$ has $p_k(\lambda) = (1 - \lambda/L)^k$. The heavy ball has $p_{k+1} = (1 + \beta - \alpha\lambda) p_k - \beta p_{k-1}$ with $p_0 = p_{-1} = 1$, the $2 \times 2$ block @eq:nest-block. Since $A$ has an orthonormal basis of eigenvectors and $f(x) - f^* = \frac12 (x - x^*)^{\mathsf T} A (x - x^*)$,
$$ f(x_k) - f^* \le \max_{\mu \le \lambda \le L} p_k(\lambda)^2 \, \bigl( f(x_0) - f^* \bigr) . $$ {#eq:nest-poly-bound}
So the question is: how small can a polynomial with $p(0) = 1$ be on $[\mu, L]$?

### The answer of Chebyshev

The [[chebyshev-polynomial|Chebyshev polynomial]] $T_k$ of N3 (@def:bap-chebyshev-t in C1) has $\lvert T_k \rvert \le 1$ on $[-1, 1]$ and grows fast outside. The map $y(\lambda) = (L + \mu - 2\lambda)/(L - \mu)$ sends $[\mu, L]$ onto $[-1, 1]$ and $0$ to $\sigma = (\kappa + 1)/(\kappa - 1) > 1$. The polynomial
$$ c_k(\lambda) = \frac{T_k(y(\lambda))}{T_k(\sigma)} $$ {#eq:nest-chebyshev}
has degree $k$, the value $1$ at $0$, and $\lvert c_k \rvert \le 1/T_k(\sigma)$ on $[\mu, L]$. By the minimal property (@thm:bap-chebyshev-minimal, in the form @eq:cit-chebyshev-p of C3), no other polynomial of degree at most $k$ with $p(0) = 1$ has a smaller maximum there. The proof of @thm:itm-cg-chebyshev computes $\sigma + \sqrt{\sigma^2 - 1} = (\sqrt\kappa + 1)/(\sqrt\kappa - 1)$, so
$$ \frac{1}{T_k(\sigma)} \le 2 \Bigl( \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} \Bigr)^k . $$ {#eq:nest-chebyshev-bound}
This is the factor of the heavy ball in @thm:nest-heavy-ball-quadratic. Its square is the factor of the lower bound @thm:nest-lower-strong, whose worst function is a quadratic. So on quadratics that factor cannot be improved. @fig:nest-chebyshev shows $c_8$ for $\kappa = 100$ beside eight gradient steps.

::: figure fig:nest-chebyshev {fig=c4-nest-chebyshev width=0.8}
The polynomial $c_8$ of @eq:nest-chebyshev for $[\mu, L] = [1, 100]$, and the polynomial $(1 - \lambda/100)^8$ of eight gradient steps with the step $1/L$. On the shaded band over $[1, 100]$, $c_8$ reaches $\pm 0.386$ at nine points. The gradient polynomial is $0.923$ at $\lambda = 1$ (the dot).
:::

The table gives the maxima of $\lvert p_8 \rvert$ on $[1, 100]$. The bound @eq:nest-chebyshev-bound is $2 (9/11)^8 = 0.402$.

| method | $\max_{[1, 100]} \lvert p_8 \rvert$ |
| --- | --- |
| gradient descent with the step $1/L$ | $0.923$ |
| constant momentum, @alg:nest-agd-strong | $0.775$ |
| the heavy ball of @thm:nest-heavy-ball-quadratic | $3.12$ |
| the Chebyshev polynomial $c_8$ | $0.386$ |

The heavy ball has the right factor $9/11$ but a bad start. At $\lambda = L$ its block has the double eigenvalue $-9/11$, and the recurrence gives $p_k(L) = (1 + 20k/11)(-9/11)^k$, which is $3.12$ at $k = 8$. The factor $k$ comes from a Jordan block, so the spectral radius (@thm:man-gelfand) gives the rate only in the limit.

### The Chebyshev iteration and momentum

The polynomials $c_k$ satisfy the three-term recurrence of $T_k$, and C3 turns it into the [[chebyshev-semi-iteration|Chebyshev iteration]] (@def:cit-chebyshev-iteration). With $\gamma = 2/(\mu + L)$ and $r_k = -\nabla f(x_k)$, its step is
$$ x_{k+1} = x_k - \omega_{k+1} \gamma \, \nabla f(x_k) + (\omega_{k+1} - 1)(x_k - x_{k-1}) , $$ {#eq:nest-chebyshev-step}
a heavy ball step @eq:nest-heavy-ball with $\alpha_k = \omega_{k+1} \gamma$ and $\beta_k = \omega_{k+1} - 1$ that change with $k$. The weights $\omega_{k+1} = 1/\bigl( 1 - \omega_k/(4\sigma^2) \bigr)$ start at $\omega_1 = 1$ and $\omega_2 = 1/\bigl( 1 - 1/(2\sigma^2) \bigr)$, and from $\omega_2$ on they decrease to the fixed point $\omega_\infty = 2(\kappa + 1)/(\sqrt\kappa + 1)^2$ of this map. In the limit
$$ \beta_\infty = \omega_\infty - 1 = \Bigl( \frac{\sqrt\kappa - 1}{\sqrt\kappa + 1} \Bigr)^2 , \qquad \alpha_\infty = \omega_\infty \gamma = \frac{4}{(\sqrt L + \sqrt\mu)^2} , $$
the parameters of @thm:nest-heavy-ball-quadratic. So the heavy ball of Polyak is the Chebyshev iteration with its coefficients frozen at their limits. Freezing loses the best start, as the table shows.

Both methods need $\mu$ and $L$, and the polynomial view holds only for quadratics. Nesterov's method keeps its rate for every $L$-smooth, $\mu$-strongly convex function. It pays with a constant in the exponent: its guaranteed factor for the gap is $1 - 1/\sqrt\kappa$, against about $1 - 4/\sqrt\kappa$ for $c_k$ in @eq:nest-poly-bound.

### Conjugate gradients

The [[conjugate-gradient|conjugate gradient method]] of A2 chooses the best polynomial for the matrix at hand, not for the interval. By @thm:nla-cg-optimal, its $x_k$ minimizes $\lVert x - x^* \rVert_A$ over the Krylov space. So it does at least as well as $c_k$, which gives @eq:itm-cg-bound.

- Conjugate gradients reach the Chebyshev rate without knowing $\mu$ and $L$.
- They are faster when the eigenvalues form clusters. With $m$ distinct eigenvalues, the polynomial with these roots gives $e_m = 0$. On @eq:gdes-valley the method ends in $2$ steps from every start, against $84$ steps of constant momentum from $(1, 1)$ (`TestCounts` checks the $84$).
- They work only for quadratics, since the proof uses that all gradients are images of one matrix. Nonlinear variants lose the optimality [@nocedal2006, Chapter 5].

::: check chk:nest-link-cg
Let $\mu = 1$ and $L = 4$. Write $c_2$ of @eq:nest-chebyshev and find its maximum on $[1, 4]$. Compare it with the bound @eq:nest-chebyshev-bound and with two gradient steps of the step $2/(\mu + L)$. Then find two steps $h_0$ and $h_1$ such that two gradient steps with them have the polynomial $c_2$.
:::
