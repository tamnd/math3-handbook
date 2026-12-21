---
title: The spectral theorem
---

In this section $H \ne \{0\}$ is a Hilbert space over $\mathbb{K} = \mathbb{R}$ or $\mathbb{C}$, and $T \in B(H)$ is compact and self-adjoint, so $\langle x, T y \rangle = \langle T x, y \rangle$ for all $x, y \in H$. Then $\langle x, T x \rangle$ is real for each $x$. The proof has four steps.

## Step 1: an eigenvalue of largest modulus

For a symmetric matrix, the greatest and the least value of $\langle x, A x \rangle$ on the unit sphere are eigenvalues, attained at eigenvectors. @fig:cst-quadratic-form shows this for
$$ A = \begin{pmatrix} 1 & 2 \\ 2 & 1 \end{pmatrix} , \qquad \langle x, A x \rangle = 1 + 2 \sin 2\theta \quad \text{for } x = (\cos\theta, \sin\theta) . $$
The greatest value $3$ is taken at $\theta = \pi/4$, on the eigenvector $(1, 1)/\sqrt2$, and the least value $-1$ at $\theta = 3\pi/4$, on the eigenvector $(-1, 1)/\sqrt2$. So $\lVert A \rVert = 3$, the largest modulus of an eigenvalue.

::: figure fig:cst-quadratic-form {fig=n7-cst-quadratic-form width=0.95}
The symmetric matrix $A$ with the rows $(1, 2)$ and $(2, 1)$. Left: the unit circle and its image under $A$, an ellipse with the half axes $3$ and $1$ along the eigenvectors (arrows). Right: the value $\langle x, A x \rangle = 1 + 2 \sin 2\theta$ for $x = (\cos\theta, \sin\theta)$, $0 \le \theta \le \pi$, with its greatest value $3$ at $\theta = \pi/4$ and its least value $-1$ at $\theta = 3\pi/4$ (dots).
:::

On an infinite-dimensional space the supremum of $|\langle x, T x \rangle|$ need not be attained. Compactness of $T$ gives the eigenvector instead.

::: proposition prop:cst-norm-eigenvalue (An eigenvalue of largest modulus)
Let $T \in B(H)$ be compact and self-adjoint. Then $\lVert T \rVert$ or $-\lVert T \rVert$ is an eigenvalue of $T$.
:::

::: proof
If $T = 0$, then each $x \ne 0$ is an eigenvector for $0 = \lVert T \rVert$. Let $T \ne 0$. By @prop:sptr-numerical-norm there are unit vectors $x_n$ with $|\langle x_n, T x_n \rangle| \to \lVert T \rVert$. Its proof uses only the parallelogram law and $\langle x, T y \rangle = \langle T x, y \rangle$, so it holds for real scalars too. The numbers $\langle x_n, T x_n \rangle$ are real, so a subsequence tends to $\mu = \lVert T \rVert$ or to $\mu = -\lVert T \rVert$. Keep this subsequence. Then
$$ \lVert T x_n - \mu x_n \rVert^2 = \lVert T x_n \rVert^2 - 2 \mu \langle x_n, T x_n \rangle + \mu^2 \le 2 \mu^2 - 2 \mu \langle x_n, T x_n \rangle \to 0 . $$
Since $T$ is compact and $(x_n)$ is bounded, a further subsequence has $T x_{n_k} \to y$. Then $\mu x_{n_k} \to y$ too, so $\lVert y \rVert = |\mu| > 0$. By continuity, $T y = \lim T(\mu x_{n_k}) = \mu y$. So $\mu$ is an eigenvalue with the eigenvector $y$.
:::

For $K$ the proposition gives the eigenvalue $\lVert K \rVert = 1/\pi^2$ of @exr:bop-k-norm. For complex scalars there is a second route. By @thm:sptr-self-adjoint the end points of $W(T)$ lie in $\sigma(T)$, and by @prop:sptr-numerical-norm the one of larger modulus is $\lVert T \rVert$ or $-\lVert T \rVert$. For $T \ne 0$, part 1 of @thm:fred-spectrum makes it an eigenvalue.

## Step 2: invariant complements

::: proposition prop:cst-invariant (Invariant orthogonal complements)
Let $T \in B(H)$ be self-adjoint, and let $E \subseteq H$ be a subspace with $T(E) \subseteq E$. Then $T(E^\perp) \subseteq E^\perp$. If moreover $T$ is compact, then the restriction of $T$ to the closed subspace $E^\perp$ is a compact self-adjoint operator on the Hilbert space $E^\perp$.
:::

