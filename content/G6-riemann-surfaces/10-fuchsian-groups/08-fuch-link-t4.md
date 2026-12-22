---
title: "Link: modular forms"
---

This section is for readers of T4. The rest of the volume does not use it.

## Cusp forms of weight 2 as differentials {#sec:fuch-link-t4-modular-forms link=T4}

T4 defines modular forms and cusp forms of weight $2$ for $\Gamma_0(N)$ (@def:bsdm-modular-form, @def:bsdm-cusp-form), and says that $\dim S_2(\Gamma_0(N))$ is the genus of $X_0(N)$. We can now see why.

For $\gamma \in \Gamma_0(N)$ with the lower row $(c, d)$ we have $d(\gamma \tau) = (c \tau + d)^{-2} \, d\tau$. So $f(\gamma \tau) = (c \tau + d)^2 f(\tau)$ holds for all $\gamma$ exactly when the differential $f(\tau) \, d\tau$ on $H$ is invariant under $\Gamma_0(N)$. We check what it becomes in the charts of @thm:fuch-quotient.

*Elliptic points.* Let $w$ be a disc coordinate at a point of order $m$, and write $f(\tau) \, d\tau = \varphi(w) \, dw$. Invariance under $w \mapsto \zeta w$, for $\zeta^m = 1$, says that $\varphi(\zeta w) \zeta = \varphi(w)$. So only the powers $w^{mk - 1}$ with $k \geq 1$ occur in $\varphi$. In the chart $u = w^m$ we have $w^{mk - 1} \, dw = \frac{1}{m} u^{k - 1} \, du$, and the differential is holomorphic.

*Cusps.* Let $\sigma \infty$ be a cusp of width $h$. The function $f_\sigma(\tau) = (c \tau + d)^{-2} f(\sigma \tau)$, with the lower row $(c, d)$ of $\sigma$, has the period $h$. So it is a function $\tilde{f}(q)$ of $q = e^{2 \pi i \tau/h}$. The pullback of $f(\tau) \, d\tau$ by $\sigma$ is
$$ f_\sigma(\tau) \, d\tau = \frac{h}{2 \pi i} \, \tilde{f}(q) \, \frac{dq}{q} . $$ {#eq:fuch-cusp-differential}
For a modular form $\tilde{f}$ is bounded, so it is holomorphic at $q = 0$. The differential is then holomorphic at the cusp or has a simple pole. It is holomorphic exactly when $\tilde{f}(0) = 0$, which is the condition for a cusp form.

Conversely, a holomorphic differential on $X_0(N)$ pulls back to some $f(\tau) \, d\tau$ on $H$ with these properties. So $f \mapsto f(\tau) \, d\tau$ is an isomorphism from $S_2(\Gamma_0(N))$ onto $\Omega(X_0(N))$, and
$$ \dim S_2(\Gamma_0(N)) = g(X_0(N)) . $$ {#eq:fuch-cusp-forms-genus}
A modular form that is not a cusp form gives a differential with simple poles at some cusps, whose residues have the sum $0$.

By @prop:fuch-x011 the space for $N = 11$ has dimension $1$, and by the program it is $0$ for $N \leq 10$. This proves @eq:bsdm-small-levels, which T4 cites. The form $f_{11}$ of @prop:bsdm-level-11 spans the space. The degree of the divisor of $f_{11}(\tau) \, d\tau$ is $2g - 2 = 0$, so $f_{11}$ has no zeros in $H$. The product @eq:bsdm-f11 shows this too.
