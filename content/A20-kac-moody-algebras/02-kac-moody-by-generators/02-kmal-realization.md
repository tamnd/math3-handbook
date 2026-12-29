---
title: Room for the roots
---

The roots must live in a space where they stay independent. When $\det A = 0$ the span of the $h_i$ is too small, and we add a few elements to it.

In $\mathfrak{sl}_3$ the elements $h_1, h_2$ span the diagonal matrices of trace $0$, and the simple roots $\alpha_1, \alpha_2$ are the linear forms on this space with $\alpha_j(h_i) = a_{ij}$. The values of $\alpha_j$ on the $h_i$ form the column $j$ of $A$. For $A = \begin{pmatrix} 2 & -2 \\ -2 & 2 \end{pmatrix}$ the two columns are dependent, so on the span of $h_1, h_2$ we get $\alpha_1 = -\alpha_2$. Then $e_1$ and $f_2$ have the same weight, and the weights no longer tell the degrees apart. The cure is a larger space.

::: definition def:kmal-realization (Realization of a matrix) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet; Mathlib's CartanMatrix.Realisation is for finite type only"}
Let $A = (a_{ij})$ be a complex $n \times n$ matrix of rank $\ell$. A **realization of a matrix** $A$ is a triple $(\mathfrak{h}, \Pi, \Pi^\vee)$ of a complex vector space $\mathfrak{h}$ and two families
$$ \Pi = \{\alpha_1, \dots, \alpha_n\} \subset \mathfrak{h}^*, \qquad \Pi^\vee = \{\alpha_1^\vee, \dots, \alpha_n^\vee\} \subset \mathfrak{h} $$
such that

1. $\Pi$ is linearly independent, and $\Pi^\vee$ is linearly independent;
2. $\langle \alpha_i^\vee, \alpha_j \rangle = a_{ij}$ for all $i, j$;
3. $\dim \mathfrak{h} = 2n - \ell$.

The $\alpha_i$ are the simple roots and the $\alpha_i^\vee$ the simple coroots. An isomorphism to a second realization $(\mathfrak{h}_1, \Pi_1, \Pi_1^\vee)$ is a linear bijection $\phi\colon \mathfrak{h} \to \mathfrak{h}_1$ with $\phi(\alpha_i^\vee) = \beta_i^\vee$ and $\langle \phi(h), \beta_i \rangle = \langle h, \alpha_i \rangle$ for all $h$ and $i$, where $\Pi_1 = \{\beta_i\}$ and $\Pi_1^\vee = \{\beta_i^\vee\}$.
:::

We write $\langle h, \lambda \rangle$ and $\langle \lambda, h \rangle$ for the same number $\lambda(h)$. Condition 2 is the convention @eq:gcmx-entry of Chapter 1. We also write $Q = \sum_i \mathbb{Z}\alpha_i$ for the root lattice and $Q_+ = \sum_i \mathbb{Z}_{\ge 0}\alpha_i$.

::: pitfall pit:kmal-dimension
Condition 3 is part of the definition. Without it you may take $A = (2)$, $\mathfrak{h} = \mathbb{C}^2$, $\alpha^\vee = (1, 0)$ and $\alpha$ the form $(x, y) \mapsto 2x$. Conditions 1 and 2 hold, but the element $(0, 1)$ is killed by $\alpha$, and it becomes a central element of the algebra of @sec:kmal-algebra. That algebra is $\mathfrak{sl}_2 \oplus \mathbb{C}$, not $\mathfrak{sl}_2$. Its centre has dimension $1$, not $n - \operatorname{rank} A = 0$ as in @prop:kmal-centre.
:::

::: proposition prop:kmal-realization (Realizations exist and are unique) {lean="none: planned for Math3/A20/Ch02KacMoody.lean, which is not written yet"}
Let $A$ be a complex $n \times n$ matrix of rank $\ell$.

1. If a space $\mathfrak{h}$ contains $n$ independent vectors $\alpha_i^\vee$ and its dual contains $n$ independent forms $\alpha_j$ with $\langle \alpha_i^\vee, \alpha_j \rangle = a_{ij}$, then $\dim \mathfrak{h} \ge 2n - \ell$.
2. A realization of $A$ exists.
3. Two realizations of $A$ are isomorphic. The isomorphism is unique exactly when $\det A \neq 0$.
:::

::: proof
Plan: count dimensions with the map $\psi(h) = (\langle h, \alpha_j \rangle)_j$; build a realization from the matrix $(A \mid E)$; and fix a basis of $\mathfrak{h}$ by its values under $\psi$.

*Part 1.* Let $m = \dim \mathfrak{h}$ and $\psi\colon \mathfrak{h} \to \mathbb{C}^n$, $\psi(h) = (\langle h, \alpha_1 \rangle, \dots, \langle h, \alpha_n \rangle)$. The forms $\alpha_j$ are independent, so $\psi$ is onto, and its kernel $K$ has dimension $m - n$. Let $U$ be the span of the $\alpha_i^\vee$, so $\dim U = n$. Now $\psi(\alpha_i^\vee)$ is the row $i$ of $A$, so $\psi(U)$ is the row space of $A$, of dimension $\ell$. Hence $\dim(U \cap K) = n - \ell$, and $m - n = \dim K \ge n - \ell$.

