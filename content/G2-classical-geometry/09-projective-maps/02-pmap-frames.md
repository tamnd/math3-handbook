---
title: Projective frames and the fundamental theorem
---

A linear map of $F^{n+1}$ is fixed by the images of $n + 1$ basis vectors. A projective map sees only the points $[v_i]$, not the vectors, so it needs one point more.

::: definition def:pmap-frame (Projective frame)
A **projective frame** of $\mathbf{P}^n(F)$ is a list of $n + 2$ points such that any $n + 1$ of them are spanned by linearly independent vectors. In $\mathbf{P}^2(F)$ a frame is a list of four points, no three on a line. The standard frame is $[e_1], \dots, [e_{n+1}], [e_1 + \dots + e_{n+1}]$.
:::

::: lean def:pmap-frame
:::

::: theorem thm:pmap-frame (Frames fix projective maps) {lean="none: the proof is long and is left to a later pass"}
Let $P_1, \dots, P_{n+2}$ and $Q_1, \dots, Q_{n+2}$ be two projective frames of $\mathbf{P}^n(F)$. There is exactly one projective transformation $f$ with $f(P_i) = Q_i$ for all $i$.
:::

::: proof
Choose vectors $v_i$ with $P_i = [v_i]$. The vectors $v_1, \dots, v_{n+1}$ form a basis, so $v_{n+2} = a_1 v_1 + \dots + a_{n+1} v_{n+1}$. Each $a_i$ is nonzero: if $a_j = 0$, then $v_{n+2}$ and the $v_i$ with $i \ne j, n + 2$ are $n + 1$ dependent vectors of the frame. Replace $v_i$ by $a_i v_i$. This does not change the points, and now
$$v_{n+2} = v_1 + \dots + v_{n+1}.$$
In the same way choose $w_i$ with $Q_i = [w_i]$ and $w_{n+2} = w_1 + \dots + w_{n+1}$. Let $A$ be the linear map with $Av_i = w_i$ for $i \le n + 1$. Then $Av_{n+2} = w_{n+2}$, so $f_A$ maps each $P_i$ to $Q_i$.

Let $f_B$ be a second such map. Then $Bv_i = c_i w_i$ for $i \le n + 1$, and $Bv_{n+2} = c\, w_{n+2}$, with nonzero $c_i$ and $c$. Apply $B$ to $v_{n+2} = \sum v_i$:
$$c_1 w_1 + \dots + c_{n+1} w_{n+1} = c\, w_1 + \dots + c\, w_{n+1}.$$
The $w_i$ are independent, so each $c_i = c$, and $B = cA$. By @prop:pmap-pgl-kernel, $f_B = f_A$.
:::

The proof is also an algorithm. To send the standard frame of $\mathbf{P}^2(F)$ to $Q_1, \dots, Q_4$, solve $w_4 = a_1 w_1 + a_2 w_2 + a_3 w_3$ and take the matrix with the columns $a_1 w_1$, $a_2 w_2$, $a_3 w_3$. To send one frame to another, go back to the standard frame and then forward. @sec:pmap-compute does this by program.

::: example ex:pmap-frame-matrix (A map from the standard frame)
Send the standard frame to $Q_1 = [1 : 0 : 1]$, $Q_2 = [0 : 1 : 1]$, $Q_3 = [0 : 0 : 1]$, $Q_4 = [1 : 1 : 3]$. Solve $(1, 1, 3) = a_1(1, 0, 1) + a_2(0, 1, 1) + a_3(0, 0, 1)$: then $a_1 = 1$, $a_2 = 1$ and $a_3 = 1$. The matrix is
$$\begin{pmatrix} 1 & 0 & 0 \\ 0 & 1 & 0 \\ 1 & 1 & 1 \end{pmatrix}.$$
In the chart $z \ne 0$ it maps $(x, y)$ to $(x, y) / (x + y + 1)$. The unit square goes to the quadrilateral with the corners $(0, 0)$, $(1/2, 0)$, $(1/3, 1/3)$ and $(0, 1/2)$.
:::

The group $\mathrm{PGL}_3(F)$ acts on the ordered frames of $\mathbf{P}^2(F)$, and @thm:pmap-frame says that each frame has exactly one element of the group that moves the standard frame to it. So there are as many ordered frames as elements of $\mathrm{PGL}_3(F)$. Over $\mathbb{F}_q$, both numbers equal $q^3(q^3 - 1)(q^2 - 1)$ (@exr:pmap-pgl-count).

## The fundamental theorem

Over the real numbers, keeping lines is enough to be projective.

::: theorem thm:pmap-fundamental (Fundamental theorem of real projective geometry) {lean="none: the proof is long and is left to a later pass"}
Every collineation of $\mathbb{RP}^2$ is a projective transformation.
:::

::: proof
Let $f$ be a collineation, and let $\ell_\infty$ be the line $z = 0$. The line $f(\ell_\infty)$ is the image of $\ell_\infty$ under some projective transformation $g$, because $\mathrm{PGL}_3(\mathbb{R})$ moves any line to any other line (choose frames that contain two points of each). So $h = g^{-1} \circ f$ is a collineation that maps $\ell_\infty$ onto itself.

Then $h$ maps the complement of $\ell_\infty$, which is the chart $\mathbb{R}^2$, onto itself. A line of $\mathbb{R}^2$ is a projective line other than $\ell_\infty$, minus its point at infinity. So $h$ maps the lines of $\mathbb{R}^2$ onto lines of $\mathbb{R}^2$. By the fundamental theorem of affine geometry (@thm:afg-fundamental), $h$ agrees on $\mathbb{R}^2$ with an affine map $a$. By @prop:pmap-affine-maps, $a$ is a projective transformation.

The collineation $k = a^{-1} \circ h$ fixes each point of $\mathbb{R}^2$ and maps $\ell_\infty$ onto itself. Let $P$ be a point of $\ell_\infty$, and let $m$ be a line through $P$ other than $\ell_\infty$. The line $m$ has two points $X$ and $Y$ in $\mathbb{R}^2$, which $k$ fixes, so $k(m) = m$. Then $k(P) = k(m \cap \ell_\infty) = m \cap \ell_\infty = P$. So $k$ is the identity, and $f = g \circ a$ is projective.
:::

The theorem fails over $\mathbb{C}$, as the conjugation map of @sec:pmap-transformations shows. The general statement needs the automorphisms of the field: the bijections $\sigma \colon F \to F$ with $\sigma(a + b) = \sigma(a) + \sigma(b)$ and $\sigma(ab) = \sigma(a)\sigma(b)$.

::: remark rem:pmap-semilinear (Collineations over other fields)
Let $F$ be a field. Every collineation of $\mathbf{P}^2(F)$ has the form $[v] \mapsto [A\sigma(v)]$, where $A$ is an invertible matrix and $\sigma$ is an automorphism of $F$ applied to each coordinate [@artin1957]. The field $\mathbb{R}$ has no automorphism other than the identity, and $\mathbb{F}_p$ has none either. So over these fields every collineation is projective. The field $\mathbb{C}$ has conjugation, and $\mathbb{F}_{p^k}$ with $k \ge 2$ has the map $x \mapsto x^p$.
:::

::: check chk:pmap-frames
1. Is $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[1 : 1 : 0]$, $[0 : 0 : 1]$ a projective frame?
2. Find the matrix that sends the standard frame to $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$, $[1 : 2 : 3]$.
3. In the proof of @thm:pmap-fundamental, why can the line $f(\ell_\infty)$ not be a set of points that is not a line?
:::
