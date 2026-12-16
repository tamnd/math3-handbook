---
title: Examples
---

The rings of numbers in @sec:rng-rings are commutative, and their products of nonzero numbers are nonzero. Most rings are not so tidy. This section collects the examples that the rest of the volume uses: matrices, polynomials, functions, rings of algebraic integers, the quaternions and the subsets of a set.

## Matrix rings

Let $R$ be a commutative ring and let $n \geq 1$. The set $M_n(R)$ of $n \times n$ matrices with entries in $R$ is a ring under the usual sum and [[matrix-product|product]] of matrices,
$$ (A + B)_{ij} = A_{ij} + B_{ij}, \qquad (AB)_{ij} = \sum_{k=1}^{n} A_{ik} B_{kj} . $$
The zero is the zero matrix, and the identity is $I_n$. A1 proved the associative and distributive laws for real matrices (@prop:product-rules), and the proofs use only the ring axioms of the entries. So they hold over every commutative ring $R$, such as $\mathbb{Z}$ or $\mathbb{Z}/n$.

For $n \geq 2$ the ring $M_n(R)$ is not commutative, when $1 \neq 0$ in $R$. Let $E_{ij}$ be the matrix with $1$ in place $(i, j)$ and $0$ elsewhere. Then
$$ E_{ij} E_{kl} = \begin{cases} E_{il} & \text{if } j = k, \\ 0 & \text{if } j \neq k . \end{cases} $$ {#eq:rng-matrix-units}
So $E_{12} E_{21} = E_{11}$ but $E_{21} E_{12} = E_{22}$. The rule also gives products of nonzero matrices that are zero, for instance $E_{12} E_{12} = 0$.

## Polynomial rings

Let $R$ be a commutative ring. A polynomial with coefficients in $R$ is an expression $a_0 + a_1 x + \dots + a_m x^m$ with each $a_i$ in $R$. Two polynomials are equal when they have the same coefficients. The set $R[x]$ of these polynomials is a commutative ring with the usual sum and product,
$$ \Big( \sum_i a_i x^i \Big) \Big( \sum_j b_j x^j \Big) = \sum_k c_k x^k, \qquad c_k = \sum_{i + j = k} a_i b_j . $$ {#eq:rng-poly-product}
A2 used $F[x]$ for a field $F$. Here the coefficients can lie in any commutative ring, and new things happen. In $(\mathbb{Z}/4)[x]$,
$$ (2x + 1)^2 = 4x^2 + 4x + 1 = 1 , $$
so a polynomial of degree 1 has a square of degree 0, and $2x + 1$ has an inverse. Chapter 5 studies polynomial rings in detail. In this chapter we need only the definition and the rule @eq:rng-poly-product.

## Rings of functions

Let $X$ be a set and let $R$ be a ring. The functions $f : X \to R$ form a ring $R^X$ with the pointwise operations
$$ (f + g)(x) = f(x) + g(x), \qquad (fg)(x) = f(x)g(x) . $$
The zero is the constant function $0$, and the identity is the constant function $1$. Each axiom holds because it holds at each point $x$. The ring $\mathbb{R}^{\mathbb{R}}$ of all real functions is an example. The continuous functions on $[0, 1]$ form a ring $C[0, 1]$, since sums and products of continuous functions are continuous.

The ring $C[0, 1]$ has products of nonzero functions that are zero. Let $f(x) = \max(0, \tfrac12 - x)$ and $g(x) = \max(0, x - \tfrac12)$. Then $f$ and $g$ are continuous and nonzero, and at each point one of them is $0$. So $fg = 0$.

## Gaussian integers and other rings of numbers

The Gaussian integers are the complex numbers $a + bi$ with $a$ and $b$ in $\mathbb{Z}$. They form the ring $\mathbb{Z}[i]$. The sum of two Gaussian integers is one, and so is the product:
$$ (a + bi)(c + di) = (ac - bd) + (ad + bc)i . $$
The ring axioms hold since they hold in $\mathbb{C}$. In the plane, $\mathbb{Z}[i]$ is the lattice of points with integer coordinates, as in @fig:rng-gaussian-lattice. Multiplication by $i$ sends $a + bi$ to $-b + ai$, which is a quarter turn about $0$, and so it maps the lattice onto itself.

::: figure fig:rng-gaussian-lattice {fig=a4-rng-gaussian-lattice width=0.6}
The Gaussian integers as the lattice of integer points of the plane. The four ringed points are $1, i, -1, -i$. The point $z = 2 + i$ goes to $iz = -1 + 2i$ by a quarter turn, and the points $z, iz, -z, -iz$ are the corners of a square about $0$.
:::

In the same way, $\mathbb{Z}[\sqrt{2}] = \{a + b\sqrt{2} : a, b \in \mathbb{Z}\}$ is a ring inside $\mathbb{R}$, since
$$ (a + b\sqrt{2})(c + d\sqrt{2}) = (ac + 2bd) + (ad + bc)\sqrt{2} . $$
Chapter 3 studies these rings $\mathbb{Z}[\sqrt{d}]$ and their units. One fact is already visible: $(1 + \sqrt{2})(-1 + \sqrt{2}) = 1$, so $1 + \sqrt{2}$ has an inverse in $\mathbb{Z}[\sqrt{2}]$.

## The quaternions

A3 used the eight quaternions $\pm 1, \pm i, \pm j, \pm k$ as a group (@def:cos-quaternion). Hamilton's ring contains all their real combinations. The quaternions are the expressions
$$ q = a + bi + cj + dk, \qquad a, b, c, d \in \mathbb{R} , $$
added term by term and multiplied by the distributive laws and the rules
$$ i^2 = j^2 = k^2 = ijk = -1, \qquad ij = k = -ji, \quad jk = i = -kj, \quad ki = j = -ik , $$ {#eq:rng-hamilton-rules}
where the real numbers commute with $i$, $j$ and $k$. We write $\mathbb{H}$ for this set.

Associativity is not clear from the rules. A3 settled it for $Q_8$ with $2 \times 2$ complex matrices, and the same matrices settle it here. Send $a + bi + cj + dk$ to
$$ \begin{bmatrix} a + bi & c + di \\ -c + di & a - bi \end{bmatrix} = \begin{bmatrix} z & w \\ -\bar w & \bar z \end{bmatrix}, \qquad z = a + bi, \quad w = c + di . $$
The images of $i$, $j$ and $k$ are the matrices $\mathbf{i}$, $\mathbf{j}$ and $\mathbf{k}$ of A3, which satisfy @eq:rng-hamilton-rules. The sum and the product of two matrices of this form are of this form again. So $\mathbb{H}$ is a copy of a set of complex matrices that is closed under sums and products, and the associative and distributive laws hold there. Thus $\mathbb{H}$ is a ring, and it is not commutative.

For $q = a + bi + cj + dk$, the conjugate is $\bar q = a - bi - cj - dk$. A short computation with @eq:rng-hamilton-rules gives
$$ q \bar q = \bar q q = a^2 + b^2 + c^2 + d^2 . $$ {#eq:rng-quaternion-norm}
This is the determinant of the matrix of $q$, namely $|z|^2 + |w|^2$. It is a real number, and it is $0$ only for $q = 0$. So each $q \neq 0$ has the inverse $q^{-1} = \bar q / (a^2 + b^2 + c^2 + d^2)$. @exr:rng-quaternions-division asks for the details.

## The ring of subsets of a set

Let $S$ be a set, and let $\mathcal{P}(S)$ be its [[power-set|power set]]. For subsets $A$ and $B$, put
$$ A + B = (A \setminus B) \cup (B \setminus A), \qquad AB = A \cap B . $$
The sum is the symmetric difference: the elements that lie in exactly one of $A$ and $B$. With these operations $\mathcal{P}(S)$ is a commutative ring. Its zero is $\emptyset$, its identity is $S$, and $-A = A$, since $A + A = \emptyset$. Every element satisfies $A^2 = A$. @fig:rng-subset-ring draws the ring for a set of three elements.

::: figure fig:rng-subset-ring {fig=a4-rng-subset-ring width=0.95}
The ring of subsets of $S = \{1, 2, 3\}$. Left: the eight subsets, from $\emptyset$ at the bottom to $S$ at the top, with a line from each subset to each subset with one more element. Middle: two subsets $A$ and $B$; their sum $A + B$ is the shaded part, which lies in exactly one of them. Right: their product $AB = A \cap B$, shaded.
:::

The axioms are easier to check through [[indicator-function|indicator functions]]. Send $A$ to its indicator $\chi_A : S \to \mathbb{Z}/2$, with $\chi_A(s) = 1$ when $s \in A$. Then $\chi_{A + B} = \chi_A + \chi_B$ and $\chi_{AB} = \chi_A \chi_B$, computed modulo $2$ at each point. So $\mathcal{P}(S)$ is a copy of the function ring $(\mathbb{Z}/2)^S$, and the axioms hold there.

## Products of rings

For rings $R$ and $S$, the product $R \times S$ is the set of pairs $(r, s)$ with the operations in each place:
$$ (r, s) + (r', s') = (r + r', s + s'), \qquad (r, s)(r', s') = (rr', ss') . $$
Its zero is $(0, 0)$, and its identity is $(1, 1)$. In $\mathbb{Z} \times \mathbb{Z}$ the nonzero elements $(1, 0)$ and $(0, 1)$ have product $(0, 0)$. Chapter 7 shows that $\mathbb{Z}/6$ and $\mathbb{Z}/2 \times \mathbb{Z}/3$ are the same ring in a new form, by the Chinese remainder theorem.

::: check chk:rng-examples
1. Compute $(1 + 2i)(3 - i)$ in $\mathbb{Z}[i]$ and $(1 + \sqrt{2})^2$ in $\mathbb{Z}[\sqrt{2}]$.
2. Compute $(1 + i)(1 + j)$ and $(1 + j)(1 + i)$ in $\mathbb{H}$.
3. In $\mathcal{P}(\{1, 2, 3\})$, find $\{1, 2\} + \{2, 3\}$ and $\{1, 2\}\{2, 3\}$. Which set $X$ satisfies $\{1, 2\} + X = \{3\}$?
4. Find two nonzero matrices $A$ and $B$ in $M_2(\mathbb{Z})$ with $AB = 0$ and $BA \neq 0$.
:::
