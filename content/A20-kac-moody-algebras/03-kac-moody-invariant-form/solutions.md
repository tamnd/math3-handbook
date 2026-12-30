---
title: Solutions
---

## Check yourself

::: answer chk:ivbf-opening
Since $f = -\tfrac12 [h, f]$, invariance gives $(f \mid f) = -\tfrac12 (h \mid [f, f]) = 0$. Since $h = [e, f]$, it gives $(h \mid f) = (e \mid [f, f]) = 0$. On the basis $e, h, f$ the map $\operatorname{ad} h$ has the eigenvalues $2, 0, -2$, so $\kappa(h, h) = 4 + 0 + 4 = 8$.
:::

::: answer chk:ivbf-cartan
1. By @eq:ivbf-cartan, $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_j a_{ij} = a_{ij}$, so the Gram matrix is $\begin{pmatrix} 2 & -1 \\ -1 & 2 \end{pmatrix}$.
2. With $\alpha_2^\vee = K - \alpha_1^\vee$ and the Gram matrix of @ex:ivbf-cartan-affine, $(\alpha_2^\vee \mid \alpha_2^\vee) = (K \mid K) - 2(K \mid \alpha_1^\vee) + (\alpha_1^\vee \mid \alpha_1^\vee) = 0 - 0 + 2 = 2$ and $(\alpha_2^\vee \mid d) = (K \mid d) - (\alpha_1^\vee \mid d) = 1$.
:::

::: answer chk:ivbf-form
1. Since $[e_2, [f_2, f_1]] = [\alpha_2^\vee, f_1] = -a_{21} f_1$, invariance gives $([e_1, e_2] \mid [f_2, f_1]) = (e_1 \mid [e_2, [f_2, f_1]]) = -a_{21} (e_1 \mid f_1) = -a_{21}\varepsilon_1$. This equals $-a_{12}\varepsilon_2$, since $a_{12}/\varepsilon_1 = a_{21}/\varepsilon_2$.
2. The definition is $V_1$, summed over $q$. The proof that it does not depend on how $y$ is written uses $V_1 = V_3$.
:::

::: answer chk:ivbf-roots
1. Since $[x, y] = 2K$, take $y' = \tfrac12 y$. Then $(x \mid y') = 1$.
2. Here $\nu^{-1}(\alpha_1 + \alpha_2) = \alpha_1^\vee + \alpha_2^\vee$ and $(\alpha_1 + \alpha_2 \mid \alpha_1 + \alpha_2) = 2 - 6 + 2 = -2$. So $t = 2\nu^{-1}(\alpha)/(\alpha \mid \alpha) = -\alpha_1^\vee - \alpha_2^\vee$.
:::

::: answer chk:ivbf-affine
1. Here $x = 1$, $y = -1$, $z = 1$, so @eq:ivbf-light-cone gives $2 \cdot 1 + 2 \cdot (-1) \cdot 1 = 0$.
2. By @prop:ivbf-normalized, $(\alpha_1 \mid \Lambda_0) = 0$, since the index $1$ is not $0$. Also $|\delta + \Lambda_0|^2 = (\delta \mid \delta) + 2(\delta \mid \Lambda_0) + (\Lambda_0 \mid \Lambda_0) = 0 + 2 + 0 = 2$.
:::

::: answer chk:ivbf-casimir
1. If $\rho$ is a Weyl vector, then so is $\rho + \delta$ with $\delta = \alpha_1 + \alpha_2$, since $\langle \delta, \alpha_i^\vee \rangle = 2 - 2 = 0$. The operators differ by $2\nu^{-1}(\delta) = 2(\alpha_1^\vee + \alpha_2^\vee) = 2K$.
2. Since $\alpha_1 - \alpha_2$ is neither in $Q_+$ nor in $-Q_+$, it is not a root and not $0$. So $[e_1, \mathfrak{g}_{-\alpha_2}] \subseteq \mathfrak{g}_{\alpha_1 - \alpha_2} = 0$.
:::