::: proof
Let $y \in E^\perp$ and $x \in E$. Then $T x \in E$, so $\langle x, T y \rangle = \langle T x, y \rangle = 0$. Thus $T y \in E^\perp$. The restriction $S$ of $T$ to $E^\perp$ satisfies $\langle x, S y \rangle = \langle S x, y \rangle$ for $x, y \in E^\perp$, so it is self-adjoint. The unit ball of $E^\perp$ lies in the unit ball of $H$, so its image under $S$ is relatively compact in $H$. Since $E^\perp$ is closed, the closure of this image lies in $E^\perp$, and it is compact there.
:::

## Step 3: a sequence of eigenvectors

Let $\mu_1$ be the eigenvalue of @prop:cst-norm-eigenvalue, with $|\mu_1| = \lVert T \rVert$, and let $e_1$ be a unit eigenvector for it. If $\mu_1 = 0$, then $T = 0$, and we stop. Otherwise let $H_1 = \{ e_1 \}^\perp$. The span of $e_1$ is invariant, so by @prop:cst-invariant the restriction $T_1$ of $T$ to $H_1$ is compact and self-adjoint. Apply @prop:cst-norm-eigenvalue to $T_1$. This gives a unit vector $e_2 \in H_1$ with $T e_2 = \mu_2 e_2$ and $|\mu_2| = \lVert T_1 \rVert \le |\mu_1|$.

Go on in the same way. After $n$ steps we have orthonormal eigenvectors $e_1, \dots, e_n$, with
$$ T e_k = \mu_k e_k , \qquad |\mu_k| = \lVert T_{k-1} \rVert , \qquad |\mu_1| \ge |\mu_2| \ge \cdots \ge |\mu_n| > 0 , $$
where $T_k$ is the restriction of $T$ to $H_k = \{ e_1, \dots, e_k \}^\perp$ and $T_0 = T$. The process stops when $T_n = 0$ or when $H_n = \{0\}$. Otherwise it gives an infinite orthonormal sequence. Then $\mu_n \to 0$. Indeed, for $n \ne m$,
$$ \lVert T e_n - T e_m \rVert^2 = \lVert \mu_n e_n - \mu_m e_m \rVert^2 = \mu_n^2 + \mu_m^2 . $$
The sequence $(T e_n)$ has a convergent subsequence, since $T$ is compact. Along it the left side tends to $0$, so $\mu_n^2 \to 0$ along the subsequence. Since $|\mu_n|$ decreases, $\mu_n \to 0$.

## Step 4: the expansion

::: theorem thm:cst-spectral (Spectral theorem for compact self-adjoint operators)
Let $H$ be a Hilbert space over $\mathbb{R}$ or $\mathbb{C}$, and let $T \in B(H)$ be compact and self-adjoint. There are an orthonormal sequence $(e_n)$ in $H$, finite or infinite, and real numbers $\mu_n \ne 0$ with $T e_n = \mu_n e_n$ and $|\mu_1| \ge |\mu_2| \ge \cdots$, such that:

