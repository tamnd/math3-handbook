---
title: Derivatives of eigenvalues and eigenvectors
---

The bounds of Sections 6.2 to 6.7 hold for every perturbation, small or large. For a small perturbation of a simple eigenvalue we can say more. The eigenvalue moves along a smooth path, and its first derivative has a short formula. Our tool is the implicit function theorem of N3 (@thm:bder-implicit-function). At a double eigenvalue the smooth path can fail to exist, and the last part of the section shows this with two parameters.

## Left and right eigenvectors

An eigenvalue $\lambda_0$ of $A \in M_n$ is simple when its [[algebraic-multiplicity|algebraic multiplicity]] is $1$, that is, when $\lambda_0$ is a simple root of the characteristic polynomial. A right eigenvector is a vector $x \ne 0$ with $Ax = \lambda_0 x$. A left eigenvector is a vector $y \ne 0$ with $y^*A = \lambda_0 y^*$, that is, $A^*y = \bar\lambda_0 y$. Left eigenvectors exist, since $\det(A^* - \bar\lambda_0 I)$ is the complex conjugate of $\det(A - \lambda_0 I) = 0$.

::: lemma lem:pert-left-right (Left and right eigenvectors of a simple eigenvalue) {lean="none: Mathlib has eigenvectors and the multiplicity of a root, but not this link between them"}
Let $\lambda_0$ be a simple eigenvalue of $A \in M_n$ with a right eigenvector $x_0$ and a left eigenvector $y_0$.

1. Each $x \in \mathbb{C}^n$ with $(A - \lambda_0 I)x = 0$ is a multiple of $x_0$, and each $y \in \mathbb{C}^n$ with $y^*(A - \lambda_0 I) = 0$ is a multiple of $y_0$.
2. $y_0^*x_0 \ne 0$.
:::

::: proof
For $n = 1$ all vectors are numbers, and both claims hold. Let $n \ge 2$. Put $u_1 = x_0/\lVert x_0 \rVert$, extend it to an orthonormal basis $u_1, \dots, u_n$ of $\mathbb{C}^n$ (@alg:cip-gram-schmidt), and let $U$ be the unitary matrix with the columns $u_j$. Then $U^*AUe_1 = U^*Au_1 = \lambda_0 e_1$, so
$$ U^*AU = \begin{pmatrix} \lambda_0 & w^* \\ 0 & C \end{pmatrix} $$
with $w \in \mathbb{C}^{n-1}$ and $C \in M_{n-1}$. By @lem:inv-block-det, $\det(zI - A) = \det(zI - U^*AU) = (z - \lambda_0)\det(zI - C)$. Since $\lambda_0$ is a simple root, $\det(\lambda_0 I - C) \ne 0$, so $C - \lambda_0 I$ is invertible.

Let $(A - \lambda_0 I)x = 0$, and write $U^*x = (\xi, v)$ with $\xi \in \mathbb{C}$ and $v \in \mathbb{C}^{n-1}$. The last $n - 1$ rows of $(U^*AU - \lambda_0 I)U^*x = 0$ say $(C - \lambda_0 I)v = 0$. So $v = 0$ and $x = \xi u_1$, a multiple of $x_0$.

Let $y^*(A - \lambda_0 I) = 0$, and write $U^*y = (\eta, v)$. Then $(U^*y)^*(U^*AU - \lambda_0 I) = y^*(A - \lambda_0 I)U = 0$. The last $n - 1$ entries of this row vector give
$$ \bar\eta\, w^* + v^*(C - \lambda_0 I) = 0 , \qquad \text{so} \qquad v^* = -\bar\eta\, w^*(C - \lambda_0 I)^{-1} . $$
So $\eta$ fixes $v$, and $\eta = 0$ gives $y = 0$. The solutions $y$ form a subspace, and the linear map $y \mapsto \eta$ is one to one on it. So the subspace has dimension at most $1$, and it is spanned by $y_0$. This proves part 1. For $y = y_0 \ne 0$ we get $\eta \ne 0$, and $U^*x_0 = \lVert x_0 \rVert e_1$ gives
$$ y_0^*x_0 = (U^*y_0)^*(U^*x_0) = \bar\eta\,\lVert x_0 \rVert \ne 0 . $$
:::

For a double eigenvalue part 2 can fail. The matrix $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ has the right eigenvector $e_1$ and the left eigenvector $e_2$ of the eigenvalue $0$, and $e_2^*e_1 = 0$.