::: answer chk:ivbf-value
1. Here $(\alpha_1 \mid \alpha_1) = 2$ and $\rho = \tfrac12 \alpha_1$, so $(\Lambda \mid \Lambda + 2\rho) = \tfrac{k}{2}\big(\tfrac{k}{2} + 1\big) \cdot 2 = \tfrac12 k(k + 2)$.
2. With $\langle \Lambda_0, \alpha_0^\vee \rangle = 1$, $e_0 f_0^2 v = \alpha_0^\vee f_0 v + f_0 \alpha_0^\vee v = (1 - 2) f_0 v + f_0 v = 0$. Also $e_1 f_0^2 v = 0$, since $[e_1, f_0] = 0$. For $(a, b) = (2, 0)$ we have $m = 2$ and $m(m + 1) = 6 = 3a$.
:::

::: answer chk:ivbf-next
1. By @eq:ivbf-light-cone, $|\alpha_1|^2 = |\alpha_1 + \delta|^2 = 2 > 0$, and $|\delta|^2 = |2\delta|^2 = 0$.
2. The solutions are $(0, 0)$, $(0, 1)$, $(2, 0)$, $(2, 5)$, $(4, 1)$ and $(4, 8)$: $m(m + 1) = 3a$ gives $m \in \{0, -1\}$ for $a = 0$, $m \in \{2, -3\}$ for $a = 2$, $m \in \{3, -4\}$ for $a = 4$, and none for $a = 1, 3$.
:::

## Exercises

::: solution exr:ivbf-sl2
Here $\varepsilon_1 = 1$, so $(h \mid h) = \varepsilon_1 \langle \alpha_1, h \rangle = 2$, and $\kappa(h, h) = 8 = 4(h \mid h)$ by @chk:ivbf-opening.
:::

::: solution exr:ivbf-twisted-lengths
With $b_{ij} = a_{ij}/\varepsilon_i$: $(\alpha_1 \mid \alpha_1) = \tfrac12$, $(\alpha_1 \mid \alpha_2) = -1$, $(\alpha_2 \mid \alpha_2) = 2$. In @ex:ivbf-cartan-twisted, $\varepsilon = (1, \tfrac14)$ and $B = (2, -4; -4, 8)$. Multiplying $\varepsilon$ by $4$ divides $B$ by $4$.
:::

::: solution exr:ivbf-nu-k
All marks and comarks are $1$, so $\varepsilon_i = 1$ and $K = \alpha_0^\vee + \alpha_1^\vee$. By @eq:ivbf-cartan, $(K \mid h) = \langle \alpha_0 + \alpha_1, h \rangle = \langle \delta, h \rangle$ for all $h$. On $\alpha_0^\vee$, $\alpha_1^\vee$, $d$ the values are $2 - 2 = 0$, $-2 + 2 = 0$ and $1$. So $\nu(K) = \delta$.
:::

::: solution exr:ivbf-rho-choices
By @sec:ivbf-value, $2\Lambda_0 + \tfrac12 \alpha_1$ is a Weyl vector. Two Weyl vectors differ by a $\lambda$ that vanishes on $\mathfrak{h}' = \mathbb{C}\alpha_0^\vee + \mathbb{C}\alpha_1^\vee$. These $\lambda$ form a line in the $3$-dimensional $\mathfrak{h}^*$, and $\delta \ne 0$ lies on it.
:::

::: solution exr:ivbf-cycle
The matrix is a generalized Cartan matrix with the cycle $1, 2, 3$. Since $a_{12}a_{23}a_{31} = -1$ and $a_{21}a_{32}a_{13} = -2$, @prop:gcmx-cycles shows that $A$ is not symmetrizable. By @prop:ivbf-converse, $\mathfrak{g}(A)$ has no nondegenerate invariant form.
:::

::: solution exr:ivbf-radical-ideal
Write invariance as $\varphi([x, y], z) = \varphi(x, [y, z])$. If $\varphi(x, \mathfrak{g}) = 0$, then $\varphi([z, x], y) = -\varphi([x, z], y) = -\varphi(x, [z, y]) = 0$. If $\varphi(\mathfrak{g}, y) = 0$, then $\varphi(w, [z, y]) = \varphi([w, z], y) = 0$.
:::

