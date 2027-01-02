---
title: One entry of size 10^-10
---

Let $N$ be the $10 \times 10$ matrix with ones directly above the diagonal and zeros elsewhere. All ten eigenvalues of $N$ are $0$, since $N$ is upper triangular with a zero diagonal. Now change one entry. Let $E = e_{10}e_1^{\mathsf T}$ be the matrix with $1$ in the lower left corner and zeros elsewhere, and put
$$ M = N + \varepsilon E , \qquad \varepsilon = 10^{-10} . $$
The change has the norm $\lVert \varepsilon E \rVert = 10^{-10}$. By @prop:jor-perturbation, the characteristic polynomial of $M$ is $x^{10} - \varepsilon$. So the eigenvalues of $M$ are the ten complex roots of $x^{10} = 10^{-10}$, and each of them has the absolute value $(10^{-10})^{1/10} = 10^{-1}$. A change of size $10^{-10}$ moved every eigenvalue by $0.1$, a billion times the size of the change.

The ten new eigenvalues are $0.1\,\omega^k$ for $k = 0, \dots, 9$, with $\omega = e^{2\pi i/10}$. They lie at equal steps on the circle of radius $0.1$, as in the left part of @fig:pert-opening. If the entries come from a measurement or from an earlier computation, an error of $10^{-10}$ in one entry is common. Then a program can return eigenvalues of size $0.1$, although the exact eigenvalues of $N$ are $0$. Even a rounding error of $10^{-16}$ in this entry moves them by $(10^{-16})^{1/10} \approx 0.025$.

::: figure fig:pert-opening {fig=a17-pert-opening width=0.95}
Left: the eigenvalue $0$ of $N$ (black dot, ten times) and the ten eigenvalues of $N + 10^{-10}E$ (blue) on the circle of radius $0.1$. Right: the ten eigenvalues $2\cos(k\pi/11)$ of the symmetric matrix $S = N + N^{\mathsf T}$ (black) and those of $S + F$ with $\lVert F \rVert = 10^{-10}$ (blue rings). The two lists differ by less than $10^{-10}$, so each black dot sits in the middle of a blue ring.
:::

A symmetric matrix behaves in a different way. Let $S = N + N^{\mathsf T}$, the matrix with ones directly above and directly below the diagonal. Its eigenvalues are $2\cos(k\pi/11)$ for $k = 1, \dots, 10$. Change $S$ by the symmetric matrix $F = \varepsilon(e_1e_{10}^{\mathsf T} + e_{10}e_1^{\mathsf T})$. The matrix $F$ moves the vector $e_1$ to $\varepsilon e_{10}$ and $e_{10}$ to $\varepsilon e_1$, and it sends the other unit vectors to $0$. So $\lVert F \rVert = \varepsilon$. By Weyl's inequalities (@cor:man-weyl),
$$ |\lambda_k(S + F) - \lambda_k(S)| \le \lVert F \rVert = 10^{-10} \qquad (k = 1, \dots, 10) . $$
Here a change of size $10^{-10}$ moves no eigenvalue by more than $10^{-10}$. The right part of @fig:pert-opening shows the two lists.

What decides between the two cases? The symmetric matrix $S$ is normal, and it has an orthonormal basis of eigenvectors. The matrix $N$ has only one eigenvector up to scalar multiples, so it is far from normal. This chapter measures the distance from normal in two ways and gives a bound for each case.

- Section 6.2 shows that the eigenvalues always move continuously, in a suitable sense for lists.
- Section 6.3 gives the theorem of Bauer and Fike. It bounds the move by the condition number of a matrix of eigenvectors. For normal matrices this number is $1$.
- Section 6.4 bounds all the moves together for two normal matrices, by the inequality of Hoffman and Wielandt.
- Section 6.5 gives Elsner's bound for any two matrices. It has the form $C\lVert E \rVert^{1/n}$, and the matrix $M$ above shows that the exponent $1/n$ cannot be larger.
- Sections 6.6 and 6.7 bound the move of eigenvectors and of spaces of eigenvectors of Hermitian matrices. The result is the theorem of Davis and Kahan.
- Section 6.8 differentiates a simple eigenvalue and its eigenvector.

In this chapter the norm $\lVert A \rVert$ is the operator norm of the Euclidean length, so $\lVert A \rVert = \sigma_1(A)$. For an invertible matrix $X$ we put $\kappa(X) = \lVert X \rVert \, \lVert X^{-1} \rVert$, the [[condition-number|condition number]] of $X$. For $A \in M_n$ we write $\Lambda(A)$ for the list of the $n$ eigenvalues of $A$, each repeated by its algebraic multiplicity, in any order. For a Hermitian matrix, $\lambda(A)$ is this list in decreasing order.

::: check chk:pert-opening
1. Find the eigenvalues of $N_2 + \varepsilon E$ for the $2 \times 2$ matrices with $\varepsilon = 10^{-10}$.
2. For $n = 10$ and $\varepsilon = 10^{-20}$, what is the absolute value of the eigenvalues of $N + \varepsilon E$?
3. Why is the matrix $N$ not normal? Compare $N^*N$ and $NN^*$.
:::
