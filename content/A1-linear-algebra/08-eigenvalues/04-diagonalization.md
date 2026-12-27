---
title: Diagonalization
---

Go back to $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ and its eigenvectors $\mathbf{v}_1 = (1, 1)$ and $\mathbf{v}_2 = (1, -2)$. Write a vector $\mathbf{x}$ in this basis, $\mathbf{x} = c_1\mathbf{v}_1 + c_2\mathbf{v}_2$. Then $A\mathbf{x} = 5c_1\mathbf{v}_1 + 2c_2\mathbf{v}_2$. In the coordinates $(c_1, c_2)$, the matrix does nothing but multiply the first coordinate by 5 and the second by 2. That is the action of the diagonal matrix $\begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$. @fig:eigenbasis-grid draws the grid of these coordinates before and after $A$.

::: figure fig:eigenbasis-grid {fig=a1-eigenbasis-grid}
(a) The grid of the eigenvector coordinates of $A$, built on $\mathbf{v}_1 = (1, 1)$ and $\mathbf{v}_2 = (1, -2)$, drawn at half size. (b) Its image under $A$. Each cell stretches by 5 along $\mathbf{v}_1$ and by 2 along $\mathbf{v}_2$, and the lines of the grid keep their directions. In these coordinates $A$ acts as a diagonal matrix.
:::

## The factorization

