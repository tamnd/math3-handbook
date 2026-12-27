---
title: Two groups with one algebra
---

Let $G$ be a finite group and $K$ a field. The [[group-algebra|group algebra]] $K[G]$ has the elements of $G$ as a basis and the product of $G$ (@def:lmod-group-algebra). Does $K[G]$ know the group $G$?

## One algebra

Take $K = \mathbb{C}$ and $G = \mathbb{Z}/4$, written with a generator $g$ and the elements $1, g, g^2, g^3$. A homomorphism from $\mathbb{Z}/4$ to $\mathbb{C}^\times$ sends $g$ to one of the four numbers $i^k$, for $k = 0, 1, 2, 3$. It extends to a homomorphism of algebras $\mathbb{C}[\mathbb{Z}/4] \to \mathbb{C}$. All four together give
$$ F \colon \mathbb{C}[\mathbb{Z}/4] \to \mathbb{C}^4 , \qquad F(g^j) = (1, \, i^j, \, i^{2j}, \, i^{3j}) . $$
The matrix of $F$ has the entries $i^{jk}$, a Vandermonde matrix for four different numbers. So $F$ is an isomorphism of algebras.

The second group $\mathbb{Z}/2 \times \mathbb{Z}/2$ has the generators $a$ and $b$ and the elements $1, a, b, ab$. A homomorphism to $\mathbb{C}^\times$ is a choice of two signs, and there are again four. They give
$$ F' \colon \mathbb{C}[\mathbb{Z}/2 \times \mathbb{Z}/2] \to \mathbb{C}^4 , \qquad F'(a) = (1, -1, 1, -1) , \quad F'(b) = (1, 1, -1, -1) . $$
The vectors $F'(1)$, $F'(a)$, $F'(b)$ and $F'(ab) = (1, -1, -1, 1)$ are orthogonal to each other, so $F'$ is an isomorphism too. Hence
$$ \mathbb{C}[\mathbb{Z}/4] \cong \mathbb{C}^4 \cong \mathbb{C}[\mathbb{Z}/2 \times \mathbb{Z}/2] $$
as algebras. The groups are not isomorphic, since only $\mathbb{Z}/4$ has an element of order 4.

## A map that sees the group

The group was the basis, and the isomorphism has mixed the basis vectors. So we record the basis by a linear map. Let
$$ \Delta \colon K[G] \to K[G] \otimes K[G] , \qquad \Delta(g) = g \otimes g \quad \text{for } g \in G . $$ {#eq:hpfm-group-coproduct}
On a general element we get $\Delta\bigl( \sum_g c_g g \bigr) = \sum_g c_g \, g \otimes g$. This is not $x \otimes x$ for most $x$. The next example shows for which $x$ it is.

::: example ex:hpfm-two-groups (The group inside the algebra)
Let $x = c_0 1 + c_1 g + c_2 g^2 + c_3 g^3$ in $\mathbb{C}[\mathbb{Z}/4]$, with $x \neq 0$ and $\Delta(x) = x \otimes x$. Then
$$ \sum_j c_j \, g^j \otimes g^j = \sum_{j, k} c_j c_k \, g^j \otimes g^k . $$
The 16 vectors $g^j \otimes g^k$ are a basis. Compare the coefficients. For $j \neq k$ we get $c_j c_k = 0$, so at most one $c_j$ is not zero. For $j = k$ we get $c_j^2 = c_j$, so this $c_j$ is 1. Hence $x$ is one of $1, g, g^2, g^3$.

The same argument in $\mathbb{C}[\mathbb{Z}/2 \times \mathbb{Z}/2]$ gives the four elements $1, a, b, ab$. In both cases the solutions of $\Delta(x) = x \otimes x$ with $x \neq 0$ are the group, with its product.
:::

So the pair of the algebra and $\Delta$ knows the group. No isomorphism between the two algebras respects $\Delta$. If one did, then it would send solutions to solutions, and the two groups would be isomorphic.

What kind of map is $\Delta$? Three facts are visible in @eq:hpfm-group-coproduct. If we apply $\Delta$ again to the left or to the right factor, we get $g \otimes g \otimes g$ both times. If we then send one factor to 1, we are back at $g$. And $\Delta(gh) = \Delta(g) \Delta(h)$. The first two facts are the laws of a monoid turned upside down, and the third one says that $\Delta$ is a map of algebras. The next three sections make this precise, first for the product, then for the coproduct, then for both. @sec:hpfm-antipode adds the inverse $g \mapsto g^{-1}$.
