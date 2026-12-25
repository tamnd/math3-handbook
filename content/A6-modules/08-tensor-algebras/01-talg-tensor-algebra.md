---
title: The tensor algebra
---

## Tensor powers

In this chapter $R$ is a commutative ring, and a module is an $R$-module. A map $f: M^k \to N$ is $k$-linear when it is linear in each variable. The tensor power $T^k(M) = M \otimes \dots \otimes M$, with $k$ factors, is built as in @def:tnsm-tensor-product, from the free module on $M^k$. Each $k$-linear map $f$ gives exactly one linear map $L: T^k(M) \to N$ with $L(x_1 \otimes \dots \otimes x_k) = f(x_1, \dots, x_k)$. We put $T^0(M) = R$ and $T^1(M) = M$. The pure tensors $x_1 \otimes \dots \otimes x_k$ generate $T^k(M)$.

::: lemma lem:talg-words (Tensor powers of a free module)
Let $M$ be free with the basis $e_1, \dots, e_n$. Then $T^k(M)$ is free with the basis of the $n^k$ tensors $e_{i_1} \otimes \dots \otimes e_{i_k}$, one for each sequence $(i_1, \dots, i_k)$ of numbers in $\{1, \dots, n\}$.
:::

::: proof
Expand by $k$-linearity: these tensors generate. For a sequence $w = (i_1, \dots, i_k)$, let $x_{j,i}$ be coordinate $i$ of $x_j$. The product $x_{1,i_1} \cdots x_{k,i_k}$ is $k$-linear. So it gives a linear form $L_w$ on $T^k(M)$ that is $1$ on the tensor of $w$ and $0$ on the others. Apply each $L_w$ to a relation to see that its coefficients are $0$.
:::

::: lean lem:talg-words
:::

For $M = R^2$ with the basis $x, y$, we read the basis $x \otimes x$, $x \otimes y$, $y \otimes x$, $y \otimes y$ of $T^2(R^2)$ as the words $xx$, $xy$, $yx$, $yy$.

## The algebra of all tensor powers

::: definition def:talg-tensor-algebra (Tensor algebra)
Let $M$ be a module. The **tensor algebra** of $M$ is the direct sum
$$ T(M) = \bigoplus_{k \geq 0} T^k(M) = R \oplus M \oplus (M \otimes M) \oplus \dots , $$
with the product that writes one tensor after the other:
$$ (x_1 \otimes \dots \otimes x_p) \cdot (y_1 \otimes \dots \otimes y_q) = x_1 \otimes \dots \otimes x_p \otimes y_1 \otimes \dots \otimes y_q . $$ {#eq:talg-concatenate}
The elements of $T^k(M)$ are homogeneous of degree $k$.
:::

::: lean def:talg-tensor-algebra
:::

The right side of @eq:talg-concatenate is $p$-linear in the $x_i$ and $q$-linear in the $y_j$, so the universal property gives a bilinear product $T^p(M) \times T^q(M) \to T^{p+q}(M)$. On pure tensors $(uv)w$ and $u(vw)$ are the same concatenation, so the product is associative, with the identity $1 \in R$. So $T(M)$ is an $R$-algebra (@def:tnsm-algebra). For $M = R$, $T(R) = R[x]$. For $M = R^2$, $xy \neq yx$, so $T(R^2)$ is not commutative.

## Free algebras

Words in letters make sense for each set of letters.

::: definition def:talg-free-algebra (Free algebra)
Let $X$ be a set. The **free algebra** $R\langle X \rangle$ is the free $R$-module with a basis of all words $x_1 x_2 \cdots x_k$ in letters $x_i \in X$, with $k \geq 0$. The empty word is $1$. The product of two words writes them one after the other, and it extends to $R\langle X \rangle$ by bilinearity. For $X = \{x_1, \dots, x_n\}$ we write $R\langle x_1, \dots, x_n \rangle$.
:::

::: lean def:talg-free-algebra
:::

By @lem:talg-words, $e_{i_1} \otimes \dots \otimes e_{i_k} \mapsto x_{i_1} \cdots x_{i_k}$ is an isomorphism of algebras $T(R^n) \to R\langle x_1, \dots, x_n \rangle$ (@fig:talg-words).

::: figure fig:talg-words {fig=a6-talg-words width=0.9}
The words in $x$ and $y$ as a tree: each word $w$ has the children $wx$ and $wy$. The path to $xyx$ is marked.
:::

## The universal property

::: theorem thm:talg-universal (The universal property of the tensor algebra)
Let $M$ be a module, $A$ an $R$-algebra, and $f: M \to A$ a linear map. There is exactly one homomorphism of $R$-algebras $F: T(M) \to A$ with $F(x) = f(x)$ for each $x \in M$. It is
$$ F(x_1 \otimes \dots \otimes x_k) = f(x_1) f(x_2) \cdots f(x_k) . $$
:::

::: proof
The product $f(x_1) \cdots f(x_k)$ is $k$-linear, so it gives a linear map $F_k: T^k(M) \to A$. Put $F_0(r) = r \cdot 1$ and $F = \sum_k F_k$. On pure tensors $F(uv) = F(u)F(v)$, since both sides are the same product of values of $f$. Both sides are bilinear, so this holds for all $u, v$. Uniqueness: $M$ generates $T(M)$ as an algebra, since $x_1 \otimes \dots \otimes x_k = x_1 \cdots x_k$.
:::

::: lean thm:talg-universal
:::

So we may send the letters of a free algebra to any elements of any $R$-algebra, which need not commute. Compare @prop:pring-universal.

::: example ex:talg-matrix-units (Two letters as matrices)
Send $x \mapsto E_{12}$ and $y \mapsto E_{21}$ in $M_2(\mathbb{Z})$. This gives $F: \mathbb{Z}\langle x, y \rangle \to M_2(\mathbb{Z})$ with $F(xy) = E_{11}$, $F(yx) = E_{22}$ and $F(xyx) = E_{12}$. The values $F(xy)$, $F(x)$, $F(y)$, $F(yx)$ are the matrix units, so $F$ is onto. It is not injective, since $F(x^2) = 0$.
:::

::: check chk:talg-tensor-algebra
1. Expand $(x + y)^2$ and $(x + y)^3$ in $\mathbb{Z}\langle x, y \rangle$. How many words appear in $(x + y)^3$?
2. Find the ranks of $T^3(\mathbb{Z}^3)$ and of $T^0(\mathbb{Z}^3) \oplus \dots \oplus T^3(\mathbb{Z}^3)$.
3. In @ex:talg-matrix-units, find $F(yxy)$ and $F((xy)^5)$.
:::