::: solution exr:ivbf-weights
Let $x \in \mathfrak{g}_\alpha$, $y \in \mathfrak{g}_\beta$ and $h \in \mathfrak{h}$, where $\mathfrak{g}_0 = \mathfrak{h}$. Then $\langle \alpha, h \rangle \varphi(x, y) = -\varphi([x, h], y) = -\varphi(x, [h, y]) = -\langle \beta, h \rangle \varphi(x, y)$. If $\alpha + \beta \ne 0$, choose $h$ with $\langle \alpha + \beta, h \rangle \ne 0$.
:::

::: solution exr:ivbf-killing-sln
All marks and comarks of $A_{n-1}^{(1)}$ are $1$, so $\varepsilon_i = 1$, and $(\alpha_i^\vee \mid \alpha_j^\vee) = a_{ij} = \operatorname{tr}(\alpha_i^\vee \alpha_j^\vee)$ for $1 \le i, j \le n - 1$. Also $h^\vee = \sum_i a_i^\vee = n$. On $E_{jk}$ the map $\operatorname{ad} \alpha_1^\vee$ has the eigenvalue $\pm 2$ for $\{j, k\} = \{1, 2\}$, $\pm 1$ on $4(n - 2)$ of the $E_{jk}$, and $0$ on the rest. So $\kappa(\alpha_1^\vee, \alpha_1^\vee) = 8 + 4(n - 2) = 4n = 2h^\vee \cdot 2$. This agrees with $\kappa = 2n \operatorname{tr}(xy)$ of @ex:ivbf-sl.
:::

::: solution exr:ivbf-omega
Since $\omega$ is an automorphism, $\varphi(x, y) = (\omega(x) \mid \omega(y))$ is symmetric and invariant. On $\mathfrak{h}$, $\omega = -1$, so $\varphi = (\cdot \mid \cdot)$ there. By the uniqueness in @thm:ivbf-form, $\varphi = (\cdot \mid \cdot)$.
:::

::: solution exr:ivbf-casimir-sl3
By @ex:ivbf-sl, the form is $\operatorname{tr}(xy)$, and $(\alpha_i \mid \rho) = 1$. The trivial module has $\Lambda = 0$, so $\Omega = 0$. The adjoint module is generated by $E_{13}$, of weight $\theta = \alpha_1 + \alpha_2$, and $e_1$, $e_2$ kill it. By @cor:ivbf-value, $\Omega = (\theta \mid \theta) + 2(\theta \mid \rho) = 2 + 4 = 6$. By @prop:ivbf-root-bracket, $e_\alpha e_{-\alpha} = e_{-\alpha} e_\alpha + \nu^{-1}(\alpha)$ for dual $e_{\pm\alpha}$, and half the sum of the positive roots is the Weyl vector (@prop:wchf-rho). So $\Omega$ is the Casimir element of $\operatorname{tr}(xy)$. The Killing form is $6\operatorname{tr}(xy)$, so its Casimir element is $\Omega/6$, which acts by $1$ on the adjoint module.
:::

::: solution exr:ivbf-casimir-bases
The pairing identifies $\mathfrak{g}_{-\alpha} \otimes \mathfrak{g}_\alpha$ with the linear maps of $\mathfrak{g}_\alpha$, by $y \otimes x \mapsto (z \mapsto (z \mid y) x)$. Then $\sum_s e_{-\alpha}^{(s)} \otimes e_\alpha^{(s)}$ goes to the identity for every choice of bases, and $T_\alpha$ is its image under $a \otimes b \mapsto ab$. The same argument on $\mathfrak{h}$ gives $\sum_k u_k u^k$.
:::

::: solution exr:ivbf-gram-compute
The program gives
$$ P = \begin{pmatrix} 3024 & 1728 & 864 \\ 1728 & 2016 & 1728 \\ 864 & 1728 & 2016 \end{pmatrix} , $$
with the leading minors $3024$, $3110400$ and $895795200$. All are positive, so $P$ is positive definite.
:::

