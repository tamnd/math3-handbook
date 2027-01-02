---
title: Which functions keep the order
---

Chapter 7 showed that the square root keeps the Loewner order and that the square does not. This chapter asks the general question. For which functions $f$ on an interval does $A \preceq B$ always give $f(A) \preceq f(B)$? Here $f(A)$ is the matrix of @sec:shor-trace-functions. If $A = \sum_i \lambda_iu_iu_i^*$ with an orthonormal eigenbasis $u_1, \dots, u_n$, then $f(A) = \sum_i f(\lambda_i)u_iu_i^*$. This matrix is $f(\lambda)$ times the identity on the eigenspace of each eigenvalue $\lambda$, so it does not depend on the choice of the eigenbasis.

## Four functions on one pair

Take again the pair @eq:psdm-pair,
$$ A = \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}, \qquad B = \begin{pmatrix} 2 & 1 \\ 1 & 1 \end{pmatrix}, \qquad B - A = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix} \succeq 0 . $$
Both matrices are positive semidefinite, and $A \preceq B$. We apply four functions to them.

1. The square. Here $A^2 = 2A$ and $B^2 - A^2 = \begin{pmatrix} 3 & 1 \\ 1 & 0 \end{pmatrix}$. This matrix has the determinant $-1$, so it has a negative eigenvalue, and $A^2 \not\preceq B^2$.
2. The square root. By @prop:psdm-root-monotone, $A^{1/2} \preceq B^{1/2}$. Numerically, the eigenvalues of $B^{1/2} - A^{1/2}$ are about $0.068$ and $0.754$.
3. The function $t/(1 + t)$. @ex:psdm-t-over-1-plus-t proves that it keeps the order. For our pair, $A(I + A)^{-1} = A/3$, since $A$ has the eigenvalues $2$ and $0$, and $2/(1 + 2) = 2/3$. Also $B(I + B)^{-1} = I - (I + B)^{-1}$, and a short computation gives
$$ B(I + B)^{-1} - A(I + A)^{-1} = \frac{1}{15}\begin{pmatrix} 4 & -2 \\ -2 & 1 \end{pmatrix} = \frac{1}{15}\begin{pmatrix} 2 \\ -1 \end{pmatrix}\begin{pmatrix} 2 & -1 \end{pmatrix} \succeq 0 . $$
4. The exponential. Since $A^2 = 2A$, we have $A^k = 2^{k - 1}A$ for $k \ge 1$, and the exponential series gives $e^A = I + \tfrac12(e^2 - 1)A$. The matrix $B$ has the eigenvalues $\tfrac12(3 \pm \sqrt 5)$. A computation to three digits gives
$$ e^B - e^A \approx \begin{pmatrix} 6.130 & 2.281 \\ 2.281 & 0.655 \end{pmatrix}, \qquad \det(e^B - e^A) \approx -1.19 . $$
So $e^B - e^A$ has a negative eigenvalue, and $e^A \not\preceq e^B$.

The exponential is increasing and convex on $\mathbb{R}$, as is the square on $[0, \infty)$. Neither property helps for matrices. The square root and $t/(1 + t)$ are increasing and concave, and both keep the order. We will see that concavity is in fact necessary for a positive function on $(0, \infty)$ that keeps the order in all sizes (@thm:mmon-concave). @exr:mmon-exp proves without numbers that the exponential fails on every interval.

## Loewner's answer

In 1934 K. Löwner found all the functions that keep the order for matrices of every size [@hansen2013, Section 1.1]. We spell his name Loewner, as in Chapter 7. For a positive function on $(0, \infty)$ his answer takes the following form, which we prove in @thm:mmon-loewner. Such a function keeps the order in all sizes if and only if
$$ f(t) = f(1)\int_0^1 \frac{t}{\lambda + (1 - \lambda)t} \, d\alpha(\lambda) \qquad (t > 0) $$ {#eq:mmon-preview}
for a nondecreasing function $\alpha$ on $[0, 1]$ with $\alpha(0) = 0$ and $\alpha(1) = 1$. The integral is a Riemann-Stieltjes integral (@def:bv-rs-integral). For $\lambda = 0$ the integrand is the constant $1$, and for $\lambda = 1$ it is $t$. Each integrand
$$ g_\lambda(t) = \frac{t}{\lambda + (1 - \lambda)t} $$
keeps the order. For $0 < \lambda < 1$ it is the positive multiple $(1 - \lambda)^{-1}\,t/(t + s)$ of the function of @ex:psdm-t-over-1-plus-t, rescaled with $s = \lambda/(1 - \lambda)$. For the square root, @ex:mmon-root-measure shows that $\alpha(\lambda) = (2/\pi)\arcsin\sqrt\lambda$.

So every such function is an average of the simple functions $g_\lambda$. This explains at once why the class is small. For example, each function of the class is concave, and it extends to an analytic function off the negative real axis, since each $g_\lambda$ does.

## The plan of the chapter

Section 8.2 defines the classes of functions and proves the first rules and examples. Section 8.3 differentiates $f(A)$ and proves Loewner's first test: $f$ keeps the order in size $n$ if and only if the matrices $[f[\lambda_i, \lambda_j]]$ of divided differences are positive semidefinite. Section 8.4 proves Jensen's inequality for operator convex functions and shows that a positive function that keeps the order is concave in the matrix sense.

The proof of Loewner's theorem takes the next three sections. @fig:mmon-proof shows its steps. Section 8.5 normalizes the functions by $f(1) = 1$ and shows that they form a compact convex set $\mathcal{K}$. Section 8.6 splits each $f \in \mathcal{K}$ into two other members of $\mathcal{K}$, and so finds all extreme points: they are the functions $g_\lambda$. Section 8.7 proves a theorem of Krein and Milman type and then the integral formula @eq:mmon-preview. This route follows F. Hansen [@hansen2013, Sections 2 to 4]. It goes back to the idea of Hansen and Pedersen to find the extreme points and to use the theorem of Krein and Milman [@hansen2013, Section 1.1].

::: figure fig:mmon-proof {fig=a17-mmon-proof width=0.95}
The steps of the proof of Loewner's theorem in this chapter, with their sections. Each arrow means "is used to prove". The boxes on the left work with matrices: the operator Jensen inequality with its consequence that monotone functions are concave, and Loewner's and Kraus's tests with divided differences. The bottom box on the left holds the Krein-Milman argument and the selection of integrators of Section 8.7. The boxes on the right work with the set $\mathcal{K}$ of functions: compactness, the splitting, the extreme points $g_\lambda$, and then the integral. Loewner's theorem, shaded, is the only box from which no arrow starts.
:::

Section 8.8 moves the theorem to the interval $(-1, 1)$, where the answer becomes a power series with a simple integral form. Section 8.9 gives three uses: integral formulas for $t^r$ and $\log t$, the concavity theorem of Lieb and Ando, and the operator means of Kubo and Ando.

::: check chk:mmon-opening
1. Compute $B^2 - A^2$ for the pair $A + I \preceq B + I$, where $A$ and $B$ are the matrices of @eq:psdm-pair, and show that it has a negative eigenvalue. So $t^2$ fails to keep the order also for positive definite matrices.
2. Check the formula $e^A = I + \tfrac12(e^2 - 1)A$ on the eigenvectors $(1, 1)$ and $(1, -1)$ of $A$.
3. Write $g_{1/2}$ in the form $b\,t/(t + s)$ with numbers $b$ and $s$.
:::
