---
title: Complex groups and real forms
---

A9 found two real Lie algebras with one complexification (@cor:kill-real-forms). New here are complex groups, the two algebras as sets of matrices in $\mathfrak{sl}(2, \mathbb{C})$, and a theorem that explains why compact groups are not complex.

A smooth map between open sets of $\mathbb{C}^m$ and $\mathbb{C}^n$ is holomorphic if its differential at each point is complex linear.

::: definition def:gliea-complex-lie-group (Complex Lie group)
A **complex Lie group** is a Lie group $G$ with charts to open sets of $\mathbb{C}^n$ that cover $G$, such that the changes of charts, the multiplication and the inversion are holomorphic.
:::

::: lean def:gliea-complex-lie-group
:::

Then $\mathfrak{g} = T_eG$ is a complex vector space. Each $C_g$ is holomorphic, so $\operatorname{Ad}(g)$ is complex linear. By @eq:gliea-ad the bracket $[X, Y]$ is complex linear in $Y$, and so also in $X$. So $\mathfrak{g}$ is a complex Lie algebra.

The groups $GL(n, \mathbb{C})$, $SL(n, \mathbb{C})$, $O(n, \mathbb{C})$ and $Sp(2n, \mathbb{C})$ are complex. More generally, let $G$ be a closed subgroup of $GL(n, \mathbb{C})$ whose Lie algebra $\mathfrak{g}$ is a complex subspace of $M(n, \mathbb{C})$. The maps $X \mapsto he^X$, for $h \in G$ and $X$ near $0$ in $\mathfrak{g}$, are inverses of charts. A change of charts is $X \mapsto \log(h'^{-1}he^X)$. It is holomorphic, because $\exp$ is a power series and $\log$ is its inverse near $I$. The same argument works for the product and the inverse. For $U(n)$ the Lie algebra is not a complex subspace: if $X$ and $iX$ are both skew-Hermitian, then $X = 0$.

::: definition def:gliea-real-form (Real form)
Let $\mathfrak{h}$ be a complex Lie algebra. A **real form** of $\mathfrak{h}$ is a real Lie subalgebra $\mathfrak{g}$ with $\mathfrak{h} = \mathfrak{g} \oplus i\mathfrak{g}$ as a real vector space.
:::

::: lean def:gliea-real-form
:::

Then $X + iY \mapsto X + iY$ is an isomorphism from the [[complexification|complexification]] $\mathfrak{g}_{\mathbb{C}}$ to $\mathfrak{h}$. For example, $\mathfrak{u}(n)$ is a real form of $\mathfrak{gl}(n, \mathbb{C})$, because
$$ X = \tfrac12 (X - X^*) + i \cdot \tfrac{1}{2i} (X + X^*) , $$ {#eq:gliea-skew-hermitian}
and both $X - X^*$ and $\frac1i(X + X^*)$ are skew-Hermitian. $\mathfrak{gl}(n, \mathbb{R})$ is another real form of the same algebra.

::: proposition prop:gliea-two-real-forms (Two real forms of $\mathfrak{sl}(2, \mathbb{C})$) {lean="none: this library has the definition of a real form, but not this result"}
$\mathfrak{su}(2)$ and $\mathfrak{sl}(2, \mathbb{R})$ are real forms of $\mathfrak{sl}(2, \mathbb{C})$, and they are not isomorphic. Their Killing forms have the signatures $(0, 3)$ and $(2, 1)$.
:::

::: proof
The real and imaginary parts of a complex matrix with trace $0$ have trace $0$, so $\mathfrak{sl}(2, \mathbb{R})$ is a real form. If $\operatorname{tr} X = 0$, then both parts in @eq:gliea-skew-hermitian have trace $0$, and the sum is direct since $\mathfrak{su}(2) \cap i\mathfrak{su}(2) = 0$. So $\mathfrak{su}(2)$ is a real form.

A basis of a real form $\mathfrak{g}$ is a complex basis of $\mathfrak{h}$, and in it $\operatorname{ad} X$ has the same matrix for both. So the [[killing-form|Killing form]] of $\mathfrak{g}$ is the restriction of the one of $\mathfrak{sl}(2, \mathbb{C})$. By @prop:kill-sl-n this is $\kappa(X, Y) = 4\operatorname{tr}(XY)$. For $X$ in the first and in the second algebra,
$$ \begin{aligned} X &= \begin{pmatrix} ix & y + iz \\ -y + iz & -ix \end{pmatrix} , & \kappa(X, X) &= -8(x^2 + y^2 + z^2) ; \\ X &= \begin{pmatrix} x & y + z \\ y - z & -x \end{pmatrix} , & \kappa(X, X) &= 8(x^2 + y^2 - z^2) . \end{aligned} $$
Isomorphic real Lie algebras have Killing forms of the same signature (@prop:kill-iso). @fig:gliea-real-forms shows the two forms.
:::

::: figure fig:gliea-real-forms {fig=g12-gliea-real-forms width=1.0}
Level sets of the Killing form in the coordinates $x, y, z$ of the proof. (a) $\mathfrak{su}(2)$: $\kappa = -8$ is a sphere, and no level set with a value above $0$ exists. (b) $\mathfrak{sl}(2, \mathbb{R})$: $\kappa = 8$ is a hyperboloid with one sheet, $\kappa = -8$ has two sheets, and $\kappa = 0$ is the cone between them.
:::

@exr:gliea-sl2-real-forms shows that there are no others up to isomorphism. The groups differ in the same way: $SU(2)$ is compact and $SL(2, \mathbb{R})$ is not. A compact real form will be the main tool of Chapter 10.

::: proposition prop:gliea-compact-complex (Compact complex groups are abelian) {lean="none: the proof needs the adjoint representation of a Lie group, which Mathlib does not have"}
A connected compact complex Lie group is abelian.
:::

::: proof
Let $G$ be such a group, let $X \in \mathfrak{g}$ and put $D = \operatorname{ad} X$. For $z \in \mathbb{C}$, $\operatorname{ad}(zX) = zD$. So @thm:gliea-ad gives
$$ f(z) = \operatorname{Ad}(\exp zX) = e^{zD} = \sum_{k=0}^\infty \frac{z^k}{k!} D^k . $$
The values $f(z)$ lie in the compact set $\operatorname{Ad}(G)$. So a constant $M$ bounds the absolute values of all matrix entries of $f(z)$, for all $z$. On the circle $z = re^{i\theta}$ the series converges uniformly, and we may integrate it term by term:
$$ \frac{1}{2\pi} \int_0^{2\pi} f(re^{i\theta}) \, e^{-i\theta} \, d\theta = rD . $$
So the entries of $rD$ are at most $M$ in absolute value for each $r > 0$, and $D = 0$. Hence $\mathfrak{g}$ is abelian, and $G$ is abelian by @cor:gliea-center.
:::

For $n \ge 2$, $U(n)$ is compact, connected and not abelian. So no choice of charts makes it a complex Lie group. The circle has the odd dimension $1$. The torus $\mathbb{C}/(\mathbb{Z} + i\mathbb{Z})$ is a compact complex Lie group.

::: check chk:gliea-complex
1. Is $\{ X \in \mathfrak{sl}(2, \mathbb{C}) : X \text{ is upper triangular} \}$ a real form of $\mathfrak{sl}(2, \mathbb{C})$?
2. Which real form of $\mathfrak{gl}(1, \mathbb{C}) = \mathbb{C}$ is the Lie algebra of $U(1)$? How many real forms does $\mathbb{C}$ have as subsets, and how many up to isomorphism?
3. Where does the proof of @prop:gliea-compact-complex fail for $SL(2, \mathbb{C})$?
:::
