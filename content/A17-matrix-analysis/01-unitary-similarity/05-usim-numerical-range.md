---
title: The numerical range
---

A Hermitian matrix has a real number $\langle x, Ax \rangle$ for each $x$, and the largest of these numbers on the unit sphere is $\lambda_1(A)$ (@thm:man-courant-fischer). For a general matrix the numbers are complex, and together they make a set in the plane. This set holds the eigenvalues, and it also sees the part of $A$ that the eigenvalues miss.

## Definition and first properties

::: definition def:usim-numerical-range (Numerical range) {lean="none: the numerical range of a matrix is not in Mathlib"}
The [numerical range]{.idx} of $A \in M_n$ is the set
$$ W(A) = \{ \langle x, Ax \rangle : x \in \mathbb{C}^n, \ \lVert x \rVert = 1 \} . $$
:::

The numerical range of an operator on a Hilbert space of infinite dimension is studied in N7. Here everything is finite.

::: proposition prop:usim-range-basic (First properties of the numerical range) {lean="none: the numerical range of a matrix is not in Mathlib"}
Let $A \in M_n$. Then:

1. $W(A)$ is compact and contains every eigenvalue of $A$;
2. $W(U^*AU) = W(A)$ for every unitary $U$, and $W(\alpha A + \beta I) = \alpha W(A) + \beta$ for $\alpha, \beta \in \mathbb{C}$;
3. $\{\operatorname{Re} z : z \in W(A)\} = W(H)$, where $H = (A + A^*)/2$;
4. if $A$ is normal, then $W(A)$ is the convex hull of the eigenvalues of $A$.
:::

::: proof
Part 1. The unit sphere of $\mathbb{C}^n$ is compact, and $x \mapsto \langle x, Ax \rangle$ is continuous, so the image is compact. If $Ax = \lambda x$ with $\lVert x \rVert = 1$, then $\langle x, Ax \rangle = \lambda$.

Part 2. The map $x \mapsto Ux$ is a bijection of the unit sphere, and $\langle x, U^*AUx \rangle = \langle Ux, A(Ux) \rangle$. Also $\langle x, (\alpha A + \beta I)x \rangle = \alpha\langle x, Ax \rangle + \beta$ for a unit vector $x$.

Part 3. Since $\langle x, A^*x \rangle = \langle Ax, x \rangle = \overline{\langle x, Ax \rangle}$, we get $\langle x, Hx \rangle = \operatorname{Re} \langle x, Ax \rangle$.

Part 4. Write $A = VDV^*$ with $V$ unitary and $D = \operatorname{diag}(\lambda_1, \dots, \lambda_n)$. By part 2, $W(A) = W(D)$. For a unit vector $y$,
$$ \langle y, Dy \rangle = \sum_{i=1}^n |y_i|^2 \lambda_i , \qquad \sum_{i=1}^n |y_i|^2 = 1 . $$
The weights $|y_i|^2$ run over all lists of $n$ numbers $t_i \ge 0$ with sum 1. So $W(D)$ is the set of the convex combinations of the $\lambda_i$.
:::

::: example ex:usim-triangle (A triangle)
For $D = \operatorname{diag}(0, 1, i)$ part 4 gives the closed triangle with the vertices $0$, $1$ and $i$. The point $\tfrac{1}{3}(1 + i)$, the centroid, comes from $y = \tfrac{1}{\sqrt 3}(1, 1, 1)$.
:::

::: example ex:usim-nilpotent-disc (A disc)
Let $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. For a unit vector $x$, $\langle x, Nx \rangle = \overline{x_1}x_2$. Its size is $|x_1||x_2| \le \tfrac{1}{2}(|x_1|^2 + |x_2|^2) = \tfrac12$, with equality when $|x_1| = |x_2|$. Its argument is free, since we may multiply $x_2$ by any $e^{i\varphi}$. And $|x_1||x_2|$ takes each value in $[0, \tfrac12]$. So $W(N)$ is the closed disc with center $0$ and radius $\tfrac12$. The only eigenvalue is $0$, at the center. The disc comes from the entry above the diagonal.
:::

## Supporting lines

