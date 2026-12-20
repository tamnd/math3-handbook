---
title: The Brauer group
---

Each central simple algebra is $M_n(D)$ for a central division algebra $D$, and the tensor product of two central simple algebras is central simple. If we forget the size $n$, the tensor product becomes a group law on the division algebras. This group is the Brauer group of $k$.

## Brauer equivalence

For an algebra $A$, the matrix ring $M_m(A)$ is isomorphic to $A \otimes M_m(k)$, by $a \otimes E_{rs} \mapsto aE_{rs}$, the matrix with $a$ at the place $(r, s)$. Block matrices give $M_m(M_r(D)) \cong M_{mr}(D)$.

::: definition def:csa-brauer-equivalence (Brauer equivalence)
Two central simple algebras $A$ and $B$ over $k$ are **Brauer equivalent** when $M_m(A) \cong M_n(B)$ for some $m, n \geq 1$. We write $[A]$ for the class of $A$.
:::

Let $A \cong M_r(D)$ and $B \cong M_s(D')$ with division algebras $D$ and $D'$. If $M_m(A) \cong M_n(B)$, then $M_{mr}(D) \cong M_{ns}(D')$, and $D \cong D'$ by the uniqueness in @thm:artw-wedderburn. Conversely, if $D \cong D'$, then $M_s(A) \cong M_{rs}(D) \cong M_r(B)$. So $A$ and $B$ are Brauer equivalent exactly when they have isomorphic division algebras. This shows that Brauer equivalence is an equivalence relation, and that each class contains exactly one division algebra up to isomorphism. For example, $[M_n(k)] = [k]$ and $[M_n(\mathbb{H})] = [\mathbb{H}]$.

::: theorem thm:csa-brauer-group (The Brauer group)
The classes of central simple algebras over $k$ form an abelian group $\operatorname{Br}(k)$ with
$$ [A][B] = [A \otimes B], \qquad 1 = [k], \qquad [A]^{-1} = [A^{\mathrm{op}}] . $$
:::

We call $\operatorname{Br}(k)$ the **Brauer group** of $k$, after Brauer's paper of 1929 [@brauer1929].

::: proof
The algebra $A \otimes B$ is central simple by @thm:csa-tensor. The product is well defined: if $M_m(A) \cong M_{m'}(A')$, then
$$ M_m(A \otimes B) \cong M_m(k) \otimes A \otimes B \cong M_m(A) \otimes B \cong M_{m'}(A') \otimes B \cong M_{m'}(A' \otimes B) , $$
and in the same way for $B$. The maps $(a \otimes b) \otimes c \mapsto a \otimes (b \otimes c)$, $a \otimes b \mapsto b \otimes a$ and $a \otimes 1 \mapsto a$ are isomorphisms of algebras, by @lem:csa-commuting. So the product is associative and commutative, and $[k]$ is the identity. By @prop:csa-opposite, $[A][A^{\mathrm{op}}] = [M_N(k)] = [k]$.
:::

The Brauer group is a set of isomorphism classes of division algebras with a group law. @fig:csa-brauer shows the algebras of two classes over $\mathbb{R}$.

**Algebraically closed fields.** If $k$ is algebraically closed, the proof of @cor:artw-closed shows that $k$ is the only division algebra over $k$. So $\operatorname{Br}(k) = 0$. For example $\operatorname{Br}(\mathbb{C}) = 0$.

**Quaternion algebras.** In $(a, b)_k$ the conjugation $x \mapsto \bar x$ is an isomorphism $(a, b)_k \to (a, b)_k^{\mathrm{op}}$, by @prop:csa-quaternion-norm. So $[(a, b)_k]^{-1} = [(a, b)_k]$, and each quaternion algebra has order $1$ or $2$ in $\operatorname{Br}(k)$. Its order is $1$ exactly when $(a, b)_k \cong M_2(k)$.

## Frobenius's theorem

The real division algebras are known. In the next theorem $D$ need not be central over $\mathbb{R}$, but $\mathbb{R}$ lies in its center, as in each $\mathbb{R}$-algebra.

::: theorem thm:csa-frobenius (Frobenius's theorem)
Each division algebra over $\mathbb{R}$ is isomorphic to $\mathbb{R}$, $\mathbb{C}$ or $\mathbb{H}$.
:::

Chapter 11 stated this theorem in @sec:artw-artin-wedderburn. Frobenius proved it in 1878 [@frobenius1878]. The proof below finds the pure quaternions inside $D$.

::: proof
**Each element is real or has degree $2$.** Let $x \in D$. The ring $\mathbb{R}[x]$ is commutative, has no zero divisors and has finite dimension, so it is a field, as in the proof of @cor:artw-closed. So the minimal polynomial of $x$ over $\mathbb{R}$ is irreducible. By the [[fundamental-theorem-of-algebra|fundamental theorem of algebra]], it has degree $1$ or $2$ (@sec:irrt-eisenstein).

**The set $V$.** Let $V = \{ x \in D : x^2 \in \mathbb{R} \text{ and } x^2 \leq 0 \}$. If $x \notin \mathbb{R}$, its minimal polynomial is $t^2 + \beta t + \gamma$ with $\beta^2 < 4\gamma$. Then $y = x + \beta/2$ has $y^2 = \beta^2/4 - \gamma < 0$, so $y \in V$. Also $\mathbb{R} \cap V = 0$. So $D = \mathbb{R} \oplus V$ as sets, once we know that $V$ is a subspace.

**$V$ is a subspace.** It is closed under real multiples. Let $x, y \in V$ be linearly independent. Then $1, x, y$ are linearly independent. Indeed, if $y = \alpha + \beta x$ with $\beta \neq 0$, then $y^2 = \alpha^2 + 2\alpha\beta x + \beta^2 x^2$ forces $\alpha = 0$, against the choice of $y$. Now $x + y \notin \mathbb{R}$ and $x - y \notin \mathbb{R}$, so $(x + y)^2 = p(x + y) + q$ and $(x - y)^2 = r(x - y) + s$ with $p, q, r, s \in \mathbb{R}$. The sum of the two left sides is $2x^2 + 2y^2 \in \mathbb{R}$. So $(p + r)x + (p - r)y \in \mathbb{R}$, which gives $p = r = 0$. Then $(x + y)^2 = q$. If $q \geq 0$, then $(x + y - \sqrt q)(x + y + \sqrt q) = 0$, so $x + y = \pm\sqrt q \in \mathbb{R}$, which is false. So $q < 0$ and $x + y \in V$.

**An inner product.** For $x, y \in V$, $xy + yx = (x + y)^2 - x^2 - y^2 \in \mathbb{R}$. So $\langle x, y \rangle = -\frac{1}{2}(xy + yx)$ is a symmetric bilinear form on $V$, and $\langle x, x \rangle = -x^2 > 0$ for $x \neq 0$. Orthogonal elements of $V$ anticommute.

**The three cases.** If $V = 0$, then $D = \mathbb{R}$. If $\dim V = 1$, then $V = \mathbb{R}i$ with $i^2 = -1$, and $D \cong \mathbb{C}$. Let $\dim V \geq 2$, and take orthonormal $i, j \in V$. Then $i^2 = j^2 = -1$ and $ji = -ij$, so @lem:csa-quaternion-maps gives a homomorphism $\mathbb{H} = (-1, -1)_{\mathbb{R}} \to D$. It is injective, since $\mathbb{H}$ is simple. Its image has the basis $1, i, j, ij$, with $ij \in V$ orthogonal to $i$ and $j$. Suppose some $e \in V$ with $e \neq 0$ is orthogonal to $i$, $j$ and $ij$. Then $e$ anticommutes with $i$ and $j$, so $e(ij) = -iej = (ij)e$. It also anticommutes with $ij$, so $2e(ij) = 0$ and $e = 0$. So $V$ has the basis $i, j, ij$, and $D \cong \mathbb{H}$.
:::

## The Brauer group of the real numbers

By @thm:csa-frobenius, the central division algebras over $\mathbb{R}$ are $\mathbb{R}$ and $\mathbb{H}$. The field $\mathbb{C}$ is not central over $\mathbb{R}$. So $\operatorname{Br}(\mathbb{R})$ has two elements, $[\mathbb{R}]$ and $[\mathbb{H}]$, and
$$ \operatorname{Br}(\mathbb{R}) \cong \mathbb{Z}/2 . $$ {#eq:csa-br-r}
The relation $[\mathbb{H}]^2 = 1$ says that $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{H} \cong M_4(\mathbb{R})$. @sec:csa-central-simple gave the map $p \otimes q \mapsto (x \mapsto px\bar q)$. In the basis $1, i, j, ij$ of $\mathbb{H}$, the elements $i \otimes 1$ and $1 \otimes j$ go to
$$ L = \begin{bmatrix} 0 & -1 & 0 & 0 \\ 1 & 0 & 0 & 0 \\ 0 & 0 & 0 & -1 \\ 0 & 0 & 1 & 0 \end{bmatrix}, \qquad T = \begin{bmatrix} 0 & 0 & 1 & 0 \\ 0 & 0 & 0 & 1 \\ -1 & 0 & 0 & 0 \\ 0 & -1 & 0 & 0 \end{bmatrix} . $$
The columns of $L$ are the images of the basis under $x \mapsto ix$: $1 \mapsto i$, $i \mapsto -1$, $j \mapsto ij$ and $ij \mapsto -j$. The columns of $T$ come from $x \mapsto x\bar j = -xj$: $1 \mapsto -j$, $i \mapsto -ij$, $j \mapsto 1$ and $ij \mapsto i$. Then $L^2 = T^2 = -I$ and $LT = TL$. A real $4 \times 4$ matrix is a combination of the $16$ products of $1, L, L', LL'$ with $1, T, T', TT'$, where $L'$ and $T'$ come from $j \otimes 1$ and $1 \otimes i$.

::: figure fig:csa-brauer {fig=a6-csa-brauer width=0.95}
The central simple algebras over $\mathbb{R}$ up to isomorphism, in two rows. The class $[\mathbb{R}]$ holds $M_n(\mathbb{R})$ of dimension $n^2$, and the class $[\mathbb{H}]$ holds $M_n(\mathbb{H})$ of dimension $4n^2$. The tensor product adds the classes in $\mathbb{Z}/2$: $\mathbb{H} \otimes \mathbb{H} \cong M_4(\mathbb{R})$.
:::

So a real central simple algebra is $M_n(\mathbb{R})$ or $M_n(\mathbb{H})$. Each real quaternion algebra $(a, b)_{\mathbb{R}}$ is $\mathbb{H}$ when $a < 0$ and $b < 0$, and $M_2(\mathbb{R})$ otherwise (@exr:csa-real-quaternions).

::: check chk:csa-brauer
1. Which class in $\operatorname{Br}(\mathbb{R})$ holds $\mathbb{H} \otimes \mathbb{H} \otimes \mathbb{H}$, and what is its dimension?
2. Why is $\mathbb{C}$ not in $\operatorname{Br}(\mathbb{R})$?
3. Is $M_2(\mathbb{H}) \cong M_4(\mathbb{R})$?
:::
