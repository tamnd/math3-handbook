---
title: Isomorphisms
---

The polynomial $3 - x + 2x^2$ and the vector $(3, -1, 2)$ are different objects. But each computation with sums and multiples in $\mathcal{P}_2$ has a twin computation in $\mathbb{R}^3$, done on the coefficients. Chapter 5 used this to test polynomials for independence with elimination. This section names the match, and shows that it exists between any two spaces of the same finite dimension.

::: definition def:isomorphism (Isomorphism)
An **isomorphism** is a linear map $T \colon V \to W$ that is injective and surjective. Two vector spaces $V$ and $W$ are isomorphic if there is an isomorphism of $V$ to $W$, and then we write $V \cong W$.
:::

::: lean def:isomorphism
:::

An isomorphism pairs each vector of $V$ with exactly one vector of $W$, and it respects sums and multiples. So the two spaces have the same structure: each statement about sums and multiples in $V$ becomes a true statement in $W$, with the paired vectors. The word comes from the Greek for "equal shape".

A bijection has an inverse map $T^{-1} \colon W \to V$ that undoes it, with $T^{-1}(T\mathbf{v}) = \mathbf{v}$ and $T(T^{-1}\mathbf{w}) = \mathbf{w}$. For an isomorphism the inverse is again linear, so the match goes both ways.

::: proposition prop:inverse-linear (The inverse is linear)
If $T \colon V \to W$ is an isomorphism, then its inverse $T^{-1} \colon W \to V$ is linear, and it is an isomorphism. So $S = T^{-1}$ is a linear map with $S \circ T = I$ on $V$ and $T \circ S = I$ on $W$.
:::

::: proof
Let $\mathbf{w}_1$, $\mathbf{w}_2$ be in $W$, and put $\mathbf{v}_i = T^{-1}\mathbf{w}_i$. Then $T(\mathbf{v}_1 + \mathbf{v}_2) = \mathbf{w}_1 + \mathbf{w}_2$ by linearity of $T$. So $\mathbf{v}_1 + \mathbf{v}_2$ is the vector that $T$ sends to $\mathbf{w}_1 + \mathbf{w}_2$, that is, $T^{-1}(\mathbf{w}_1 + \mathbf{w}_2) = T^{-1}\mathbf{w}_1 + T^{-1}\mathbf{w}_2$. In the same way $T(c\mathbf{v}_1) = c\mathbf{w}_1$ gives $T^{-1}(c\mathbf{w}_1) = c\,T^{-1}\mathbf{w}_1$. The inverse of a bijection is a bijection, so $T^{-1}$ is an isomorphism.
:::

::: lean prop:inverse-linear
:::

::: example ex:isomorphisms (Isomorphisms)
1. Let $\mathcal{B}$ be a basis of $V$ with $n$ vectors. The coordinate map $\mathbf{v} \mapsto [\mathbf{v}]_{\mathcal{B}}$ of $V$ to $\mathbb{R}^n$ is linear and bijective by @prop:coordinates-linear, so it is an isomorphism. Its inverse sends $(c_1, \dots, c_n)$ to $c_1\mathbf{v}_1 + \dots + c_n\mathbf{v}_n$.
2. The coefficient map $a_0 + a_1x + \dots + a_nx^n \mapsto (a_0, a_1, \dots, a_n)$ shows $\mathcal{P}_n \cong \mathbb{R}^{n+1}$. Writing the entries of a matrix in a row, row after row, shows $\mathbb{R}^{m \times n} \cong \mathbb{R}^{mn}$.
3. The plane $x + y + z = 0$ in $\mathbb{R}^3$ is isomorphic to $\mathbb{R}^2$: the map $(s, t) \mapsto (s, t, -s - t)$ is linear, injective, and reaches each point of the plane.
4. Each invertible $n \times n$ matrix $A$ gives an isomorphism of $\mathbb{R}^n$ to itself, with the inverse map of $A^{-1}$.
:::

An isomorphism keeps everything that sums and multiples can express. It sends an independent list to an independent list, a spanning list to a spanning list, and a basis to a basis. It sends each subspace to a subspace of the same dimension. @exr:isomorphism-basis asks for the proofs. This is why the coordinate map turns questions about $V$ into questions about $\mathbb{R}^n$ without changing the answers.

## Classification by dimension

When are two spaces isomorphic? For spaces of finite dimension one number decides.

::: theorem thm:isomorphic-iff-dimension (Isomorphic spaces)
Two vector spaces $V$ and $W$ of finite dimension are isomorphic exactly when $\dim V = \dim W$.
:::

::: proof
Let $T \colon V \to W$ be an isomorphism. Its kernel is $\{\mathbf{0}\}$ and its image is $W$, so @eq:rank-nullity-maps gives $\dim V = 0 + \dim W$. Conversely, let $\dim V = \dim W = n$, with bases $\mathbf{v}_1, \dots, \mathbf{v}_n$ of $V$ and $\mathbf{w}_1, \dots, \mathbf{w}_n$ of $W$. By @prop:map-from-basis there is a linear map $T$ with $T\mathbf{v}_i = \mathbf{w}_i$. Its image is a subspace that contains all $\mathbf{w}_i$, so it is $W$. So $T$ is surjective, and by @cor:injective-iff-surjective it is also injective.
:::

