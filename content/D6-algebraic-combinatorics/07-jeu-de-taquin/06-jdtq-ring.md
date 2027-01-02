---
title: Sums of tableaux and Schur polynomials
---

The Schur polynomial $s_\lambda(x_1, \dots, x_m)$ is a sum of monomials, one for each tableau of shape $\lambda$. In this section we keep the tableaux and forget the monomials. We add tableaux as formal symbols and multiply them by the product of @sec:jdtq-product. The sum of all tableaux of one shape then behaves like a Schur polynomial. Products of such sums commute, although the products of single tableaux do not. This gives a new proof that Schur polynomials multiply with coefficients that are counts.

## The ring of tableaux

Fix $m \ge 1$. Let $R_m$ be the set of finite formal sums $\sum_T a_T\, T$ with $a_T \in \mathbb{Z}$ and $T \in \operatorname{Tab}_m$. We add two sums term by term. We multiply them by the rule

$$ \Bigl( \sum_T a_T\, T \Bigr) \Bigl( \sum_U b_U\, U \Bigr) = \sum_{T, U} a_T\, b_U\, (T \cdot U) , $$

and we collect the terms with the same tableau. The ring $R_m$ is built like a [[group-algebra|group ring]], with the monoid $\operatorname{Tab}_m$ in place of a group. The product is bilinear by its definition. It is associative because the product of tableaux is associative, by part 3 of @prop:jdtq-product. The empty tableau $\varnothing$ is the unit element, and we also write it as $1$. So $R_m$ is a ring, and the tableaux in $\operatorname{Tab}_m$ form a $\mathbb{Z}$-basis of its additive group. The ring is not commutative, since $1 \cdot 2 = 1\,2$ and $2 \cdot 1 = 1 \mid 2$.

For a partition $\lambda$, let

$$ S_\lambda = \sum_{T} T \in R_m , $$

where $T$ runs over the tableaux of shape $\lambda$ with entries at most $m$. There are finitely many of them. A column of $T$ strictly increases, so it has at most $m$ cells. Thus $S_\lambda = 0$ if $\ell(\lambda) > m$, and $S_\varnothing = 1$. If $\ell(\lambda) \le m$, then $S_\lambda \ne 0$: the filling with the entry $i$ in each cell of row $i$ is a tableau. Let $A_m$ be the set of all $\mathbb{Z}$-linear combinations of the $S_\lambda$. We write $S_{(p)}$ for the sum of the one-row tableaux with $p$ cells, and $S_{(1^p)}$ for the sum of the one-column tableaux with $p$ cells.

## Pieri's rules for tableaux

In Chapter 4, @thm:schf-pieri multiplies $s_\lambda$ by $h_p = s_{(p)}$ and by $e_p = s_{(1^p)}$. The same rules hold in $R_m$, for the tableaux themselves.

