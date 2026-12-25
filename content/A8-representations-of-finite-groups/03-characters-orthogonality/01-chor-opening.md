---
title: The trace remembers
---

In this chapter $G$ is a finite group, and every representation is over $\mathbb{C}$ and of finite degree, unless we say otherwise. We start from the question of @fig:chor-opening.

## Two sets of matrices

Put the vertex $1$ of the triangle at $(0, 1)$, as in @sec:rgal-opening, and let $v_1$ and $v_2$ be the vectors from the center to the vertices $1$ and $2$. Let $A(g)$ be the matrix of the symmetry $g$ in the standard basis, and $B(g)$ its matrix in the basis $v_1, v_2$. If $P$ is the matrix with the columns $v_1$ and $v_2$, then $B(g) = P^{-1}A(g)P$ for all six elements. So the two rows of @fig:chor-opening are one representation, written in two bases.

The traces show this without $P$. For square matrices $\operatorname{tr}(XY) = \operatorname{tr}(YX)$, so
$$ \operatorname{tr}(P^{-1}A(g)P) = \operatorname{tr}(A(g)PP^{-1}) = \operatorname{tr} A(g). $$
So equivalent representations have the same traces. The converse is the question of this chapter. Suppose that two representations of $S_3$ of degree $2$ have the same traces. Must there be a matrix $P$ that turns one into the other? The answer is yes, and @cor:chor-determines proves it for every finite group.

## Characters

::: definition def:chor-character (Character)
The **character of a representation** $\rho: G \to \mathrm{GL}(V)$ is the function $\chi_\rho: G \to \mathbb{C}$ with $\chi_\rho(g) = \operatorname{tr}\rho(g)$. We also write $\chi_V$. The degree of $\chi_\rho$ is the degree of $\rho$. The character of an irreducible representation is an **irreducible character**, and $\operatorname{Irr}(G)$ is the set of the irreducible characters of $G$.
:::

::: lean def:chor-character
:::

If $f: V \to W$ is an equivalence from $\rho$ to $\sigma$, then $\sigma(g) = f\rho(g)f^{-1}$, and the computation above gives $\chi_\sigma = \chi_\rho$. A character is not a homomorphism in general, since the trace of a product is not the product of the traces.

The first examples come from Chapter 1.

- The trivial representation has the character $1$. A linear character (@def:rgal-linear-character) is its own character, since the trace of a $1 \times 1$ matrix is its entry. So the sign representation of $S_n$ has the character $\operatorname{sgn}$.
- Let $G$ act on a finite set $X$. The trace of a permutation matrix counts the points that it fixes (@sec:rgal-examples). So the permutation representation has the character $\pi(g) = |\{x \in X : gx = x\}|$, the number of fixed points of $g$.
- The regular representation is the permutation representation of $G$ on itself. Only $g = 1$ fixes a point, so its character is $|G|$ at $1$ and $0$ at every other element.
- Let $V_0 \subset \mathbb{C}^n$ be the standard representation of $S_n$, the vectors with coordinate sum $0$. The line $L$ of $(1, \dots, 1)$ meets $V_0$ only in $0$, so $\mathbb{C}^n = V_0 \oplus L$. In a basis that follows this sum, the matrix of each $\sigma$ is block diagonal. So the character of $V_0$ is $\pi - 1$, where $\pi$ is the permutation character of $S_n$ on $n$ points.

By A3, @thm:alt-conjugacy, two permutations are conjugate exactly when they have the same cycle type. The group $S_4$ has five classes, those of $1$, $(1\ 2)$, $(1\ 2)(3\ 4)$, $(1\ 2\ 3)$ and $(1\ 2\ 3\ 4)$, of sizes $1, 6, 3, 8, 6$ (A3, @prop:alt-class-size). In this order the permutation character of $S_4$ on four points is $4, 2, 0, 1, 0$ (@fig:chor-fixed-points), and the standard character is $3, 1, -1, 0, -1$. For $S_3$, on the classes of $1$, $(1\ 2)$ and $(1\ 2\ 3)$, the standard character is $2, 0, -1$, the traces of @fig:chor-opening.

::: figure fig:chor-fixed-points {fig=a8-chor-fixed-points width=0.8}
The permutation character of $S_4$ on $\{1, 2, 3, 4\}$. Each bar stands over one class, with its size below, and its height is the number of points that an element of the class fixes: $4, 2, 0, 1, 0$. The dots inside each bar mark the fixed points of the chosen element.
:::