Part 3 of @prop:usim-range-basic turns a question on $W(A)$ into a question on a Hermitian matrix. Rotate first. For a real $\theta$ let
$$ H_\theta = \tfrac{1}{2}\bigl( e^{-i\theta}A + e^{i\theta}A^* \bigr) , $$ {#eq:usim-h-theta}
the Hermitian part of $e^{-i\theta}A$. Then $\operatorname{Re}(e^{-i\theta}\langle x, Ax \rangle) = \langle x, H_\theta x \rangle$.

::: proposition prop:usim-support (Supporting lines of the numerical range) {lean="none: the numerical range of a matrix is not in Mathlib"}
Let $A \in M_n$ and $\theta \in \mathbb{R}$. Then
$$ \max \{ \operatorname{Re}(e^{-i\theta}z) : z \in W(A) \} = \lambda_1(H_\theta) . $$
The maximum is reached at $z = \langle x, Ax \rangle$ for each unit eigenvector $x$ of $H_\theta$ for $\lambda_1(H_\theta)$, and only at such $x$. So the line $\{ z : \operatorname{Re}(e^{-i\theta}z) = \lambda_1(H_\theta) \}$ meets $W(A)$, and $W(A)$ lies on one side of it. For $\theta = 0$ the largest real part of $W(A)$ is $\lambda_1\bigl((A + A^*)/2\bigr)$.
:::

::: proof
Let $H_\theta = \sum_i \mu_i u_iu_i^*$ with an orthonormal basis of eigenvectors $u_i$ and $\mu_1 = \lambda_1(H_\theta) \ge \mu_2 \ge \dots \ge \mu_n$ (@thm:spec-complex). For a unit vector $x$ with coordinates $y_i = \langle u_i, x \rangle$,
$$ \operatorname{Re}(e^{-i\theta}\langle x, Ax \rangle) = \langle x, H_\theta x \rangle = \sum_i \mu_i |y_i|^2 \le \mu_1 \sum_i |y_i|^2 = \mu_1 . $$
Equality holds exactly when $y_i = 0$ for each $i$ with $\mu_i < \mu_1$, that is, when $x$ is an eigenvector of $H_\theta$ for $\mu_1$.
:::

Each angle $\theta$ gives a half-plane that contains $W(A)$, and a point of $W(A)$ on its edge. @fig:usim-support shows eight of them. The points $\langle x_\theta, Ax_\theta \rangle$ for many angles trace the boundary of $W(A)$, and this is how a computer draws a numerical range. After the convexity theorem below we will see that the half-planes cut out $W(A)$ exactly (@cor:usim-half-planes).

::: figure fig:usim-support {fig=a17-usim-support width=0.7}
The numerical range of $A = \begin{pmatrix} 1 & 2 & 0 \\ 0 & i & 1 \\ 0 & 0 & -1 \end{pmatrix}$ (shaded) with its supporting lines for the eight angles $\theta = k\pi/4$. Each dot is the point $\langle x_\theta, Ax_\theta \rangle$ for the top eigenvector $x_\theta$ of $H_\theta$. The circles are the eigenvalues $1$, $i$ and $-1$.
:::

The rule fits in a few lines of code. The package `examples/A17/numrange` finds the top eigenvector of $H_\theta$ by the Jacobi method on the real form of $H_\theta$, and then the boundary point:

```go file=examples/A17/numrange/numrange.go region=boundary
for k := 0; k < m; k++ {
    theta := 2 * math.Pi * float64(k) / float64(m)
    h, err := HermitianPart(a, theta) // (e^{-i theta} A + e^{i theta} A^*)/2
    if err != nil {
        return nil, nil, err
    }
    lam, x, err := TopEigen(h) // the support value and a top eigenvector
    if err != nil {
        return nil, nil, err
    }
    pts[k] = Form(a, x) // the point <x, Ax> on the supporting line
    sup[k] = lam
}
```

## Two by two matrices

For $n = 2$ the numerical range has a closed form. The minor axis below is the number $\delta(A)$ of @sec:usim-schur-inequality.

::: proposition prop:usim-ellipse (The elliptical range theorem) {lean="none: the numerical range of a matrix is not in Mathlib"}
Let $A \in M_2$ have the eigenvalues $\lambda_1, \lambda_2$, and let
$$ c = \bigl( \operatorname{tr} A^*A - |\lambda_1|^2 - |\lambda_2|^2 \bigr)^{1/2} . $$
Then $W(A)$ is the closed elliptical disc with the foci $\lambda_1$ and $\lambda_2$, the minor axis of length $c$, and the major axis of length $\bigl( |\lambda_1 - \lambda_2|^2 + c^2 \bigr)^{1/2}$. If $c = 0$, this disc is the segment from $\lambda_1$ to $\lambda_2$.
:::

::: proof
The plan is to bring $A$ to a normal position, and then to see $W(A)$ as the shadow of a ball in $\mathbb{R}^3$.

Step 1. By @thm:spec-schur and a diagonal unitary matrix, $A$ is unitarily similar to $\begin{pmatrix} \lambda_1 & c \\ 0 & \lambda_2 \end{pmatrix}$ with $c \ge 0$, and this $c$ is the number of the statement by @eq:usim-departure. Let $m = (\lambda_1 + \lambda_2)/2$ and write $\lambda_1 - \lambda_2 = 2re^{i\psi}$ with $r \ge 0$. The matrix $e^{-i\psi}(A - mI)$ has the eigenvalues $\pm r$, and after one more diagonal unitary similarity it becomes
$$ B = \begin{pmatrix} r & c \\ 0 & -r \end{pmatrix} . $$
By @prop:usim-range-basic, $W(A) = m + e^{i\psi}W(B)$. The map $z \mapsto m + e^{i\psi}z$ is a rotation followed by a translation, and it takes $\pm r$ to $\lambda_1, \lambda_2$. So it is enough to prove the statement for $B$ with the foci $\pm r$.

Step 2. For a unit vector $x = (x_1, x_2)$ put
$$ u = |x_1|^2 - |x_2|^2 , \qquad v + iw = 2\overline{x_1}x_2 \quad (u, v, w \in \mathbb{R}) . $$
Then $u^2 + v^2 + w^2 = (|x_1|^2 - |x_2|^2)^2 + 4|x_1|^2|x_2|^2 = 1$, and
$$ \langle x, Bx \rangle = r|x_1|^2 - r|x_2|^2 + c\,\overline{x_1}x_2 = ru + \tfrac{c}{2}v + i\,\tfrac{c}{2}w . $$
Each point $(u, v, w)$ of the unit sphere comes from some $x$. If $u = -1$, take $x = (0, 1)$. Otherwise take $x_1 = \sqrt{(1 + u)/2} > 0$ and $x_2 = (v + iw)/(2x_1)$; then $|x_2|^2 = (1 - u^2)/(2(1 + u)) = (1 - u)/2$. So $W(B)$ is the image of the unit sphere under the linear map $L(u, v, w) = \bigl( ru + \tfrac{c}{2}v, \tfrac{c}{2}w \bigr)$ of $\mathbb{R}^3$ to $\mathbb{R}^2 = \mathbb{C}$.

Step 3. The image of the sphere is the image of the closed ball. If $r = c = 0$, both are $\{0\}$. Otherwise $L$ has a kernel vector $k \ne 0$, since it maps $\mathbb{R}^3$ to $\mathbb{R}^2$. For a point $p$ of the ball, $t \mapsto \lVert p + tk \rVert$ is continuous, at most $1$ at $t = 0$, and unbounded. So $\lVert p + tk \rVert = 1$ for some $t$, and $L(p + tk) = L(p)$.

Step 4. Let $c > 0$, $a^2 = r^2 + c^2/4$ and $b = c/2$. For $(u, v, w)$ in the ball, the Cauchy-Schwarz inequality gives
$$ \frac{(ru + bv)^2}{a^2} + \frac{(bw)^2}{b^2} \le (u^2 + v^2) + w^2 \le 1 . $$
Conversely, let $X^2/a^2 + Y^2/b^2 \le 1$. Put $w = Y/b$ and $(u, v) = (X/a^2)(r, b)$. Then $u^2 + v^2 + w^2 = X^2/a^2 + Y^2/b^2 \le 1$ and $L(u, v, w) = (X, Y)$. So $W(B)$ is the elliptical disc $X^2/a^2 + Y^2/b^2 \le 1$. Since $a \ge b$, its foci are $\pm(a^2 - b^2)^{1/2} = \pm r$, its minor axis is $2b = c$, and its major axis is $2a = (4r^2 + c^2)^{1/2} = (|\lambda_1 - \lambda_2|^2 + c^2)^{1/2}$. If $c = 0$, then $L(u, v, w) = (ru, 0)$, and the image of the ball is the segment $[-r, r]$.
:::

::: example ex:usim-ellipse-numbers (An ellipse with integer axes)
Let $A = \begin{pmatrix} 1 + i & 2 \\ 0 & 2 - i \end{pmatrix}$. Here $\operatorname{tr} A^*A = 2 + 4 + 5 = 11$ and $|\lambda_1|^2 + |\lambda_2|^2 = 2 + 5 = 7$, so $c = 2$. The foci are $1 + i$ and $2 - i$, at the distance $|{-1} + 2i| = \sqrt 5$. The major axis is $\sqrt{5 + 4} = 3$, and the minor axis is $2$ (@fig:usim-ellipse). For the matrix $A$ of @sec:usim-opening the foci are $1$ and $2$, $c = 1$, and the major axis is $\sqrt 2$. For the nilpotent $N$ of @ex:usim-nilpotent-disc both foci are $0$ and $c = 1$, so the ellipse is the disc of diameter $1$, as we found by hand.
:::

::: figure fig:usim-ellipse {fig=a17-usim-ellipse width=0.6}
The numerical range of $A = \begin{pmatrix} 1 + i & 2 \\ 0 & 2 - i \end{pmatrix}$, an elliptical disc with the eigenvalues $\lambda_1 = 1 + i$ and $\lambda_2 = 2 - i$ as foci. The dashed segments are the axes, of the lengths $3$ and $2$. The grey dots are $\langle x, Ax \rangle$ for 200 random unit vectors $x$.
:::

## Convexity

The triangle and the discs above are convex. This holds for every matrix.

::: theorem thm:usim-toeplitz-hausdorff (Toeplitz-Hausdorff theorem) {lean="none: the numerical range of a matrix is not in Mathlib"}
For every $A \in M_n$ the numerical range $W(A)$ is convex.
:::

The **Toeplitz-Hausdorff theorem** does not follow at once from the definition: the unit sphere is not convex, and $x \mapsto \langle x, Ax \rangle$ is not linear. The proof reduces it to two dimensions, where @prop:usim-ellipse has done the work.

::: proof
Let $p = \langle x, Ax \rangle$ and $q = \langle y, Ay \rangle$ with unit vectors $x$ and $y$. We show that the segment from $p$ to $q$ lies in $W(A)$. If $y = e^{i\varphi}x$ for some $\varphi$, then $q = p$. Otherwise $x$ and $y$ span a plane $S$ of dimension 2. Let $v_1, v_2$ be an orthonormal basis of $S$ (@alg:cip-gram-schmidt), let $Q$ be the $n \times 2$ matrix with the columns $v_1, v_2$, and put $B = Q^*AQ \in M_2$. Each unit vector of $S$ is $Q\xi$ with $\xi \in \mathbb{C}^2$, $\lVert \xi \rVert = 1$, and
$$ \langle Q\xi, AQ\xi \rangle = \langle \xi, Q^*AQ\xi \rangle = \langle \xi, B\xi \rangle . $$
So $W(B)$ is the set of the values of $\langle z, Az \rangle$ for the unit vectors $z$ of $S$. Hence $W(B) \subseteq W(A)$, and $p, q \in W(B)$. By @prop:usim-ellipse, $W(B)$ is an elliptical disc or a segment, which is convex. So the segment from $p$ to $q$ lies in $W(B)$, and so in $W(A)$ (@fig:usim-hausdorff).
:::

::: figure fig:usim-hausdorff {fig=a17-usim-hausdorff width=0.65}
The proof of the Toeplitz-Hausdorff theorem for a $3 \times 3$ matrix. Two unit vectors $x$ and $y$ give the points $p$ and $q$ of $W(A)$ (light). The unit vectors of their span give the elliptical disc $W(B)$ (dark), which contains $p$, $q$ and the segment between them.
:::

The matrix $B = Q^*AQ$ of the proof is a compression of $A$ to the plane $S$. The same argument shows that $W(Q^*AQ) \subseteq W(A)$ for every matrix $Q$ with orthonormal columns. With the convexity we can now describe $W(A)$ by its supporting lines.

::: corollary cor:usim-half-planes (The numerical range from its supporting lines) {lean="none: the numerical range of a matrix is not in Mathlib"}
For every $A \in M_n$,
$$ W(A) = \bigcap_{0 \le \theta < 2\pi} \{ z \in \mathbb{C} : \operatorname{Re}(e^{-i\theta}z) \le \lambda_1(H_\theta) \} . $$
:::

::: proof
By @prop:usim-support, $W(A)$ lies in each half-plane. Conversely, let $z \notin W(A)$. The set $W(A)$ is compact, so it has a point $p$ nearest to $z$. Let $e^{i\theta} = (z - p)/|z - p|$. For $q \in W(A)$ and $0 < t \le 1$ the point $p + t(q - p)$ lies in $W(A)$ by convexity, so
$$ |z - p|^2 \le |z - p - t(q - p)|^2 = |z - p|^2 - 2t\operatorname{Re}\bigl( \overline{(z - p)}(q - p) \bigr) + t^2|q - p|^2 . $$
Divide by $t$ and let $t \to 0$. This gives $\operatorname{Re}(e^{-i\theta}(q - p)) \le 0$, so $\operatorname{Re}(e^{-i\theta}q) \le \operatorname{Re}(e^{-i\theta}p)$ for all $q \in W(A)$. By @prop:usim-support the largest of these numbers is $\lambda_1(H_\theta)$, so $\lambda_1(H_\theta) = \operatorname{Re}(e^{-i\theta}p)$. But $\operatorname{Re}(e^{-i\theta}z) = \operatorname{Re}(e^{-i\theta}p) + |z - p| > \lambda_1(H_\theta)$. So $z$ is outside the half-plane for this $\theta$.
:::

::: check chk:usim-numerical-range
1. Find $W(A)$ for $A = \begin{pmatrix} 2 & 0 \\ 0 & -2 \end{pmatrix}$ and for $A = \begin{pmatrix} 0 & 2 \\ 0 & 0 \end{pmatrix}$.
2. Find the largest real part of $W(A)$ for $A = \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$, by @prop:usim-support and by @prop:usim-ellipse.
3. Let $A$ have trace $0$. Show that $0 \in W(A)$.
:::
