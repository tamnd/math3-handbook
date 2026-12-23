---
title: The trace of a random unitary matrix
---

Let $g$ be a random element of $U(n)$, chosen with the Haar measure of total mass $1$. Its trace is a random complex number. We look at the averages
$$ M_k(n) = \int_{U(n)} |\operatorname{tr} g|^{2k} \, dg , \qquad k = 0, 1, 2, \dots $$ {#eq:wint-moments}

| | $k = 1$ | $k = 2$ | $k = 3$ | $k = 4$ | $k = 5$ | $k = 6$ |
| --- | --- | --- | --- | --- | --- | --- |
| $M_k(1)$ | $1$ | $1$ | $1$ | $1$ | $1$ | $1$ |
| $M_k(2)$ | $1$ | $2$ | $5$ | $14$ | $42$ | $132$ |
| $M_k(3)$ | $1$ | $2$ | $6$ | $23$ | $103$ | $513$ |
| $M_k(4)$ | $1$ | $2$ | $6$ | $24$ | $119$ | $694$ |

These values are exact, and Section 9.9 computes them. The second row consists of the [Catalan numbers]{.idx} of @exr:sutw-catalan. In each column the numbers grow to $k!$, and they reach it for $n = k$.

## Why whole numbers?

The trace is the character of the representation $\mathbb{C}^n$ of $U(n)$. Characters multiply when we take tensor products. So $(\operatorname{tr} g)^k$ is the character of
$$ (\mathbb{C}^n)^{\otimes k} = \mathbb{C}^n \otimes \dots \otimes \mathbb{C}^n \quad (k \text{ factors}) . $$
Let this representation contain $m_V$ copies of the irreducible representation $V$. By @cor:pewe-characters the mean of the square of the absolute value of a character is the sum of the squares of its multiplicities:
$$ M_k(n) = \sum_{V} m_V^2 . $$ {#eq:wint-squares}
So $M_k(n)$ is a whole number for each $k$ and each $n$.

For $k = 2$ and $n \ge 2$ we have $\mathbb{C}^n \otimes \mathbb{C}^n = S^2\mathbb{C}^n \oplus \Lambda^2\mathbb{C}^n$. The value $M_2(n) = 2 = 1^2 + 1^2$ says that these two parts are irreducible and different. For $k = 3$ and $n \ge 3$ the symmetric and the alternating tensors are two parts. On the rest the permutations of the factors act by copies of their irreducible representation of dimension $2$, so the rest is the sum of two equal halves. The value $6 = 1^2 + 1^2 + 2^2$ says that both parts and the half are irreducible and different. To explain the number $23$ for $k = 4$ and $n = 3$ we have to know all the parts.

## The eigenvalues are not independent

The trace depends only on the eigenvalues $e^{i\theta_1}, \dots, e^{i\theta_n}$ of $g$. Are they $n$ independent random points on the circle? We test this for $n = 2$. For independent points the mean of $|e^{i\theta_1} + e^{i\theta_2}|^2 = 2 + 2\cos(\theta_1 - \theta_2)$ is $2$. But $M_1(2) = 1$. So the answer is no, and $\cos(\theta_1 - \theta_2)$ has the mean $-\frac12$. The two eigenvalues tend to lie on opposite sides of the circle.

The reason is in the shape of the group. A matrix with two equal eigenvalues in $U(2)$ is a scalar matrix. These matrices form a circle in a group of dimension $4$. The matrices with two given different eigenvalues form a sphere of dimension $2$. So few matrices have eigenvalues that are close together. Section 9.2 computes the density.

## What we use

In the whole chapter $G$ is a compact connected Lie group and $T$ is a maximal torus with the Lie algebra $\mathfrak{t}$, the Weyl group $W$ and the roots $\Phi$. The integrals over $G$ and over $T$ use the Haar measures $dg$ and $dt$ of total mass $1$. For a weight $\lambda \in X^*(T)$ the function $e^\lambda$ on $T$ is given by
$$ e^\lambda(\exp H) = e^{\lambda(H)} , \qquad H \in \mathfrak{t} . $$
The weights have real values on $i\mathfrak{t}$. We fix a chamber $C$ of $i\mathfrak{t}$ as in Section 8.7. It gives the positive roots $\Phi^+$ and the base $\{\alpha_1, \dots, \alpha_\ell\}$, and
$$ \rho = \tfrac12\sum_{\alpha \in \Phi^+} \alpha . $$ {#eq:wint-rho}
For $U(n)$ and $SU(n)$ we always take the roots $\theta_j - \theta_k$ with $j < k$ as the positive ones. If $G$ is a torus, then $\Phi$ is empty, $W$ is trivial, $\rho = 0$, and an empty product is $1$. All results of the chapter hold for this case too.

::: check chk:wint-opening
1. Find $M_k(1)$ without a table.
2. Compute $M_1(n)$ from @eq:wint-squares.
3. Let $g$ be a random element of $U(n)$. What is the mean of $\operatorname{tr} g$, and what is the mean of $(\operatorname{tr} g)^2$? Use the multiplication by a scalar matrix.
:::