1. if the sequence is infinite, then $\mu_n \to 0$;
2. for each $x \in H$,
$$ T x = \sum_{n} \mu_n \langle e_n, x \rangle \, e_n ; $$ {#eq:cst-expansion}
3. $H$ is the orthogonal sum of $\ker T$ and the closed span of the $e_n$;
4. each eigenvalue $\mu \ne 0$ of $T$ equals some $\mu_n$, and its eigenspace is spanned by the finitely many $e_n$ with $\mu_n = \mu$.
:::

::: proof
Take $e_n$ and $\mu_n$ from Step 3. Part 1 was shown there. For part 2, let $x \in H$ and let
$$ y_N = x - \sum_{n \le N} \langle e_n, x \rangle \, e_n . $$
Then $y_N \in H_N$, and $\lVert y_N \rVert \le \lVert x \rVert$ by Bessel's inequality. Since $T e_n = \mu_n e_n$,
$$ \Big\lVert T x - \sum_{n \le N} \mu_n \langle e_n, x \rangle \, e_n \Big\rVert = \lVert T y_N \rVert \le \lVert T_N \rVert \, \lVert y_N \rVert \le \lVert T_N \rVert \, \lVert x \rVert . $$
If the sequence stops at $N$, then $T_N = 0$ or $H_N = \{0\}$, and the right side is $0$. Otherwise $\lVert T_N \rVert = |\mu_{N+1}| \to 0$. This proves @eq:cst-expansion.

For part 3, let $P x = \sum_n \langle e_n, x \rangle e_n$, the orthogonal projection onto the closed span $E$ of the $e_n$ (@thm:hilb-parseval applied in $E$). By @eq:cst-expansion and the continuity of $T$, $T(x - P x) = T x - \sum_n \mu_n \langle e_n, x \rangle e_n = 0$. So $x = P x + (x - P x)$ with $x - P x \in \ker T$. Conversely, each $z \in \ker T$ is orthogonal to $E$, since $\langle e_n, z \rangle = \langle T e_n, z \rangle / \mu_n = \langle e_n, T z \rangle / \mu_n = 0$.

For part 4, let $T x = \mu x$ with $\mu \ne 0$. Then $x = T x / \mu$ lies in $E$ by @eq:cst-expansion, and the inner product of @eq:cst-expansion with $e_m$ gives $(\mu_m - \mu) \langle e_m, x \rangle = 0$. So $x$ is a combination of the finitely many $e_m$ with $\mu_m = \mu$.
:::

This is the **spectral theorem for compact self-adjoint operators**. It holds with no assumption that $H$ is separable. The sequence $(\mu_n)$ lists each nonzero eigenvalue as often as the dimension of its eigenspace, which is finite. This is parts 1 and 2 of @thm:fred-spectrum again, now with a proof for real scalars too. @fig:cst-steps shows the four steps in $\mathbb{R}^3$.

::: figure fig:cst-steps {fig=n7-cst-steps width=0.5}
The four steps for a symmetric $3 \times 3$ matrix. Step 1 finds the eigenvector $e_1$ of the eigenvalue of largest modulus. Step 2 passes to the plane $H_1 = \{e_1\}^\perp$ (shaded), which the matrix maps into itself. Step 3 repeats Step 1 in $H_1$ and finds $e_2$, and then $e_3$ spans the line $H_2 = \{e_1, e_2\}^\perp$ (dashed). Step 4 sums the components.
:::

::: corollary cor:cst-eigenbasis (A complete system of eigenvectors)
Let $H$ be separable, and let $T \in B(H)$ be compact and self-adjoint. Then $H$ has a countable complete orthonormal system of eigenvectors of $T$. If $\ker T = \{0\}$, the $e_n$ of @thm:cst-spectral form such a system.
:::

::: proof
The closed subspace $\ker T$ is separable, so it has a countable complete orthonormal system by @thm:hilb-separable. Its vectors are eigenvectors for $0$. Together with the $e_n$ they form an orthonormal system, and it is complete by part 3 of @thm:cst-spectral.
:::

## The sines again

For $K$ the eigenvectors are the multiples of $e_n = \sqrt2 \sin(n \pi x)$, and $\ker K = \{0\}$. Let $K f = 0$, and let $u$ be of class $C^2$ with $u(0) = u(1) = 0$. Then $u = K(-u'')$, so $\langle u, f \rangle = \langle -u'', K f \rangle = 0$, and these $u$ are dense. So the $e_n$ form a complete orthonormal system of $L^2[0, 1]$ by @cor:cst-eigenbasis and part 4 of @thm:cst-spectral. In this basis $K$ is the diagonal matrix with the entries $1/(n^2 \pi^2)$, as Chapter 3 promised, and @eq:cst-string-expansion holds for each $f \in L^2[0, 1]$.

@thm:cst-spectral also keeps the promises of A2, Chapter 9 and Section 14.6, and of N3, Chapter 10: the spectral theorem of matrices holds for compact self-adjoint operators, with eigenvalues that tend to $0$.

::: check chk:cst-theorem
1. Let $T$ be the diagonal operator $T x = (x_1, x_2/2, x_3/3, \ldots)$ on $\ell^2$. Find $\mu_n$ and $e_n$ of @thm:cst-spectral.
2. Let $T$ be compact and self-adjoint with $\lVert T \rVert = 1$, and suppose that $1$ is not an eigenvalue. What does @prop:cst-norm-eigenvalue give?
3. Let $u$ be a unit vector and $T x = \langle u, x \rangle u - \langle v, x \rangle v$ with a unit vector $v \perp u$. Find $\ker T$ and the expansion @eq:cst-expansion.
:::