::: lean thm:isomorphic-iff-dimension
:::

So, up to isomorphism, there is one real vector space of each finite dimension $n$, and $\mathbb{R}^n$ is a model of it. The spaces $\mathcal{P}_5$, $\mathbb{R}^{2 \times 3}$ and $\mathbb{R}^6$ are three faces of one space. This is the reason why the matrix computations of Chapters 2 and 3 apply to all spaces of finite dimension.

The isomorphism of the proof depends on the choice of the two bases. There is no best choice in general, and different choices give different isomorphisms. A space $V$ of dimension $n$ is not equal to $\mathbb{R}^n$: it becomes $\mathbb{R}^n$ only after we choose a basis.

::: pitfall pit:isomorphic-not-equal
Isomorphic spaces are not the same space. The plane $z = 0$ in $\mathbb{R}^3$ is isomorphic to $\mathbb{R}^2$, but its vectors have three entries, and it is not $\mathbb{R}^2$. Also, $\mathbb{R}^2$ is not a subspace of $\mathbb{R}^3$, although $\mathbb{R}^3$ has many subspaces isomorphic to it.
:::

::: pitfall pit:bijection-not-isomorphism
A bijection is an isomorphism only if it is linear. The map $x \mapsto x^3$ of $\mathbb{R}$ to itself is bijective, but it is not linear, so it is not an isomorphism. The theorems of this section say nothing about it.
:::

Without finite dimension, a space can be isomorphic to a proper subspace of itself. The right shift $R$ on the space of all sequences is injective, so it is an isomorphism of that space onto its image, the sequences that start with 0. No space of finite dimension has this property, by @prop:subspace-dimension.

## The invertible matrix theorem

An $n \times n$ matrix $A$ gives an operator on $\mathbb{R}^n$. It is an isomorphism exactly when the map has an inverse, and the inverse map is then linear by @prop:inverse-linear, with a matrix by @thm:matrix-of-map. So $A$ is invertible exactly when its map is an isomorphism. The results of this chapter and of Chapter 5 give many more forms of this property. We collect them in one theorem, which extends @thm:invertible-elementary of Chapter 3.

::: theorem thm:invertible-matrix (Invertible matrix theorem)
For an $n \times n$ matrix $A$, these statements are equivalent:

1. $A$ is invertible;
2. the system $A\mathbf{x} = \mathbf{0}$ has only the solution $\mathbf{x} = \mathbf{0}$;
3. the columns of $A$ are linearly independent;
4. the columns of $A$ span $\mathbb{R}^n$;
5. the rank of $A$ is $n$;
6. the reduced echelon form of $A$ is $I$;
7. $A$ is a product of elementary matrices.
:::

::: proof
Statements 1, 2, 6 and 7 are equivalent by @thm:invertible-elementary. Statement 2 says that the only combination $x_1\mathbf{a}_1 + \dots + x_n\mathbf{a}_n$ of the columns that gives $\mathbf{0}$ is the one with all $x_j = 0$, which is statement 3. Statement 2 also says that the map of $A$ has the kernel $\{\mathbf{0}\}$, that is, it is injective. Statement 4 says that the column space is $\mathbb{R}^n$, that is, the map is surjective. By @cor:injective-iff-surjective these two are equivalent. Last, the rank is the dimension of the column space, and by @prop:subspace-dimension a subspace of $\mathbb{R}^n$ has dimension $n$ exactly when it is $\mathbb{R}^n$. So statements 4 and 5 are equivalent.
:::

To show that a matrix is invertible, it is enough to check any one of the seven statements, and then all the others hold. The list grows in later chapters. Chapter 7 adds the statement $\det A \neq 0$, and Chapter 8 adds the statement that 0 is not an eigenvalue of $A$. The rows of $A$ can also join the list, since $A$ is invertible exactly when $A^{\mathsf T}$ is: the rows of $A$ are independent, and they span $\mathbb{R}^n$.

::: example ex:invertible-matrix (Using the theorem)
The columns $(1, 2, 3)$, $(0, 1, 4)$ and $(5, 6, 0)$ span $\mathbb{R}^3$ exactly when they are independent. Elimination on the matrix with these columns gives three pivots, so the rank is 3, and by @thm:invertible-matrix the columns are a basis of $\mathbb{R}^3$. We did not need to show separately that they span $\mathbb{R}^3$.
:::

In the Lean library of this book the invertible matrix theorem is one statement of Mathlib's `TFAE` form, a list of seven propositions that are all equivalent. Its proof uses the four statements of Chapter 3 that the library has already proved, together with Mathlib's results on the rank and the columns of a matrix.

::: lean thm:invertible-matrix
:::

::: check chk:isomorphisms
1. Which of these spaces are isomorphic: $\mathbb{R}^6$, $\mathcal{P}_5$, $\mathcal{P}_6$, $\mathbb{R}^{2 \times 3}$, $\mathbb{R}^{3 \times 3}$?
2. Show that $(x, y) \mapsto (x + y,\ x - y)$ is an isomorphism of $\mathbb{R}^2$, and find its inverse.
3. Do the columns of $\begin{bmatrix} 1 & 2 \\ 2 & 4 \end{bmatrix}$ span $\mathbb{R}^2$? Use @thm:invertible-matrix.
:::