## Eigenvalues

A character keeps much more than the trace of one matrix suggests, since each $\rho(g)$ has finite order.

::: proposition prop:chor-basic (Basic properties of characters)
Let $\chi$ be the character of a representation $\rho: G \to \mathrm{GL}(V)$ of degree $n$, and let $g, h \in G$.

1. $\chi(1) = n$, and $\chi(hgh^{-1}) = \chi(g)$.
2. If $g$ has order $m$, then $\rho(g)$ is diagonalizable, and its eigenvalues $\lambda_1, \dots, \lambda_n$ satisfy $\lambda_i^m = 1$. So $\chi(g) = \lambda_1 + \dots + \lambda_n$ is a sum of $m$th roots of unity.
3. $\chi(g^{-1}) = \overline{\chi(g)}$.
4. $|\chi(g)| \le \chi(1)$, with equality exactly when $\rho(g)$ is a scalar $cI$.
:::

::: proof
1. $\rho(1) = I$ has the trace $n$. The matrices $\rho(hgh^{-1}) = \rho(h)\rho(g)\rho(h)^{-1}$ and $\rho(g)$ are similar, so they have the same trace.
2. $\rho(g)^m = \rho(g^m) = I$, so the minimal polynomial of $\rho(g)$ divides $x^m - 1$. This polynomial has the $m$ distinct roots $e^{2\pi ik/m}$, so $\rho(g)$ is diagonalizable by A2, @thm:minp-diagonalizable, and each eigenvalue is a root of $x^m - 1$. The trace is the sum of the eigenvalues.
3. In a basis of eigenvectors, $\rho(g^{-1}) = \rho(g)^{-1}$ is diagonal with the entries $\lambda_i^{-1}$. Since $|\lambda_i| = 1$, $\lambda_i^{-1} = \overline{\lambda_i}$, and the sum is $\overline{\chi(g)}$.
4. The triangle inequality gives $|\chi(g)| \le \sum |\lambda_i| = n$. Also $|\chi(g)|^2 = \sum_{i,j} \lambda_i\overline{\lambda_j}$, and each of the $n^2$ terms has real part at most $1$, with equality only when $\lambda_i = \lambda_j$. So $|\chi(g)| = n$ exactly when all $\lambda_i$ are equal to one $\lambda$. Then the diagonalizable map $\rho(g)$ has the one eigenvalue $\lambda$, so it is $\lambda I$. Conversely, $\rho(g) = cI$ with $c^m = 1$ gives $|\chi(g)| = n|c| = n$.
:::

::: lean prop:chor-basic
:::

So a character is a function on the conjugacy classes, and its values are sums of roots of unity. @fig:chor-eigenvalues shows part 2 for the standard representation of $S_4$. A cycle of length $\ell$ acts on its $\ell$ coordinates with the eigenvalues $1, \zeta, \dots, \zeta^{\ell - 1}$, where $\zeta = e^{2\pi i/\ell}$. So a permutation has on $\mathbb{C}^4$ the roots of unity of all its cycles, and on $V_0$ the same list with one eigenvalue $1$ removed. For $(1\ 2\ 3\ 4)$ this leaves $i, -1, -i$, with the sum $-1$.

::: figure fig:chor-eigenvalues {fig=a8-chor-eigenvalues width=0.95}
The eigenvalues of the standard representation of $S_4$, one unit circle for each class. The dots are the three eigenvalues of an element of the class, with an extra ring for each repeat of an eigenvalue. Below each circle stands their sum, the character value $3, 1, -1, 0, -1$.
:::

Part 4 finds the elements that act by scalars. In the representation of $Q_8$ of degree $2$ (@sec:rgal-examples), $\rho(-1) = -I$, and the character is $2$ at $1$, $-2$ at $-1$ and $0$ at the other six elements. Here $|\chi(-1)| = \chi(1)$. Part 3 also shows that $\chi(g)$ is real when $g$ is conjugate to $g^{-1}$, as in every symmetric group.

::: check chk:chor-opening
1. Find the character of the representation of $D_4$ on the plane of the square.
2. A representation of degree $3$ has $\chi(g) = -3$. What is $\rho(g)$?
3. Can a character of $S_3$ take the value $\tfrac{1}{2}$?
:::
