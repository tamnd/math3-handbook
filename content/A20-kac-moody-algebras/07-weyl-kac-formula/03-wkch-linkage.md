---
title: Which highest weights can occur
---

The Casimir operator acts on a highest weight module by one scalar. So the factors $L(\mu)$ of the module lie on one sphere around $-\rho$, and the character becomes a sum over that sphere.

In this section $A$ is symmetrizable, with a standard invariant form (@def:ivbf-standard), and $|\lambda|^2 = (\lambda \mid \lambda)$ is the squared length on $\mathfrak{h}^*$; it can be $0$ or negative. For $\Lambda \in \mathfrak{h}^*$ put
$$ S(\Lambda) = \{\lambda \in \mathfrak{h}^* : \lambda \le \Lambda, \ |\lambda + \rho|^2 = |\Lambda + \rho|^2\} . $$
If $\nu \in S(\Lambda)$, then $S(\nu) \subseteq S(\Lambda)$.

## The factors lie on the sphere

::: lemma lem:wkch-factors (Factors of a highest weight module) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $V$ be a quotient of $M(\Lambda)$. If $[V : L(\mu)] \ne 0$, then $\mu \in S(\Lambda)$. Also $[V : L(\Lambda)] = 1$.
:::

::: proof
Since $[V : L(\mu)] \ne 0$, $\mu$ is a weight of $V$, so $\mu \le \Lambda$. Take a filtration $0 = V_0 \subseteq \dots \subseteq V_t = V$ as in @lem:ihwm-local-series for the weight $\mu$. Some factor $V_j / V_{j-1}$ is isomorphic to $L(\mu)$.

The module $V$ is as in @eq:ivbf-top, so by @cor:ivbf-value the Casimir operator $\Omega$ acts on it as the scalar $|\Lambda + \rho|^2 - |\rho|^2$. The operator $\Omega$ of a module is given by a formula in the action (@eq:ivbf-casimir). So on the submodules $V_j$, $V_{j-1}$ and on the quotient $V_j / V_{j-1}$ it acts by the same scalar. On $L(\mu)$, again by @cor:ivbf-value, it acts as $|\mu + \rho|^2 - |\rho|^2$. Since $L(\mu) \ne 0$, the two scalars are equal.

For the last claim, part 3 of @lem:ihwm-local-series with $\nu = \Lambda$ gives $1 = \dim V_\Lambda = \sum_\mu [V : L(\mu)] \dim L(\mu)_\Lambda$. Only $\mu = \Lambda$ has $L(\mu)_\Lambda \ne 0$, since all weights of $V$ are $\le \Lambda$.
:::

The proof needs only the value of $\Omega$, not the structure of $L(\mu)$. In finite type the same argument rests on @prop:wchf-casimir-value.

## From the factors to the Verma modules

