---
title: Eigenfunctions
---

A rotation is not weakly mixing because of its waves: $e_1 \circ R_\alpha = e^{2 \pi i \alpha} e_1$. Such functions are the only obstacle to weak mixing.

::: definition def:wmx-eigenfunction (Eigenfunction)
An **eigenfunction of a system** is a function $f \in L^2(\mu)$ with $\lVert f \rVert_2 > 0$ and $f \circ T = \lambda f$ almost everywhere for a number $\lambda \in \mathbb{C}$. The number $\lambda$ is an eigenvalue of the system.
:::

The constants are eigenfunctions with $\lambda = 1$. Each eigenvalue has $\lvert \lambda \rvert = 1$, since $\lVert f \circ T \rVert = \lVert f \rVert$. Eigenfunctions $f, g$ of different eigenvalues $\lambda, \kappa$ are orthogonal: $\langle f, g \rangle = \langle Uf, Ug \rangle = \lambda \overline{\kappa} \langle f, g \rangle$, and $\lambda \overline{\kappa} \ne 1$.

::: proposition prop:wmx-eigenvalue-group (Eigenvalues of an ergodic system)
Let the system be ergodic, invertible or not.

1. Each eigenfunction has a constant modulus almost everywhere.
2. Each eigenvalue is simple: two eigenfunctions of $\lambda$ are proportional.
3. The eigenvalues form a subgroup of the circle group $\{ \lambda \in \mathbb{C} : \lvert \lambda \rvert = 1 \}$.
:::

::: proof
Parts 1 and 2 are @exr:wmx-simple. For part 3 let $f \circ T = \lambda f$ and $g \circ T = \kappa g$. By part 1 both functions are bounded and different from $0$ at almost every point, so $f \overline{g}$ is an eigenfunction, and its eigenvalue is $\lambda \overline{\kappa} = \lambda \kappa^{-1}$.
:::

For an irrational rotation the waves are an orthonormal basis of eigenfunctions, so by orthogonality its eigenvalues are the numbers $e^{2 \pi i n \alpha}$ with $n \in \mathbb{Z}$. Chapter 7 shows that an ergodic system on a standard space with such a basis is determined by this group.

::: theorem thm:wmx-eigenfunctions (Weak mixing and eigenfunctions)
A system, invertible or not and standard or not, is weakly mixing exactly if each of its eigenfunctions is constant almost everywhere.
:::

::: proof
Let $T$ be weakly mixing and $f \circ T = \lambda f$ with $f \ne 0$. The function $F(x, y) = f(x) \overline{f(y)}$ is in $L^2(\mu \times \mu)$, and $F \circ (T \times T) = \lvert \lambda \rvert^2 F = F$. By @thm:wmx-forms $T \times T$ is ergodic, so $F$ is a constant $c$ almost everywhere. By @thm:fub-fubini there is a point $y$ with $f(y) \ne 0$ such that $f(x) = c / \overline{f(y)}$ for almost every $x$.

Now let $T$ not be weakly mixing. We find an eigenfunction that is not constant, in four steps.

*An invariant kernel.* By @thm:wmx-forms there is a set $E \subseteq X \times X$ of measure strictly between $0$ and $1$ with $(T \times T)^{-1}E = E$. Let $F = 1_E$, $k_1(x, y) = F(x, y) + F(y, x)$ and $k_2(x, y) = i ( F(x, y) - F(y, x) )$. Since $F = \frac12 (k_1 - i k_2)$ is not equal almost everywhere to a constant, the same holds for one of the two, say $k_0$. It satisfies $k_0(y, x) = \overline{k_0(x, y)}$, so its integral is real. Let $k = k_0 - \int k_0 \, d(\mu \times \mu)$. Then $k$ is bounded with $\lVert k \rVert_2 > 0$, and for all $x, y$
$$ k(y, x) = \overline{k(x, y)} , \qquad k(Tx, Ty) = k(x, y) , \qquad \int k \, d(\mu \times \mu) = 0 . $$ {#eq:wmx-kernel}

*A compact operator.* Let $Kf(x) = \int k(x, y) f(y) \, d\mu(y)$ for $f \in L^2(\mu)$. The inequality of Cauchy and Schwarz gives $\lVert Kf \rVert \le \lVert k \rVert \lVert f \rVert$, with the norm of $k$ in $L^2(\mu \times \mu)$. By Fubini's theorem and @eq:wmx-kernel $K$ is self-adjoint. By @lem:wmx-pi-dense there are linear combinations $k^{(j)}$ of indicators of rectangles with $\lVert k - k^{(j)} \rVert \to 0$. Their operators have finite rank and tend to $K$ in norm, so $K$ is compact by @prop:fred-ideal. It is not $0$: otherwise $\int_{A \times B} k \, d(\mu \times \mu) = \langle K 1_B, 1_A \rangle = 0$ for all rectangles, and $k$ would be $0$ almost everywhere.

*It commutes with $U$.* Because $T$ keeps $\mu$ and $k$ is invariant,
$$ \begin{aligned} (UKf)(x) &= \int k(Tx, y) f(y) \, d\mu(y) = \int k(Tx, Ty) f(Ty) \, d\mu(y) \\ &= \int k(x, y) f(Ty) \, d\mu(y) = (KUf)(x) . \end{aligned} $$ {#eq:wmx-commute}

*An eigenfunction.* By @thm:cst-spectral the operator $K$ has an eigenvalue $\kappa \ne 0$, and its eigenspace $V = \{ f : Kf = \kappa f \}$ has finite dimension. If $f \in V$, then $K(Uf) = U(Kf) = \kappa \, Uf$, so $U$ maps $V$ into $V$. It keeps norms there. A linear isometry of a space of finite dimension is onto, so $U$ is unitary on $V$, though it may not be unitary on $L^2$. So $U$ has an eigenvector $f \in V$, which is an eigenfunction of the system. If $f$ were constant, then $K1 = \kappa 1$, and $\int k \, d(\mu \times \mu) = \langle K1, 1 \rangle = \kappa \ne 0$, against @eq:wmx-kernel.
:::

For $R_\alpha \times R_\alpha$ the kernel $\cos(2 \pi (x - y))$ is invariant. Its operator has the eigenvalue $\frac12$, and the eigenspace is the span of $e_1$ and $e_{-1}$.

::: check chk:wmx-eigenfunctions
1. Let $f \circ T = \lambda f$ for the doubling map $T$. Show with Fourier coefficients that $f$ is constant.
2. Let $T$ be weakly mixing and let $f$ be measurable with values in the circle and $f \circ T = \lambda f$. What is $\lambda$?
3. Find all eigenvalues of the cyclic system $x \mapsto x + 1$ on $\{0, \dots, q - 1\}$ with equal weights $\frac1q$.
:::
