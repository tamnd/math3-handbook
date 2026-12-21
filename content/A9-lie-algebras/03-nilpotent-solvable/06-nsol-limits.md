---
title: Where the theorems stop
---

Engel's theorem holds over every field, and its proof never divides. Lie's theorem used two properties of $\mathbb{C}$: characteristic $0$ and algebraic closure. This section shows that neither can be dropped, and that Engel's theorem asks about every element, not about a basis.

Let $k$ have characteristic $p > 0$. Number the basis of $V = k^p$ as $e_0, e_1, \dots, e_{p-1}$, and read the indices modulo $p$. Let $x$ be the cyclic shift and $y$ the diagonal map

$$
x e_i = e_{i+1}, \qquad y e_i = i\, e_i \qquad (i = 0, 1, \dots, p - 1).
$$

For $p = 3$, with the columns giving the images of $e_0, e_1, e_2$,

$$
x = \begin{pmatrix} 0 & 0 & 1 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}, \qquad y = \begin{pmatrix} 0 & 0 & 0 \\ 0 & 1 & 0 \\ 0 & 0 & 2 \end{pmatrix}, \qquad yx - xy = \begin{pmatrix} 0 & 0 & -2 \\ 1 & 0 & 0 \\ 0 & 1 & 0 \end{pmatrix}.
$$

Over $\mathbb{Q}$ the corner entry is $-2$. Modulo $3$ it is $1$, and then $[y, x] = x$ (@fig:nsol-char-p).

::: figure fig:nsol-char-p {fig=a9-nsol-char-p width=0.9}
The maps $x$ and $y$ for $p = 3$ on the basis $e_0, e_1, e_2$, placed on a circle. The arrows of $x$ go once around the circle, and $y$ multiplies $e_i$ by $i$. The bracket $[y, x]$ sends $e_i$ to $(i + 1 - i)e_{i+1}$ for $i = 0, 1$, and $e_2$ to $(0 - 2)e_0 = e_0$, since $-2 = 1$ modulo $3$. So $[y, x] = x$.
:::

::: proposition prop:nsol-char-p (A solvable algebra with no common eigenvector)
Let $k$ be a field of characteristic $p > 0$, and let $x$ and $y$ be the maps above on $V = k^p$. Then $[y, x] = x$, so the span $L$ of $x$ and $y$ is a solvable subalgebra of $\mathfrak{gl}(V)$ of dimension $2$. But $x$ and $y$ have no common eigenvector.
:::

::: proof
For $i = 0, \dots, p - 2$, $[y, x] e_i = y e_{i+1} - x(i e_i) = (i + 1) e_{i+1} - i e_{i+1} = e_{i+1}$. For $i = p - 1$, $[y, x] e_{p-1} = y e_0 - (p - 1) e_0 = (1 - p) e_0 = e_0$, since $p = 0$ in $k$. So $[y, x] e_i = x e_i$ for every $i$, and $[y, x] = x$. Then $[L, L] = kx$ and $[kx, kx] = 0$, so $L$ is solvable. The maps $x$ and $y$ are independent, since $y$ is diagonal and $x$ is not.

The eigenvalues $0, 1, \dots, p - 1$ of $y$ are distinct elements of $k$. So each eigenvector of $y$ is a nonzero multiple of one $e_i$. But $x e_i = e_{i+1}$ is not a multiple of $e_i$, since $p \ge 2$. So no eigenvector of $y$ is an eigenvector of $x$.
:::

The proof of @thm:nsol-lie breaks in the lemma. Here $K = [L, L] = kx$ is an ideal of codimension $1$. Since $x^p = 1$, the characteristic polynomial of $x$ is $t^p - 1 = (t - 1)^p$ in characteristic $p$, so $1$ is the only eigenvalue of $x$. Its eigenvectors are the multiples of $u = e_0 + e_1 + \dots + e_{p-1}$, so $\lambda(x) = 1$ and $W = ku$. But $yu = e_1 + 2e_2 + \dots + (p - 1)e_{p-1}$ is not in $W$. In the proof of @lem:nsol-invariance, with $w = u$ and $y$ in the role of $x$, the vectors $u, yu, \dots, y^{p-1}u$ span $V$. So $m = p$, and $m\lambda([x, y]) = p \cdot (-1) = 0$ in $k$ gives no information. @exr:nsol-invariance shows that Lie's theorem holds in characteristic $p$ when $\dim V < p$, so for each $p$ this example has the smallest dimension possible.

The Go function `CommonEigenvectorsMod` tries all lines of $\mathbb{F}_p^p$ for $p = 2, 3, 5, 7$. It finds $p$ eigenlines of $y$, one eigenline of $x$, and no common one.

Over $\mathbb{R}$ the eigenvalues may fail to exist. The rotations

$$
L = \mathbb{R} J, \qquad J = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix},
$$

form an abelian, so solvable, subalgebra of $\mathfrak{gl}_2(\mathbb{R})$. The characteristic polynomial of $J$ is $t^2 + 1$, with no real root, so $L$ has no common eigenvector in $\mathbb{R}^2$. Over $\mathbb{C}$, $J$ has the eigenvectors $(1, -i)$ with eigenvalue $i$ and $(1, i)$ with eigenvalue $-i$, as Lie's theorem promises.

::: example ex:nsol-sl2-nilpotent-basis (A basis of nilpotent matrices)
Let $k$ have characteristic other than $2$. In $\mathfrak{sl}_2$ take

$$
e = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}, \qquad f = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}, \qquad h + e - f = \begin{pmatrix} 1 & 1 \\ -1 & -1 \end{pmatrix}.
$$

Each squares to $0$: for the third, the product has entries $1 - 1$, $1 - 1$, $-1 + 1$ and $-1 + 1$. The three are independent, since $h = (h + e - f) - e + f$, so they form a basis of $\mathfrak{sl}_2$. Each is an ad-nilpotent element by @lem:nsol-ad-of-nilpotent. Yet $\mathfrak{sl}_2$ is not nilpotent, and not even solvable, by @ex:nsol-solvable-examples. The element $h$ is not ad-nilpotent: $\operatorname{ad} h$ has the eigenvalues $2$, $0$ and $-2$, with the eigenvectors $e$, $h$ and $f$.
:::

So the hypothesis of Engel's theorem is about all elements of $L$. The set of nilpotent matrices in $\mathfrak{sl}_2$ is the cone $a^2 + bc = 0$ of the matrices $\begin{pmatrix} a & b \\ c & -a \end{pmatrix}$, and it is not a subspace. A Lie algebra of nilpotent matrices is a subspace that lies inside this cone, and then @cor:nsol-strict-triangular puts it inside $\mathfrak{n}_2$, a line.

::: check chk:nsol-limits
1. For $p = 2$, write down $x$ and $y$ and check that $[y, x] = x$ over $\mathbb{F}_2$.
2. Does the algebra $\mathbb{R}J$ have a common eigenvector in $\mathbb{R}^2$ if we add the identity matrix to it?
3. Is $e + f$ a nilpotent matrix? Is it an ad-nilpotent element of $\mathfrak{sl}_2(\mathbb{C})$?
:::