*Part 2.* The column space of $A$ has dimension $\ell$. Choose an $n \times (n - \ell)$ matrix $E$ whose columns complete it to a basis of $\mathbb{C}^n$. Then the $n \times (2n - \ell)$ matrix $B = (A \mid E)$ has rank $n$. Let $\mathfrak{h}$ be the space of rows of length $2n - \ell$, and identify $\mathfrak{h}^*$ with the columns, paired by the matrix product. Let $\alpha_i^\vee$ be the row $i$ of $B$, and let $\alpha_j$ be the column with $1$ at place $j$ and $0$ elsewhere, for $j \le n$. The rows of $B$ are independent since $B$ has rank $n$, the $\alpha_j$ are independent, and $\langle \alpha_i^\vee, \alpha_j \rangle = b_{ij} = a_{ij}$.

*Part 3.* Let $(\mathfrak{h}, \Pi, \Pi^\vee)$ be a realization, with $\psi$, $U$ and $K$ as in part 1. Now $\dim K = n - \ell = \dim(U \cap K)$, so $K \subseteq U$. Fix vectors $r_1, \dots, r_{n - \ell}$ in $\mathbb{C}^n$ that complete the row space of $A$ to $\mathbb{C}^n$, and choose $d_k \in \mathfrak{h}$ with $\psi(d_k) = r_k$. We claim that the $\alpha_i^\vee$ and the $d_k$ form a basis of $\mathfrak{h}$. Their number is $2n - \ell$. Let $h \in \mathfrak{h}$. The images $\psi(\alpha_i^\vee)$ and $\psi(d_k)$ span $\mathbb{C}^n$, so some combination $x$ of these vectors has $\psi(x) = \psi(h)$. Then $h - x \in K \subseteq U$, and $h$ lies in their span.

Do the same in a second realization $(\mathfrak{h}_1, \{\beta_i\}, \{\beta_i^\vee\})$ with the same vectors $r_k$, and get $d_k'$. Define $\phi$ on the bases by $\phi(\alpha_i^\vee) = \beta_i^\vee$ and $\phi(d_k) = d_k'$. Then $\langle \phi(h), \beta_j \rangle = \langle h, \alpha_j \rangle$ holds on each basis vector: both sides are $a_{ij}$ for $h = \alpha_i^\vee$, and both are the entry $j$ of $r_k$ for $h = d_k$. So $\phi$ is an isomorphism.

If $\det A \neq 0$, then $\ell = n$ and $\mathfrak{h} = U$, and an isomorphism is fixed by $\phi(\alpha_i^\vee) = \beta_i^\vee$. If $\det A = 0$, let $U_1$ be the span of the $\beta_i^\vee$, and let $K_1 \subseteq \mathfrak{h}_1$ be the set of $h$ with $\langle h, \beta_j \rangle = 0$ for all $j$. As above, $K_1 \subseteq U_1$, and $K_1$ contains some $c \neq 0$. Change $\phi$ on $d_1$ only, to $\phi'(d_1) = d_1' + c$. The pairing with each $\beta_j$ does not change, and the images still form a basis because $c \in K_1 \subseteq U_1$. So $\phi' \neq \phi$ is a second isomorphism.
:::

For an indecomposable affine matrix the rank is $n - 1$ (@def:gcmx-types), so $\dim \mathfrak{h} = n + 1$. Part 3 of the proof shows that $\mathfrak{h}$ is spanned by the coroots and one more element $d$, chosen so that the row $(\langle d, \alpha_j \rangle)_j$ is not in the row space of $A$.

::: example ex:kmal-realization-affine (A realization of $(2, -2; -2, 2)$ in $\mathbb{C}^3$)
Here $n = 2$, $\ell = 1$ and $\dim \mathfrak{h} = 3$. The column space of $A$ is the line of $(1, -1)$, and $E = (0, 1)^T$ completes it. So $B$ has the rows $\alpha_1^\vee = (2, -2, 0)$ and $\alpha_2^\vee = (-2, 2, 1)$, and $\alpha_1, \alpha_2$ are the first two coordinate forms. Then $K = \alpha_1^\vee + \alpha_2^\vee = (0, 0, 1)$ has $\langle K, \alpha_1 \rangle = \langle K, \alpha_2 \rangle = 0$. The element $d = (0, 1, 0)$ has $\langle d, \alpha_1 \rangle = 0$ and $\langle d, \alpha_2 \rangle = 1$, and $\alpha_1^\vee, \alpha_2^\vee, d$ form a basis. In $\mathfrak{h}^*$ the root $\delta = \alpha_1 + \alpha_2$ has $\langle \alpha_i^\vee, \delta \rangle = 0$ for both $i$, since the rows of $A$ have the sum $0$; but $\langle d, \delta \rangle = 1$, so $\delta \neq 0$. @fig:kmal-realization draws this realization.
:::

::: figure fig:kmal-realization {fig=a20-kmal-realization width=0.95}
The realization of @ex:kmal-realization-affine, drawn over $\mathbb{R}$. On the left, in $\mathfrak{h}$, the coroots $\alpha_1^\vee$ and $\alpha_2^\vee$ span a plane, the element $K = \alpha_1^\vee + \alpha_2^\vee$ lies in it, and $d$ leaves it. The arrow shows $2d$, and the dashed line joins its tip to the foot of the perpendicular in the plane. On the right, in $\mathfrak{h}^*$, the roots $\alpha_1$, $\alpha_2$ and $\delta = \alpha_1 + \alpha_2$, and the line of the forms that vanish on both coroots, which is the line through $\delta$.
:::

::: check chk:kmal-realization

1. Find the dimension of $\mathfrak{h}$ for $A = 2I_n$, for an indecomposable affine matrix of size $n$, and for $A = \begin{pmatrix} 2 & -3 \\ -3 & 2 \end{pmatrix}$.
2. In @ex:kmal-realization-affine, which elements $h \in \mathfrak{h}$ have $\langle h, \alpha_1 \rangle = \langle h, \alpha_2 \rangle = 0$?
:::