Put the eigenvectors into the columns of a matrix $P = [\mathbf{v}_1 \; \mathbf{v}_2]$. By the column rule for products, $AP = [A\mathbf{v}_1 \; A\mathbf{v}_2] = [5\mathbf{v}_1 \; 2\mathbf{v}_2]$. Multiplying the columns of $P$ by 5 and 2 is the same as multiplying $P$ by the diagonal matrix $D = \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix}$ on the right. So $AP = PD$. The columns of $P$ are independent, so $P$ is invertible, and
$$ A = PDP^{-1} , \qquad \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix} = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix} \begin{bmatrix} 5 & 0 \\ 0 & 2 \end{bmatrix} \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix} . $$ {#eq:eig-factor-a}

::: definition def:diagonalizable (Diagonalizable matrix)
An $n \times n$ matrix $A$ is **diagonalizable** if there are an invertible $n \times n$ matrix $P$ and a diagonal matrix $D$ with
$$ A = PDP^{-1} . $$ {#eq:eig-diagonalization}
To [diagonalize]{.idx} $A$ is to find such $P$ and $D$.
:::

::: lean def:diagonalizable
:::

Read @eq:eig-diagonalization from right to left, as three steps applied to a vector $\mathbf{x}$. First $P^{-1}\mathbf{x}$ gives the coordinates of $\mathbf{x}$ in the basis of the columns of $P$. Then $D$ scales each coordinate. Then $P$ turns the coordinates back into a vector. In the words of Chapter 6, $D$ is the matrix of the same map in another basis.

::: theorem thm:diagonalizable-criterion (When a matrix is diagonalizable)
Let $A$ be an $n \times n$ matrix. The following are equivalent.

1. $A$ is diagonalizable.
2. $\mathbb{R}^n$ has a basis of eigenvectors of $A$.
3. The dimensions of the eigenspaces of $A$ add up to $n$.

When they hold, $A = PDP^{-1}$, where the columns of $P$ are a basis of eigenvectors, and the diagonal entries of $D$ are the eigenvalues for these columns, in the same order.
:::

::: proof
(1 implies 2.) Let $A = PDP^{-1}$, with the columns $\mathbf{p}_1, \dots, \mathbf{p}_n$ of $P$ and the diagonal entries $d_1, \dots, d_n$ of $D$. Then $AP = PD$. Column $j$ of $AP$ is $A\mathbf{p}_j$, and column $j$ of $PD$ is $d_j\mathbf{p}_j$. So $A\mathbf{p}_j = d_j\mathbf{p}_j$. Since $P$ is invertible, its columns are independent and nonzero by @thm:invertible-elementary. So each $\mathbf{p}_j$ is an eigenvector for $d_j$, and the $n$ columns form a basis of $\mathbb{R}^n$.

(2 implies 1.) Let $\mathbf{p}_1, \dots, \mathbf{p}_n$ be a basis of eigenvectors with $A\mathbf{p}_j = d_j\mathbf{p}_j$. Let $P$ have these columns and let $D$ have the diagonal $d_1, \dots, d_n$. The same column computation gives $AP = PD$. The columns of $P$ are independent, so $P$ is invertible, and $A = PDP^{-1}$.

(2 implies 3.) Group the basis vectors by their eigenvalues $\lambda_1, \dots, \lambda_k$. The $m_i$ vectors for $\lambda_i$ are independent vectors in $E_{\lambda_i}$, so $m_i \le \dim E_{\lambda_i}$. Then $n = m_1 + \dots + m_k \le \sum \dim E_{\lambda_i}$, and @prop:eig-union-independent gives $\sum \dim E_{\lambda_i} \le n$. So the sum is $n$.

(3 implies 2.) Combine bases of all the eigenspaces. By @prop:eig-union-independent the list is independent, and it has $n$ vectors. So it is a basis of $\mathbb{R}^n$, made of eigenvectors.
:::

::: lean thm:diagonalizable-criterion
:::

A special case is the one you meet most often.

::: corollary cor:distinct-eigenvalues (Distinct eigenvalues)
An $n \times n$ matrix with $n$ distinct real eigenvalues is diagonalizable.
:::

::: proof
Choose one eigenvector for each of the $n$ eigenvalues. By @thm:eigenvectors-independent they are $n$ independent vectors in $\mathbb{R}^n$, so they form a basis. Apply @thm:diagonalizable-criterion.
:::

::: lean cor:distinct-eigenvalues
:::

The converse is false. The identity $I$ has only the eigenvalue 1, and it is diagonal already. The matrix $B$ of @ex:eig-eigenspaces-b has the repeated eigenvalue 1, and its eigenspaces have the dimensions 2 and 1, with the sum 3. So $B$ is diagonalizable, with $P$ built from $(-1, 1, 0)$, $(-1, 0, 1)$, $(1, 1, 1)$ and $D = \operatorname{diag}(1, 1, 4)$.

::: example ex:eig-not-diagonalizable (A non-example)
The shear $S = \begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ is not diagonalizable. By @ex:eig-eigenspaces-shear its only eigenspace is the $x$-axis, of dimension 1, and $1 < 2$. The rotation $Q = \begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ is not diagonalizable with real matrices either, since it has no real eigenvector at all. @sec:complex-eigenvalues shows that $Q$ becomes diagonalizable when complex numbers are allowed, but $S$ does not.
:::

## Powers

The factorization turns powers into powers of numbers. In $A^2 = PDP^{-1}PDP^{-1}$ the middle factors cancel to $I$, so $A^2 = PD^2P^{-1}$. In the same way, by induction on $k$,
$$ A^k = PD^kP^{-1} , \qquad D^k = \operatorname{diag}(d_1^k, \dots, d_n^k) . $$ {#eq:eig-powers}
For $A = \begin{bmatrix} 4 & 1 \\ 2 & 3 \end{bmatrix}$ and @eq:eig-factor-a,
$$ A^k = \begin{bmatrix} 1 & 1 \\ 1 & -2 \end{bmatrix} \begin{bmatrix} 5^k & 0 \\ 0 & 2^k \end{bmatrix} \frac{1}{3}\begin{bmatrix} 2 & 1 \\ 1 & -1 \end{bmatrix} = \frac{1}{3}\begin{bmatrix} 2 \cdot 5^k + 2^k & 5^k - 2^k \\ 2 \cdot 5^k - 2 \cdot 2^k & 5^k + 2 \cdot 2^k \end{bmatrix} . $$ {#eq:eig-powers-a}
For $k = 1$ this gives $\frac{1}{3}\begin{bmatrix} 12 & 3 \\ 6 & 9 \end{bmatrix} = A$, as it should. For $k = 10$ it gives the entries of $A^{10}$ with four powers and no matrix products.

The formula also shows the shape of $A^k\mathbf{x}$ for large $k$. Write $\mathbf{x} = c_1\mathbf{v}_1 + c_2\mathbf{v}_2$. Then
$$ A^k\mathbf{x} = c_1 5^k\mathbf{v}_1 + c_2 2^k\mathbf{v}_2 = 5^k\Big(c_1\mathbf{v}_1 + c_2 (2/5)^k\mathbf{v}_2\Big) . $$
Since $(2/5)^k \to 0$, the direction of $A^k\mathbf{x}$ approaches the direction of $\mathbf{v}_1$ when $c_1 \neq 0$. The eigenvalue of largest size wins. @fig:diagonal-powers shows this for the matrix $A/4$, with the eigenvalues $5/4$ and $1/2$, so that the points stay on the page.

::: figure fig:diagonal-powers {fig=a1-diagonal-powers width=0.85}
The points $\mathbf{x}_k = (A/4)^k\mathbf{x}_0$ for $\mathbf{x}_0 = (0, 1.5) = 0.5\,\mathbf{v}_1 - 0.5\,\mathbf{v}_2$ and $k = 0, \dots, 8$. (a) In the usual coordinates the path bends toward the eigenline of $\mathbf{v}_1$. (b) In the eigenvector coordinates $(c_1, c_2)$ the first coordinate grows by $5/4$ and the second shrinks by $1/2$ at each step, with no mixing.
:::

::: example ex:eig-diagonalize-three (Diagonalizing a $3 \times 3$ matrix)
The matrix $C = \begin{bmatrix} 3 & 0 & 0 \\ 1 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix}$ of @ex:eig-method has the eigenspaces $E_3$ of dimension 1 and $E_2$ of dimension 2. The sum is 3, so
$$ C = PDP^{-1} , \qquad P = \begin{bmatrix} 1 & 0 & 0 \\ 1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix} , \quad D = \begin{bmatrix} 3 & 0 & 0 \\ 0 & 2 & 0 \\ 0 & 0 & 2 \end{bmatrix} . $$
You can check $CP = PD$ column by column: $C(1, 1, 0) = (3, 3, 0)$, $C(0, 1, 0) = (0, 2, 0)$ and $C(0, 0, 1) = (0, 0, 2)$. Then $C^k = PD^kP^{-1}$, with $P^{-1} = \begin{bmatrix} 1 & 0 & 0 \\ -1 & 1 & 0 \\ 0 & 0 & 1 \end{bmatrix}$, gives
$$ C^k = \begin{bmatrix} 3^k & 0 & 0 \\ 3^k - 2^k & 2^k & 0 \\ 0 & 0 & 2^k \end{bmatrix} . $$
:::

## Method

To diagonalize an $n \times n$ matrix $A$:

1. Find the eigenvalues and a basis of each eigenspace, as in @sec:eigenspaces.
2. Add the dimensions. If the sum is less than $n$, stop: $A$ is not diagonalizable.
3. Put the basis vectors into the columns of $P$, and put the eigenvalue of each column at the same place on the diagonal of $D$.
4. Check $AP = PD$. This check needs no inverse.

::: pitfall pit:eig-order
The order of the columns of $P$ and the order of the diagonal of $D$ must match. With $P = [\mathbf{v}_2 \; \mathbf{v}_1]$ you must take $D = \operatorname{diag}(2, 5)$. With $P = [\mathbf{v}_1 \; \mathbf{v}_2]$ and $D = \operatorname{diag}(2, 5)$, the product $PDP^{-1}$ is another matrix, not $A$.
:::

::: pitfall pit:eig-diag-invertible
Diagonalizable and invertible are different properties. The projection $\frac{1}{5}\begin{bmatrix} 4 & 2 \\ 2 & 1 \end{bmatrix}$ of @ex:eig-gallery is diagonalizable, with $D = \operatorname{diag}(1, 0)$, but it is not invertible. The shear $S$ is invertible, with $\det S = 1$, but it is not diagonalizable. A zero eigenvalue decides invertibility (@prop:eig-zero-singular). The dimensions of the eigenspaces decide diagonalizability.
:::

::: pitfall pit:eig-a-not-d
The matrices $A$ and $D$ are not equal, and $A^k$ is not $D^k$. The powers of $D$ are easy, but you must multiply by $P$ and $P^{-1}$ to get back to $A^k$.
:::

::: check chk:eig-diagonalization
1. Diagonalize $\begin{bmatrix} 1 & 2 \\ 0 & 3 \end{bmatrix}$.
2. A $3 \times 3$ matrix has the eigenvalues 1, 2 and 3. Is it diagonalizable? Give a reason.
3. Let $A = PDP^{-1}$ with $D = \operatorname{diag}(1, -1)$. Find $A^{2}$ without $P$.
:::
