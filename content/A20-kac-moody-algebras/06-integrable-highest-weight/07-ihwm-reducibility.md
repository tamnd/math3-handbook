---
title: Complete reducibility
---

For a symmetrizable matrix, an integrable module in $\mathcal{O}$ is a direct sum of modules $L(\mu)$ with $\mu \in P_+$. The Casimir operator separates the summands.

In this section $A$ is symmetrizable. We fix once a standard form (@def:ivbf-standard) and a Weyl vector $\rho$ (@def:ivbf-weyl-vector). Modules in $\mathcal{O}$ are restricted (@sec:ihwm-verma), so $\Omega$ acts on them and commutes with $\mathfrak{g}$ (@thm:ivbf-casimir).

We use two facts. Submodules and quotients of integrable modules are integrable (@exr:ihwm-integrable-quotient). The step from 3 to 2 in @thm:ihwm-integrable used only $e_i v = 0$ and $f_i^N v = 0$, so an integrable highest weight module has its highest weight in $P_+$.

::: lemma lem:ihwm-dominant-length (Dominant weights have different lengths) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $\mu, \nu \in P_+$ with $\mu - \nu \in Q_+$ and $\mu \ne \nu$. Then $|\mu + \rho|^2 - |\nu + \rho|^2$ is a real number $> 0$.
:::

::: proof
Let $\mu - \nu = \sum_j b_j \alpha_j$. Since $(\alpha_j \mid \lambda) = \langle \lambda, \alpha_j^\vee \rangle / \varepsilon_j$,
$$ |\mu + \rho|^2 - |\nu + \rho|^2 = (\mu - \nu \mid \mu + \nu + 2\rho) = \sum_j \frac{b_j}{\varepsilon_j} \langle \mu + \nu + 2\rho, \alpha_j^\vee \rangle . $$
Each value $\langle \mu + \nu + 2\rho, \alpha_j^\vee \rangle$ is an integer $\ge 2$, each $b_j \ge 0$ is an integer, some $b_j > 0$, and $\varepsilon_j > 0$.
:::

::: theorem thm:ihwm-complete-reducibility (Complete reducibility) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $A$ be symmetrizable, and let $V$ be an integrable module in $\mathcal{O}$. For each $\mu$ let $S_\mu$ be the space of $u \in V_\mu$ with $e_i u = 0$ for all $i$. Then
$$ V \cong \bigoplus_{\mu \in P_+} L(\mu)^{\oplus \dim S_\mu} . $$
:::

::: proof
*Step 1: each $u \in S_\mu$ with $u \ne 0$ generates a copy of $L(\mu)$, and $\mu \in P_+$.* The module $U = U(\mathfrak{g})u$ is a highest weight module with highest weight $\mu$, and it is integrable, so $\mu \in P_+$. Let $U' \subset U$ be a nonzero proper submodule. It is in $\mathcal{O}$, so by part 3 of @prop:ihwm-verma it has a highest weight vector $u'$ of a weight $\nu$. Since $U_\mu = \mathbb{C}u$ and $u \notin U'$, we have $\nu < \mu$. As before $\nu \in P_+$. By @prop:ivbf-singular, $|\nu + \rho|^2 = |\mu + \rho|^2$, against @lem:ihwm-dominant-length. So $U$ is irreducible, and $U \cong L(\mu)$ by @prop:ihwm-verma.

*Step 2: these copies form a direct sum.* For each $\mu$ choose a basis $u_{\mu, 1}, \dots, u_{\mu, r_\mu}$ of $S_\mu$. Let $X = \bigoplus_{\mu, s} L(\mu)$ with one copy for each $u_{\mu, s}$, and let $\Phi : X \to V$ map the highest weight vector of the copy $(\mu, s)$ to $u_{\mu, s}$. The weights $\mu$ with $S_\mu \ne 0$ lie in the finitely many cones of $V$, and only finitely many of them are $\ge$ a given weight. So $X$ is in $\mathcal{O}$. If $\ker \Phi \ne 0$, it has a highest weight vector $z$ of some weight $\nu$. Each component of $z$ is killed by all $e_i$, so by part 2 of @prop:ihwm-schur it is a multiple of the highest weight vector of its copy, and it is $0$ unless that copy is $L(\nu)$. So $\Phi(z) = \sum_s c_s u_{\nu, s} = 0$, all $c_s = 0$ and $z = 0$. Hence $\Phi$ is injective. Let $V'$ be its image.

*Step 3: $V' = V$.* $\Omega$ keeps each $V_\lambda$, which has finite dimension. Let $V^{(c)}$ be the sum over $\lambda$ of the generalized eigenspaces of $\Omega$ on $V_\lambda$ for the eigenvalue $c$. It is a submodule, since $\Omega$ commutes with $\mathfrak{g}$, and $V = \bigoplus_c V^{(c)}$. By @cor:ivbf-value, $\Omega$ acts on the copy $(\nu, s)$ by $c_\nu = |\nu + \rho|^2 - |\rho|^2$. So $V' \cap V^{(c)}$ is the sum of the copies with $c_\nu = c$.

