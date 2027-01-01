---
title: The formula
---

Antisymmetry moves the coefficients of @eq:wkch-linkage around the orbits of $W$, and the sphere allows only one orbit. This proves the **Weyl-Kac character formula** for every symmetrizable matrix.

## The theorem

::: theorem thm:wkch-character-formula (Weyl-Kac character formula) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $A$ be symmetrizable, let $\Lambda \in P_+$, and let $V$ be an integrable quotient of $M(\Lambda)$. Then
$$ e^\rho R \operatorname{ch} V = \sum_{w \in W} \varepsilon(w)\, e^{w(\Lambda + \rho)} . $$ {#eq:wkch-character-formula}
The exponents $w(\Lambda + \rho)$ are distinct and $\le \Lambda + \rho$, so the right side lies in $\mathcal{E}$.
:::

::: proof
*Plan.* Write $F = e^\rho R \operatorname{ch} V$ as in @eq:wkch-linkage. Since $\operatorname{ch} V$ is $W$-invariant, $F$ is antisymmetric, and $W$ permutes its coefficients up to sign. In each orbit that carries a coefficient $c_\lambda \ne 0$ we take a highest point. It is dominant, and the sphere then forces it to be $\Lambda$. Last, $W$ moves $\Lambda + \rho$ without fixed points.

*Antisymmetry.* By part 2 of @prop:ihwm-weyl-invariance, $\dim V_{w\lambda} = \dim V_\lambda$, so $w \operatorname{ch} V = \operatorname{ch} V$. The product $F$ is defined, since both factors lie in $\mathcal{E}$. By @lem:wkch-action and @lem:wkch-antisymmetric, $wF = \varepsilon(w) F$. Write $F = \sum_\lambda c_\lambda e^{\lambda + \rho}$, with $c_\lambda$ as in @prop:wkch-linkage and $c_\lambda = 0$ for $\lambda \notin S(\Lambda)$. The coefficient of $e^{w(\lambda + \rho)}$ in $wF$ is $c_\lambda$, so
$$ c_{w(\lambda + \rho) - \rho} = \varepsilon(w)\, c_\lambda \qquad (\lambda \in \mathfrak{h}^*,\ w \in W) . $$ {#eq:wkch-coefficients}

*A dominant point.* Let $c_\lambda \ne 0$. By @eq:wkch-coefficients, each $\mu$ with $\mu + \rho \in W(\lambda + \rho)$ has $c_\mu \ne 0$. So $\mu \in S(\Lambda)$, and $\Lambda - \mu \in Q_+$ has a height. Choose such a $\mu$ with the least height of $\Lambda - \mu$. Fix $i$, and put $k = \langle \mu + \rho, \alpha_i^\vee \rangle$. Then $k = \langle \Lambda + \rho, \alpha_i^\vee \rangle - \langle \Lambda - \mu, \alpha_i^\vee \rangle$ is an integer, because $\Lambda \in P$ and the $a_{ij}$ are integers.

- If $k < 0$, then $r_i(\mu + \rho) - \rho = \mu - k\alpha_i$ is in the orbit, and $\Lambda - (\mu - k\alpha_i)$ has a smaller height. This is impossible.
- If $k = 0$, then $r_i(\mu + \rho) = \mu + \rho$. Now @eq:wkch-coefficients gives $c_\mu = -c_\mu$, so $c_\mu = 0$, which is false.

So $\langle \mu + \rho, \alpha_i^\vee \rangle \ge 1$ for all $i$.

*The point is $\Lambda$.* Put $\Lambda - \mu = \sum_i k_i \alpha_i$ with all $k_i \ge 0$. Since $\mu \in S(\Lambda)$,
$$ 0 = |\Lambda + \rho|^2 - |\mu + \rho|^2 = \big(\Lambda - \mu \mid (\Lambda + \rho) + (\mu + \rho)\big) = \sum_i k_i \big((\Lambda + \rho \mid \alpha_i) + (\mu + \rho \mid \alpha_i)\big) . $$
By @eq:ivbf-coroot, $(\nu \mid \alpha_i) = \frac{1}{2}\langle \nu, \alpha_i^\vee \rangle (\alpha_i \mid \alpha_i)$, and $(\alpha_i \mid \alpha_i) > 0$. So each bracket is positive, and all $k_i = 0$. Hence $\mu = \Lambda$, and $\lambda + \rho \in W(\Lambda + \rho)$.

*No fixed points.* Let $w \ne 1$ with $w(\Lambda + \rho) = \Lambda + \rho$. By part 4 of @prop:rirt-length there is a $j$ with $w\alpha_j \in \Delta_-$, say $w\alpha_j = -\sum_i k_i \alpha_i$ with $k_i \ge 0$, not all $0$. The form is $W$-invariant (part 5 of @prop:rirt-real), so
$$ (\Lambda + \rho \mid \alpha_j) = \big(w(\Lambda + \rho) \mid w\alpha_j\big) = -\sum_i k_i (\Lambda + \rho \mid \alpha_i) . $$
The left side is positive and the right side is negative, as above. So $w \mapsto w(\Lambda + \rho)$ is injective.

*End.* By the last two steps, $c_\lambda \ne 0$ only for $\lambda + \rho = w(\Lambda + \rho)$, with one $w$ for each such $\lambda$. Then $c_\lambda = \varepsilon(w) c_\Lambda = \varepsilon(w)$ by @eq:wkch-coefficients.
:::

The proof uses integrability only through the invariance of $\operatorname{ch} V$. The step "no fixed points" is @lem:rirt-chamber read in $\mathfrak{h}^*$; @exr:wkch-stabilizer derives it from that lemma.

::: corollary cor:wkch-irreducible (Integrable quotients are irreducible) {lean="none: planned for Math3/A20/Ch07Character.lean, which is not written yet"}
Let $A$ be symmetrizable and $\Lambda \in P_+$. Each integrable quotient $V$ of $M(\Lambda)$ is isomorphic to $L(\Lambda)$, and
$$ \operatorname{ch} L(\Lambda) = \frac{\sum_{w \in W} \varepsilon(w)\, e^{w(\Lambda + \rho) - \rho}}{\prod_{\alpha \in \Delta_+} (1 - e^{-\alpha})^{\operatorname{mult}\alpha}} \qquad \text{in } \mathcal{E} . $$
:::

::: proof
The module $L(\Lambda)$ is integrable by @thm:ihwm-integrable, and it is a quotient of $M(\Lambda)$. So @thm:wkch-character-formula applies to $V$ and to $L(\Lambda)$, with the same right side. The element $e^\rho R$ is invertible in $\mathcal{E}$ (@sec:wkch-algebra), so $\operatorname{ch} V = \operatorname{ch} L(\Lambda)$; this also gives the displayed formula. By part 2 of @prop:ihwm-verma, $V$ maps onto $L(\Lambda)$. The kernel $K$ has $\dim K_\nu = \dim V_\nu - \dim L(\Lambda)_\nu = 0$ for all $\nu$, so $K = 0$.
:::

## The orbit for $\widehat{\mathfrak{sl}}_2$

For $\widehat{\mathfrak{sl}}_2$ and $\Lambda = \Lambda_0$, the numbers $\langle \Lambda_0 + \rho, \alpha_i^\vee \rangle$ are $2$ and $1$. Write $w(\Lambda_0 + \rho) = \Lambda_0 + \rho - (a, b)$. A step by $r_i$ adds $\langle \Lambda_0 + \rho - (a, b), \alpha_i^\vee \rangle$ to the coordinate $i$. From $(0, 0)$ the steps give $(2, 0)$ and $(0, 1)$, then $(4, 1)$ and $(2, 5)$, then $(10, 5)$ and $(4, 8)$. So
$$ e^{-\Lambda_0 - \rho} \sum_w \varepsilon(w) e^{w(\Lambda_0 + \rho)} = 1 - e^{-2\alpha_0} - e^{-\alpha_1} + e^{-4\alpha_0 - \alpha_1} + e^{-2\alpha_0 - 5\alpha_1} - \cdots . $$
All points lie on the parabola $(a - b)^2 = 2a + b$ of @sec:wkch-linkage. Unlike in @fig:wkch-sphere, every integer point of the parabola in the box of @fig:wkch-orbit lies in the orbit. The program `examples/A20/character` divides this sum by the product; @sec:wkch-denominator reads off the result.

::: figure fig:wkch-orbit {fig=a20-wkch-orbit width=0.6}
The points $(a, b)$ with $w(\Lambda_0 + \rho) = \Lambda_0 + \rho - a\alpha_0 - b\alpha_1$ for $\widehat{\mathfrak{sl}}_2$, with the signs $\varepsilon(w)$. They are all the integer points with $a, b \ge 0$ on the parabola $(a - b)^2 = 2a + b$ in the box.
:::

## Finite type

Let $A$ be of finite type, and let $L$ be the semisimple Lie algebra with Cartan matrix $A^T$. By @thm:kmal-finite, $\mathfrak{g}(A) \cong L$, with $\mathfrak{h}$ as a Cartan subalgebra. The roots are those of $L$, each of multiplicity $1$, and $W$ is the Weyl group of $L$. A Weyl vector is then half the sum of the positive roots, since both have $\langle \rho, \alpha_i^\vee \rangle = 1$ and $\mathfrak{h} = \mathfrak{h}'$. So $e^\rho R = \prod_{\alpha > 0} (e^{\alpha/2} - e^{-\alpha/2})$, which is $\sum_w \varepsilon(w) e^{w\rho}$ by @eq:wchf-identity. The module $L(\Lambda)$ is the module $L(\lambda)$ of A9, of finite dimension by @thm:hwm-dominant-finite. So @thm:wkch-character-formula becomes @eq:wchf-character-formula, and its proof is a second proof of @thm:wchf-character-formula.

For $\mathfrak{sl}_3$, write $(x, y) = x\omega_1 + y\omega_2$ as in @sec:wkch-linkage, and let $\Lambda + \rho = (x, y)$ with $x, y \ge 1$. The orbit of $(x, y)$, with signs, is
$$ +(x, y), \quad -(-x, x + y), \quad -(x + y, -y), \quad +(-x - y, x), \quad +(y, -x - y), \quad -(-y, -x) . $$
The map $e^{(a, b)} \mapsto t^{2a + 2b}$ is a ring homomorphism from finite sums to Laurent polynomials in $t$. It sends the alternating sum to
$$ t^{2x + 2y} - t^{2x} - t^{2y} + t^{-2x} + t^{-2y} - t^{-2x - 2y} = (t^x - t^{-x})(t^y - t^{-y})(t^{x + y} - t^{-x - y}) . $$
Each factor is $t^{-k}(t^2 - 1)[k]$ with $[k] = 1 + t^2 + \dots + t^{2k - 2}$. Since $\operatorname{ch} L(\Lambda)$ is a finite sum, its image $P(t)$ satisfies $P(t)\,[1][1][2] = t^{c}\,[x][y][x + y]$ for some integer $c$, after the factor $(t^2 - 1)^3$ cancels. At $t = 1$ this gives
$$ \dim L(\Lambda) = \frac{x\, y\, (x + y)}{2} , $$
the formula of @thm:wchf-dimension for $\mathfrak{sl}_3$. For $\Lambda = \omega_1 + \omega_2$ it gives $8$, the adjoint module.

::: check chk:wkch-formula

1. In the proof of @thm:wkch-character-formula, why can the highest point $\mu$ not have $\langle \mu + \rho, \alpha_i^\vee \rangle = 0$?
2. Compute $\dim L(2\omega_1)$ for $\mathfrak{sl}_3$ from the last formula.
:::
