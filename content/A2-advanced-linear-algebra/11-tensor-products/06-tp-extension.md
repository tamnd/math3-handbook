---
title: Extension of scalars
---

The real matrix $A = \begin{bmatrix} 0.8 & -0.6 \\ 0.5 & 0.7 \end{bmatrix}$ has the characteristic polynomial $t^2 - 1.5t + 0.86$ and no real eigenvalue. A1 found its complex eigenvalues $0.75 \pm 0.5454\,i$ by treating $A$ as a complex matrix acting on $\mathbb{C}^2$. For a matrix this is harmless. For an operator $T$ on a real vector space $V$ it is not clear what "treat $T$ as complex" means, since $V$ has no complex vectors. The tensor product gives a space with complex vectors, built from $V$ with no choice of basis.

## The complexification

The field $\mathbb{C}$ is a real vector space of dimension 2, with the basis $1, i$. So for a real vector space $V$ the tensor product $\mathbb{C} \otimes_{\mathbb{R}} V$ over $\mathbb{R}$ is defined. It is a real vector space, and we make it a complex one. For $z \in \mathbb{C}$ let $m_z : \mathbb{C} \to \mathbb{C}$ be the real linear map $w \mapsto zw$, and define the product of $z$ with a tensor $t$ by
$$ z \cdot t = (m_z \otimes \mathrm{id}_V)(t), \qquad \text{so that} \quad z \cdot (w \otimes v) = (zw) \otimes v. $$
The rules of @prop:tp-map-product give $z \cdot (z' \cdot t) = (zz') \cdot t$, and $m_{z + z'} = m_z + m_{z'}$ gives the distributive law. For real $z$ this is the old product by real scalars.

::: definition def:tp-complexification (Complexification)
The **complexification** of a real vector space $V$ is the complex vector space $V_{\mathbb{C}} = \mathbb{C} \otimes_{\mathbb{R}} V$, with the product by complex scalars above. The complexification of a real linear map $T : V \to W$ is $T_{\mathbb{C}} = \mathrm{id}_{\mathbb{C}} \otimes T : V_{\mathbb{C}} \to W_{\mathbb{C}}$.
:::

The map $T_{\mathbb{C}}$ is complex linear: $T_{\mathbb{C}}$ and $m_z \otimes \mathrm{id}$ commute, because both composites are $m_z \otimes T$ by @prop:tp-map-product.

::: proposition prop:tp-complex-basis (Vectors and bases of $V_{\mathbb{C}}$)
Let $V$ be a real vector space.

1. Every element of $V_{\mathbb{C}}$ can be written in exactly one way as $1 \otimes x + i \otimes y$ with $x, y \in V$. We write it $x + iy$.
2. If $e_1, \dots, e_n$ is a basis of $V$ over $\mathbb{R}$, then $1 \otimes e_1, \dots, 1 \otimes e_n$ is a basis of $V_{\mathbb{C}}$ over $\mathbb{C}$. So $\dim_{\mathbb{C}} V_{\mathbb{C}} = \dim_{\mathbb{R}} V$.
3. For a real linear map $T$, $T_{\mathbb{C}}(x + iy) = Tx + i\,Ty$, and the matrix of $T_{\mathbb{C}}$ in the bases of part 2 is the real matrix of $T$.
:::

::: proof
By @thm:tp-basis, with the real basis $1, i$ of $\mathbb{C}$, the $2n$ tensors $1 \otimes e_k$ and $i \otimes e_k$ form a real basis of $V_{\mathbb{C}}$. So every element is $\sum_k a_k (1 \otimes e_k) + \sum_k b_k (i \otimes e_k) = 1 \otimes x + i \otimes y$ with $x = \sum a_k e_k$ and $y = \sum b_k e_k$, and the real numbers $a_k$, $b_k$ are unique, so $x$ and $y$ are unique. This proves part 1.

For part 2, $i \otimes e_k = i \cdot (1 \otimes e_k)$, so the complex span of the $1 \otimes e_k$ contains a real basis and is all of $V_{\mathbb{C}}$. If $\sum_k (a_k + i b_k) \cdot (1 \otimes e_k) = 0$ with real $a_k$, $b_k$, then $1 \otimes \sum a_k e_k + i \otimes \sum b_k e_k = 0$, and part 1 gives $\sum a_k e_k = \sum b_k e_k = 0$, so all $a_k$ and $b_k$ vanish.

For part 3, $T_{\mathbb{C}}(1 \otimes x + i \otimes y) = 1 \otimes Tx + i \otimes Ty$. In particular $T_{\mathbb{C}}(1 \otimes e_j) = 1 \otimes Te_j = \sum_i a_{ij}\,(1 \otimes e_i)$, where $[a_{ij}]$ is the matrix of $T$.
:::

So $(\mathbb{R}^n)_{\mathbb{C}} = \mathbb{C}^n$, a real matrix acts on $\mathbb{C}^n$ by the same formula, and the complex eigenvalues of a real matrix $A$ are the eigenvalues of the operator $T_{\mathbb{C}}$. Now they are defined for an operator $T$ on any real space, with no basis. Viewed as a real space, $V_{\mathbb{C}}$ has dimension $2n$; this is the restriction of scalars of @def:fld-restriction-of-scalars.

The space $V_{\mathbb{C}}$ has a conjugation, $\overline{x + iy} = x - iy$. It is the map $\kappa \otimes \mathrm{id}_V$, where $\kappa(z) = \bar z$ is real linear on $\mathbb{C}$, so it is real linear, and it is conjugate linear over $\mathbb{C}$: $\overline{z \cdot t} = \bar z \cdot \bar t$. It commutes with $T_{\mathbb{C}}$. So if $T_{\mathbb{C}} u = \lambda u$, then $T_{\mathbb{C}} \bar u = \bar\lambda \bar u$: the complex eigenvalues of a real operator come in conjugate pairs, as A1 showed for matrices (@prop:eig-conjugate).