::: proposition prop:wkch-linkage (The character on the sphere) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $A$ be symmetrizable, $\Lambda \in \mathfrak{h}^*$, and $V$ a quotient of $M(\Lambda)$. There are integers $c_\lambda$, $\lambda \in S(\Lambda)$, with $c_\Lambda = 1$ and
$$ e^\rho R \operatorname{ch} V = \sum_{\lambda \in S(\Lambda)} c_\lambda\, e^{\lambda + \rho} . $$ {#eq:wkch-linkage}
:::

::: proof
*Plan.* We write each $\operatorname{ch} L(\mu)$ with $\mu \in S(\Lambda)$ as an integral combination of the $\operatorname{ch} M(\nu)$ with $\nu \in S(\mu)$. Then we put this into $\operatorname{ch} V = \sum_\mu [V : L(\mu)] \operatorname{ch} L(\mu)$. Last we multiply by $e^\rho R$ and use @eq:wkch-verma.

*The triangular system.* For $\nu \in S(\Lambda)$, apply @lem:wkch-factors to $M(\nu)$ and part 3 of @lem:ihwm-local-series:
$$ \operatorname{ch} M(\nu) = \sum_{\nu' \in S(\nu)} a_{\nu\nu'} \operatorname{ch} L(\nu'), \qquad a_{\nu\nu'} = [M(\nu) : L(\nu')], \qquad a_{\nu\nu} = 1 . $$
Fix $\mu \in S(\Lambda)$. For $\nu \in S(\mu)$ define integers $b_{\mu\nu}$ by induction on the height of $\mu - \nu$:
$$ b_{\mu\mu} = 1, \qquad b_{\mu\nu} = -\sum_{\nu < \nu' \le \mu,\ \nu' \in S(\mu)} b_{\mu\nu'}\, a_{\nu'\nu} . $$
The sum is finite, since only finitely many $\nu'$ satisfy $\nu \le \nu' \le \mu$. So for $\nu'' \in S(\mu)$,
$$ \sum_{\nu'' \le \nu \le \mu} b_{\mu\nu}\, a_{\nu\nu''} = \begin{cases} 1, & \nu'' = \mu, \\ 0, & \nu'' \ne \mu . \end{cases} $$ {#eq:wkch-inverse}

*Inversion.* Consider the family of the elements $b_{\mu\nu} a_{\nu\nu''} \operatorname{ch} L(\nu'')$ with $\nu'' \le \nu \le \mu$. All supports lie in $D(\mu)$. A weight $\kappa$ occurs only in the terms with $\kappa \le \nu'' \le \nu \le \mu$, and there are finitely many. So the family is locally finite, and we may sum it in any order. Summing first over $\nu''$ and then over $\nu$, and then in the other order with @eq:wkch-inverse, gives
$$ \sum_{\nu \in S(\mu)} b_{\mu\nu} \operatorname{ch} M(\nu) = \operatorname{ch} L(\mu) . $$

*The character of $V$.* By part 3 of @lem:ihwm-local-series and @lem:wkch-factors, $\operatorname{ch} V = \sum_{\mu \in S(\Lambda)} [V : L(\mu)] \operatorname{ch} L(\mu)$. Put in the last formula. By the same count of terms, the family is locally finite, and
$$ \operatorname{ch} V = \sum_{\nu \in S(\Lambda)} c_\nu \operatorname{ch} M(\nu), \qquad c_\nu = \sum_{\nu \le \mu \le \Lambda} [V : L(\mu)]\, b_{\mu\nu} \in \mathbb{Z} . $$
Here $c_\Lambda = [V : L(\Lambda)] = 1$ by @lem:wkch-factors. Multiply by $e^\rho R$. By @eq:wkch-distributive and @eq:wkch-verma, each $\operatorname{ch} M(\nu)$ becomes $e^{\nu + \rho}$.
:::

The proposition does not say which $c_\lambda$ are $0$. It says only that the support lies on a sphere. In finite type it is @lem:wchf-verma-expansion, multiplied by the denominator.

## Points on the sphere

For $\widehat{\mathfrak{sl}}_2$ and $\Lambda = \Lambda_0$, put $\lambda = \Lambda_0 - (a, b)$. Here $(\alpha_i \mid \alpha_i) = 2$ and $(\alpha_0 \mid \alpha_1) = -2$, so $|(a, b)|^2 = 2(a - b)^2$. Also $(\Lambda_0 + \rho \mid \alpha_0) = 2$ and $(\Lambda_0 + \rho \mid \alpha_1) = 1$, so
$$ |\lambda + \rho|^2 - |\Lambda_0 + \rho|^2 = 2(a - b)^2 - 2(2a + b) . $$
The sphere is the parabola $(a - b)^2 = 2a + b$. Its points with $a, b \ge 0$ integers begin $(0, 0)$, $(0, 1)$, $(2, 0)$, $(4, 1)$, $(2, 5)$. We meet them again in @fig:wkch-orbit.

In finite type the sphere is a true sphere, and it can hold more points than the formula of @sec:wkch-formula uses. For $\mathfrak{sl}_3$ write $(x, y)$ for $x\omega_1 + y\omega_2$, so that $|(x, y)|^2 = \frac{2}{3}(x^2 + xy + y^2)$. Take $\Lambda + \rho = (7, 7)$. Then $\lambda + \rho = (-11, 13)$ lies on the sphere, and $(7, 7) - (-11, 13) = 10\alpha_1 + 2\alpha_2$. So $\lambda \in S(\Lambda)$, but $\lambda + \rho$ is not in the orbit $W(\Lambda + \rho)$ (@fig:wkch-sphere).

::: figure fig:wkch-sphere {fig=a20-wkch-sphere width=0.7}
The weights $\lambda + \rho$ of $\mathfrak{sl}_3$ on the circle $x^2 + xy + y^2 = 147$, for $\Lambda + \rho = (7, 7)$. The two rays bound the cone $\Lambda + \rho - Q_+$. Black dots: the orbit $W(\Lambda + \rho)$. Open dots: the eight other points of $\rho + S(\Lambda)$. Grey dots: points of the circle that are not below $\Lambda + \rho$.
:::

::: check chk:wkch-linkage

1. Check that $\Lambda_0 - (4, 1)$ lies in $S(\Lambda_0)$ for $\widehat{\mathfrak{sl}}_2$.
2. Why is $[V : L(\Lambda)] = 1$ but $[M(\nu) : L(\mu)]$ can be larger than $1$ in general?
:::
