---
title: Two directions
---

An image is a function of two variables. We transform it in the direction $x$ and then in the direction $y$. For one step this gives four quarters: averages in both directions, details in one of them, and details in both. In terms of functions:

::: proposition prop:wvlt-two-dimensions (Wavelets in the plane) {lean="none: the wavelets in the plane need a multiresolution analysis on L^2 of the line and tensor products of Hilbert bases of L^2, which Mathlib does not have"}
Let $\varphi$ and $\psi$ be the scaling function and the wavelet of a multiresolution analysis. The functions
$$ \varphi_{j, k}(x) \, \psi_{j, l}(y) , \qquad \psi_{j, k}(x) \, \varphi_{j, l}(y) , \qquad \psi_{j, k}(x) \, \psi_{j, l}(y) , \qquad j, k, l \in \mathbb{Z} , $$ {#eq:wvlt-plane}
are an orthonormal basis of $L^2(\mathbb{R}^2)$.
:::

The products $\varphi_{j, k}(x) \varphi_{j, l}(y)$ span a space that grows with $j$. The step from $j$ to $j + 1$ adds the three kinds of details, since $(V_j \oplus W_j) \otimes (V_j \oplus W_j)$ has three parts besides $V_j \otimes V_j$. @exr:wvlt-two-dimensions asks for the proof.

The three kinds see different things. The product $\varphi(x) \psi(y)$ is a mean along $x$ and a difference along $y$, so it answers to horizontal edges. The product $\psi(x) \varphi(y)$ answers to vertical edges, and $\psi(x) \psi(y)$ to corners and slanted edges.

::: example ex:wvlt-small-image (A small image)
Take the Haar filters and the image with four rows and four columns
$$ \begin{pmatrix} 2 & 2 & 2 & 6 \\ 2 & 2 & 2 & 6 \\ 2 & 2 & 2 & 6 \\ 8 & 8 & 8 & 8 \end{pmatrix} . $$
A block $\begin{pmatrix} a & b \\ c & d \end{pmatrix}$ of four pixels gives the average $\frac12 (a + b + c + d)$ and the details $\frac12 (a + b - c - d)$ along $y$, $\frac12 (a - b + c - d)$ along $x$, and $\frac12 (a - b - c + d)$ along both. For the four blocks the results are
$$ \begin{pmatrix} 4 & 8 \\ 10 & 12 \end{pmatrix} , \qquad \begin{pmatrix} 0 & 0 \\ -6 & -4 \end{pmatrix} , \qquad \begin{pmatrix} 0 & -4 \\ 0 & -2 \end{pmatrix} , \qquad \begin{pmatrix} 0 & 0 \\ 0 & -2 \end{pmatrix} . $$
The second table shows the edge above the last row, and the third the edge before the last column. The energy of the image is $400$, and the four tables hold $324$, $52$, $20$ and $4$ of it.
:::

One step on an image with $N$ pixels costs less than $2LN$ operations for the rows and the same for the columns. The next step has $\frac N4$ pixels. So the whole transform needs less than $4LN (1 + \frac14 + \dots) = \frac{16}{3} LN$ operations.

In @fig:wvlt-image most details are close to $0$. If we keep the largest coefficients and set the others to $0$, the edges stay sharp and the smooth parts stay smooth. Chapter 8 compares this with the cosine transform for the compression of images, and Chapter 9 asks how good such a short sum can be. There is a limit too. A curved edge of length $1$ meets about $2^j$ squares of the scale $j$, so an edge in the plane costs many more coefficients than a jump on the line.

::: figure fig:wvlt-image {fig=c6-wvlt-image width=0.95}
A test image with $128 \times 128$ pixels (left) and its transform over two scales with the four-tap filter (right). The small square at the top left holds the averages. In the other parts dark means a large detail. The details are large only at the edges.
:::

::: check chk:wvlt-image
1. An image is constant along $x$. Which of the three kinds of details are $0$?
2. How many of the numbers in the transform of an image with $N$ pixels are averages after three steps?
:::
