---
title: A vibrating string
---

A string of length $1$ is fixed at both ends. A mode is a motion that keeps its shape $u(x)$ and changes only its size, as $u(x) \cos(\omega t)$. By the wave equation the shape solves
$$ -u'' = \lambda u , \qquad u(0) = u(1) = 0 , $$
with $\lambda = \omega^2$ in suitable units. The solutions other than $0$ are the multiples of $\sin(n \pi x)$, with $\lambda = n^2 \pi^2$ for $n = 1, 2, \ldots$. @fig:cst-opening shows the first four modes. The frequency $\omega = n \pi$ of the mode $n$ is $n$ times the lowest one.

::: figure fig:cst-opening {fig=n7-cst-opening width=0.8}
The first four modes $\sin(n \pi x)$ of the string on $[0, 1]$, for $n = 1, 2, 3, 4$. The mode $n$ has $n - 1$ zeros inside the interval, and the string is fixed at $0$ and $1$.
:::

## The string as an integral equation

The operator $K$ of Chapter 3 is the integral operator on $L^2[0, 1]$ with the kernel $\min(x, y) - x y$. For a continuous $f$, the function $K f$ is the solution of $-u'' = f$ with $u(0) = u(1) = 0$ (@sec:bop-examples). So $K$ inverts the differential operator, and the eigenvalue problem of the string becomes an eigenvalue problem for $K$.

::: proposition prop:cst-string (The string and the operator $K$)
Let $\lambda \in \mathbb{C}$, and let $u$ be a continuous function on $[0, 1]$. Then $u$ is twice continuously differentiable with $-u'' = \lambda u$ and $u(0) = u(1) = 0$ if and only if $u = \lambda K u$.
:::

::: proof
Suppose that $u$ solves the problem. The function $f = \lambda u$ is continuous, and both $u$ and $K f$ solve $-w'' = f$ with $w(0) = w(1) = 0$. Their difference $d$ has $d'' = 0$, so it is linear, and it vanishes at $0$ and $1$. So $u = K f = \lambda K u$. Conversely, let $u = \lambda K u$. Then $u = K(\lambda u)$ with $\lambda u$ continuous, so $u$ is twice continuously differentiable, $-u'' = \lambda u$, and $u(0) = u(1) = 0$.
:::

For $\lambda \ne 0$, $u = \lambda K u$ says that $K u = \mu u$ with $\mu = 1/\lambda$. Section 9.6 found all eigenvalues of $K$ in this way: $\mu_n = 1/(n^2 \pi^2)$, and the eigenspace of $\mu_n$ is spanned by $\sin(n \pi x)$. @fig:cst-eigenvalues shows them on the real line. They are positive, they decrease, and they tend to $0$, which lies in $\sigma(K)$ but is not an eigenvalue.

::: figure fig:cst-eigenvalues {fig=n7-cst-eigenvalues width=0.8}
The eigenvalues $\mu_n = 1/(n^2 \pi^2)$ of $K$ for $n = 1, \dots, 12$, as dots on the real line, with the first three labelled. The dots crowd towards $0$, the only limit point of $\sigma(K)$.
:::

## Matrices and the plan

For a real symmetric $n \times n$ matrix $A$ there is an orthonormal basis $v_1, \dots, v_n$ of eigenvectors, with real eigenvalues $\lambda_1, \dots, \lambda_n$. This is the [[spectral-decomposition|spectral theorem for symmetric matrices]] of A1 (@thm:spectral-real). In the basis the matrix is diagonal:
$$ A x = \sum_{k=1}^{n} \lambda_k \langle v_k, x \rangle \, v_k . $$
A2 extends this to normal operators (@thm:spec-complex). The proofs use the dimension: the characteristic polynomial has a root, or $\langle x, A x \rangle$ has a maximum on the compact unit sphere.

For $K$ the same formula would read
$$ K f = \sum_{n=1}^{\infty} \frac{1}{n^2 \pi^2} \, \langle e_n, f \rangle \, e_n , \qquad e_n(x) = \sqrt2 \sin(n \pi x) . $$ {#eq:cst-string-expansion}
For $f = 1$ the coefficients $\langle e_n, 1 \rangle = \sqrt2 \big( 1 - (-1)^n \big) / (n \pi)$ vanish for even $n$, and $K 1 = \frac12 x (1 - x)$ solves $-u'' = 1$. So the formula claims
$$ \frac{x (1 - x)}{2} = \frac{4}{\pi^3} \Big( \sin \pi x + \frac{\sin 3 \pi x}{27} + \frac{\sin 5 \pi x}{125} + \cdots \Big) . $$
At $x = \frac12$ this is the correct sum $1 - \frac{1}{27} + \frac{1}{125} - \cdots = \frac{\pi^3}{32}$. Section 10.2 proves @eq:cst-string-expansion for every $f$, and for every compact self-adjoint operator.

The infinite dimension costs two things. The unit sphere is not compact, so $\langle x, T x \rangle$ need not attain its supremum, and compactness of the operator has to replace it. An operator may also have no eigenvalues at all, as $V$ and $M$ show (Section 8.1). Section 10.2 proves the theorem, Section 10.3 gives the min-max principle, and Section 10.4 defines functions of an operator. Sections 10.5 to 10.8 apply this to integral operators, integral equations and the differential equations of N4.

::: check chk:cst-examples
1. Find all $\lambda$ for which $-u'' = \lambda u$ has a solution $u \ne 0$ with $u(0) = 0$ and $u'(1) = 0$, and give the solutions.
2. Is $u(x) = \sin(\pi x) + \sin(2 \pi x)$ an eigenvector of $K$? Use @prop:cst-string.
3. The first term of the series for $K 1$ at $x = \frac12$ is $4/\pi^3$. How far is it from $\frac18$, and why is it larger?
:::
