---
title: Computing the Jordan form
---

Over $\mathbb{Q}$, @alg:jor-structure computes the Jordan form exactly: the eigenvalues are found by factoring $\chi_A$, and each rank is exact. In floating point the same plan fails. The Jordan form is not a continuous function of the matrix, and a change in the last digit of one entry can change it.

Take $A_\varepsilon = \begin{bmatrix} 0 & 1 \\ \varepsilon & 0 \end{bmatrix}$. For $\varepsilon > 0$ its eigenvalues are $\pm \sqrt{\varepsilon}$, distinct, so $A_\varepsilon$ is diagonalizable with Jordan form $\operatorname{diag}(\sqrt{\varepsilon}, -\sqrt{\varepsilon})$. As $\varepsilon \to 0$, this form tends to the zero matrix. But $A_0 = J_2(0)$ is not the zero matrix and not similar to it. The forms of the $A_\varepsilon$ do not tend to the form of $A_0$. The eigenvalues also move fast: a change of size $\varepsilon$ in one entry moves them by $\sqrt{\varepsilon}$, which is much larger when $\varepsilon$ is small. For a larger block the effect is stronger.

::: proposition prop:jor-perturbation (A perturbed Jordan block) {lean="none: the proof is a computation of the characteristic polynomial by an expansion along the first column, and it is long"}
Let $n \geq 2$, let $\varepsilon \neq 0$, and let $E$ be the $n \times n$ matrix with $1$ in entry $(n, 1)$ and $0$ elsewhere. Then
$$ \chi_{N_n + \varepsilon E}(x) = x^n - \varepsilon. $$
So the eigenvalues of $N_n + \varepsilon E$ are the $n$ complex $n$-th roots of $\varepsilon$, and each has absolute value $|\varepsilon|^{1/n}$.
:::

::: proof
The matrix $xI - N_n - \varepsilon E$ has $x$ on the diagonal, $-1$ directly above it, $-\varepsilon$ in entry $(n, 1)$ and $0$ elsewhere. Expand its determinant along the first column. The entry $x$ in position $(1, 1)$ has a minor of the same shape without the corner, which is upper triangular with determinant $x^{n-1}$. The entry $-\varepsilon$ in position $(n, 1)$ has the sign $(-1)^{n+1}$, and its minor is lower triangular with $-1$ on the diagonal, so it equals $(-1)^{n-1}$. The determinant is $x \cdot x^{n-1} + (-\varepsilon)(-1)^{n+1}(-1)^{n-1} = x^n - \varepsilon$.
:::

Take $n = 10$ and $\varepsilon = 10^{-10}$. One entry changes by $10^{-10}$, and the eigenvalue $0$ of multiplicity $10$ becomes ten distinct eigenvalues on the circle $|z| = 0.1$ (@fig:jor-unstable). The perturbed matrix has distinct eigenvalues, so its Jordan form is diagonal, with ten blocks of size $1$ in place of one block of size $10$.

::: figure fig:jor-unstable {fig=a2-jor-unstable width=0.85}
The eigenvalues of $N_{10} + \varepsilon E$ in the complex plane. For $\varepsilon = 10^{-10}$ they lie on the circle of radius $0.1$, and for $\varepsilon = 10^{-5}$ on the circle of radius $10^{-1/2} \approx 0.32$. The unperturbed matrix $N_{10}$ has the one eigenvalue $0$.
:::

A computer stores each entry with a relative error of about $10^{-16}$ in double precision. By the proposition, an eigenvalue in a Jordan block of size $n$ can move by about $(10^{-16})^{1/n}$, which is $10^{-8}$ for $n = 2$ and $0.1$ for $n = 16$. So the computed eigenvalues of a matrix with a large Jordan block come out as a cluster, not as one repeated value. The matrix $A$ of @ex:jor-four has a block of size $3$ and a block of size $1$, so three of its computed eigenvalues can move by about $(10^{-16})^{1/3} \approx 5 \cdot 10^{-6}$. On one computer NumPy returned the value $2$ and three different numbers at the distance $1.3 \cdot 10^{-5}$ from $2$. The numbers depend on the numerical library: on another computer the largest distance was $2.2 \cdot 10^{-8}$. The computed ranks have the same trouble: a rank is the number of nonzero pivots, and a pivot of size $10^{-12}$ may be a rounded $0$ or a true small number.

::: remark rem:jor-generic (A typical matrix is diagonalizable)
The proposition also shows the other side. Near each complex matrix there is a matrix with distinct eigenvalues, and such a matrix is diagonalizable (@cor:jor-complex and part 2 of @thm:jor-existence). So the diagonalizable matrices are dense in the space of complex $n \times n$ matrices, and a matrix with random entries is diagonalizable with probability $1$. The Jordan form matters for matrices with structure, such as companion matrices, the matrices of differential operators and the matrices of Markov chains with repeated eigenvalues, not for random ones.
:::

For these reasons, numerical software does not compute the Jordan form. Golub and Wilkinson studied the problem in 1976 [@golubwilkinson1976]. Their conclusion was that a numerical algorithm must decide, with a tolerance, which eigenvalues to treat as equal, and the answer depends on that tolerance. In practice programs use two other tools. The Schur form of Chapter 9 is a triangular form reached by a unitary change of basis, and it is stable in floating point. The singular values of A1 measure how far a matrix is from one of lower rank. The Jordan form remains the right tool for exact data, and for proofs.

::: pitfall pit:jor-numerical (A computed Jordan form)
A program that computes eigenvalues in floating point and then rounds them to decide which are equal can return a wrong Jordan form. For exact input, such as a matrix of integers, compute in exact arithmetic: factor $\chi_A$ over $\mathbb{Q}$, and compute the ranks of $(A - \lambda I)^k$ over $\mathbb{Q}$ or over the field generated by $\lambda$.
:::

::: check chk:jor-computing
Let $n = 4$ and $\varepsilon = 10^{-8}$. Find the absolute value of the eigenvalues of $N_4 + \varepsilon E$, and compare it with the size of the change to $N_4$.
:::