::: proposition prop:jdtq-tableau-pieri (Pieri's rules for tableaux) {lean="none: Mathlib has no row insertion"}
Let $\lambda$ be a partition and let $p \ge 1$.

1. Let $T$ be a tableau of shape $\lambda$ and let $R$ be a one-row tableau with $p$ cells. Then $T \cdot R$ has a shape $\nu$ for which $\nu/\lambda$ is a horizontal strip with $p$ cells. Conversely, let $\nu/\lambda$ be such a strip and let $V$ be a tableau of shape $\nu$. Then there is exactly one such pair $(T, R)$ with $T \cdot R = V$.
2. The same holds with a one-column tableau $C$ with $p$ cells in place of $R$, and with vertical strips in place of horizontal strips.
3. In $R_m$,

$$ S_\lambda\, S_{(p)} = \sum_{\nu} S_\nu \qquad \text{and} \qquad S_\lambda\, S_{(1^p)} = \sum_{\nu'} S_{\nu'} , $$ {#eq:jdtq-pieri}

Here $\nu$ runs over the partitions for which $\nu/\lambda$ is a horizontal strip with $p$ cells. The partition $\nu'$ runs over those for which $\nu'/\lambda$ is a vertical strip with $p$ cells.
:::

::: proof
Part 1. Let $w(R) = r_1 r_2 \cdots r_p$, with $r_1 \le r_2 \le \dots \le r_p$. By part 1 of @prop:jdtq-product, $T \cdot R$ comes from $T$ by the insertions of $r_1, \dots, r_p$, one after another. Let $c_i$ be the new cell of the insertion of $r_i$. Since $r_i \le r_{i+1}$, part 1 of @lem:rskc-row-bumping puts $c_{i+1}$ strictly to the right of $c_i$. So the cells $c_1, \dots, c_p$ lie in different columns, and they form a horizontal strip.

For the converse, let the cells of $\nu/\lambda$ be $c_1, \dots, c_p$ from left to right. Since no two of them lie in one column, their columns strictly increase. For $0 \le i \le p$, let $\nu^{(i)} = \lambda \cup \{ c_1, \dots, c_i \}$. We show that $\nu^{(i)}$ is a partition and that $c_i$ is a corner of it. Let $c_i = (r, j)$, so $j > \lambda_r$. If $j > \lambda_r + 1$, the cell $(r, j - 1)$ lies in $\nu/\lambda$ and stands to the left of $c_i$, so it lies in $\nu^{(i)}$. If $r > 1$, the cell $(r - 1, j)$ lies in $\lambda$, because $\nu/\lambda$ has no two cells in the column $j$. So by induction on $i$, each $\nu^{(i)}$ is a partition. The cell $(r, j + 1)$ is not in $\nu^{(i)}$, because it is not in $\lambda$ and it stands to the right of $c_i$. The cell $(r + 1, j)$ is not in $\nu$, because $(r, j) \notin \lambda$ and no two cells of $\nu/\lambda$ lie in the column $j$. So $c_i$ is a corner of $\nu^{(i)}$.

Now let $V_p = V$. For $i = p, p - 1, \dots, 1$, reverse bump $V_i$ at the corner $c_i$. By part 3 of @prop:rskc-insertion, this gives the unique tableau $V_{i-1}$ and letter $x_i$ with $V_{i-1} \leftarrow x_i = V_i$ and the new cell $c_i$. The shape of $V_{i-1}$ is $\nu^{(i-1)}$, so $V_0$ has the shape $\lambda$. Suppose that $x_i > x_{i+1}$ for some $i$. Then part 2 of @lem:rskc-row-bumping puts $c_{i+1}$ strictly below $c_i$ and weakly to its left, which is false. So $x_1 \le \dots \le x_p$, and $R = x_1\, x_2 \cdots x_p$ is a one-row tableau. Then $V_0 \cdot R = V$ by part 1 of @prop:jdtq-product. For uniqueness, let $T \cdot R = V$ with $T$ of shape $\lambda$. By the first paragraph, the insertion of $r_i$ adds the cell $c_i$, since the new cells go from left to right. Let $T_i$ be the tableau after the insertions of $r_1, \dots, r_i$, so $T_p = V$. Then $T_{i-1} \leftarrow r_i = T_i$ with the new cell $c_i$. By part 3 of @prop:rskc-insertion and induction downward on $i$, we get $T_i = V_i$ and $r_i = x_i$ for all $i$. So $T = V_0$.

Part 2. Let the column $C$ have the entries $y_1 < y_2 < \dots < y_p$ from the top. Its reading word is $y_p\, y_{p-1} \cdots y_1$, a strictly decreasing word. So the letters are inserted in a decreasing order, and part 2 of @lem:rskc-row-bumping puts each new cell strictly below the one before it. The new cells lie in different rows, so they form a vertical strip. For the converse, let the cells of $\nu/\lambda$ be $d_1, \dots, d_p$ from the top to the bottom. Reverse bump them in the order $d_p, \dots, d_1$, and let $x_i$ be the letter that comes out at $d_i$. The argument of part 1, with rows and columns exchanged, shows that each cell is a corner when we reach it. Suppose that $x_i \le x_{i+1}$ for some $i$. Then part 1 of @lem:rskc-row-bumping puts $d_{i+1}$ weakly above $d_i$, which is false. So $x_1 > \dots > x_p$, and $x_1 \cdots x_p$ is the reading word of a column. Uniqueness follows as in part 1.

Part 3. The product $V = T \cdot R$ has the entries of $T$ and $R$, since insertion keeps the letters. So if $T$ and $R$ lie in $\operatorname{Tab}_m$, so does $V$. Conversely, the pair that part 1 gives for $V \in \operatorname{Tab}_m$ has entries at most $m$. So

$$ S_\lambda\, S_{(p)} = \sum_{T, R} T \cdot R = \sum_{\nu} \sum_{V} V = \sum_\nu S_\nu , $$

where $V$ runs over the tableaux of shape $\nu$ in $\operatorname{Tab}_m$. The rule for columns follows from part 2 in the same way.
:::

The rules hold also when $S_\lambda = 0$. Then each $\nu$ in the sum has $\ell(\nu) \ge \ell(\lambda) > m$, so both sides are $0$.

Take $\lambda = (q)$ with $q \ge 1$. A partition $\nu$ with $\nu/(q)$ a horizontal strip of $p$ cells has at most two rows, with $\nu_2 \le q \le \nu_1$. So $\nu = (p + q - k, k)$ with $0 \le k \le \min(p, q)$, and

$$ S_{(q)}\, S_{(p)} = \sum_{k=0}^{\min(p, q)} S_{(p+q-k,\, k)} . $$ {#eq:jdtq-rows-commute}

The right side does not change if we exchange $p$ and $q$. So $S_{(p)}$ and $S_{(q)}$ commute in $R_m$, for all $p$ and $q$. The single tableaux do not commute, but their sums do.

## An example with two letters

Take $m = 2$. The tableaux of shape $(1)$ are $1$ and $2$, and those of shape $(2)$ are $1\,1$, $1\,2$ and $2\,2$. The six products are

$$ \begin{aligned} 1 \cdot 1\,1 &= 1\,1\,1 , & 1 \cdot 1\,2 &= 1\,1\,2 , & 1 \cdot 2\,2 &= 1\,2\,2 , \\ 2 \cdot 1\,1 &= 1\,1 \mid 2 , & 2 \cdot 1\,2 &= 1\,2 \mid 2 , & 2 \cdot 2\,2 &= 2\,2\,2 . \end{aligned} $$

For example, $2 \cdot 1\,1 = P(2\,1\,1)$, and the first $1$ bumps the $2$. So $S_{(1)} S_{(2)} = S_{(3)} + S_{(2,1)}$, as @eq:jdtq-pieri says. In the other order, $1\,1 \cdot 1 = 1\,1\,1$, $1\,1 \cdot 2 = 1\,1\,2$, $1\,2 \cdot 1 = 1\,1 \mid 2$, $1\,2 \cdot 2 = 1\,2\,2$, $2\,2 \cdot 1 = 1\,2 \mid 2$ and $2\,2 \cdot 2 = 2\,2\,2$. The sum is the same, but the terms pair up in another way. For example, $1\,2 \cdot 1 = 1\,1 \mid 2$, while $1 \cdot 1\,2 = 1\,1\,2$.

## Sums of tableaux are Schur polynomials

For a composition $\alpha = (\alpha_1, \dots, \alpha_k)$ with positive parts, let $H_\alpha = S_{(\alpha_1)} S_{(\alpha_2)} \cdots S_{(\alpha_k)}$, with $H_\varnothing = 1$. Let $\Lambda_m$ be the ring of symmetric polynomials in $x_1, \dots, x_m$ with integer coefficients, as in Chapter 2.

::: theorem thm:jdtq-plactic-symmetric (The ring of Schur sums) {lean="none: Mathlib has no plactic monoid"}
Let $m \ge 1$.

1. $A_m$ is a commutative subring of $R_m$. It is the subring generated by the $S_{(p)}$ with $p \ge 1$.
2. The $S_\lambda$ with $\ell(\lambda) \le m$ form a $\mathbb{Z}$-basis of $A_m$.
3. The linear map $A_m \to \Lambda_m$ with $S_\lambda \mapsto s_\lambda(x_1, \dots, x_m)$ for $\ell(\lambda) \le m$ is an isomorphism of rings.
:::

The plan of the proof has four steps:

1. By Pieri's rule, $H_\alpha$ is a sum of the $S_\lambda$, with the numbers of tableaux of weight $\alpha$ as coefficients.
2. For a partition $\mu$, these coefficients form a unitriangular matrix, so each $S_\mu$ is a combination of the $H_\lambda$.
3. So $A_m$ is the subring generated by the $S_{(p)}$, and these commute. This gives parts 1 and 2.
4. The map $T \mapsto x^T$ is a ring homomorphism. It maps $S_\lambda$ to $s_\lambda(x_1, \dots, x_m)$, a basis onto a basis.

::: proof
Step 1. We show that for each composition $\alpha$ with positive parts,

$$ H_\alpha = \sum_\lambda K_{\lambda/\varnothing, \alpha}\, S_\lambda , $$ {#eq:jdtq-h-expansion}

where $K_{\lambda/\varnothing, \alpha}$ is the number of tableaux of shape $\lambda$ and weight $\alpha$ (@def:ptab-skew-tableau). Start from $H_\varnothing = S_\varnothing$, and multiply on the right by $S_{(\alpha_1)}, \dots, S_{(\alpha_k)}$, one after another. By @eq:jdtq-pieri, each factor $S_{(\alpha_i)}$ turns each $S_\kappa$ into the sum of the $S_\nu$ with $\nu/\kappa$ a horizontal strip of $\alpha_i$ cells. So $H_\alpha$ is the sum of $S_\lambda$ over the chains $\varnothing = \lambda^{(0)} \subseteq \lambda^{(1)} \subseteq \dots \subseteq \lambda^{(k)} = \lambda$ in which each $\lambda^{(i)}/\lambda^{(i-1)}$ is a horizontal strip with $\alpha_i$ cells. By @lem:ptab-strips, the chains that end at $\lambda$ match the tableaux of shape $\lambda$ and weight $\alpha$. This proves @eq:jdtq-h-expansion.

Step 2. Let $d \ge 0$ and let $\mu \vdash d$. For a partition, $K_{\lambda/\varnothing, \mu}$ is the Kostka number $K_{\lambda\mu}$. By @prop:schf-basis, $K_{\mu\mu} = 1$, and $K_{\lambda\mu} = 0$ unless $\mu \le \lambda$ in the dominance order. So @eq:jdtq-h-expansion reads

$$ S_\mu = H_\mu - \sum_{\lambda > \mu} K_{\lambda\mu}\, S_\lambda , $$

where $\lambda$ runs over the partitions of $d$ that strictly dominate $\mu$. We claim that each $S_\mu$ with $\mu \vdash d$ is a $\mathbb{Z}$-linear combination of the $H_\lambda$ with $\lambda \vdash d$. We use induction along the dominance order, from the top. Let $\mu \vdash d$, and suppose that the claim holds for all $\lambda \vdash d$ with $\lambda > \mu$. Then the display gives the claim for $\mu$. For $\mu = (d)$ the sum is empty, and $S_{(d)} = H_{(d)}$. The set of partitions of $d$ is finite, so the induction reaches every $\mu$.

Step 3. Let $B$ be the subring of $R_m$ generated by the $S_{(p)}$. It is the set of $\mathbb{Z}$-linear combinations of the products $H_\alpha$. By @eq:jdtq-rows-commute the generators commute, so any two products $H_\alpha$ and $H_\beta$ commute, and $B$ is commutative. By step 1, each $H_\alpha$ lies in $A_m$, so $B \subseteq A_m$. By step 2, each $S_\mu$ lies in $B$, so $A_m \subseteq B$. Thus $A_m = B$, which proves part 1. For part 2, the $S_\lambda$ with $\ell(\lambda) \le m$ span $A_m$, because the other $S_\lambda$ are $0$. Each of them is a sum of tableaux of shape $\lambda$, and it is not $0$. Sums over disjoint sets of basis elements of $R_m$ are linearly independent. So these $S_\lambda$ form a basis.

Step 4. For $T \in \operatorname{Tab}_m$, let $x^T$ be the monomial of @def:schf-schur. Let $\psi \colon R_m \to \mathbb{Z}[x_1, \dots, x_m]$ be the linear map with $\psi(T) = x^T$. Row insertion keeps the letters, so $T \cdot U = P(w(T)\, w(U))$ has the entries of $T$ and of $U$ together. So $\psi(T \cdot U) = x^T x^U = \psi(T) \psi(U)$. With $\psi(\varnothing) = 1$ and bilinearity, $\psi$ is a ring homomorphism. By the remark after @prop:schf-symmetric, $\psi(S_\lambda) = s_\lambda(x_1, \dots, x_m)$. By @prop:schf-basis, the $s_\lambda(x_1, \dots, x_m)$ with $\ell(\lambda) \le m$ form a $\mathbb{Z}$-basis of $\Lambda_m$. So $\psi$ maps the basis of part 2 bijectively onto a basis of $\Lambda_m$. Thus its restriction to $A_m$ is the map of part 3, and it is a bijective ring homomorphism.
:::

The commutativity of $A_m$ comes from @eq:jdtq-rows-commute, that is, from the bumping lemma. From $\Lambda_m$ the proof takes only the Kostka numbers and the Schur basis. The isomorphism works in the other direction too: we can compute products in $\Lambda_m$ with tableaux.

## Products of Schur functions count tableaux

For partitions $\lambda$ and $\mu$, the product $s_\lambda s_\mu$ lies in $\Lambda^{\lvert \lambda \rvert + \lvert \mu \rvert}$. By @prop:schf-basis, it has a unique expansion $s_\lambda s_\mu = \sum_\nu c^\nu_{\lambda\mu}\, s_\nu$ with integers $c^\nu_{\lambda\mu}$. We put $c^\nu_{\lambda\mu} = 0$ if $\lvert \nu \rvert \ne \lvert \lambda \rvert + \lvert \mu \rvert$.

::: corollary cor:jdtq-product-count (Products of Schur functions count tableaux) {lean="none: Mathlib has no plactic monoid"}
Let $\lambda$, $\mu$ and $\nu$ be partitions, and let $V$ be a tableau of shape $\nu$. The number of pairs $(T, U)$ of tableaux of shapes $\lambda$ and $\mu$ with $T \cdot U = V$ is $c^\nu_{\lambda\mu}$. In particular it depends only on the shape of $V$, and $c^\nu_{\lambda\mu} \ge 0$.
:::

::: proof
Let $N(V)$ be the number of the pairs. The product $T \cdot U$ has $\lvert \lambda \rvert + \lvert \mu \rvert$ cells. So if $\lvert \nu \rvert \ne \lvert \lambda \rvert + \lvert \mu \rvert$, then $N(V) = 0 = c^\nu_{\lambda\mu}$. Let $\lvert \nu \rvert = \lvert \lambda \rvert + \lvert \mu \rvert = d$. Choose $m$ with $m \ge d$ and $m$ at least each entry of $V$. If $T \cdot U = V$, then $T$ and $U$ have their entries among those of $V$, so they lie in $\operatorname{Tab}_m$. In $R_m$ we get

$$ S_\lambda\, S_\mu = \sum_{T, U} T \cdot U = \sum_{W} N(W)\, W , $$

where $W$ runs over $\operatorname{Tab}_m$. By @thm:jdtq-plactic-symmetric, the left side lies in $A_m$. So it is $\sum_\kappa a_\kappa S_\kappa$ for integers $a_\kappa$, and we compare the coefficients of $W$ in the basis $\operatorname{Tab}_m$. This gives $N(W) = a_\kappa$ for each $W$ of shape $\kappa$. So $N(V) = a_\nu$. Now apply the isomorphism of part 3:

$$ s_\lambda(x_1, \dots, x_m)\, s_\mu(x_1, \dots, x_m) = \sum_{\kappa \vdash d} a_\kappa\, s_\kappa(x_1, \dots, x_m) . $$

The truncation $\pi_m$ of @prop:symf-truncation is a ring homomorphism, and it maps $s_\kappa$ to $s_\kappa(x_1, \dots, x_m)$. So it maps the expansion of $s_\lambda s_\mu$ to the same left side, with the coefficients $c^\kappa_{\lambda\mu}$. Each $\kappa \vdash d$ has $\ell(\kappa) \le d \le m$, so the $s_\kappa(x_1, \dots, x_m)$ with $\kappa \vdash d$ are linearly independent by @prop:schf-basis. Thus $a_\kappa = c^\kappa_{\lambda\mu}$ for all $\kappa$, and $N(V) = c^\nu_{\lambda\mu}$.
:::

In the example with two letters, $V = 1\,1 \mid 2$ has the pair $(2, 1\,1)$ for the shapes $(1)$ and $(2)$. It has the pair $(1\,2, 1)$ for the shapes $(2)$ and $(1)$. Each count is $1 = c^{(2,1)}_{(1)(2)}$. The corollary does not say how to find the numbers $c^\nu_{\lambda\mu}$ without a search through all pairs. Chapter 12 turns the count into a rule, the Littlewood-Richardson rule. Its proof rests on @cor:jdtq-product-count. @exr:jdtq-not-commutative shows that the counts for the shapes $(\lambda, \mu)$ and $(\mu, \lambda)$ agree.

Our test program took $m = 3$ and all shapes with at most $5$ cells. It checked both rules of @eq:jdtq-pieri, and that $S_{(p)}$ and $S_{(q)}$ commute for $p + q \le 5$. For all pairs $\lambda$ and $\mu$ with $\lvert \lambda \rvert + \lvert \mu \rvert \le 5$, it checked that $S_\lambda S_\mu = S_\mu S_\lambda$. It also checked that the coefficient of $W$ in $S_\lambda S_\mu$ depends only on the shape of $W$, and that these numbers give $s_\lambda s_\mu$ in three variables.

::: check chk:jdtq-ring
1. Compute $S_{(1)} S_{(1)}$ in $R_2$, term by term, and write it as $S_{(2)} + S_{(1,1)}$.
2. Use @eq:jdtq-pieri to write $S_{(1,1)} S_{(1)}$ as a sum of the $S_\nu$, for $m = 3$.
3. Let $m = 1$. Show that $R_1$ is commutative, and that $S_{(p)} = 1\,1 \cdots 1$ with $p$ cells.
:::
