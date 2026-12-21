---
title: Lie algebras of dimension three
---

Chapter 1 found the two Lie algebras of dimension $2$: the abelian one and the algebra with $[x, y] = y$. Both are solvable. In dimension $3$ over $\mathbb{C}$ the theorems of this chapter sort all Lie algebras by the dimension of $[L, L]$ (@fig:nsol-dim-three). In the list, brackets of basis vectors that are not given are $0$, apart from the rule $[u, v] = -[v, u]$.

::: proposition prop:nsol-dim-three (The Lie algebras of dimension three)
Let $L$ be a Lie algebra of dimension $3$ over $\mathbb{C}$. Then $L$ is isomorphic to exactly one of the following algebras, each with a basis $x, y, z$.

1. $\dim [L, L] = 0$: the abelian algebra.
2. $\dim [L, L] = 1$ and $[L, L] \subseteq Z(L)$: the Heisenberg algebra, with $[x, y] = z$.
3. $\dim [L, L] = 1$ and $[L, L] \not\subseteq Z(L)$: the algebra with $[x, y] = y$, plus the central line $\mathbb{C}z$.
4. $\dim [L, L] = 2$: either the algebra $L_\mu$ with $[x, y] = y$ and $[x, z] = \mu z$, for some $\mu \ne 0$, or the algebra with $[x, y] = y$ and $[x, z] = y + z$. Here $L_\mu$ is isomorphic to $L_\nu$ exactly when $\nu = \mu$ or $\nu = 1/\mu$.
5. $\dim [L, L] = 3$: the algebra $\mathfrak{sl}_2$.
:::

::: figure fig:nsol-dim-three {fig=a9-nsol-dim-three width=0.95}
The Lie algebras of dimension $3$ over $\mathbb{C}$ in five columns, by the dimension $0$, $1$, $2$ or $3$ of $[L, L]$, with the column for dimension $1$ split in two. Each box gives the nonzero brackets of a basis $x, y, z$. The column for dimension $2$ holds the family $L_\mu$, one algebra for each pair $\{\mu, 1/\mu\}$, and the algebra with a Jordan block.
:::

::: proof
Each algebra exists. Chapter 1 gives the abelian algebra, $\mathfrak{sl}_2$ and the Heisenberg algebra $\mathfrak{n}_3$. The algebra of item 3 is the span of $E_{11}, E_{12}, E_{33}$ in $\mathfrak{gl}_3$. For item 4, let $\varphi$ be an invertible $2 \times 2$ matrix, and in $\mathfrak{gl}_3$ let $x$ be the block matrix with $\varphi$ in the top left corner and $0$ elsewhere. Then $[x, E_{13}]$ and $[x, E_{23}]$ are the columns $\varphi e_1$ and $\varphi e_2$ placed in column $3$. With $\varphi = \operatorname{diag}(1, \mu)$ this gives $L_\mu$, and with $\varphi = \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ the last algebra. Each is a subalgebra of $\mathfrak{gl}_3$, so the Jacobi identity holds. An isomorphism maps $[L, L]$ onto $[L, L]$ and $Z(L)$ onto $Z(L)$, so algebras in different items are not isomorphic.

Item 2 and item 3. Let $[L, L] = \mathbb{C}z$. If $z$ is central, extend it to a basis $x, y, z$. Then $[x, y] = cz$ with $c \ne 0$, since otherwise all brackets vanish. Replacing $z$ by $cz$ gives the Heisenberg algebra. If $[L, L] = \mathbb{C}y$ with $y$ not central, choose $x$ with $[x, y] \ne 0$. Then $[x, y] = ay$ with $a \ne 0$, and we replace $x$ by $x/a$, so that $[x, y] = y$. Extend to a basis $x, y, w$, with $[x, w] = by$ and $[y, w] = cy$. Then $z = w + cx - by$ has $[x, z] = by - by = 0$ and $[y, z] = cy + c[y, x] = cy - cy = 0$. So $z$ is central.

