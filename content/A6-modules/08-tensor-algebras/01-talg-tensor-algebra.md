---
title: The tensor algebra
---

## Tensor powers

In this chapter $R$ is a commutative ring, and a module is an $R$-module. Chapter 5 built $M \otimes N$ from the bilinear maps on $M \times N$. The same construction works with $k$ factors. A map $f: M^k \to N$ is $k$-linear when it is linear in each of its $k$ variables, with the others fixed. The **tensor power** $T^k(M) = M \otimes \dots \otimes M$, with $k$ factors, is a module with a $k$-linear map $(x_1, \dots, x_k) \mapsto x_1 \otimes \dots \otimes x_k$. It has this universal property: each $k$-linear map $f: M^k \to N$ gives exactly one linear map $L: T^k(M) \to N$ with $L(x_1 \otimes \dots \otimes x_k) = f(x_1, \dots, x_k)$. We build it as in @def:tnsm-tensor-product: take the free module on the set $M^k$, and divide by the relations that make the map $k$-linear. We put $T^0(M) = R$ and $T^1(M) = M$.

The elements $x_1 \otimes \dots \otimes x_k$ are the pure tensors, and they generate $T^k(M)$. When $M$ is free, the tensor power is free too, with a basis of words.

::: lemma lem:talg-words (Tensor powers of a free module)
Let $M$ be free with the basis $e_1, \dots, e_n$. Then $T^k(M)$ is free with the basis of the $n^k$ tensors $e_{i_1} \otimes \dots \otimes e_{i_k}$, one for each sequence $(i_1, \dots, i_k)$ of numbers in $\{1, \dots, n\}$.
:::

::: proof
Write each $x_j$ in the basis and expand $x_1 \otimes \dots \otimes x_k$ by $k$-linearity. So the tensors of the basis elements generate $T^k(M)$. For the independence, fix a sequence $w = (i_1, \dots, i_k)$, and write $x_{j,i}$ for coordinate $i$ of $x_j$. The product $x_{1,i_1} x_{2,i_2} \cdots x_{k,i_k}$ is $k$-linear in $x_1, \dots, x_k$, so it gives a linear form $L_w$ on $T^k(M)$. It takes the value $1$ on $e_{i_1} \otimes \dots \otimes e_{i_k}$ and $0$ on the tensors of the other sequences. If a combination of these tensors is $0$, apply each $L_w$ to see that each coefficient is $0$.
:::

For $k = 2$ this is part 2 of @thm:tnsm-free. For $M = R^2$ with the basis $x, y$, the basis of $T^2(R^2)$ is $x \otimes x$, $x \otimes y$, $y \otimes x$ and $y \otimes y$. We read these tensors as the words $xx$, $xy$, $yx$ and $yy$.

## The algebra of all tensor powers

