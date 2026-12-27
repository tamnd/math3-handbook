---
title: "Link: responses of a linear system"
---

N4 writes the solution of a linear equation with constant coefficients as a convolution with one function, and this chapter shows how to find that function from its transform. Signal processing has the same picture for sequences, with sums in place of integrals. This section compares the two.

## The response to an impulse {#sec:lopc-link-response link=C6}

Let $p$ be a polynomial of degree $m \ge 1$ with the leading coefficient 1 and the simple zeros $\alpha_1, \dots, \alpha_m$. We look at the equation $p(D) y = x$ with $D = \frac{d}{dt}$, for a system that is at rest at $t = 0$, so $y$ and its derivatives up to the order $m - 1$ are 0 there. Let $x$ be continuous with a transform that converges absolutely somewhere. By the rule for derivatives $p(s) Y(s) = X(s)$. With
$$ H(s) = \frac{1}{p(s)} , \qquad h(t) = \sum_{k=1}^m \frac{e^{\alpha_k t}}{p'(\alpha_k)} \quad (t \ge 0) $$ {#eq:lopc-response}
@prop:lopc-heaviside and @thm:lopc-convolution give $y = h * x$. If $x$ is an impulse, that is, a function $\ge 0$ that is 0 outside a short interval $[0, \varepsilon]$ and has the integral 1, then $y$ is close to $h$ for small $\varepsilon$. So $h$ is the response to an impulse, and $H$ is its transform (@eq:lsys-transfer).

In C6 time is discrete. A system that is linear and time-invariant has an [[impulse-response]] $h[n]$, and the output is the sum $\sum_k x[k] \, h[n - k]$ (@thm:ltis-convolution). Its [[transfer-function]] is the [[z-transform]] $\sum_n h[n] z^{-n}$ (@def:ztrf-transfer-function). So $z^{-n}$ takes the place of $e^{-st}$. If the time step is $\tau$, then $z = e^{s\tau}$.

| | continuous time | discrete time |
| --- | --- | --- |
| response | $y(t) = \int_0^t h(t - u) \, x(u) \, du$ | $y[n] = \sum_{k=0}^n h[n - k] \, x[k]$ |
| transform of $h$ | $H(s) = \int_0^\infty h(t) \, e^{-st} \, dt$ | $\sum_{n \ge 0} h[n] \, z^{-n}$ |
| a pole at | $s = \alpha$ | $z = q$ |
| gives the term | $e^{\alpha t}$ | $q^n$ |
| decay if | $\operatorname{Re} \alpha < 0$ | $\lvert q \rvert < 1$ |

*From one to the other.* Take samples of the response, $h[n] = h(n\tau)$ for $n \ge 0$. By @eq:lopc-response this is $\sum_k \frac{1}{p'(\alpha_k)} q_k^n$ with $q_k = e^{\alpha_k \tau}$, and the transfer function of the discrete system is
$$ \sum_{k=1}^m \frac{1}{p'(\alpha_k)} \cdot \frac{z}{z - q_k} \qquad \big( |z| > \max_k |q_k| \big) . $$ {#eq:lopc-sampled}
A pole $\alpha$ becomes the pole $e^{\alpha\tau}$, and $|e^{\alpha\tau}| = e^{\tau \operatorname{Re} \alpha}$. Two poles $\alpha$ and $\alpha'$ can give the same $q$, if $\alpha - \alpha'$ is a multiple of $\frac{2\pi i}{\tau}$. This is the loss of information by sampling.

*Stability.* A discrete system is stable if a bounded input always gives a bounded output (@def:ltis-stable), and by @thm:ztrf-stability this means that the poles $q \ne 0$ lie in $|q| < 1$. In continuous time let all $\operatorname{Re} \alpha_k < 0$. Then $\int_0^\infty |h| < \infty$, and $|y(t)| \le \sup|x| \int_0^\infty |h|$. Conversely, let $\operatorname{Re} \alpha_1 \ge 0$, and take the bounded input $x(t) = e^{i\omega t}$ with $\omega = \operatorname{Im} \alpha_1$. For $\operatorname{Re} \alpha_1 = 0$ the function $\frac{1}{p(s) (s - i\omega)}$ has a double pole at $\alpha_1$, and $y$ has a term that grows like $t$. For $\operatorname{Re} \alpha_1 > 0$ it has a term with $e^{\alpha_1 t}$. So the condition is that all poles of $H$ lie in the left half-plane, and the map $z = e^{s\tau}$ carries it to the unit disc.

For $y'' + 3y' + 2y = x$ we get $H(s) = \frac{1}{(s + 1)(s + 2)}$ and $h(t) = e^{-t} - e^{-2t}$. With $q = e^{-\tau}$ the samples have the transfer function
$$ \frac{z}{z - q} - \frac{z}{z - q^2} = \frac{(q - q^2) \, z}{(z - q)(z - q^2)} . $$

Nothing later depends on this section.

::: check chk:lopc-link-response
1. The response of a circuit is $h(t) = e^{-t} \sin 3t$. Find the poles of $H$, and the poles of the discrete system with $\tau = \frac\pi3$. What do you notice?
2. The equation $y'' + y = x$ has a bounded response $h(t) = \sin t$. Find a bounded input with an unbounded output.
:::