Item 4. Let $D = [L, L]$ have dimension $2$. Both Lie algebras of dimension $2$ are solvable, and $L/D$ is abelian, so $L$ is solvable by @prop:nsol-solvable-closed. By @cor:nsol-derived-nilpotent, $D$ is nilpotent. The algebra with $[x, y] = y$ is not nilpotent, since its lower central series stays at $\mathbb{C}y$. So $D$ is abelian. Choose $x \notin D$. Then $L = \mathbb{C}x + D$, and $[L, L]$ is spanned by $[x, D]$ and $[D, D] = 0$. So $\varphi = \operatorname{ad} x|_D$ maps $D$ onto $D$ and is invertible. Another choice $x' = sx + d$ with $s \ne 0$ and $d \in D$ gives $\operatorname{ad} x'|_D = s\varphi$, since $D$ is abelian. By the Jordan form (A2, Chapter 6), some basis $y, z$ of $D$ gives $\varphi$ the matrix $\operatorname{diag}(\alpha, \beta)$ or a single Jordan block with eigenvalue $\alpha$, where $\alpha \ne 0$. Replacing $x$ by $x/\alpha$ gives $L_\mu$ with $\mu = \beta/\alpha$. In the Jordan case, replacing $x$ by $x/\alpha$ and $z$ by $\alpha z$ gives the last algebra. Now let $\theta \colon L_\mu \to L_\nu$ be an isomorphism. It maps $D$ onto $D$ and $x$ to some $sx + d$, so $s\varphi_\nu$ and $\varphi_\mu$ are conjugate. Their eigenvalues agree: $\{s, s\nu\} = \{1, \mu\}$. So $s = 1$ and $\nu = \mu$, or $s = \mu$ and $\nu = 1/\mu$. Conversely, in $L_\mu$ the basis $x/\mu, z, y$ has the brackets of $L_{1/\mu}$. The Jordan block stays a Jordan block under conjugation and scaling, so the last algebra is not any $L_\mu$.

Item 5. Let $[L, L] = L$. Then $L^1 = L$, so $L$ is not nilpotent, and by @thm:nsol-engel some $x \in L$ has $\operatorname{ad} x$ not nilpotent. Every $\operatorname{ad} u$ has trace $0$, since $\operatorname{ad}[a, b] = [\operatorname{ad} a, \operatorname{ad} b]$ has trace $0$ and the brackets span $L$. Also $\operatorname{ad} x(x) = 0$, so the eigenvalues of $\operatorname{ad} x$ are $0, \alpha, \beta$ with $\alpha + \beta = 0$. If $\alpha = 0$, all eigenvalues are $0$, and $\operatorname{ad} x$ is nilpotent by the Cayley-Hamilton theorem. So $\alpha \ne 0$, and the three eigenvalues $0, \alpha, -\alpha$ are distinct. Take eigenvectors $x, y, z$, with $[x, y] = \alpha y$ and $[x, z] = -\alpha z$. By the Jacobi identity

$$
[x, [y, z]] = [[x, y], z] + [y, [x, z]] = \alpha[y, z] - \alpha[y, z] = 0,
$$

so $[y, z] \in \mathbb{C}x$, the kernel of $\operatorname{ad} x$. Write $[y, z] = cx$. Here $c \ne 0$, since otherwise $[L, L]$ lies in the span of $y$ and $z$. Put $h = 2x/\alpha$, $e = y$ and $f = 2z/(c\alpha)$. Then $[h, e] = 2e$, $[h, f] = -2f$ and $[e, f] = 2cx/(c\alpha) = h$, the brackets of $\mathfrak{sl}_2$.
:::

So $\mathfrak{sl}_2$ is the only Lie algebra of dimension $3$ over $\mathbb{C}$ that is not solvable. The proof of item 5 used Engel's theorem to find $x$, and the proof of item 4 used Lie's theorem through @cor:nsol-derived-nilpotent.

::: example ex:nsol-dim-three-examples (Finding an algebra in the list)
1. The algebra $\mathfrak{b}_2$ has $[\mathfrak{b}_2, \mathfrak{b}_2] = \mathbb{C}E_{12}$, and $E_{12}$ is not central. So it is in item 3. The proof finds $x = E_{11}$, $y = E_{12}$, and the central element $z = E_{11} + E_{22}$.
2. Let $L$ have basis $J, P, Q$ with $[J, P] = Q$, $[J, Q] = -P$ and $[P, Q] = 0$, the motions of the plane, made complex. Here $D = [L, L]$ is the span of $P$ and $Q$, and $\operatorname{ad} J|_D$ has the matrix $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, with eigenvalues $i$ and $-i$. Replacing $J$ by $J/i$ gives the eigenvalues $1$ and $-1$. So $L \cong L_{-1}$, with $y = P - iQ$ and $z = P + iQ$.
:::

The Go tests realize each algebra of the list as above, with $\mu = 3$, and check the dimensions of $[L, L]$ and $Z(L)$ that tell the items apart.

::: check chk:nsol-low-dimension
1. In which item of @prop:nsol-dim-three is $L_1$? What is $\operatorname{ad} x$ on $D$ there?
2. Find $Z(L)$ for the algebra $L_\mu$.
3. Which algebras of the list are nilpotent?
:::