Assume $V' \ne V$. Then the quotient $V^{(c)} / (V' \cap V^{(c)})$ is nonzero for some $c$, and it is in $\mathcal{O}$. By part 3 of @prop:ihwm-verma it has a highest weight vector, of a weight $\mu$. Lift it to $u \in V^{(c)}_\mu$. Then $u \notin V'$, and $e_i u \in V'$ for all $i$. Each $x \in \mathfrak{g}_\alpha$ with $\alpha > 0$ is a sum of products of the $e_i$ in $U(\mathfrak{g})$, so $x u \in V'$ too. In @eq:ivbf-casimir each $T_\alpha$ ends with such an $x$, so
$$ \Omega u \equiv \big(2(\rho \mid \mu) + (\mu \mid \mu)\big) u = c_\mu u \pmod{V'} . $$
Hence $c = c_\mu$. The image of $u$ generates an integrable highest weight module in the quotient, so $\mu \in P_+$.

If all $e_i u = 0$, then $u \in S_\mu \subseteq V'$, which is false. So some $e_i u \ne 0$, and $e_i u \in V' \cap V^{(c)}$ has the weight $\mu + \alpha_i$. Then a copy $L(\nu)$ with $c_\nu = c$ has the weight $\mu + \alpha_i$, so $\nu \ge \mu + \alpha_i > \mu$, and $\nu \in P_+$. Then $|\nu + \rho|^2 = |\mu + \rho|^2$, against @lem:ihwm-dominant-length. So $V' = V$.
:::

The theorem keeps the promise of @sec:ivbf-next, for $A$ symmetrizable and $V$ in $\mathcal{O}$. The proof never changes $\rho$ or the form.

::: proposition prop:ihwm-tensor (Tensor products) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $A$ be symmetrizable and $\Lambda, \Lambda' \in P_+$. Then $L(\Lambda) \otimes L(\Lambda')$ is an integrable module in $\mathcal{O}$. So it is a direct sum of modules $L(\mu)$ with $\mu \in P_+$, $\mu \le \Lambda + \Lambda'$, and each $L(\mu)$ occurs a finite number of times.
:::

::: proof
The weight space of $\lambda$ is $\bigoplus V_\mu \otimes V'_{\mu'}$ over $\mu + \mu' = \lambda$, with $\Lambda - \mu$ and $\Lambda' - \mu'$ in $Q_+$. Both lie below $\Lambda + \Lambda' - \lambda$, so the sum is finite, and all weights lie in $D(\Lambda + \Lambda')$. The element $e_i$ acts by $X \otimes 1 + 1 \otimes X$, two commuting operators, so
$$ (X \otimes 1 + 1 \otimes X)^N (u \otimes u') = \sum_p \binom{N}{p} X^p u \otimes X^{N - p} u' , $$
which is $0$ when $X^a u = 0$, $X^b u' = 0$ and $N \ge a + b$. The same holds for $f_i$. Now apply @thm:ihwm-complete-reducibility. The number of copies of $L(\mu)$ is $\dim S_\mu$, which is finite.
:::

::: example ex:ihwm-tensor-square (The square of $L(\Lambda_0)$)
For $\widehat{\mathfrak{sl}}_2$ write the weights of $L(\Lambda_0) \otimes L(\Lambda_0)$ as $2\Lambda_0 - a\alpha_0 - b\alpha_1$. The degree $(1, 0)$ has dimension $2$, with the basis $v \otimes f_0 v$, $f_0 v \otimes v$. $L(2\Lambda_0)$ fills one dimension, so $L(2\Lambda_0 - \alpha_0) = L(2\Lambda_1 - \delta)$ occurs. The degree $(1, 1)$ has dimension $2$, and these two fill it, so $L(2\Lambda_0 - \delta)$ does not occur. Our program finds these numbers of copies:

| $n$ | 0 | 1 | 2 | 3 | 4 |
|---|---|---|---|---|---|
| $L(2\Lambda_0 - n\delta)$ | 1 | 0 | 1 | 1 | 2 |
| $L(2\Lambda_1 - n\delta)$ | | 1 | 1 | 1 | 1 |
:::

::: check chk:ihwm-reducibility

1. In Step 3, why does $u \in S_\mu$ imply $u \in V'$?
2. Show that $L(\Lambda) \otimes L(\Lambda')$ has a vector $u \ne 0$ of the weight $\Lambda + \Lambda'$ with $e_i u = 0$ for all $i$.
:::