::: definition def:talg-tensor-algebra (Tensor algebra)
Let $M$ be a module. The **tensor algebra** of $M$ is the direct sum
$$ T(M) = \bigoplus_{k \geq 0} T^k(M) = R \oplus M \oplus (M \otimes M) \oplus \dots , $$
with the product that writes one tensor after the other:
$$ (x_1 \otimes \dots \otimes x_p) \cdot (y_1 \otimes \dots \otimes y_q) = x_1 \otimes \dots \otimes x_p \otimes y_1 \otimes \dots \otimes y_q . $$ {#eq:talg-concatenate}
The elements of $T^k(M)$ are homogeneous of degree $k$.
:::

The product is well defined. Fix $y_1, \dots, y_q$. The right side of @eq:talg-concatenate is $p$-linear in the $x_i$, so it gives a linear map $T^p(M) \to T^{p+q}(M)$. This map is $q$-linear in the $y_j$, so it gives a bilinear product $T^p(M) \times T^q(M) \to T^{p+q}(M)$. Extend it to $T(M)$ by bilinearity. Both $(uv)w$ and $u(vw)$ are the concatenation of three tensors when $u$, $v$ and $w$ are pure. Pure tensors generate $T(M)$, so the product is associative. The element $1 \in T^0(M) = R$ is an identity. So $T(M)$ is an $R$-algebra in the sense of @def:tnsm-algebra, and $T^p(M) \, T^q(M) \subseteq T^{p+q}(M)$.

For $M = R$ with the basis $x$, the word of length $k$ is $x^k$, and $T(R)$ is the polynomial ring $R[x]$. For $M = R^2$ the product is not commutative: $x \cdot y = xy$ and $y \cdot x = yx$ are different elements of the basis of $T^2(R^2)$. @fig:talg-opening shows the words of length at most $3$.

## Free algebras

Words in letters make sense for each set of letters.

::: definition def:talg-free-algebra (Free algebra)
Let $X$ be a set. The **free algebra** $R\langle X \rangle$ is the free $R$-module with a basis of all words $x_1 x_2 \cdots x_k$ in letters $x_i \in X$, with $k \geq 0$. The empty word is $1$. The product of two words writes them one after the other, and it extends to $R\langle X \rangle$ by bilinearity. For $X = \{x_1, \dots, x_n\}$ we write $R\langle x_1, \dots, x_n \rangle$.
:::

By @lem:talg-words, the map $e_{i_1} \otimes \dots \otimes e_{i_k} \mapsto x_{i_1} \cdots x_{i_k}$ is an isomorphism of modules $T(R^n) \to R\langle x_1, \dots, x_n \rangle$. Both products write words one after the other, so it is an isomorphism of algebras. @fig:talg-words shows the words in two letters as the nodes of a tree.

::: figure fig:talg-words {fig=a6-talg-words width=0.9}
The words in the letters $x$ and $y$ as a tree. The root is the empty word $1$, and each word $w$ has the two children $wx$ and $wy$. Level $k$ holds the $2^k$ words of length $k$, the basis of the degree $k$ part of $R\langle x, y \rangle$. The path to $xyx$ is marked.
:::

## The universal property

A linear map out of $M$ into an algebra extends in one way to the tensor algebra.

::: theorem thm:talg-universal (The universal property of the tensor algebra)
Let $M$ be a module, $A$ an $R$-algebra, and $f: M \to A$ a linear map. There is exactly one homomorphism of $R$-algebras $F: T(M) \to A$ with $F(x) = f(x)$ for each $x \in M$. It is
$$ F(x_1 \otimes \dots \otimes x_k) = f(x_1) f(x_2) \cdots f(x_k) . $$
:::

::: proof
The product $f(x_1) \cdots f(x_k)$ is $k$-linear in the $x_i$, since the product of $A$ is bilinear. So it gives a linear map $F_k: T^k(M) \to A$. Put $F_0(r) = r \cdot 1$ and $F = \sum_k F_k$. For pure tensors $u$ of degree $p$ and $v$ of degree $q$, $F(uv) = F(u)F(v)$, since both sides are the product of $p + q$ values of $f$ in order. Both sides are bilinear in $u$ and $v$, so $F(uv) = F(u)F(v)$ for all $u$ and $v$, and $F(1) = 1$. So $F$ is a homomorphism of algebras.

Each pure tensor $x_1 \otimes \dots \otimes x_k$ is the product $x_1 x_2 \cdots x_k$ in $T(M)$. So $M$ generates $T(M)$ as an algebra, and a homomorphism is fixed by its values on $M$.
:::

For the free algebra, the theorem says that we may send the letters $x_i$ to any elements $a_i$ of any $R$-algebra. The $a_i$ need not commute. Compare @prop:pring-universal, where the target must be commutative.

::: example ex:talg-matrix-units (Two letters as matrices)
Send $x \mapsto E_{12}$ and $y \mapsto E_{21}$ in $M_2(\mathbb{Z})$. This gives a homomorphism $F: \mathbb{Z}\langle x, y \rangle \to M_2(\mathbb{Z})$. Then $F(xy) = E_{12}E_{21} = E_{11}$ and $F(yx) = E_{22}$, so $F(xy - yx) = \operatorname{diag}(1, -1)$. Also $F(x^2) = 0$ and $F(xyx) = E_{11}E_{12} = E_{12}$. The four values $F(xy)$, $F(x)$, $F(y)$ and $F(yx)$ are the matrix units, so $F$ is onto. It is not injective, since $x^2 \neq 0$.
:::

::: check chk:talg-tensor-algebra
1. Expand $(x + y)^2$ and $(x + y)^3$ in $\mathbb{Z}\langle x, y \rangle$. How many words appear in $(x + y)^3$?
2. Find the ranks of $T^3(\mathbb{Z}^3)$ and of $T^0(\mathbb{Z}^3) \oplus \dots \oplus T^3(\mathbb{Z}^3)$.
3. In @ex:talg-matrix-units, find $F(yxy)$ and $F((xy)^5)$.
:::
