---
title: The theorem of Bauer and Fike
---

Let $A$ be diagonalizable, so $A = XDX^{-1}$ with an invertible matrix $X$ and a diagonal matrix $D = \operatorname{diag}(d_1, \dots, d_n)$. The columns of $X$ are eigenvectors of $A$, and $d_1, \dots, d_n$ are the eigenvalues. F. L. Bauer and C. T. Fike bounded the move of the eigenvalues under a change $E$ by the condition number $\kappa(X)$. A2 states the same bound for three operator norms (@prop:man-bauer-fike). Here we prove it for the operator norm of this chapter, and we look at the size of the bound.

We use one property of diagonal matrices. For $c \in \mathbb{C}^n$ and $x \in \mathbb{C}^n$, the vector $\operatorname{diag}(c)x$ has the entries $c_ix_i$, so its length is at most $\max_i |c_i| \, \lVert x \rVert$. For $x = e_i$ with $|c_i|$ largest, equality holds. Thus
$$ \lVert \operatorname{diag}(c) \rVert = \max_i |c_i| . $$ {#eq:pert-diagonal-norm}

::: theorem thm:pert-bauer-fike (Bauer and Fike) {lean="none: Mathlib has no condition number of a matrix"}
Let $A = XDX^{-1}$ with $D = \operatorname{diag}(d_1, \dots, d_n)$, and let $E \in M_n$. Each eigenvalue $\mu$ of $A + E$ satisfies
$$ \min_i |\mu - d_i| \le \lVert X^{-1}EX \rVert \le \kappa(X) \, \lVert E \rVert . $$ {#eq:pert-bauer-fike}
If $A$ is normal, then each eigenvalue $\mu$ of $A + E$ satisfies $\min_i |\mu - d_i| \le \lVert E \rVert$.
:::

::: proof
If $\mu$ is one of the $d_i$, the left side is $0$. Otherwise $D - \mu I$ is invertible. Put $F = X^{-1}EX$. Then
$$ A + E - \mu I = X(D - \mu I + F)X^{-1} = X(D - \mu I)\big(I + (D - \mu I)^{-1}F\big)X^{-1} . $$
The left side is singular, since $\mu$ is an eigenvalue of $A + E$. So $I + G$ is singular, with $G = (D - \mu I)^{-1}F$. If $\lVert G \rVert < 1$, then @lem:man-near-invertible, applied to the invertible matrix $I$ and the change $G$, makes $I + G$ invertible. Hence $\lVert G \rVert \ge 1$. By @eq:pert-diagonal-norm,
$$ 1 \le \lVert G \rVert \le \lVert (D - \mu I)^{-1} \rVert \, \lVert F \rVert = \frac{\lVert F \rVert}{\min_i |d_i - \mu|} . $$
This is the first inequality. The second one is $\lVert X^{-1}EX \rVert \le \lVert X^{-1} \rVert \, \lVert E \rVert \, \lVert X \rVert$.

If $A$ is normal, then by the complex spectral theorem (@thm:spec-complex) $\mathbb{C}^n$ has an orthonormal basis of eigenvectors of $A$. Take them as the columns of $X$. Then $X$ is unitary, so $\lVert X \rVert = \lVert X^{-1} \rVert = 1$ and $\kappa(X) = 1$.
:::

The first part of the proof uses three facts on the norm: it is an operator norm, the norm of a product is at most the product of the norms, and @eq:pert-diagonal-norm holds. So the first part of the theorem holds for each operator norm with @eq:pert-diagonal-norm, for example for the norms of @prop:man-bauer-fike. The part on normal matrices also uses $\lVert X \rVert = \lVert X^{-1} \rVert = 1$ for unitary $X$, and this fails for other norms.

The theorem says that each eigenvalue of $A + E$ lies in one of the discs with the centers $d_i$ and the radius $\kappa(X)\lVert E \rVert$. In this respect the discs are like the [[gershgorin-disc|Gershgorin discs]] of @thm:man-gershgorin, but here the centers are the eigenvalues of $A$.

For a normal matrix, the bound $\lVert E \rVert$ is the best possible. Let $E = \varepsilon I$. Then the eigenvalues of $A + E$ are $d_i + \varepsilon$, and each of them has the distance $\varepsilon = \lVert E \rVert$ from $d_i$. For the symmetric matrix $S$ of Section 6.1 the theorem gives the bound $10^{-10}$ again, without Weyl's inequalities. For the matrix $N$ of Section 6.1 the theorem says nothing, since $N$ is not diagonalizable.

## How large is the bound?

The bound depends on the choice of $X$. If the eigenvalues of $A$ are distinct, the eigenvectors are fixed up to scalar factors, so we may replace $X$ by $XC$ with an invertible diagonal matrix $C$. This changes $\kappa(X)$. The theorem holds for each such choice, and the best bound comes from the smallest $\kappa(XC)$.

::: example ex:pert-kappa-hundred (A condition number of 100)
Let
$$ A = \begin{pmatrix} 1 & 9.9 \\ 0 & 2 \end{pmatrix} , \qquad X = \begin{pmatrix} 1 & 9.9 \\ 0 & 1 \end{pmatrix} , \qquad D = \operatorname{diag}(1, 2) . $$
The columns of $X$ are eigenvectors: $Ae_1 = e_1$, and $A(9.9, 1)^{\mathsf T} = (19.8, 2)^{\mathsf T}$. So $A = XDX^{-1}$. The matrix $X^{\mathsf T}X$ has the trace $1 + 9.9^2 + 1 = 100.01$ and the determinant $1$. Its eigenvalues are $\sigma_1^2$ and $\sigma_2^2$ with $\sigma_1\sigma_2 = 1$, so $\sigma_1^2 + \sigma_1^{-2} = 100.01$ and $(\sigma_1 - \sigma_1^{-1})^2 = 98.01 = 9.9^2$. This gives $\sigma_1 = 10$ and $\sigma_2 = 0.1$, so
$$ \lVert X \rVert = 10 , \qquad \lVert X^{-1} \rVert = \frac{1}{\sigma_2} = 10 , \qquad \kappa(X) = 100 . $$
The theorem says that each eigenvalue of $A + E$ is within $100\lVert E \rVert$ of $1$ or of $2$.

What is the true move? Take $E = \varepsilon e_2e_1^{\mathsf T}$, the matrix with $\varepsilon$ in the lower left corner. Then $\det(A + E - \lambda I) = (1 - \lambda)(2 - \lambda) - 9.9\varepsilon$, and
$$ \lambda = \frac{3}{2} \pm \sqrt{\frac14 + 9.9\varepsilon} . $$
For small $\varepsilon > 0$ the square root is about $\frac12 + 9.9\varepsilon$, so the eigenvalues move by about $9.9\varepsilon$. For $\varepsilon = 0.003$ our program gives the eigenvalues $0.97113$ and $2.02887$, a move of $0.0289$, against the bound $0.3$. In 20000 random matrices $E$ with $\lVert E \rVert = 0.003$, the largest move that our program found was $0.0304$.
:::

So in this example the bound is about ten times too large. The true move for small $E$ is decided by a different number. Section 6.8 shows that a simple eigenvalue $\lambda$ with the right eigenvector $x$ and the left eigenvector $y$ (that is, $y^*A = \lambda y^*$) moves by about $y^*Ex/(y^*x)$. By Cauchy-Schwarz this is at most $\lVert y \rVert\lVert x \rVert\lVert E \rVert/|y^*x|$. The number $\lVert y \rVert\lVert x \rVert/|y^*x|$ is called the condition number of the eigenvalue. For $\lambda = 1$ we have $x = e_1$ and $y = (1, -9.9)^{\mathsf T}$, so this number is $\sqrt{1 + 9.9^2} \approx 9.95$. @fig:pert-discs shows both radii.

::: figure fig:pert-discs {fig=a17-pert-discs width=0.95}
The matrix $A$ of @ex:pert-kappa-hundred, with $\varepsilon = 0.003$. Left: the discs of Bauer and Fike, with the centers $1$ and $2$ and the radius $\kappa(X)\varepsilon = 0.3$. The blue dots are the eigenvalues of $A + E$ for 400 random matrices $E$ with $\lVert E \rVert = \varepsilon$. Right: the dots near $1$, enlarged. The dashed circle has the radius $9.95\varepsilon \approx 0.03$, which the condition number of the eigenvalue gives to first order. The dots fill this small circle, and the largest distance of a dot from its center is $0.0303$.
:::

The two eigenvalues of $A + \varepsilon e_2e_1^{\mathsf T}$ are real for $\varepsilon \ge -1/39.6$. At $\varepsilon = -1/39.6$ they meet at $3/2$, and for smaller $\varepsilon$ they leave the real line. The two discs of the theorem meet when $100\lVert E \rVert \ge 1/2$. The theorem itself does not count the eigenvalues in a disc. While the two discs are disjoint, the continuity of the eigenvalues along $A + tE$, $0 \le t \le 1$, puts one eigenvalue in each disc, as in the proof of @cor:pert-matching. When the discs meet, this argument fails.

::: check chk:pert-bauer-fike
1. What does @thm:pert-bauer-fike say for $n = 1$?
2. Let $A = \operatorname{diag}(1, 2)$ and $\lVert E \rVert = 0.1$. In which set do the eigenvalues of $A + E$ lie?
3. Why does the theorem give the same bound for $X$ and for $2X$?
:::