::: solution exr:ivbf-lean
For $M = L$ the action is the bracket, and the condition reads $\Phi([x, y], z) = -\Phi(y, [x, z])$. From @def:kill-invariant, $\Phi([x, y], z) = -\Phi([y, x], z) = -\Phi(y, [x, z])$. Conversely, the condition for $(y, x, z)$ gives $\Phi([x, y], z) = -\Phi([y, x], z) = \Phi(x, [y, z])$. A Lie ideal is a `LieSubmodule R L L`, so `LieAlgebra.InvariantForm.orthogonal` turns it into a `LieSubmodule R L L`, which is again an ideal. We did not compile this in Lean.
:::

::: solution exr:ivbf-unique-derived
If $a_{ij} \ne 0$, then $a_{ij}/\varepsilon_i = a_{ji}/\varepsilon_j$ fixes $\varepsilon_j/\varepsilon_i$. The diagram is connected, so $D$ is unique up to a factor $c > 0$. On $\mathfrak{h}'$, $(\alpha_i^\vee \mid \alpha_j^\vee) = \varepsilon_j a_{ij}$ does not use $\mathfrak{h}''$. Let $\varphi$ be the second form minus $c$ times the first, on $\mathfrak{g}'(A)$. It is invariant, $0$ on $\mathfrak{h}'$ and on each $(e_i, f_i)$, and $\varphi(\mathfrak{g}_\alpha, \mathfrak{g}_\beta) = 0$ for $\alpha + \beta \ne 0$ (@exr:ivbf-weights). For $\alpha > 0$ of height above $1$, $\mathfrak{g}_\alpha$ is spanned by brackets $[e_i, x']$, and $\varphi([e_i, x'], y) = -\varphi(x', [e_i, y])$. By induction on the height, $\varphi = 0$.
:::

::: solution exr:ivbf-blocks
Let $J_1$, $J_2$ be the index sets of the blocks. If $j \in J_2$, then $e_j$ commutes with all $e_i, f_i$ for $i \in J_1$, by @thm:kmal-serre and $[e_j, f_i] = 0$, and the same holds for $f_j$. So each root lies in one block, and $e_j$, $f_j$ commute with $\mathfrak{g}_\alpha$ for the roots $\alpha$ of $J_1$. With $\mathfrak{h} = \mathfrak{h}_1 \oplus \mathfrak{h}_2$ block by block, the two parts are orthogonal, and $\alpha_j$ vanishes on $\mathfrak{h}_1$. Take $\rho = \rho_1 + \rho_2$ with $\nu^{-1}(\rho_k) \in \mathfrak{h}_k$, and split each sum of @eq:ivbf-casimir by blocks: $\Omega = \Omega_1 + \Omega_2$. Then $e_j$, $f_j$ commute with $\Omega_1$, and the weight $0$ gives $[\mathfrak{h}, \Omega_1] = 0$. For $i \in J_1$, $[e_i, \Omega_1] = [e_i, \Omega] - [e_i, \Omega_2] = 0$ by @thm:ivbf-casimir, and the same holds for $f_i$. So $\Omega_1$, and also $\Omega_2$, commute with $\mathfrak{g}(A)$. For $v \in V$, take $\Omega_{2, F}$ with $\Omega_{2, F} v = \Omega_2 v$ and $\Omega_{2, F}\Omega_1 v = \Omega_2 \Omega_1 v$. As $\Omega_{2, F} \in U(\mathfrak{g})$, $\Omega_1 \Omega_2 v = \Omega_2 \Omega_1 v$.
:::

::: solution exr:ivbf-dd
Here $\mathfrak{g}(A) = \mathfrak{g}'(A) \oplus \mathbb{C}d$. Let $\sigma$ be the identity on $\mathfrak{g}'(A)$, with $\sigma(d) = d + tK$. Since $K$ is central and $[d, \mathfrak{g}(A)] \subseteq \mathfrak{g}'(A)$, $\sigma$ is an automorphism. So $\varphi(x, y) = (\sigma x \mid \sigma y)$ is symmetric and invariant. It agrees with the normalized form on $\mathfrak{g}'(A)$, and also on $d \times \mathfrak{g}'(A)$, since $(K \mid \mathfrak{g}'(A)) = 0$. Finally $\varphi(d, d) = 2t(K \mid d) = 2ta_0$, so $t = c/(2a_0)$ gives $(d \mid d) = c$, and $\sigma^{-1}$ takes $\varphi$ back to the normalized form.
:::
