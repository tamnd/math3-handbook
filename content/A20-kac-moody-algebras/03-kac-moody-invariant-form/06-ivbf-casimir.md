---
title: The Casimir operator
---

The Casimir element of a semisimple algebra is a sum over dual bases. For $\mathfrak{g}(A)$ this sum is infinite, and we rearrange it so that it acts on a large class of modules.

Let $A$ be symmetrizable with a standard invariant form $(\cdot \mid \cdot)$ on $\mathfrak{g} = \mathfrak{g}(A)$. In A9 the Weyl vector is half the sum of the positive roots, and $\langle \rho, \alpha_i^\vee \rangle = 1$ for each $i$ (@prop:wchf-rho). Here the sum is infinite, so we keep only the second property.

::: definition def:ivbf-weyl-vector (Weyl vector) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
A **Weyl vector of the Kac-Moody algebra** $\mathfrak{g}(A)$ is an element $\rho \in \mathfrak{h}^*$ with $\langle \rho, \alpha_i^\vee \rangle = 1$ for $i = 1, \dots, n$.
:::

The coroots are independent, so a Weyl vector exists. Two Weyl vectors differ by a $\lambda$ that vanishes on $\mathfrak{h}'$, and these $\lambda$ form a space of dimension $\dim \mathfrak{h} - n = n - r$. So $\rho$ is unique exactly when $\det A \ne 0$. For an indecomposable affine matrix the $\lambda$ are the multiples of $\delta$, since $\delta \ne 0$ vanishes on $\mathfrak{h}'$ (@sec:ivbf-affine). By @eq:ivbf-coroot every Weyl vector has
$$ (\rho \mid \alpha_i) = \tfrac12 (\alpha_i \mid \alpha_i) . $$ {#eq:ivbf-rho}

::: definition def:ivbf-restricted (Restricted module) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
A $\mathfrak{g}(A)$-module $V$ is a **restricted module** if for each $v \in V$ we have $\mathfrak{g}_\alpha v = 0$ for all but finitely many $\alpha \in \Delta_+$.
:::

The adjoint module is not restricted when $\Delta_+$ is infinite, since $[x, h] = -\operatorname{ht}(\alpha)\, x \ne 0$ for each nonzero $x \in \mathfrak{g}_\alpha$ when $\langle \alpha_i, h \rangle = 1$ for all $i$. The modules of @sec:ivbf-value are restricted.

For $\alpha \in Q_+ \setminus \{0\}$, let $e_\alpha^{(1)}, \dots, e_\alpha^{(m)}$ be a basis of $\mathfrak{g}_\alpha$, with $m = \dim \mathfrak{g}_\alpha$, possibly $0$. By part 2 of @thm:ivbf-form there is a dual basis $e_{-\alpha}^{(1)}, \dots, e_{-\alpha}^{(m)}$ of $\mathfrak{g}_{-\alpha}$, with $(e_\alpha^{(s)} \mid e_{-\alpha}^{(t)}) = \delta_{st}$. Let $u_1, \dots, u_N$ be a basis of $\mathfrak{h}$ and $u^1, \dots, u^N$ its [[dual-basis|dual basis]] for the form, with $(u_k \mid u^j) = \delta_{kj}$. In the enveloping algebra $U(\mathfrak{g})$ (@def:pbw-enveloping) put
$$ T_\alpha = \sum_s e_{-\alpha}^{(s)} e_\alpha^{(s)} . $$
On a restricted module $V$, $T_\alpha v = 0$ unless $\mathfrak{g}_\alpha v \ne 0$. So for $v \in V$ the following sum has finitely many nonzero terms:
$$ \Omega v = 2\nu^{-1}(\rho)\, v + \sum_k u_k u^k v + 2\sum_{\alpha \in \Delta_+} T_\alpha v . $$ {#eq:ivbf-casimir}

::: definition def:ivbf-casimir (Casimir operator) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
The operator $\Omega$ of @eq:ivbf-casimir is the **Casimir operator of the Kac-Moody algebra** $\mathfrak{g}(A)$ on the restricted module $V$.
:::

Why these three terms? Suppose that $A^T$ is the Cartan matrix of a finite-dimensional simple Lie algebra $L$. Then $\mathfrak{g} \cong L$ (@thm:kmal-finite), and the Casimir element of the form (@def:ssla-casimir) is
$$ \sum_k u_k u^k + \sum_{\alpha > 0} \sum_s \big( e_\alpha^{(s)} e_{-\alpha}^{(s)} + e_{-\alpha}^{(s)} e_\alpha^{(s)} \big) = \sum_k u_k u^k + \sum_{\alpha > 0} \nu^{-1}(\alpha) + 2\sum_{\alpha > 0} T_\alpha , $$
by @eq:ivbf-root-bracket, since each $\mathfrak{g}_\alpha$ has dimension $1$. Half the sum of the positive roots is $\rho$, so this is $\Omega$. For infinitely many roots, $2\nu^{-1}(\rho)$ replaces the sum of the $\nu^{-1}(\alpha)$.

$\Omega$ depends on the choices. If $\rho$ changes to $\rho + \lambda$, then $\Omega$ changes by $2\nu^{-1}(\lambda)$, an element of $\mathfrak{c}$. If the form is multiplied by $t > 0$, all dual bases are divided by $t$, and so is $\nu^{-1}$; so $\Omega$ is divided by $t$. A change of $\mathfrak{h}''$ changes the form on $\mathfrak{h}$, and with it the first two terms. The element $T_\alpha$ does not depend on the bases (@exr:ivbf-casimir-bases).

::: lemma lem:ivbf-dual-shift (Moving a factor across dual bases) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Let $\alpha, \beta \in Q_+ \setminus \{0\}$ and $z \in \mathfrak{g}_{\beta - \alpha}$. Then, in $\mathfrak{g} \otimes \mathfrak{g}$,
$$ \sum_s e_{-\alpha}^{(s)} \otimes [z, e_\alpha^{(s)}] = \sum_s [e_{-\beta}^{(s)}, z] \otimes e_\beta^{(s)} . $$ {#eq:ivbf-dual-shift}
:::

::: proof
Both sides lie in $\mathfrak{g}_{-\alpha} \otimes \mathfrak{g}_\beta$. Define a bilinear pairing of $\mathfrak{g}_{-\alpha} \otimes \mathfrak{g}_\beta$ with $\mathfrak{g}_\alpha \otimes \mathfrak{g}_{-\beta}$ by $\langle x \otimes y, x' \otimes y' \rangle = (x \mid x')(y \mid y')$. By symmetry of the form, the basis $e_{-\alpha}^{(s)} \otimes e_\beta^{(t)}$ pairs with the basis $e_\alpha^{(p)} \otimes e_{-\beta}^{(q)}$ to $\delta_{sp}\delta_{tq}$. So the pairing is perfect, and it is enough to pair both sides with each $e_\alpha^{(p)} \otimes e_{-\beta}^{(q)}$. The left side gives $([z, e_\alpha^{(p)}] \mid e_{-\beta}^{(q)})$, and the right side gives $([e_{-\beta}^{(q)}, z] \mid e_\alpha^{(p)})$. For any $x$, $y$, invariance and symmetry give
$$ ([z, x] \mid y) = -([x, z] \mid y) = -(x \mid [z, y]) = (x \mid [y, z]) = ([y, z] \mid x) . $$
With $x = e_\alpha^{(p)}$ and $y = e_{-\beta}^{(q)}$ the two numbers agree. When $\mathfrak{g}_\alpha$ or $\mathfrak{g}_\beta$ is $0$, both sides are $0$.
:::

::: theorem thm:ivbf-casimir (The Casimir operator commutes) {lean="none: planned for Math3/A20/Ch03Form.lean, which is not written yet"}
Let $V$ be a restricted $\mathfrak{g}(A)$-module. Then $\Omega x v = x \Omega v$ for all $x \in \mathfrak{g}(A)$ and $v \in V$.
:::

The proof uses only that $V$ is restricted. We do not need $\mathfrak{h}$ to act diagonally on $V$.

::: proof
*Finite sums.* Let $x \in \mathfrak{g}$ and $v \in V$. Choose a finite set $F \subset \Delta_+$ that contains every $\alpha$ with $\mathfrak{g}_\alpha v \ne 0$ or $\mathfrak{g}_\alpha x v \ne 0$. Let $\Omega_F$ be the element of $U(\mathfrak{g})$ given by @eq:ivbf-casimir with the sum over $F$ only. Then $\Omega v = \Omega_F v$ and $\Omega x v = \Omega_F x v$, so $(x\Omega - \Omega x) v = [x, \Omega_F] v$. This stays true when $F$ grows. We compute $[x, \Omega_F]$ in $U(\mathfrak{g})$.

*The Cartan part.* For $h \in \mathfrak{h}$ we have $[h, T_\alpha] = \sum_s \big( -\langle \alpha, h \rangle + \langle \alpha, h \rangle \big) e_{-\alpha}^{(s)} e_\alpha^{(s)} = 0$, and $U(\mathfrak{h})$ is commutative. So $[h, \Omega_F] = 0$.

*The element $e_i$.* For $\lambda \in \mathfrak{h}^*$ we have $\sum_k \langle \lambda, u_k \rangle u^k = \nu^{-1}(\lambda) = \sum_k \langle \lambda, u^k \rangle u_k$, since both sides have the value $\langle \lambda, u_j \rangle$ against $u_j$. With $[e_i, h] = -\langle \alpha_i, h \rangle e_i$ this gives
$$ \Big[e_i, \sum_k u_k u^k\Big] = -e_i \nu^{-1}(\alpha_i) - \nu^{-1}(\alpha_i) e_i = -2\nu^{-1}(\alpha_i) e_i + (\alpha_i \mid \alpha_i) e_i . $$
By @eq:ivbf-rho, $[e_i, 2\nu^{-1}(\rho)] = -2(\rho \mid \alpha_i) e_i = -(\alpha_i \mid \alpha_i) e_i$. So the Weyl vector removes the last term, and the first two terms of $\Omega_F$ give $-2\nu^{-1}(\alpha_i) e_i$.

For $\gamma \in Q_+ \setminus \{0\}$ put $Y_\gamma = \sum_s [e_i, e_{-\gamma}^{(s)}] e_\gamma^{(s)}$ and $X_\gamma = \sum_s e_{-\gamma}^{(s)} [e_i, e_\gamma^{(s)}]$, so $[e_i, T_\gamma] = Y_\gamma + X_\gamma$. Apply @lem:ivbf-dual-shift with $\beta = \gamma + \alpha_i$ and $z = e_i$, and then the map $a \otimes b \mapsto ab$. This gives $X_\gamma = -Y_{\gamma + \alpha_i}$. Now $Y_\gamma v \ne 0$ only if $\mathfrak{g}_\gamma v \ne 0$, and $X_\gamma v \ne 0$ only if $\mathfrak{g}_{\gamma + \alpha_i} v \ne 0$. So we may take $F$ so large that all these $\gamma$ lie in $F$, and then
$$ \sum_{\gamma \in F} [e_i, T_\gamma] v = \sum_\gamma Y_\gamma v - \sum_\gamma Y_{\gamma + \alpha_i} v = \sum_{\gamma - \alpha_i \notin Q_+ \setminus \{0\}} Y_\gamma v , $$
with $\gamma$ over $Q_+ \setminus \{0\}$. In the last sum, $\gamma = \alpha_i$ gives $Y_{\alpha_i} = [e_i, f_i] e_i / \varepsilon_i = \nu^{-1}(\alpha_i) e_i$, since $f_i / \varepsilon_i$ is dual to $e_i$. Any other $\gamma$ has no $\alpha_i$ in it, so $\alpha_i - \gamma$ lies in neither $Q_+$ nor $-Q_+$. Then $[e_i, \mathfrak{g}_{-\gamma}] \subseteq \mathfrak{g}_{\alpha_i - \gamma} = 0$, and $Y_\gamma = 0$. Hence $[e_i, \Omega_F] v = -2\nu^{-1}(\alpha_i) e_i v + 2\nu^{-1}(\alpha_i) e_i v = 0$.

*The element $f_i$.* In the same way, with $[f_i, h] = \langle \alpha_i, h \rangle f_i$ and @eq:ivbf-rho, the first two terms of $\Omega_F$ give $2 f_i \nu^{-1}(\alpha_i)$. Put $Y'_\gamma = \sum_s [f_i, e_{-\gamma}^{(s)}] e_\gamma^{(s)}$ and $X'_\gamma = \sum_s e_{-\gamma}^{(s)} [f_i, e_\gamma^{(s)}]$. Then $X'_{\alpha_i} = (f_i / \varepsilon_i)[f_i, e_i] = -f_i \nu^{-1}(\alpha_i)$. For $\gamma \ne \alpha_i$, @lem:ivbf-dual-shift with $\beta = \gamma - \alpha_i$ and $z = f_i$ gives $X'_\gamma = -Y'_{\gamma - \alpha_i}$ when $\gamma - \alpha_i \in Q_+$; otherwise $\mathfrak{g}_{\gamma - \alpha_i} = 0$ and $X'_\gamma = 0$. So the sums of the $Y'_\gamma v$ and the $X'_\gamma v$ cancel except for $X'_{\alpha_i} v$, and $[f_i, \Omega_F] v = 2f_i \nu^{-1}(\alpha_i) v - 2f_i \nu^{-1}(\alpha_i) v = 0$.

*Generation.* The $x \in \mathfrak{g}$ with $x\Omega = \Omega x$ on $V$ form a subalgebra: if $x$ and $y$ commute with $\Omega$, then $xy\Omega - yx\Omega = \Omega xy - \Omega yx$. By @prop:kmal-derived the $e_i$ and $f_i$ generate $\mathfrak{g}'(A)$, and $\mathfrak{g}(A) = \mathfrak{g}'(A) + \mathfrak{h}$. So the subalgebra is all of $\mathfrak{g}(A)$.
:::

@fig:ivbf-casimir shows the cancellation for $e_1$.

::: figure fig:ivbf-casimir {fig=a20-ivbf-casimir width=0.8}
The cancellation in the proof of @thm:ivbf-casimir for $z = e_1$ and $A = (2, -3; -3, 2)$, on the positive roots $\gamma = x\alpha_1 + y\alpha_2$ of height at most $6$. An arrow from $\gamma$ to $\gamma + \alpha_1$ means that $X_\gamma$ cancels $Y_{\gamma + \alpha_1}$. The other roots without an incoming arrow have $Y_\gamma = 0$. Only $Y_{\alpha_1}$ (square) is left, and it cancels the terms from $\mathfrak{h}$.
:::

::: check chk:ivbf-casimir

1. For $A = (2, -2; -2, 2)$, give two different Weyl vectors, and the difference of their Casimir operators.
2. In the proof, why is $Y_\gamma = 0$ for $\gamma = \alpha_2$ and $z = e_1$?
:::
