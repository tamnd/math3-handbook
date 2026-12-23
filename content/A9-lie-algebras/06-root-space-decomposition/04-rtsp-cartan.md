---
title: Cartan subalgebras
---

For $\mathfrak{sl}_3$ the space $L_0$ was $H$ itself. For the line of $\operatorname{diag}(1, 1, -2)$ it was larger. This section shows that $L_0 = H$ as soon as $H$ is a maximal toral subalgebra.

## The centralizer of a maximal toral subalgebra

For a subset $K$ of a Lie algebra $L$ we write $C_L(K)$ for the set of the $x \in L$ with $[x, y] = 0$ for all $y \in K$. This is the centralizer[centralizer]{.idx} of $K$. It is a subalgebra by the Jacobi identity: $[[x, x'], y] = [x, [x', y]] - [x', [x, y]] = 0$. For a toral subalgebra $H$ we have $C_L(H) = L_0$.

::: theorem thm:rtsp-centralizer (The centralizer of a maximal toral subalgebra)
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $H$ be a maximal toral subalgebra of $L$. Then $C_L(H) = H$.
:::

::: proof
Let $C = C_L(H)$. By @prop:rtsp-toral-abelian, $H \subseteq C$. We prove $C \subseteq H$ in six steps.

*Step 1. If $x \in C$, then $x_s \in C$ and $x_n \in C$.* Let $h \in H$. From $[x, h] = 0$ the abstract Jordan decomposition gives $[x_s, h] = [x_n, h] = 0$ (@thm:ssla-abstract-jordan).

*Step 2. If $x \in C$, then $x_s \in H$.* By step 1, $x_s$ commutes with $H$. By @prop:rtsp-commuting-toral, $H + \mathbb{C}x_s$ is a toral subalgebra. It contains $H$, and $H$ is maximal. So $x_s \in H$.

*Step 3. The form $\kappa$ is nondegenerate on $C$.* Since $C = L_0$, this is part 3 of @prop:rtsp-orthogonality.

*Step 4. $C$ is a nilpotent Lie algebra.* Let $x \in C$. Then $x_s \in H$ by step 2, so $x_s$ commutes with $C$, and $\operatorname{ad}_C x = \operatorname{ad}_C x_n$. The operator $\operatorname{ad} x_n$ is nilpotent on $L$, so it is nilpotent on $C$. Thus $\operatorname{ad}_C x$ is nilpotent for every $x \in C$, and $C$ is nilpotent by @thm:nsol-engel.

*Step 5. $C$ is abelian.* By step 4 and @prop:nsol-nilpotent-solvable, $C$ is solvable. So $\operatorname{ad}_L C$ is a solvable subalgebra of $\mathfrak{gl}(L)$. By @cor:nsol-triangular, $L$ has a basis in which $\operatorname{ad} x$ is upper triangular for all $x \in C$. For $y \in [C, C]$ the matrix of $\operatorname{ad} y$ is a sum of commutators of upper triangular matrices, so its diagonal is $0$. Then $\operatorname{ad} x \operatorname{ad} y$ is upper triangular with diagonal $0$, and
$$ \kappa(x, y) = \operatorname{tr}(\operatorname{ad} x \operatorname{ad} y) = 0 \qquad \text{for } x \in C,\ y \in [C, C] . $$
Since $[C, C] \subseteq C$, step 3 gives $[C, C] = 0$.

*Step 6. If $x \in C$, then $x_n = 0$.* By step 1, $x_n \in C$. Let $c \in C$. By step 5, $[x_n, c] = 0$, so $\operatorname{ad} x_n$ and $\operatorname{ad} c$ commute. Since $\operatorname{ad} x_n$ is nilpotent, the product $\operatorname{ad} x_n \operatorname{ad} c$ is nilpotent, and its trace $\kappa(x_n, c)$ is $0$. By step 3, $x_n = 0$.

So for each $x \in C$ we have $x = x_s$, and $x_s \in H$ by step 2.
:::

::: lean thm:rtsp-centralizer
:::

::: corollary cor:rtsp-form-on-h (The form on $H$)
Let $H$ be a maximal toral subalgebra of $L$. The restriction of $\kappa$ to $H$ is nondegenerate. So for each $\lambda \in H^*$ there is exactly one $t_\lambda \in H$ with
$$ \lambda(h) = \kappa(t_\lambda, h) \qquad \text{for all } h \in H, $$ {#eq:rtsp-t-lambda}
and $\lambda \mapsto t_\lambda$ is an isomorphism $H^* \to H$ of vector spaces.
:::

::: proof
By @thm:rtsp-centralizer, $H = L_0$, and $\kappa$ is nondegenerate on $L_0$ (@prop:rtsp-orthogonality). So the linear map $H \to H^*$, $t \mapsto \kappa(t, \,\cdot\,)$, is injective. Both spaces have the same dimension, so it is an isomorphism. Its inverse is $\lambda \mapsto t_\lambda$.
:::

::: lean cor:rtsp-form-on-h
:::

::: example ex:rtsp-t-sl3 (The elements $t_\lambda$ in $\mathfrak{sl}_3$)
By @prop:kill-sl-n, $\kappa(x, y) = 6\operatorname{tr}(xy)$ on $\mathfrak{sl}_3$. Let $\alpha = \varepsilon_1 - \varepsilon_2$ and $t = \tfrac16\operatorname{diag}(1, -1, 0)$. For $h = \operatorname{diag}(h_1, h_2, h_3)$ we get $\kappa(t, h) = h_1 - h_2 = \alpha(h)$. So $t_\alpha = \tfrac16(E_{11} - E_{22})$. For $\lambda = \varepsilon_1$ the matrix $\tfrac16E_{11}$ also gives $\kappa$-values $h_1$, but it has trace $\tfrac16$ and is not in $H$. We subtract a multiple of $I$, which has trace form $0$ with $H$: $t_{\varepsilon_1} = \tfrac16\operatorname{diag}(\tfrac23, -\tfrac13, -\tfrac13) = \tfrac1{18}\operatorname{diag}(2, -1, -1)$.
:::

## A definition without semisimple elements

The definition of a toral subalgebra uses the Jordan decomposition. There is a second description that makes sense in every Lie algebra. For a subalgebra $K \subseteq L$ the normalizer[normalizer]{.idx} is
$$ N_L(K) = \{x \in L : [x, K] \subseteq K\} . $$
It is a subalgebra that contains $K$, and $K$ is an ideal of it.

::: definition def:rtsp-cartan (Cartan subalgebras)
Let $L$ be a Lie algebra of finite dimension over $\mathbb{C}$. A **Cartan subalgebra** of $L$ is a [[nilpotent-lie-algebra|nilpotent]] subalgebra $K$ with $N_L(K) = K$.
:::

::: lean def:rtsp-cartan
:::

::: proposition prop:rtsp-toral-cartan (Maximal toral subalgebras are Cartan subalgebras) {lean="none: needs toral subalgebras, which Mathlib does not have"}
Let $H$ be a maximal toral subalgebra of the semisimple Lie algebra $L$. Then $H$ is a Cartan subalgebra of $L$. So every semisimple Lie algebra over $\mathbb{C}$ has a nonzero Cartan subalgebra.
:::

::: proof
$H$ is abelian, so it is nilpotent. Let $x \in N_L(H)$ and $h \in H$. Then $[h, x] \in H$, and $H$ is abelian, so $(\operatorname{ad} h)^2x = [h, [h, x]] = 0$. The operator $\operatorname{ad} h$ is diagonalizable, so $\ker(\operatorname{ad} h)^2 = \ker \operatorname{ad} h$, and $[h, x] = 0$. This holds for all $h \in H$, so $x \in C_L(H) = H$ by @thm:rtsp-centralizer. The last claim follows with @lem:rtsp-toral-exists.
:::

::: example ex:rtsp-cartan-tests (Three tests)
1. The diagonal matrices of trace $0$ form a Cartan subalgebra of $\mathfrak{sl}_n$ for $n \geq 2$. A matrix $x$ with $[h, x]$ diagonal for all diagonal $h$ has $(h_i - h_j)x_{ij} = 0$ for $i \neq j$ and all such $h$, so $x_{ij} = 0$.
2. In $\mathfrak{sl}_2$ the line $\mathbb{C}e$ is nilpotent, but $[h, e] = 2e$. So its normalizer contains $h$. The normalizer is $\mathbb{C}e \oplus \mathbb{C}h$, since $[f, e] = -h$ is not in $\mathbb{C}e$. So $\mathbb{C}e$ is not a Cartan subalgebra.
3. Let $L$ be the [[heisenberg-lie-algebra|Heisenberg algebra]] with $[p, q] = z$ and $z$ central. $L$ is nilpotent and equals its own normalizer, so $L$ is a Cartan subalgebra of itself. It has no other one. Let $K \neq L$ be a subalgebra. If $z \notin K$, then $[z, K] = 0$ shows that $z \in N_L(K)$. If $z \in K$, then $[L, K] \subseteq \mathbb{C}z \subseteq K$ and $N_L(K) = L$. In both cases $N_L(K) \neq K$.
:::

The third example shows that a Cartan subalgebra need not be abelian in general. In a semisimple algebra every Cartan subalgebra is a maximal toral subalgebra. This is one of the consequences of the next theorem.

## The choice of $H$

Two maximal toral subalgebras of $L$ can be different. In $\mathfrak{sl}_2$ the lines $\mathbb{C}h$ and $\mathbb{C}(e + f)$ are both maximal. Does the choice matter for what follows? The answer is a theorem of Chevalley. We state it without a proof. The products in it are automorphisms of $L$: if $\operatorname{ad} x$ is nilpotent, then $\exp(\operatorname{ad} x)$ is an automorphism of $L$. Indeed $D = \operatorname{ad} x$ is a derivation, so $\frac{D^n}{n!}[y, z] = \sum_{i + j = n} [\frac{D^i}{i!}y, \frac{D^j}{j!}z]$. The sums over $n$ are finite since $D$ is nilpotent, and $\exp(-D)$ is the inverse of $\exp D$.

::: theorem thm:rtsp-conjugacy (Chevalley's conjugacy theorem, without proof) {lean="none: Mathlib has no conjugacy theorem for Cartan subalgebras"}
Let $L$ be a semisimple Lie algebra over $\mathbb{C}$, and let $K$ and $K'$ be Cartan subalgebras of $L$. Then there are ad-nilpotent elements $x_1, \dots, x_r \in L$ such that the automorphism $g = \exp(\operatorname{ad} x_1) \cdots \exp(\operatorname{ad} x_r)$ satisfies $g(K) = K'$.
:::

A proof is in [@humphreys1972, Section 16], which treats all Lie algebras over an algebraically closed field of characteristic $0$. We use two consequences for orientation, and no proof of this chapter depends on them.

- Every Cartan subalgebra of $L$ is a maximal toral subalgebra, since some $g$ maps it to one. So its dimension depends only on $L$. This number is called the rank[rank of a semisimple Lie algebra]{.idx} of $L$.
- The functions that we find from $K$ and from $K'$ correspond to each other under the linear map $\lambda \mapsto \lambda \circ g^{-1}$ from $K^*$ to $(K')^*$.

For $\mathfrak{sl}_n$ both facts have a proof by linear algebra (@exr:rtsp-sln-conjugate).

::: check chk:rtsp-cartan
1. Which steps of the proof of @thm:rtsp-centralizer fail for the line $H$ of $\operatorname{diag}(1, 1, -2)$ in $\mathfrak{sl}_3$?
2. Let $L$ have the basis $x, y$ with $[x, y] = y$. Is $\mathbb{C}x$ a Cartan subalgebra? Is $\mathbb{C}y$?
3. Find $t_\alpha$ for $\alpha = \varepsilon_2 - \varepsilon_3$ in $\mathfrak{sl}_3$, and compute $\alpha(t_\alpha)$.
:::
