---
title: Sums of random matrices
---

Let $A_1, \ldots, A_N$ be fixed symmetric $n \times n$ matrices and $S = \sum_{i \le N} \varepsilon_i A_i$. How large is $\lVert S \rVert$? For $n = 1$ the answer is Hoeffding's inequality: $\mathbb{P}(|S| \ge t) \le 2 e^{-t^2/(2\sigma^2)}$ with $\sigma^2 = \sum_i A_i^2 > 0$. The proof has two steps. Independence gives
$$ \mathbb{E} e^{\lambda S} = \prod_i \mathbb{E} e^{\lambda \varepsilon_i A_i} \le \prod_i e^{\lambda^2 A_i^2/2} , $$
and Markov's inequality does the rest. The second step has a good form for matrices. We need functions of a matrix for it.

Let $A = Q \operatorname{diag}(\lambda_1, \ldots, \lambda_n) Q^{\mathsf T}$ be symmetric, with $Q$ orthogonal, and let $f$ be a real function on an interval that contains all $\lambda_i$. We put
$$ f(A) = Q \operatorname{diag}(f(\lambda_1), \ldots, f(\lambda_n)) Q^{\mathsf T} . $$ {#eq:mci-function}
If $p$ is a polynomial with $p(\lambda_i) = f(\lambda_i)$ for each $i$, then $f(A) = p(A)$, so the choice of $Q$ does not matter. For $f = \exp$ this is the [[matrix-exponential|matrix exponential]] (@thm:exp-diagonal). For $\log A$ and $A^{-1}$ the matrix $A$ must be [[positive-definite|positive definite]], and then $e^{\log A} = A$. The trace of $f(A)$ is $\sum_i f(\lambda_i)$.

::: proposition prop:mci-laplace (The exponential method for matrices) {lean="none: not in Mathlib"}
Let $S$ be a random symmetric $n \times n$ matrix, $\lambda > 0$ and $t \in \mathbb{R}$. Then
$$ \mathbb{P}\big( \lambda_{\max}(S) \ge t \big) \le e^{-\lambda t} \, \mathbb{E} \operatorname{tr} e^{\lambda S} . $$ {#eq:mci-laplace}
:::

::: proof
By @cor:man-weyl $\lambda_{\max}$ is a continuous function of the matrix, so $\lambda_{\max}(S)$ is a random variable. The eigenvalues of $e^{\lambda S}$ are positive, and $e^{\lambda \lambda_{\max}(S)}$ is one of them. So $e^{\lambda \lambda_{\max}(S)} \le \operatorname{tr} e^{\lambda S}$. Take the mean and use Markov's inequality (@thm:markov-inequality).
:::

The norm is $\lVert S \rVert = \max(\lambda_{\max}(S), \lambda_{\max}(-S))$, so two uses of @eq:mci-laplace bound it. The trace replaces one eigenvalue by the sum of all. This costs at most a factor $n$, because $\operatorname{tr} e^{\lambda S} \le n e^{\lambda \lambda_{\max}(S)}$. In return the trace is linear, so it can be exchanged with the mean.

The first step is the difficult one. It uses $e^{a+b} = e^a e^b$.

::: example ex:mci-two-traces (Two traces)
Let $A = \operatorname{diag}(1, -1)$ and $B = \begin{bmatrix} 0 & 1 \\ 1 & 0 \end{bmatrix}$. Here $A^2 = B^2 = I$, so the exponential series gives $e^A = (\cosh 1) I + (\sinh 1) A$, and the same for $B$. All of $A$, $B$ and $AB$ have the trace $0$. So
$$ \operatorname{tr}(e^A e^B) = 2 \cosh^2 1 = 4.762 . $$
Next, $AB + BA = 0$ and $(A + B)^2 = 2I$. So $e^{A+B} = (\cosh \sqrt2) I + \frac{\sinh \sqrt2}{\sqrt2} (A + B)$, and $\operatorname{tr} e^{A+B} = 2 \cosh \sqrt2 = 4.356$. The two traces differ, and the product $e^A e^B$ is not even symmetric.
:::

So the mean of $\operatorname{tr} e^{\lambda S}$ is not a product. We look for a statement in the place of the equality that still separates the summands. There are two. @sec:mci-golden-thompson proves $\operatorname{tr} e^{A+B} \le \operatorname{tr}(e^A e^B)$, which splits off one summand at a time. @sec:mci-lieb replaces $e^{X_i}$ by its mean inside the trace, for all summands at once, and this gives the right variance.

A net as in Chapter 6 needs neither of them, but it pays more. For $A_i = e_i e_i^{\mathsf T}$ and $N = n$ the matrix $S$ is diagonal with signs as entries, and $\lVert S \rVert = 1$. For a fixed unit vector $x$ the number $\langle x, Sx \rangle = \sum_i \varepsilon_i x_i^2$ is sub-Gaussian with a parameter of at most $1$. A union bound over $e^{cn}$ points gives a bound of the order $\sqrt n$. The bounds of this chapter give the order $\sqrt{\log n}$.

::: check chk:mci-opening
1. Compute $f(A)$ for $f(x) = x^2$ with @eq:mci-function, and compare it with the matrix product $AA$.
2. Why can the bound @eq:mci-laplace not be used with $\lambda < 0$?
3. For which symmetric matrices $S$ is $\operatorname{tr} e^S = n e^{\lambda_{\max}(S)}$?
:::
