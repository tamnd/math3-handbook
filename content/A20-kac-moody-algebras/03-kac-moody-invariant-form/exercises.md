---
title: Exercises
---

Unless an exercise says otherwise, $A$ is symmetrizable with a standard invariant form.

::: exercise exr:ivbf-sl2 {level=1}
For $\mathfrak{sl}_2$, compare $(h \mid h)$ with $\kappa(h, h)$.
:::

::: exercise exr:ivbf-twisted-lengths {level=1}
For $(2, -4; -1, 2)$ take $\varepsilon = (4, 1)$. Compute $(\alpha_1 \mid \alpha_1)$, $(\alpha_1 \mid \alpha_2)$ and $(\alpha_2 \mid \alpha_2)$, and compare with @ex:ivbf-cartan-twisted.
:::

::: exercise exr:ivbf-nu-k {level=1}
For $A_1^{(1)}$ with the normalized form, compute the values of $\nu(K)$ on $\alpha_0^\vee$, $\alpha_1^\vee$, $d$ from @eq:ivbf-cartan, and check that $\nu(K) = \delta$.
:::

::: exercise exr:ivbf-rho-choices {level=1}
For $A_1^{(1)}$, show that the Weyl vectors are exactly the elements $2\Lambda_0 + \tfrac12 \alpha_1 + c\delta$ with $c \in \mathbb{C}$.
:::

::: exercise exr:ivbf-cycle {level=1}
Show that $\mathfrak{g}(A)$ for $A = \begin{pmatrix} 2 & -1 & -1 \\ -2 & 2 & -1 \\ -1 & -1 & 2 \end{pmatrix}$ has no nondegenerate invariant bilinear form.
:::

::: exercise exr:ivbf-radical-ideal {level=2}
Let $\varphi$ be an invariant bilinear form on a Lie algebra $\mathfrak{g}$, not necessarily symmetric. Show that $\{x : \varphi(x, \mathfrak{g}) = 0\}$ and $\{y : \varphi(\mathfrak{g}, y) = 0\}$ are ideals.
:::

::: exercise exr:ivbf-weights {level=2}
Let $\varphi$ be any invariant bilinear form on $\mathfrak{g}(A)$, where $A$ need not be symmetrizable. Show that $\varphi(\mathfrak{g}_\alpha, \mathfrak{g}_\beta) = 0$ unless $\alpha + \beta = 0$, and $\varphi(\mathfrak{h}, \mathfrak{g}_\alpha) = 0$ for $\alpha \ne 0$.
:::

::: exercise exr:ivbf-killing-sln {level=2}
For $A_{n-1}^{(1)}$, show that the normalized form agrees with $\operatorname{tr}(xy)$ of @ex:ivbf-sl on $\alpha_1^\vee, \dots, \alpha_{n-1}^\vee$. Then show that $\kappa(\alpha_1^\vee, \alpha_1^\vee) = 2h^\vee (\alpha_1^\vee \mid \alpha_1^\vee)$ on $\mathfrak{sl}_n$, with $h^\vee = n$.
:::

::: exercise exr:ivbf-omega {level=2}
Show that the Chevalley involution $\omega$ preserves the form.
:::

::: exercise exr:ivbf-casimir-sl3 {level=2}
For $\mathfrak{sl}_3$ with the standard form, compute $\Omega$ on the trivial module and on the adjoint module. What does the Casimir element of the Killing form give?
:::

::: exercise exr:ivbf-casimir-bases {level=2}
Show that $T_\alpha$ and $\sum_k u_k u^k$ do not depend on the choice of the bases.
:::

::: exercise exr:ivbf-gram-compute {level=2 compute=true}
With the program, compute the matrix $P$ with the entries $-(\omega(b_p) \mid b_q)$ for $(2, -3; -3, 2)$. Here $b_1, b_2, b_3$ is the basis of $\mathfrak{g}_{-3\alpha_1 - 3\alpha_2}$ that the program builds. Show that $P$ is positive definite.
:::

::: exercise exr:ivbf-lean {level=2 lean=true}
Show that Mathlib's `LinearMap.BilinForm.lieInvariant`, for the adjoint module, is @def:kill-invariant. State with `LieAlgebra.InvariantForm.orthogonal` that the orthogonal of an ideal is an ideal.
:::

::: exercise exr:ivbf-unique-derived {level=3}
Let $A$ be indecomposable. Show that the standard forms for two choices of $D$ and $\mathfrak{h}''$ agree on $\mathfrak{g}'(A)$ up to a positive factor.
:::

::: exercise exr:ivbf-blocks {level=3}
Let $A$ have two diagonal blocks, with $D$ and $\mathfrak{h}''$ chosen block by block. On a restricted module, show that $\Omega = \Omega_1 + \Omega_2$ with commuting $\Omega_1$, $\Omega_2$ that commute with $\mathfrak{g}(A)$.
:::

::: exercise exr:ivbf-dd {level=3}
For an indecomposable affine $A$ and $c \in \mathbb{C}$, find an invariant symmetric form that agrees with the normalized form on $\mathfrak{g}'(A)$ and has $(d \mid d) = c$. Then find an automorphism that takes it to the normalized form.
:::
