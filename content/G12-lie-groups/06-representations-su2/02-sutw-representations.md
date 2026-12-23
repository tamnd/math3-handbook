---
title: Representations and characters
---

In this chapter $dg$ is the Haar measure of a compact group $G$ with total mass $1$ (@thm:lhaa-haar). Vector spaces are complex if we do not say something else, and a scalar product is linear in the second place.

::: definition def:sutw-representation (Continuous representation)
Let $G$ be a Lie group and $V$ a real or complex vector space of finite dimension. A **continuous representation** of $G$ on $V$ is a continuous homomorphism from $G$ to $GL(V)$. We write $gv$ for the image of $v \in V$ under $g \in G$.

If $V$ is a Hilbert space of infinite dimension, then each $g$ must act by a bounded linear map, with $(gh)v = g(hv)$ and $ev = v$, and the map $g \mapsto gv$ from $G$ to $V$ must be continuous for each $v \in V$.
:::

In finite dimension the condition for each $v$ is the same as the first one: apply it to the vectors of a basis. In infinite dimension we do not ask that $g \mapsto g$ is continuous for the operator norm, because this fails for functions on a sphere. In this chapter each representation has finite dimension, except for the spaces of functions in Section 6.6.

A linear map $A \colon V \to W$ between two representations is a [$G$-map]{.idx} if $A(gv) = g(Av)$ for all $g$ and $v$. The representations are isomorphic if there is a bijective $G$-map. Invariant subspaces and irreducible representations are defined in @sec:lhaa-averaging. If $G$ is compact, then $V$ has an invariant scalar product (@thm:lhaa-averaging), and $V$ is a direct sum of irreducible representations (@cor:lhaa-complete-reducibility).

From $V$ and $W$ we make new representations. On $V \oplus W$ the group acts in both parts. On the [[tensor-product|tensor product]] and on the [[dual-space|dual space]] it acts by
$$ g(v \otimes w) = gv \otimes gw , \qquad (g\varphi)(v) = \varphi(g^{-1}v) , $$ {#eq:sutw-constructions}
and on the linear maps $A \colon V \to W$ by $gAg^{-1}$. The matrix entries are polynomials in those of $g$ and $g^{-1}$, so these representations are continuous. The inverse in the dual is needed. Without it the rule would give $(gh)\varphi = h(g\varphi)$. The [[symmetric-power|symmetric power]] $\operatorname{Sym}^2 V$ and the [[exterior-power|exterior power]] $\Lambda^2 V$ are the images of the two projections $\frac12(1 \pm s)$ of $V \otimes V$, where $s(v \otimes w) = w \otimes v$. As $s$ is a $G$-map, $V \otimes V = \operatorname{Sym}^2 V \oplus \Lambda^2 V$ as a representation.

::: proposition prop:sutw-schur (Schur's lemma)
Let $V$ and $W$ be irreducible complex representations of $G$ of finite dimension.

1. A $G$-map $A \colon V \to W$ is $0$ or bijective.
2. A $G$-map $A \colon V \to V$ is $c \cdot 1$ with a number $c \in \mathbb{C}$.
:::

::: proof
The kernel and the image of $A$ are invariant. If $A \ne 0$, then the kernel is $0$ and the image is $W$. This is part 1. In part 2 let $c$ be an eigenvalue of $A$. Then $A - c \cdot 1$ is a $G$-map that is not bijective, so it is $0$ by part 1.
:::

This is the form of [[schur-lemma|Schur's lemma]] for groups. One consequence is used many times. If $V = V_1 \oplus \dots \oplus V_r$ with irreducible $V_i$, and $W$ is irreducible, then the $G$-maps $W \to V$ form a space whose dimension is the number of the $V_i$ that are isomorphic to $W$. So this number depends only on $V$. We call it the multiplicity of $W$ in $V$.

A second consequence is that different irreducible representations are orthogonal.

::: lemma lem:sutw-orthogonal (Orthogonal pieces)
Let $U$ and $W$ be irreducible subspaces of a representation $V$ with an invariant scalar product, where $V$ can be a Hilbert space and $U$, $W$ have finite dimension. If $U$ and $W$ are not isomorphic, then $U \perp W$.
:::

::: proof
The orthogonal projection onto $W$ is a $G$-map, because $W$ and $W^\perp$ are invariant. Its restriction $U \to W$ is $0$ by @prop:sutw-schur.
:::

::: definition def:sutw-character (Character)
Let $V$ be a complex continuous representation of $G$ of finite dimension. The **character of a continuous representation** $V$ is the function
$$ \chi_V \colon G \to \mathbb{C} , \qquad \chi_V(g) = \operatorname{tr}\big( g \text{ on } V \big) . $$
:::

The character is continuous, $\chi_V(e) = \dim V$, and $\chi_V(hgh^{-1}) = \chi_V(g)$. A function with the last property is called a [class function]{.idx}. Isomorphic representations have the same character. From the traces of block matrices and of tensor products we get
$$ \chi_{V \oplus W} = \chi_V + \chi_W , \qquad \chi_{V \otimes W} = \chi_V\chi_W , \qquad \chi_{V^*}(g) = \chi_V(g^{-1}) . $$ {#eq:sutw-character-rules}

Let $G$ be compact. In an orthonormal basis for an invariant scalar product each $g$ is a unitary matrix, so it is diagonalizable, with eigenvalues $\lambda_1, \dots, \lambda_n$ of absolute value $1$. So $\chi_{V^*} = \overline{\chi_V}$. The eigenvalues of $g$ are $\lambda_i\lambda_j$ with $i \le j$ on $\operatorname{Sym}^2 V$, and with $i < j$ on $\Lambda^2 V$. Hence
$$ \chi_{\operatorname{Sym}^2 V}(g) = \tfrac12\big( \chi_V(g)^2 + \chi_V(g^2) \big) , \qquad \chi_{\Lambda^2 V}(g) = \tfrac12\big( \chi_V(g)^2 - \chi_V(g^2) \big) . $$ {#eq:sutw-squares}

::: example ex:sutw-circle (The circle)
Let $G = U(1)$ be the circle group. If $V$ is irreducible, then each $g$ is itself a $G$-map, because $G$ is commutative. So $g$ acts by a scalar, and $\dim V = 1$. The continuous homomorphisms $U(1) \to \mathbb{C}^\times$ are $e^{it} \mapsto e^{ikt}$ with $k \in \mathbb{Z}$: a one-parameter group $t \mapsto e^{ct}$ has the period $2\pi$ exactly if $c \in i\mathbb{Z}$. Their characters $e^{ikt}$ are the functions of the theory of Fourier series.
:::

::: pitfall pit:sutw-real (Real spaces)
Part 2 of @prop:sutw-schur is false for real vector spaces. The turns of the plane act on $\mathbb{R}^2$, and this representation is irreducible. But each turn commutes with all others, and it is not a multiple of $1$. On the [[complexification|complexification]] $\mathbb{C}^2$ the same matrices have the common eigenvectors $(1, \pm i)$, so $\mathbb{C}^2$ splits.
:::

::: check chk:sutw-representations
1. Let $SO(3)$ act on $V = \mathbb{C}^3$. What is $\chi_V$ at the turn by the angle $\theta$, and what is $\chi_{V \otimes V}$?
2. Show that $A \mapsto gAg^{-1}$ on the linear maps $V \to W$ is isomorphic to $V^* \otimes W$.
3. Let $V$ be irreducible. How many $G$-maps $V \oplus V \to V \oplus V$ are there: what is the dimension of the space?
:::