## Real invariant planes

A complex eigenvector of $T_{\mathbb{C}}$ gives a real plane that $T$ maps into itself.

::: proposition prop:tp-real-plane (The plane of a complex eigenvalue)
Let $T$ be an operator on a real vector space $V$, and let $\lambda = a + ib$ with $b \ne 0$ be an eigenvalue of $T_{\mathbb{C}}$ with eigenvector $u = x + iy$. Then $x$ and $y$ are linearly independent, and
$$ Tx = ax - by, \qquad Ty = bx + ay. $$ {#eq:tp-real-plane}
So the plane $P$ spanned by $x$ and $y$ is invariant under $T$, and the matrix of $T$ on $P$ in the basis $x, y$ is $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$.
:::

::: proof
By part 3 of @prop:tp-complex-basis, $T_{\mathbb{C}} u = Tx + i\,Ty$, and $\lambda u = (a + ib)(x + iy) = (ax - by) + i(bx + ay)$. By the uniqueness in part 1 the real parts and the imaginary parts agree, which is @eq:tp-real-plane.

Suppose $x$ and $y$ were dependent. Then both lie on one line $\mathbb{R} w$ with $w \ne 0$, say $x = sw$ and $y = rw$, and $u = (s + ir) \cdot (1 \otimes w)$ with $s + ir \ne 0$ since $u \ne 0$. Then $T_{\mathbb{C}} u = (s + ir)(1 \otimes Tw)$ and $\lambda u = (s + ir)\lambda (1 \otimes w)$, so $1 \otimes Tw = \lambda \cdot (1 \otimes w) = 1 \otimes aw + i \otimes bw$. By part 1 again $bw = 0$, which is false since $b \ne 0$ and $w \ne 0$.
:::

This is the source of the invariant planes of @prop:inv-real-invariant. Write $\lambda = r(\cos\theta + i \sin\theta)$ with $r = |\lambda|$. The matrix $\begin{bmatrix} a & b \\ -b & a \end{bmatrix}$ is $r$ times the rotation matrix for the angle $-\theta$. So on the plane $P$, in the coordinates of the basis $x, y$, the operator $T$ turns each vector by the angle $\theta$ in the sense from $y$ towards $x$, and multiplies its length by $r$. The basis $x, y$ is not orthonormal in general, so in the usual picture the turn follows an ellipse.

For the matrix $A$ at the start of the section, $\lambda = 0.75 + 0.5454\,i$ has $r = \sqrt{0.86} \approx 0.927$, so every orbit $p, Ap, A^2 p, \dots$ spirals in towards 0 and turns by $\theta \approx 36^\circ$ at each step. @fig:tp-spiral shows one orbit and the two vectors $x$ and $y$.

::: figure fig:tp-spiral {fig=a2-tp-spiral width=0.8}
The orbit of $p = (1.6, 0.4)$ under $A = \begin{bmatrix} 0.8 & -0.6 \\ 0.5 & 0.7 \end{bmatrix}$: the dots are $A^k p$ for $k = 0, \dots, 14$. The black arrows are the real part $x$ and the imaginary part $y$ of an eigenvector of $A$ for $\lambda = 0.75 + 0.5454\,i$. In the basis $x, y$ the matrix $A$ is $0.927$ times a rotation by about $36^\circ$, so the orbit turns and shrinks by the same factor at each step.
:::

## Other fields

Nothing in the construction is special to $\mathbb{R}$ and $\mathbb{C}$. For a field $K$ that contains $F$, such as $\mathbb{Q} \subset \mathbb{R}$ or $\mathbb{F}_2 \subset \mathbb{F}_4$, the space $K \otimes_F V$ is a vector space over $K$ with $\dim_K (K \otimes_F V) = \dim_F V$, by the same proof as @prop:tp-complex-basis with a basis of $K$ over $F$. This is the extension of scalars from $F$ to $K$. It lets you find the eigenvalues of a rational matrix in $\mathbb{R}$ or $\mathbb{C}$, or the roots of a polynomial over $\mathbb{F}_2$ in a larger finite field, and come back with facts about the original space.

::: pitfall pit:tp-base-field (The field under the tensor sign matters)
The space $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ is not $\mathbb{C}$. By @thm:tp-basis it has the real basis $1 \otimes 1$, $1 \otimes i$, $i \otimes 1$, $i \otimes i$, so its real dimension is 4, and as a complex space (by the left factor) it has dimension 2. The space $\mathbb{C} \otimes_{\mathbb{C}} \mathbb{C}$, a tensor product of complex spaces, has complex dimension $1 \cdot 1 = 1$, and $z \otimes w \mapsto zw$ is an isomorphism to $\mathbb{C}$. In $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ you cannot move $i$ across the tensor sign: $i \otimes 1 \ne 1 \otimes i$. @exr:tp-c-tensor-c finds what $\mathbb{C} \otimes_{\mathbb{R}} \mathbb{C}$ is.
:::

::: check chk:tp-extension
1. Write $(2 + i) \cdot \bigl((1 - i) \otimes e_1\bigr)$ in the form $x + iy$ with $x, y \in \mathbb{R}^2$.
2. The real matrix $\begin{bmatrix} 0 & -2 \\ 1 & 0 \end{bmatrix}$ has the eigenvector $u = (i\sqrt2, 1)$ for $\lambda = i\sqrt2$. Find $x$ and $y$, and check @eq:tp-real-plane.
3. What is $\dim_{\mathbb{R}} \bigl(\mathbb{C}^2 \otimes_{\mathbb{R}} \mathbb{R}^3\bigr)$?
:::
