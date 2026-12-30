---
title: Unitarity
---

On $L(\Lambda)$ there is a hermitian form for which $f_i$ is the adjoint of $e_i$. For symmetrizable $A$ it is positive definite exactly when $\Lambda$ is dominant integral and real.

## The antilinear involution

Take the basis $\alpha_1^\vee, \dots, \alpha_n^\vee, h_1, \dots, h_m$ of $\mathfrak{h}$ and its real span $\mathfrak{h}_{\mathbb{R}}$ from @sec:rirt-tits. Let $h \mapsto \bar h$ be the conjugation that fixes $\mathfrak{h}_{\mathbb{R}}$, and let $\mathfrak{h}^*_{\mathbb{R}}$ be the set of $\lambda$ that are real on $\mathfrak{h}_{\mathbb{R}}$, such as the $\alpha_j$. Then $\langle \lambda, \bar h \rangle = \overline{\langle \lambda, h \rangle}$ for $\lambda \in \mathfrak{h}^*_{\mathbb{R}}$.

::: lemma lem:ihwm-compact (The involution $\omega_0$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
There is a unique antilinear map $\omega_0 : \mathfrak{g}(A) \to \mathfrak{g}(A)$ that respects brackets and has
$$ \omega_0(e_i) = -f_i, \qquad \omega_0(f_i) = -e_i, \qquad \omega_0(h) = -\bar h \quad (h \in \mathfrak{h}) . $$
Then $\omega_0^2 = 1$ and $\omega_0(\mathfrak{g}_\alpha) = \mathfrak{g}_{-\alpha}$. If $A$ is symmetrizable and the standard form is built with $\mathfrak{h}'' = \mathbb{C}h_1 + \dots + \mathbb{C}h_m$, then $(\omega_0 x \mid \omega_0 y) = \overline{(x \mid y)}$.
:::

::: proof
Let $\bar{\mathfrak{g}}$ be $\mathfrak{g}$ with the scalar $c$ acting as $\bar c$. The rules $e_i \mapsto e_i$, $f_i \mapsto f_i$, $h \mapsto \bar h$ respect @eq:kmal-relations in $\bar{\mathfrak{g}}$, since $\langle \alpha_i, \bar h \rangle = \overline{\langle \alpha_i, h \rangle}$. So they give a homomorphism of $\tilde{\mathfrak{g}}(A)$ onto $\bar{\mathfrak{g}}$ that maps $\tilde{\mathfrak{g}}_\alpha$ into $\mathfrak{g}_\alpha$. The image of $\mathfrak{r}$ is an ideal that meets $\mathfrak{h}$ in $0$, so it is $0$ (@sec:kmal-algebra). This gives an antilinear map $\kappa$ of $\mathfrak{g}$ that respects brackets and fixes all $e_i, f_i$. Put $\omega_0 = \omega\kappa$ with the Chevalley involution $\omega$. Two such maps that agree on the generators are equal; this gives uniqueness and $\omega_0^2 = 1$. Also $\kappa(\mathfrak{g}_\alpha) = \mathfrak{g}_\alpha$, so $\omega_0(\mathfrak{g}_\alpha) = \mathfrak{g}_{-\alpha}$.

With this $\mathfrak{h}''$ the form @eq:ivbf-cartan is real on $\mathfrak{h}_{\mathbb{R}}$, since the $\varepsilon_i$ are real. The form $(x, y) \mapsto \overline{(\omega_0 x \mid \omega_0 y)}$ is bilinear and invariant, and on $\mathfrak{h}$ it is $\overline{(\bar h \mid \bar h')} = (h \mid h')$. By the uniqueness in @thm:ivbf-form it is the standard form.
:::

From now on, for $A$ symmetrizable, we use this $\mathfrak{h}''$ and a Weyl vector $\rho \in \mathfrak{h}^*_{\mathbb{R}}$.

::: definition def:ihwm-contravariant (Contravariant hermitian form) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $V$ be a $\mathfrak{g}(A)$-module. A **contravariant hermitian form** on $V$ is a [[hermitian-form|hermitian form]] $H$, antilinear in the first argument, with
$$ H(xu, w) = -H(u, \omega_0(x) w) \qquad (x \in \mathfrak{g}(A),\ u, w \in V) . $$
:::

So $H(f_i u, w) = H(u, e_i w)$, and $H(hu, w) = H(u, hw)$ for $h \in \mathfrak{h}_{\mathbb{R}}$.

::: proposition prop:ihwm-contravariant (The form on $L(\Lambda)$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $A$ be a generalized Cartan matrix and $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$. Then $L(\Lambda)$ has exactly one contravariant hermitian form $H$ with $H(v, v) = 1$. Different weight spaces are orthogonal for $H$, and $H$ is nondegenerate.
:::

::: proof
All weights of $L = L(\Lambda)$ lie in $\Lambda - Q_+ \subseteq \mathfrak{h}^*_{\mathbb{R}}$. Let $L^\vee = \bigoplus_\lambda L_\lambda^\dagger$, where $L_\lambda^\dagger$ is the space of antilinear maps $L_\lambda \to \mathbb{C}$, extended by $0$ on the other weight spaces, with $(x\varphi)(u) = -\varphi(\omega_0(x)u)$. This is a module, and $(h\varphi)(u) = \varphi(\langle \lambda, \bar h \rangle u) = \langle \lambda, h \rangle \varphi(u)$ for $\varphi \in L_\lambda^\dagger$.

For a submodule $N \subseteq L^\vee$, the common zeros of all $\varphi \in N$ form a submodule of $L$, so $N = 0$ or $N = L^\vee$, weight by weight. So $L^\vee$ is irreducible. The map $\varphi_0$ with $\varphi_0(v) = 1$ is a highest weight vector of weight $\Lambda$. By @prop:ihwm-verma there is an isomorphism $\Theta : L \to L^\vee$ with $\Theta(v) = \varphi_0$. Put $H(u, w) = \Theta(w)(u)$. Then $H(xu, w) = -(\omega_0(x)\Theta(w))(u) = -H(u, \omega_0(x)w)$, $H(v, v) = 1$, weight spaces are orthogonal, and $H$ is nondegenerate.

A second such form $H'$ also makes weight spaces orthogonal, so $w \mapsto H'(\cdot, w)$ is a homomorphism $L \to L^\vee$. By @prop:ihwm-schur it is $c\Theta$, and $c = H'(v, v) = 1$. Finally $(u, w) \mapsto \overline{H(w, u)}$ is again such a form, so $H$ is hermitian.
:::

## Positive on the lower part

For symmetrizable $A$ put $B(x, y) = -(\omega_0 x \mid y)$ on $\mathfrak{n}_-$. By @lem:ihwm-compact it is hermitian, the $\mathfrak{g}_{-\alpha}$ are orthogonal, and $B(f_i, f_i) = \varepsilon_i > 0$. For a positive root $\alpha$ put
$$ c_\alpha = 2(\rho \mid \alpha) - (\alpha \mid \alpha) . $$

::: lemma lem:ihwm-constant (The constant $c_\alpha$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
Let $A$ be symmetrizable and $\alpha \in \Delta_+$. Then $c_\alpha = 0$ if $\alpha$ is simple, and $c_\alpha > 0$ otherwise.
:::

::: proof
Write $\alpha = \sum_j n_j \alpha_j$. Since $\varepsilon_j (\alpha_j \mid \alpha_j) = 2$ and $(\rho \mid \alpha_j) = 1/\varepsilon_j$, we get $2(\rho \mid \alpha) = \sum_j n_j (\alpha_j \mid \alpha_j) > 0$. For $\alpha = \alpha_i$ this gives $c_\alpha = 0$. If $\alpha$ is imaginary, $(\alpha \mid \alpha) \le 0$ by @cor:rirt-imaginary-length, so $c_\alpha > 0$. Let $\alpha = w(\alpha_i)$ be real and not simple. By part 5 of @prop:rirt-real, $(\alpha \mid \alpha) > 0$ and
$$ \alpha^\vee = \frac{2\nu^{-1}(\alpha)}{(\alpha \mid \alpha)} = \sum_j \frac{n_j (\alpha_j \mid \alpha_j)}{(\alpha \mid \alpha)} \alpha_j^\vee , $$
since $\nu(\alpha_j^\vee) = \varepsilon_j \alpha_j$. So $2(\rho \mid \alpha) = (\alpha \mid \alpha) \operatorname{ht}\alpha^\vee$, where $\operatorname{ht}\alpha^\vee$ is the sum of these coefficients. They are integers $\ge 0$, since $\alpha^\vee = w(\alpha_i^\vee)$ and $W$ maps $\sum_j \mathbb{Z}\alpha_j^\vee$ to itself. If $\operatorname{ht}\alpha^\vee = 1$, then $\alpha$ is a multiple of some $\alpha_j$, so $\alpha = \alpha_j$ by part 2 of @prop:rirt-real. Hence $\operatorname{ht}\alpha^\vee \ge 2$ and $c_\alpha = (\alpha \mid \alpha)(\operatorname{ht}\alpha^\vee - 1) > 0$.
:::

::: proposition prop:ihwm-lower (The form on $\mathfrak{n}_-$) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
For $A$ symmetrizable, $B$ is positive definite on $\mathfrak{n}_-$.
:::

::: proof
We prove that $B$ is positive definite on $\mathfrak{g}_{-\alpha}$ by induction on $\operatorname{ht}\alpha$. For a simple root this is $B(f_i, f_i) > 0$. Let $\alpha$ be not simple, and assume the claim for smaller heights. For each $\beta \in \Delta_+$ with $\alpha - \beta \in \Delta_+$, choose a $B$-orthonormal basis $e_{-\beta}^{(s)}$ of $\mathfrak{g}_{-\beta}$, which exists by induction since $\operatorname{ht}\beta < \operatorname{ht}\alpha$, and put $e_\beta^{(s)} = -\omega_0(e_{-\beta}^{(s)})$. Then $(e_\beta^{(s)} \mid e_{-\beta}^{(t)}) = B(e_{-\beta}^{(s)}, e_{-\beta}^{(t)}) = \delta_{st}$: these are dual bases as in @eq:ivbf-casimir.

Let $y \in \mathfrak{g}_{-\alpha}$, and let $v_0$ be the highest weight vector of $M(0)$. By @cor:ivbf-value, $\Omega = 0$ on $M(0)$. In @eq:ivbf-casimir only the $\beta$ above give a nonzero $T_\beta y v_0 = \sum_s e_{-\beta}^{(s)} [e_\beta^{(s)}, y] v_0$, since otherwise $[e_\beta^{(s)}, y]$ lies in $\mathfrak{h} + \mathfrak{n}_+$ and kills $v_0$. So $c_\alpha y v_0 = 2S v_0$ with $S = \sum_\beta \sum_s e_{-\beta}^{(s)} [e_\beta^{(s)}, y]$, and $c_\alpha y = 2S$ in $U(\mathfrak{n}_-)$ by part 1 of @prop:ihwm-verma.

Pair both sides of $\sum_s e_{-\beta}^{(s)} \otimes [e_\beta^{(s)}, y]$ and $\sum_t [y, e_\gamma^{(t)}] \otimes e_{-\gamma}^{(t)}$, with $\gamma = \alpha - \beta$, against $x \in \mathfrak{g}_\beta$ and $z \in \mathfrak{g}_\gamma$. Both give $([x, y] \mid z) = (x \mid [y, z])$, so the two tensors are equal. Hence $S = \sum_\gamma \sum_t [y, e_\gamma^{(t)}] e_{-\gamma}^{(t)}$, and moving $e_{-\gamma}^{(t)}$ to the left gives $S = -S + T$ with
$$ T = \sum_\beta \sum_s [e_{-\beta}^{(s)}, [e_\beta^{(s)}, y]] , \qquad c_\alpha y = T . $$ {#eq:ihwm-lower}
Invariance gives $B(y, [e_{-\beta}^{(s)}, w]) = B([e_\beta^{(s)}, y], w)$. So
$$ c_\alpha B(y, y) = B(y, T) = \sum_\beta \sum_s B([e_\beta^{(s)}, y], [e_\beta^{(s)}, y]) . $$
Each $[e_\beta^{(s)}, y]$ lies in $\mathfrak{g}_{-(\alpha - \beta)}$, of smaller height, so each term is $\ge 0$. If $y \ne 0$, then $[e_i, y] \ne 0$ for some $i$ by @lem:kmal-vacuum. Then $\alpha - \alpha_i$ is a root, positive since $\alpha$ is not simple, so $\beta = \alpha_i$ occurs in the sum. The basis of $\mathfrak{g}_{-\alpha_i}$ is $f_i/\sqrt{\varepsilon_i}$ with $e_{\alpha_i}^{(1)} = e_i/\sqrt{\varepsilon_i}$. So the sum is $> 0$, and $B(y, y) > 0$ by @lem:ihwm-constant.
:::

For $\widehat{\mathfrak{sl}}_2$ with the normalized form, $\rho = 2\Lambda_0 + \tfrac12\alpha_1$, and @eq:ivbf-light-cone gives $c_\alpha = 2m + 4n - 2m^2$ for $\alpha = m\alpha_1 + n\delta$ (@fig:ihwm-unitary).

::: figure fig:ihwm-unitary {fig=a20-ihwm-unitary width=0.85}
The constant $c_\alpha$ for the positive roots of $\widehat{\mathfrak{sl}}_2$ of height at most $12$. Dots: the real roots, on the line $c = 2(\mathrm{ht} - 1)$. Squares: the imaginary roots $n\delta$, on the line $c = 2\,\mathrm{ht}$. Only the simple roots have $c_\alpha = 0$.
:::

## Positive on the module

::: definition def:ihwm-unitary (Unitary highest weight module) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
For $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$, $L(\Lambda)$ is a **unitary highest weight module** if the form $H$ of @prop:ihwm-contravariant is [[positive-definite|positive definite]].
:::

::: theorem thm:ihwm-unitary (Unitarity) {lean="none: planned for Math3/A20/Ch06Integrable.lean, which is not written yet"}
1. Let $A$ be symmetrizable and $\Lambda \in P_+ \cap \mathfrak{h}^*_{\mathbb{R}}$. Then $L(\Lambda)$ is unitary.
2. Let $A$ be any generalized Cartan matrix and $\Lambda \in \mathfrak{h}^*$. If $L(\Lambda)$ has a positive definite contravariant hermitian form, then $\Lambda \in P_+ \cap \mathfrak{h}^*_{\mathbb{R}}$.
:::

::: proof
*Part 1.* For each $\beta \in \Delta_+$ take the dual bases of @prop:ihwm-lower; they exist since $B$ is positive definite on $\mathfrak{g}_{-\beta}$. Then $\omega_0(e_\beta^{(s)}) = -e_{-\beta}^{(s)}$, so $H(e_\beta^{(s)} u, w) = H(u, e_{-\beta}^{(s)} w)$. Let $u \in L(\Lambda)_\lambda$. By @eq:ivbf-casimir and @cor:ivbf-value,
$$ \big(|\Lambda + \rho|^2 - |\lambda + \rho|^2\big) H(u, u) = 2 \sum_{\beta \in \Delta_+} \sum_s H(e_\beta^{(s)} u, e_\beta^{(s)} u) , $$ {#eq:ihwm-unitary}
a finite sum. The factor on the left is real and $> 0$ for $\lambda \ne \Lambda$. Indeed, let $\mu = w\lambda \in P_+$ (@cor:ihwm-dominant-orbit). Then $\lambda = w^{-1}\mu \le \mu$ by part 3 of that corollary, $\mu \le \Lambda$, $|\lambda|^2 = |\mu|^2$ by part 5 of @prop:rirt-real, and
$$ |\Lambda + \rho|^2 - |\lambda + \rho|^2 = \big(|\Lambda + \rho|^2 - |\mu + \rho|^2\big) + 2(\rho \mid \mu - \lambda) . $$
Both terms are $\ge 0$. The first is $> 0$ for $\mu \ne \Lambda$ by @lem:ihwm-dominant-length, and the second is $> 0$ for $\mu \ne \lambda$, since $(\rho \mid \alpha_j) = 1/\varepsilon_j$. Since $\lambda \ne \Lambda$, one of them is $> 0$.

Now prove $H > 0$ on $L(\Lambda)_\lambda$ by induction on $\operatorname{ht}(\Lambda - \lambda)$, starting from $H(v, v) = 1$. For $\lambda \ne \Lambda$ each $e_\beta^{(s)}u$ is closer to $\Lambda$, so the right side of @eq:ihwm-unitary is $\ge 0$. If $u \ne 0$, some $e_i u \ne 0$ by part 2 of @prop:ihwm-schur, and the term of $e_i/\sqrt{\varepsilon_i}$ is $> 0$. So $H(u, u) > 0$. Weight spaces are orthogonal, so $H$ is positive definite.

*Part 2.* For $h \in \mathfrak{h}_{\mathbb{R}}$, $\overline{\langle \Lambda, h \rangle} H(v, v) = H(hv, v) = H(v, hv) = \langle \Lambda, h \rangle H(v, v)$, so $\Lambda \in \mathfrak{h}^*_{\mathbb{R}}$. Let $m = \langle \Lambda, \alpha_i^\vee \rangle$. By @lem:sltw-commutation,
$$ H(f_i^k v, f_i^k v) = H(f_i^{k-1} v, e_i f_i^k v) = k(m - k + 1) H(f_i^{k-1} v, f_i^{k-1} v) . $$
If $m$ is not an integer $\ge 0$, let $k$ be the least number with $m - k + 1 < 0$. Then the factors before step $k$ are $> 0$, and $H(f_i^k v, f_i^k v) < 0$. This is false, so $m \in \mathbb{Z}_{\ge 0}$.
:::

This is the positive definite form promised in @sec:ivbf-next. For $L(-\Lambda_0)$ of $\widehat{\mathfrak{sl}}_2$, $H(f_0 v, f_0 v) = -1$ (@exr:ihwm-not-unitary).

::: check chk:ihwm-unitary

1. For $\widehat{\mathfrak{sl}}_2$, compute $c_\alpha$ for $\alpha = \alpha_1 + \delta$ and for $\alpha = 2\delta$.
2. In $L(\Lambda_0)$, compute $H(f_1 f_0 v, f_1 f_0 v)$ with the rule $H(f_i u, w) = H(u, e_i w)$.
:::