## A simple eigenvalue is a smooth function

The implicit function theorem of N3 is a theorem on real Banach spaces. We use $M_n$ as a real normed space of dimension $2n^2$ with the operator norm, and $\mathbb{C}$ and $\mathbb{C}^n$ as real normed spaces of dimensions $2$ and $2n$. So the derivative $D\lambda(A)$ below is a real linear map from $M_n$ to $\mathbb{C}$. The formula shows that it is complex linear too.

::: theorem thm:pert-simple (A simple eigenvalue is a $C^1$ function of the matrix) {lean="none: Mathlib has the implicit function theorem, but no statement on eigenvalues as functions of a matrix"}
Let $\lambda_0$ be a simple eigenvalue of $A_0 \in M_n$, with a right eigenvector $x_0$ and a left eigenvector $y_0$ scaled so that $y_0^*x_0 = 1$. Then there are an open set $U_0 \subseteq M_n$ with $A_0 \in U_0$ and $C^1$ maps $\lambda \colon U_0 \to \mathbb{C}$ and $x \colon U_0 \to \mathbb{C}^n$ with $\lambda(A_0) = \lambda_0$ and $x(A_0) = x_0$, such that for each $A \in U_0$:

1. $\lambda(A)$ is a simple eigenvalue of $A$, and $Ax(A) = \lambda(A)x(A)$ with $y_0^*x(A) = 1$;
2. for each $E \in M_n$ and each left eigenvector $y$ of $A$ for $\lambda(A)$,
$$ D\lambda(A)E = \frac{y^*E\,x(A)}{y^*x(A)} . $$ {#eq:pert-simple}

In particular $D\lambda(A_0)E = y_0^*Ex_0$.
:::

::: proof
*Step 1: the spaces and the map.* Let $X = M_n$, $Y = \mathbb{C} \times \mathbb{C}^n$ and $Z = \mathbb{C}^n \times \mathbb{C}$, as real normed spaces. The pairs in $Y$ and $Z$ have the norm of the larger of the two parts, as in N3. These spaces have finite dimension. So they are Banach spaces by part 1 of @cor:nsp-finite-dim, and each linear map between them is bounded by part 3. Let $F \colon X \times Y \to Z$ be
$$ F(A, (\lambda, x)) = \big( (A - \lambda I)x, \; y_0^*x - 1 \big) . $$
Then $F(A_0, (\lambda_0, x_0)) = 0$.

*Step 2: $F$ is $C^1$.* The maps $(A, x) \mapsto Ax$ and $(\lambda, x) \mapsto \lambda x$ are real bilinear, with $\lVert Ax \rVert \le \lVert A \rVert \lVert x \rVert$ and $\lVert \lambda x \rVert = |\lambda| \lVert x \rVert$, so they are bounded. The maps that pick $A$, $\lambda$ or $x$ out of a point are bounded and linear, so each is its own derivative. By @cor:bder-product-rule, $F$ is differentiable, and
$$ DF(A, (\lambda, x))(E, (\mu, h)) = \big( Ex + (A - \lambda I)h - \mu x, \; y_0^*h \big) . $$
Take two points $(A, (\lambda, x))$ and $(A', (\lambda', x'))$ and a direction $(E, (\mu, h))$ of norm at most $1$. The two values of $DF$ differ only in the first part, by $E(x - x') + (A - A' - (\lambda - \lambda')I)h - \mu(x - x')$. Its length is at most $2\lVert x - x' \rVert + \lVert A - A' \rVert + |\lambda - \lambda'|$. So $DF$ is continuous, and $F$ is a $C^1$ map (@def:bder-c1).

*Step 3: the partial derivative in $(\lambda, x)$ is invertible.* At the start point,
$$ D_2F(A_0, (\lambda_0, x_0))(\mu, h) = \big( (A_0 - \lambda_0 I)h - \mu x_0, \; y_0^*h \big) . $$
Let this be $0$. Multiply the first part on the left by $y_0^*$. Since $y_0^*(A_0 - \lambda_0 I) = 0$ and $y_0^*x_0 = 1$, we get $\mu = 0$. Then $(A_0 - \lambda_0 I)h = 0$, so $h = cx_0$ for some $c \in \mathbb{C}$ by part 1 of @lem:pert-left-right, and $0 = y_0^*h = c$. So $D_2F(A_0, (\lambda_0, x_0))$ is one to one. It is a real linear map between two real spaces of the same dimension $2n + 2$. So it is a bijection, and its inverse is linear and bounded.

*Step 4: the implicit function.* @thm:bder-implicit-function gives an open set $U_1 \ni A_0$, an open set $W_0 \ni (A_0, (\lambda_0, x_0))$ and a $C^1$ map $g = (\lambda, x) \colon U_1 \to Y$ with $g(A_0) = (\lambda_0, x_0)$. The map $A \mapsto (A, g(A))$ is continuous and $W_0$ is open, so after we make $U_1$ smaller, $(A, g(A)) \in W_0$ for all $A \in U_1$. The theorem then gives $F(A, g(A)) = 0$, that is,
$$ \big( A - \lambda(A)I \big)x(A) = 0 , \qquad y_0^*x(A) = 1 . $$
The second equation gives $x(A) \ne 0$. So $\lambda(A)$ is an eigenvalue of $A$ with the eigenvector $x(A)$.

*Step 5: the eigenvalue stays simple.* Choose $\varepsilon > 0$ with $2\varepsilon$ less than the distance from $\lambda_0$ to each other eigenvalue of $A_0$. If $A_0$ has no other eigenvalue, then $n = 1$, and any $\varepsilon > 0$ will do. By part 2 of @cor:pert-continuity there is a $\rho > 0$ with $d(\Lambda(A), \Lambda(A_0)) < \varepsilon$ whenever $\lVert A - A_0 \rVert < \rho$. The map $\lambda$ is continuous. So there is an open set $U_0 \subseteq U_1$ with $A_0 \in U_0$, with $\lVert A - A_0 \rVert < \rho$ and $|\lambda(A) - \lambda_0| < \varepsilon$ for all $A \in U_0$. Fix $A \in U_0$, and match the entries of $\Lambda(A)$ with those of $\Lambda(A_0)$ so that matched entries have distance less than $\varepsilon$. Let $\beta$ be an entry of $\Lambda(A)$ with $|\beta - \lambda_0| < \varepsilon$, matched with $\alpha$. Then $|\alpha - \lambda_0| < 2\varepsilon$, so $\alpha$ is the single entry $\lambda_0$ of $\Lambda(A_0)$. So at most one entry of $\Lambda(A)$ lies within $\varepsilon$ of $\lambda_0$. The entry $\lambda(A)$ does, so it occurs once in $\Lambda(A)$, and it is a simple eigenvalue. This proves part 1.

*Step 6: the derivative.* Fix $A \in U_0$ and $E \in M_n$, and write $\lambda' = D\lambda(A)E$ and $x' = Dx(A)E$. The partial derivative of $F$ in $A$ is $D_1F(A, (\lambda, x))E = (Ex, 0)$. By @eq:bder-implicit-derivative, $D_2F(A, g(A))\,Dg(A) = -D_1F(A, g(A))$. We apply it to $E$ and take the first part:
$$ E\,x(A) + \big( A - \lambda(A)I \big)x' - \lambda' x(A) = 0 . $$
Multiply on the left by $y^*$. Since $y^*(A - \lambda(A)I) = 0$, we get $y^*Ex(A) = \lambda'\, y^*x(A)$. The eigenvalue $\lambda(A)$ is simple by Step 5, so $y^*x(A) \ne 0$ by part 2 of @lem:pert-left-right. Division gives @eq:pert-simple. At $A_0$ take $y = y_0$, with $y_0^*x_0 = 1$.
:::

The maps $\lambda$ and $x$ have continuous partial derivatives of every order. Use real coordinates. By Cramer's rule, each entry of the inverse of $D_2F(A, g(A))$ is a quotient of two polynomials in the real and imaginary parts of the entries of $A$ and $g(A)$. The denominator is not $0$. So @eq:bder-implicit-derivative shows that $Dg$ has continuous partial derivatives of order $k$ whenever $g$ has them, and induction on $k$ gives every order. No proof in this book uses this.

::: example ex:pert-simple-triangular (A matrix that is not normal)
Let $A_0 = \begin{pmatrix} 1 & 1 \\ 0 & 2 \end{pmatrix}$ and $\lambda_0 = 1$. The right eigenvector is $x_0 = e_1$. The left eigenvector solves $y^*(A_0 - I) = 0$, with $A_0 - I = \begin{pmatrix} 0 & 1 \\ 0 & 1 \end{pmatrix}$, so $y_0 = (1, -1)$ and $y_0^*x_0 = 1$. For $E = e_2e_1^*$, the matrix with a single $1$ in row $2$ and column $1$, the theorem gives $D\lambda(A_0)E = y_0^*e_2\,e_1^*x_0 = -1$. We check this directly. The matrix $A_0 + tE$ has the characteristic polynomial $z^2 - 3z + 2 - t$, and its eigenvalue near $1$ is $\big(3 - \sqrt{1 + 4t}\big)/2$. Its derivative at $t = 0$ is $-\frac12 \cdot \frac{4}{2} = -1$.
:::

By @eq:pert-simple, $|D\lambda(A)E| \le \lVert E \rVert\,\lVert x \rVert \lVert y \rVert / |y^*x|$. The number $\lVert x \rVert \lVert y \rVert / |y^*x| \ge 1$ measures how fast the eigenvalue can move, and it is called the condition number of the eigenvalue. In @ex:pert-simple-triangular it is $\sqrt 2$, and $|D\lambda(A_0)E| = 1 \le \sqrt 2\,\lVert E \rVert$. For a [[normal-operator|normal]] matrix we can take $y = x$, and the number is $1$.

## Hermitian matrices

For a Hermitian matrix the left and right eigenvectors agree, and the formulas become shorter. We use a curve $t \mapsto A(t)$ of Hermitian matrices. Its derivative is $A'(t)$, a Hermitian matrix too.

::: proposition prop:pert-hermitian-derivative (Derivatives for a Hermitian curve) {lean="none: Mathlib has no derivative of the eigenvalues of a curve of matrices"}
Let $J \subseteq \mathbb{R}$ be an open interval, let $t \mapsto A(t)$ be a $C^1$ map from $J$ to $H_n$, and let $t_0 \in J$. Let $A(t_0)$ have the eigenvalues $\lambda_1 \ge \dots \ge \lambda_n$ with orthonormal eigenvectors $u_1, \dots, u_n$, and let $\lambda_k$ be simple. Then there is an open interval $J_0 \ni t_0$ such that for $t \in J_0$ the eigenvalue $\lambda_k(A(t))$ is simple and a $C^1$ function of $t$, with
$$ \frac{d}{dt}\lambda_k(A(t)) \Big|_{t = t_0} = u_k^*A'(t_0)u_k . $$ {#eq:pert-hermitian-value}
There is a $C^1$ map $t \mapsto x(t)$ on $J_0$ with $A(t)x(t) = \lambda_k(A(t))x(t)$, $u_k^*x(t) = 1$ and $x(t_0) = u_k$, and
$$ x'(t_0) = \sum_{j \ne k} \frac{u_j^*A'(t_0)u_k}{\lambda_k - \lambda_j}\, u_j . $$ {#eq:pert-hermitian-vector}
The unit vectors $v(t) = x(t)/\lVert x(t) \rVert$ have $v'(t_0) = x'(t_0)$, so $v(t_0)^*v'(t_0) = 0$.
:::

::: proof
Let $A_0 = A(t_0)$. Since $A_0^* = A_0$ and $\lambda_k$ is real, $u_k^*A_0 = (A_0u_k)^* = \lambda_k u_k^*$. So $u_k$ is a right and a left eigenvector, with $u_k^*u_k = 1$. @thm:pert-simple with $x_0 = y_0 = u_k$ gives $U_0$, $\lambda$ and $x$.

Choose $\varepsilon > 0$ with $2\varepsilon$ less than $|\lambda_j - \lambda_k|$ for all $j \ne k$. The map $t \mapsto A(t)$ is continuous, and so is $t \mapsto \lambda(A(t))$ on the open set where $A(t) \in U_0$. So there is an open interval $J_0 \ni t_0$ with $A(t) \in U_0$, $\lVert A(t) - A_0 \rVert < \varepsilon$ and $|\lambda(A(t)) - \lambda_k| < \varepsilon$ for $t \in J_0$. By Weyl's inequalities (@cor:man-weyl), $|\lambda_j(A(t)) - \lambda_j| < \varepsilon$ for each $j$. For $j \ne k$ this gives $|\lambda_j(A(t)) - \lambda_k| > \varepsilon$. So $\lambda_k(A(t))$ is the only eigenvalue of $A(t)$ within $\varepsilon$ of $\lambda_k$. The eigenvalue $\lambda(A(t))$ lies there, so $\lambda(A(t)) = \lambda_k(A(t))$, and it is simple by @thm:pert-simple.

By the chain rule, $t \mapsto \lambda(A(t))$ and $t \mapsto x(t) = x(A(t))$ are differentiable, with the derivatives $D\lambda(A(t))A'(t)$ and $Dx(A(t))A'(t)$. These are continuous in $t$, so both maps are $C^1$. At $t_0$, @eq:pert-simple with $y = x(A_0) = u_k$ gives @eq:pert-hermitian-value.

For the eigenvector, write $\lambda(t) = \lambda_k(A(t))$ and differentiate $A(t)x(t) = \lambda(t)x(t)$ at $t_0$ by the product rule:
$$ A'(t_0)u_k + A_0x'(t_0) = \lambda'(t_0)u_k + \lambda_k x'(t_0) . $$
Multiply on the left by $u_j^*$ with $j \ne k$. Since $u_j^*u_k = 0$ and $u_j^*A_0 = \lambda_j u_j^*$, we get $u_j^*A'(t_0)u_k = (\lambda_k - \lambda_j)\,u_j^*x'(t_0)$. The derivative of $u_k^*x(t) = 1$ gives $u_k^*x'(t_0) = 0$. Now $x'(t_0) = \sum_j (u_j^*x'(t_0))\,u_j$ in the orthonormal basis, and this is @eq:pert-hermitian-vector.

Last, $\lVert x(t) \rVert^2 = x(t)^*x(t)$ has the derivative $2\operatorname{Re}\big(x(t)^*x'(t)\big)$, which is $2\operatorname{Re}\big(u_k^*x'(t_0)\big) = 0$ at $t_0$. Since $\lVert x(t_0) \rVert = 1$, the quotient rule gives $v'(t_0) = x'(t_0)$. This vector is orthogonal to $u_k = v(t_0)$.
:::

The formula @eq:pert-hermitian-vector holds for one normalization: $u_k^*x(t) = 1$, with the vector $u_k$ of the start point. For unit vectors it holds at $t_0$ only, for the curve $v(t)$ of the proposition. A unit eigenvector is fixed only up to a factor $e^{i\varphi(t)}$. If we multiply $v(t)$ by such a factor with $\varphi(t_0) = 0$, then the derivative at $t_0$ gains the term $i\varphi'(t_0)u_k$. So a formula for the derivative of a unit eigenvector always rests on a choice of this factor.

::: example ex:pert-two-by-two (Two eigenvalues that move apart)
Let $A(t) = \begin{pmatrix} 1 & t \\ t & 2 \end{pmatrix}$ and $t_0 = 0$. Then $\lambda_1 = 2$ with $u_1 = e_2$, $\lambda_2 = 1$ with $u_2 = e_1$, and $A'(0) = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$. @eq:pert-hermitian-value gives the derivatives $e_2^*A'(0)e_2 = 0$ and $e_1^*A'(0)e_1 = 0$. The exact eigenvalues are $\big(3 \pm \sqrt{1 + 4t^2}\big)/2$. Their first derivatives at $0$ are $0$, and their second derivatives are $2$ and $-2$: the two eigenvalues move apart. For $k = 1$, @eq:pert-hermitian-vector gives $x'(0) = \frac{e_1^*A'(0)e_2}{2 - 1}\,e_1 = e_1$. The exact eigenvector with $e_2^*x(t) = 1$ is $x(t) = \big(t/(\lambda_1(A(t)) - 1), 1\big)$, and its derivative at $0$ is $(1, 0) = e_1$.
:::

## Two parameters are too many

At a double eigenvalue the theorem says nothing, and a smooth choice of the eigenvalues can fail. Let
$$ A(s, t) = \begin{pmatrix} s & t \\ t & -s \end{pmatrix} \qquad (s, t \in \mathbb{R}) . $$
Its characteristic polynomial is $z^2 - (s^2 + t^2)$, so its eigenvalues are $\pm\sqrt{s^2 + t^2}$. Over the plane of the points $(s, t)$ they form the double cone of @fig:pert-cone. At the origin the eigenvalue $0$ is double.

::: example ex:pert-cone (No eigenvalue is differentiable at the tip)
There is no function $\mu$ on a disc about $(0, 0)$ in $\mathbb{R}^2$ such that $\mu(s, t)$ is an eigenvalue of $A(s, t)$ for each $(s, t)$ and $\mu$ is differentiable at $(0, 0)$. We do not ask $\mu$ to be continuous.

Suppose that such a $\mu$ exists. Then $\mu(0, 0) = 0$. Let $L = D\mu(0, 0)$, so $L(s, t) = as + bt$ for some real $a$ and $b$. For an angle $\varphi$ and a small $r > 0$, the point $(r\cos\varphi, r\sin\varphi)$ gives $\mu = \pm r$. So the quotient $\mu(r\cos\varphi, r\sin\varphi)/r$ is $1$ or $-1$. As $r \to 0$ it tends to $\ell(\varphi) = L(\cos\varphi, \sin\varphi)$, by the definition of the derivative. So $\ell(\varphi) \in \{1, -1\}$ for each $\varphi$. But $\ell(\varphi) = a\cos\varphi + b\sin\varphi$ is continuous, and $\ell(\varphi + \pi) = -\ell(\varphi)$. By the intermediate value theorem (@thm:intermediate-value), $\ell$ has a zero in $[0, \pi]$. This is a contradiction.
:::

::: figure fig:pert-cone {fig=a17-pert-cone width=0.6}
The eigenvalues $\pm\sqrt{s^2 + t^2}$ of $A(s, t)$ form a double cone. In the plane $s = 0$ they are the two orange lines $\pm t$, which cross at the tip. In the plane $s = 0.35$ they are the two blue curves $\pm\sqrt{t^2 + 0.35^2}$, which stay at least $0.7$ apart.
:::

On one line through the origin the picture is different. For a fixed $\varphi$, $A(r\cos\varphi, r\sin\varphi) = r\,A(\cos\varphi, \sin\varphi)$ has the eigenvalues $r$ and $-r$, and these are linear functions of $r$. They cross at $r = 0$. The ordered eigenvalues $|r|$ and $-|r|$ are not differentiable there, but the crossing choice is. Rellich's theorem says that for one real parameter such a choice always exists.

::: theorem thm:pert-rellich (Rellich) {lean="none: stated without proof"}
Let $I$ be an open interval with $0 \in I$, and let $t \mapsto A(t)$ be a map from $I$ to $H_n$ whose entries are real analytic functions of $t$. Then there is an open interval $I' \subseteq I$ with $0 \in I'$ with the following property. There are real valued real analytic functions $\lambda_1, \dots, \lambda_n$ on $I'$ and real analytic maps $v_1, \dots, v_n$ from $I'$ to $\mathbb{C}^n$ such that for each $t \in I'$:

1. $v_1(t), \dots, v_n(t)$ is an orthonormal basis of $\mathbb{C}^n$;
2. $A(t)v_i(t) = \lambda_i(t)v_i(t)$ for $i = 1, \dots, n$.
:::

A real analytic function is one that is the sum of a convergent power series about each point of its interval. We do not prove Rellich's theorem, and no proof in this book uses it. We state it in the form of [@parusinskirainer2023, Theorem 2.1], which cites Rellich [@rellich1937] for it. The functions $\lambda_i$ need not stay in decreasing order: they may cross, as $r$ and $-r$ do. The word analytic cannot be replaced by $C^\infty$ for the eigenvectors. A curve of symmetric matrices of class $C^\infty$ can have eigenvectors with no continuous choice at $0$ [@parusinskirainer2023, Example 2.7]. With two parameters the theorem fails, as @ex:pert-cone shows, and [@parusinskirainer2023, Section 2.3] gives a second example, due to Rellich.

::: check chk:pert-derivatives
1. Let $A = \operatorname{diag}(3, 1)$ and $E = \begin{pmatrix} 1 & 2 \\ 2 & 0 \end{pmatrix}$. Find the derivative of $\lambda_1(A + tE)$ at $t = 0$.
2. Why does the matrix $\begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$, with $e_2^*e_1 = 0$, not contradict @lem:pert-left-right?
3. On the line $t = 0$ the matrix $A(s, 0)$ of @ex:pert-cone is $\operatorname{diag}(s, -s)$. Give a choice of its eigenvalues that is differentiable in $s$. Is $\lambda_1(A(s, 0))$ differentiable at $s = 0$?
:::
