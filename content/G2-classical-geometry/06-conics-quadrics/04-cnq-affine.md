---
title: The affine classification
---

An affine map $x = P x' + t$ can stretch the plane, so it moves a circle to an ellipse. Up to affine maps there are fewer classes of conics than up to isometries, and the signature of a form (@def:form-signature) tells them apart.

By @sec:cnq-matrices an affine map changes $A$ to $P^T A P$ and $\hat{A}$ to $T^T \hat{A} T$. These are congruent matrices, so by Sylvester's law of inertia (@thm:form-sylvester) the signatures of $A$ and of $\hat{A}$ do not change. Multiplication of $F$ by a negative number changes each signature $(n_+, n_-)$ to $(n_-, n_+)$. So the pair
$$(\operatorname{sig} A, \ \operatorname{sig} \hat{A}), \quad \text{up to a swap of both signatures at once},$$
is an invariant of a conic under affine maps.

::: theorem thm:cnq-affine-classification (Affine classification of conics)
Each conic is affinely equivalent to exactly one of the nine conics of the table, up to a nonzero factor.

| | Normal form | Points | $\operatorname{sig} A$ | $\operatorname{sig} \hat{A}$ |
| --- | --- | --- | --- | --- |
| 1 | $x^2 + y^2 = 1$ | ellipse | $(2, 0)$ | $(2, 1)$ |
| 2 | $x^2 + y^2 = -1$ | none (imaginary ellipse) | $(2, 0)$ | $(3, 0)$ |
| 3 | $x^2 - y^2 = 1$ | hyperbola | $(1, 1)$ | $(1, 2)$ |
| 4 | $x^2 = y$ | parabola | $(1, 0)$ | $(2, 1)$ |
| 5 | $x^2 + y^2 = 0$ | one point | $(2, 0)$ | $(2, 0)$ |
| 6 | $x^2 - y^2 = 0$ | two crossing lines | $(1, 1)$ | $(1, 1)$ |
| 7 | $x^2 = 1$ | two parallel lines | $(1, 0)$ | $(1, 1)$ |
| 8 | $x^2 = -1$ | none (imaginary parallel lines) | $(1, 0)$ | $(2, 0)$ |
| 9 | $x^2 = 0$ | a double line | $(1, 0)$ | $(1, 0)$ |
:::

::: proof
Existence. Start from the Euclidean normal form of @thm:cnq-euclidean-normal-form, and use the affine maps $x \mapsto s x$ and $y \mapsto s' y$ with $s, s' \ne 0$. Form 1 becomes $\pm x^2 \pm y^2 + c$. If $c \ne 0$, divide by $|c|$, and if needed multiply by $-1$ and swap $x$ and $y$. This gives rows 1, 2 and 3. If $c = 0$, we get row 5 or row 6. In form 2, scale $x$ so that $\lambda = 1$, and then scale $y$ by $-1/(2p)$, which gives $x^2 - y = 0$, row 4. Form 3 gives rows 7, 8 and 9.

Uniqueness. The signatures in the table are computed from the diagonal matrices of the normal forms. For row 4 the matrix $\hat{A}$ has the block $\begin{pmatrix} 0 & -1/2 \\ -1/2 & 0 \end{pmatrix}$ with eigenvalues $\pm 1/2$, so $\operatorname{sig} \hat{A} = (2, 1)$. The nine pairs of signatures are distinct, and they stay distinct when we also allow the swap of both signatures. So no two rows are affinely equivalent.
:::

The rows with $\det \hat{A} \ne 0$ are rows 1 to 4, and they are the nondegenerate conics. The rank of $A$ and the rank of $\hat{A}$ separate most rows. Within the same ranks the signatures do the rest: row 1 and row 2 differ in the sign of the constant, which the signatures see and the ranks do not.

::: example ex:cnq-xy (The hyperbola xy = 1)
The conic $xy - 1$ has $A$ with eigenvalues $\pm 1/2$, so $\operatorname{sig} A = (1, 1)$, and $\det \hat{A} = 1/4 \ne 0$. By the table it is a hyperbola. An explicit map: put $x = u + v$ and $y = u - v$. Then $xy - 1 = u^2 - v^2 - 1$.
:::

::: corollary cor:cnq-ellipse-image-circle (Each ellipse is an image of a circle)
Each ellipse is the image of the unit circle $x^2 + y^2 = 1$ under an affine map.
:::

::: proof
By @thm:cnq-affine-classification the ellipse is affinely equivalent to row 1. The equivalence maps the points of one conic to the points of the other.
:::

Affine maps keep lines, parallel lines and midpoints of segments. So each statement about a circle that uses only these notions holds for each ellipse. For example, the midpoints of a family of parallel chords of a circle lie on a diameter, so the midpoints of parallel chords of an ellipse lie on a line through its centre (@exr:cnq-midpoints). Affine maps also multiply each area by $|\det P|$. The map $(x, y) \mapsto (ax, by)$ moves the unit circle to $x^2/a^2 + y^2/b^2 = 1$, so the area of this ellipse is $\pi a b$.

::: check chk:cnq-affine
1. Find the affine class of $x^2 + 2xy + y^2 + x$.
2. Find the signatures of $A$ and $\hat{A}$ for $x^2 + 2y^2 - 3$, and its row in the table.
3. Explain why no affine map moves a parabola to a hyperbola.
:::
