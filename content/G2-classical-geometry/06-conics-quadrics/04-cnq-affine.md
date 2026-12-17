---
title: The affine classification
---

An affine map can stretch the plane in one direction. So it turns a circle into an ellipse of any shape, and the numbers $a$, $b$, $p$ of the Euclidean normal forms lose their meaning. What is left is the signature, by Sylvester's law of inertia. Recall that the [[signature]] of a real symmetric matrix is the pair $(n_+, n_-)$ of the numbers of positive and negative entries of a diagonal matrix congruent to it (@def:form-signature).

The factor $\lambda$ in "$q$ up to a factor" can be negative, and $q \mapsto -q$ swaps $n_+$ and $n_-$ in both signatures. So we normalise: we choose the sign of $q$ so that $A$ has $n_+ \ge n_-$, and so that $\hat A$ has $n_+ \ge n_-$ when $A$ has $n_+ = n_-$. The two signatures with this choice of sign form the signature pair of $q$. By @eq:cnq-change and @thm:form-sylvester, an affine change of coordinates does not change it.

::: theorem thm:cnq-affine-classification (Affine classification of conics)
For each conic there is an affine map that moves it, after a nonzero factor, to exactly one of the nine conics in the table. Two conics are moved to the same conic exactly when they have the same signature pair.

| Normal form | Name | Signature of $A$ | Signature of $\hat A$ |
| --- | --- | --- | --- |
| $x^2 + y^2 - 1$ | ellipse | $(2, 0)$ | $(2, 1)$ |
| $x^2 + y^2 + 1$ | imaginary ellipse | $(2, 0)$ | $(3, 0)$ |
| $x^2 - y^2 - 1$ | hyperbola | $(1, 1)$ | $(2, 1)$ |
| $x^2 - y$ | parabola | $(1, 0)$ | $(2, 1)$ |
| $x^2 + y^2$ | point | $(2, 0)$ | $(2, 0)$ |
| $x^2 - y^2$ | two crossing lines | $(1, 1)$ | $(1, 1)$ |
| $x^2 - 1$ | two parallel lines | $(1, 0)$ | $(1, 1)$ |
| $x^2 + 1$ | two imaginary parallel lines | $(1, 0)$ | $(2, 0)$ |
| $x^2$ | double line | $(1, 0)$ | $(1, 0)$ |
:::

::: proof
First move the conic to its Euclidean normal form (@thm:cnq-euclidean-normal-form). The affine map $(x, y) \mapsto (a x, b y)$ turns $x^2/a^2 \pm y^2/b^2$ into $x^2 \pm y^2$. It moves the ellipse, the imaginary ellipse, the hyperbola, the point and the crossing lines to the forms of the table. The map $(x, y) \mapsto (a x, y)$ does the same for the parallel lines and the imaginary parallel lines. For the parabola $y^2 - 2px$, swap $x$ and $y$ and scale $y$ by $2p$.

Each conic of the table is diagonal, or almost so, and its signatures can be read off. The only conic that is not diagonal is the parabola. Its matrix $\hat A$ is $\operatorname{diag}(1)$ next to the block with the rows $(0, -1/2)$ and $(-1/2, 0)$, and this block has the signature $(1, 1)$. For the hyperbola, $\hat A = \operatorname{diag}(1, -1, -1)$ has $n_+ < n_-$. Since $A$ has $n_+ = n_-$, we use $-q$, whose $\hat A$ has the signature $(2, 1)$. The nine signature pairs are different, so no affine map moves one conic of the table to another. A conic with a given signature pair moves to the conic of the table with that pair.
:::

The type of a conic is easy to find from the determinants. If $\det A > 0$, the conic is an ellipse, an imaginary ellipse or a point. If $\det A < 0$, it is a hyperbola or two crossing lines. If $\det A = 0$, it is a parabola or one of the three kinds of parallel lines. In each case $\det \hat A = 0$ picks the degenerate conic, as in @prop:cnq-degenerate-det. Only the ellipse and the imaginary ellipse need a signature to tell them apart, and the sign of $a_{11} \det \hat A$ does it: it is negative for the ellipse.

Over $\mathbb{C}$ there are fewer types. Each nonzero complex number is a square, so a symmetric complex matrix is congruent to $\operatorname{diag}(1, \dots, 1, 0, \dots, 0)$, and only its rank counts. The ellipse, the imaginary ellipse and the hyperbola become one type, since all three have $\operatorname{rank} A = 2$ and $\operatorname{rank} \hat A = 3$. There are five complex types, one for each possible pair of ranks.

## Ellipses are images of a circle

::: corollary cor:cnq-ellipse-image-circle (Ellipses as affine circles)
Every ellipse is the image of the unit circle under an affine map. Every hyperbola is the image of the hyperbola $xy = 1$, and every parabola is the image of the parabola $y = x^2$.
:::

::: proof
By @thm:cnq-affine-classification there is an affine map $f$ with $q \circ f = \lambda (x^2 + y^2 - 1)$ for an ellipse $q$. Then $f$ maps the unit circle onto $Z(q)$. The map $(x, y) \mapsto ((x + y)/2, (x - y)/2)$ moves the hyperbola $xy = 1$ onto $x^2 - y^2 = 1$, since $((x + y)/2)^2 - ((x - y)/2)^2 = xy$. The parabola $y = x^2$ is the parabola of the table.
:::

An affine map keeps lines, parallel lines, midpoints and ratios of parallel segments (@prop:afg-ratio-kept). So a fact about circles that uses only these notions holds for all ellipses.

::: example ex:cnq-diameters (Parallel chords)
The midpoints of a family of parallel chords of a circle lie on the diameter at right angles to the chords, by symmetry. An affine map $f$ moves the circle onto any ellipse, and it maps parallel chords to parallel chords and midpoints to midpoints. So the midpoints of parallel chords of an ellipse lie on a line through its centre. The angle between the chords and this line need not be a right angle.
:::

::: example ex:cnq-ellipse-area (The area of an ellipse)
The map $(x, y) \mapsto (a x, b y)$ moves the unit disc onto the region $x^2/a^2 + y^2/b^2 \le 1$. It multiplies areas by $\det \operatorname{diag}(a, b) = ab$, by @exr:afg-area-ratio. So the area of the ellipse is $\pi a b$.
:::

::: check chk:cnq-affine
1. Find the affine type of $x^2 + 4xy + y^2 - 1$.
2. Find the affine type of $x^2 + 2xy + y^2 + x$.
3. Which affine types have no real point? Which have exactly one?
:::
