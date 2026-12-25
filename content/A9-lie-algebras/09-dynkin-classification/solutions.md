---
title: Solutions
---

## Check yourself

::: answer chk:dynk-opening
1. The rows are $(2, -1, 0)$, $(-1, 2, -2)$ and $(0, -1, 2)$. The arrow goes from $2$ to $3$, so $\alpha_3$ is short.
2. $B_6$ and $C_6$ have $6 \cdot 13 = 78$, and $E_6$ has $78$. The equation $n(n + 2) = 78$ has no integer solution, and neither has $n(2n - 1) = 78$.
3. $A_1$ with $2$ roots, $A_3$ with $12$, and $B_3$ and $C_3$ with $18$ each. $A_5$ has $30$ roots, $D_5$ has $40$, $B_5$ and $C_5$ have $50$, and $E_7$ has $126$.
:::

::: answer chk:dynk-cartan-matrix
1. The rows are $(2, -1, 0)$, $(-1, 2, -1)$ and $(0, -2, 2)$. The determinant is $2 \cdot (4 - 2) - (-1)(-2 - 0) = 4 - 2 = 2$.
2. Height $2$: $r = 0$ and $\langle\alpha_1, \alpha_2\rangle = -2$, so $\alpha_1 + \alpha_2$ is a root. The string of $\alpha_1$ along $\alpha_2$ has $q = 2$, so $\alpha_1 + 2\alpha_2$ is a root of height $3$, and $\alpha_1 + 3\alpha_2$ is not. The string of $\alpha_2$ along $\alpha_1$ has $q = 1$, so $2\alpha_1 + \alpha_2$ is not a root. For $\beta = \alpha_1 + 2\alpha_2$ and $\alpha_1$ we have $\langle\beta, \alpha_1\rangle = 2 - 2 = 0$ and $r = 0$, since $2\alpha_2$ is not a root. So $q = 0$. The positive roots are $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$ and $\alpha_1 + 2\alpha_2$.
3. No. The sum of the three columns is $0$, so the determinant is $0$. The Coxeter graph would be a triangle.
:::

::: answer chk:dynk-diagrams
1. For $B_2$ there are two lines with the arrow from $1$ to $2$, since $\varepsilon_2$ is short. For $C_2$ the arrow goes from $2$ to $1$, since $2\varepsilon_2$ is long. The exchange of the two vertices is an isomorphism, so the diagrams are the same.
2. By @exr:rsys-dual the coroots $\alpha_i^\vee$ form a base of $\Phi^\vee$. The pairings of the dual roots are $\langle\alpha^\vee, \beta^\vee\rangle = \langle\beta, \alpha\rangle$. So the matrix is transposed, the edges stay, and every arrow is reversed.
3. The diagram is connected by @prop:dynk-connected. Start with one vertex and add the others one by one, each joined to an earlier one. Each of the $n - 1$ steps gives at least one new pair of joined vertices.
:::

::: answer chk:dynk-admissible
1. Two. By rule 4 no other edge meets $u$ or $v$, and the graph is connected.
2. Let the graph have $m$ components with $n_1, \dots, n_m$ elements. By rules 1 and 2 the component $k$ has at most $n_k - 1$ joined pairs. So there are at most $n - m$ joined pairs. If there are $n - 1$, then $m = 1$.
3. Choose a double edge and a branch point for which the path between them is as short as possible. Its edges are single. Shrink it to one vertex. At this vertex there are the two edges of the double edge and at least two more from the branch point. So there are at least four edges, against rule 4. If the double edge is at the branch point itself, there are at least four edges from the start.
:::

::: answer chk:dynk-classification-diagrams
1. $p + q + r = 9$ and $r = 2$ give $(5, 2, 2)$ and $(4, 3, 2)$. These are $D_7$ and $E_7$.
2. Here $p = 2$ and $q = 3$, so $(p - 1)(q - 1) = 2$. In step 3 of the proof of @thm:dynk-diagrams this number must be less than $2$.
3. The matrix is determined by the number of the middle vertex, because all edges are single. So there are $4$ matrices. This is $4!/6$, where $6$ is the number of symmetries of the diagram.
:::

::: answer chk:dynk-construction
1. $24$ positive roots, and the dimension is $4 + 48 = 52$.
2. The highest root is $\varepsilon_1 + \varepsilon_2$. The roots orthogonal to it are $\pm(\varepsilon_1 - \varepsilon_2)$ and $\pm\varepsilon_3$. They form $A_1 \times A_1$.
3. The height of $\beta$ is $(\gamma, \beta)$. For the short roots the largest value is $8$, at $\varepsilon_1$, because the half-integer vectors give at most $\tfrac12(8 + 3 + 2 + 1) = 7$. So the root is $\varepsilon_1 = \alpha_1 + 2\alpha_2 + 3\alpha_3 + 2\alpha_4$.
:::

::: answer chk:dynk-isomorphism
1. Here $c_{12} = -1$ and $c_{21} = -3$. So $(\operatorname{ad} e_1)^4(e_2) = 0$ and $(\operatorname{ad} e_2)^2(e_1) = 0$, and the same for $f_1$ and $f_2$.
2. The map $\varphi(\beta) = -\beta$ is an isomorphism from $\Phi$ to $\Phi$. Apply @thm:dynk-isomorphism with $L' = L$, $H' = H$ and this $\varphi$.
3. For $i = 1$ and $j = 2$ the wrong exponent is $1 - c_{12} = 2$. It would give $[e_1, [e_1, e_2]] = 0$, but this element is $2E_{13}$. The relation for the $f_i$ with $i = 1$ and $j = 2$ fails in the same way.
:::

::: answer chk:dynk-classification
1. $\mathfrak{so}_9$ and $\mathfrak{sp}_8$, since $4 \cdot 9 = 36$. The other algebras of rank $4$ have the dimensions $24$, $28$ and $52$. Find the root system and count the short roots: there are $8$ in $B_4$ and $24$ in $C_4$.
2. The first step. Over $\mathbb{R}$ an element of a toral subalgebra has an $\operatorname{ad}$ that is diagonalizable over $\mathbb{C}$, but its eigenvalues do not have to be real. So there may be no decomposition into root spaces over $\mathbb{R}$. For example, $\mathfrak{so}_3(\mathbb{R})$ contains no nonzero element whose $\operatorname{ad}$ is diagonalizable over $\mathbb{R}$. It is not isomorphic to $\mathfrak{sl}_2(\mathbb{R})$, but over $\mathbb{C}$ both become $\mathfrak{sl}_2$.
3. The simple algebras of dimension at most $11$ have the dimensions $3$, $8$ and $10$. The only sum equal to $11$ is $8 + 3$. So the only algebra is $\mathfrak{sl}_3 \oplus \mathfrak{sl}_2$.
:::

::: answer chk:dynk-ade
1. $12$, the number of the positive roots of $D_4$.
2. $q(d) = 4 + 4 - 8 = 0$. This is less than $1$, so there are infinitely many classes of representations with this dimension vector. The graph is the vertex with four edges, which is not on the list.
3. Let $\beta_1 = \tfrac12(\alpha_1 + \alpha_3)$ and $\beta_2 = \alpha_2$. Then $(\beta_1, \beta_1) = 1$, $(\beta_2, \beta_2) = 2$ and $(\beta_1, \beta_2) = -1$. The matrix has the rows $(2, -1)$ and $(-2, 2)$, and this is $C_2$.
:::

## Exercises

::: solution exr:dynk-b3-c3
The bases are $\varepsilon_1 - \varepsilon_2, \varepsilon_2 - \varepsilon_3$ and then $\varepsilon_3$ for $B_3$, $2\varepsilon_3$ for $C_3$. The matrices are
$$ B_3: \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -2 \\ 0 & -1 & 2 \end{pmatrix}, \qquad C_3: \begin{pmatrix} 2 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -2 & 2 \end{pmatrix} . $$
Each is the transpose of the other. The dual root of $\varepsilon_i \pm \varepsilon_j$ is itself, and the dual root of $\varepsilon_3$ is $2\varepsilon_3$. So the dual roots of the base of $B_3$ are the base of $C_3$. From $\langle\alpha^\vee, \beta^\vee\rangle = \langle\beta, \alpha\rangle$ we get the transposed matrix.
:::

::: solution exr:dynk-det-an
For $n = 1$ the determinant is $2$, and for $n = 2$ it is $4 - 1 = 3$. For larger $n$ use row operations that do not change the determinant. Add $\tfrac12$ of row $1$ to row $2$. The diagonal entry $2$ of row $2$ becomes $2 - \tfrac12 = \tfrac32$, and the entry before it becomes $0$. Add $\tfrac23$ of the new row $2$ to row $3$. Its diagonal entry becomes $2 - \tfrac23 = \tfrac43$. Add $\tfrac34$ of the new row $3$ to row $4$, and get $2 - \tfrac34 = \tfrac54$. The matrix is now upper triangular. So the determinants are $2$, then $2 \cdot \tfrac32 = 3$, then $3 \cdot \tfrac43 = 4$, and $4 \cdot \tfrac54 = 5$. They are $n + 1$ in each case.
:::

::: solution exr:dynk-rank-two-dim
The root system of a simple algebra is irreducible. By @thm:rsys-rank-two the irreducible root systems of rank $2$ are $A_2$, $B_2$ and $G_2$ with $6$, $8$ and $12$ roots. The dimension is $2$ plus the number of roots, so it is $8$, $10$ or $14$. All three occur, for $\mathfrak{sl}_3$, $\mathfrak{so}_5$ and $\mathfrak{g}_2$. The algebra that is semisimple but not simple has the root system $A_1 \times A_1$ with $4$ roots. It is $\mathfrak{sl}_2 \oplus \mathfrak{sl}_2$ with the dimension $6$.
:::

::: solution exr:dynk-delete
The diagram is the chain $1, 3, 4, 5, 6, 7, 8$ with the vertex $2$ joined to $4$.

| Deleted vertex | Components | Type |
| --- | --- | --- |
| $1$ | $\{2, \dots, 8\}$ | $D_7$ |
| $2$ | $\{1, 3, 4, 5, 6, 7, 8\}$ | $A_7$ |
| $3$ | $\{1\}$, $\{2, 4, 5, 6, 7, 8\}$ | $A_1$, $A_6$ |
| $4$ | $\{1, 3\}$, $\{2\}$, $\{5, 6, 7, 8\}$ | $A_2$, $A_1$, $A_4$ |
| $5$ | $\{1, 2, 3, 4\}$, $\{6, 7, 8\}$ | $A_4$, $A_3$ |
| $6$ | $\{1, 2, 3, 4, 5\}$, $\{7, 8\}$ | $D_5$, $A_2$ |
| $7$ | $\{1, \dots, 6\}$, $\{8\}$ | $E_6$, $A_1$ |
| $8$ | $\{1, \dots, 7\}$ | $E_7$ |
:::

::: solution exr:dynk-connected
1. The diagram is connected. So we can order the simple roots as $\beta_1, \dots, \beta_n$ such that each $\beta_k$ with $k \geq 2$ is joined to an earlier one. We show by induction that $\sigma_k = \beta_1 + \dots + \beta_k$ is a root. This holds for $k = 1$. If $\sigma_k$ is a root, then $(\sigma_k, \beta_{k+1})$ is a sum of numbers $\leq 0$, and at least one of them is negative. Also $\beta_{k+1} \neq \pm\sigma_k$, because the simple roots are independent. So $\sigma_{k+1} = \sigma_k + \beta_{k+1}$ is a root by @cor:rsys-difference. For $k = n$ this is the claim.

2. Suppose that $\Phi$ is the union of nonempty sets $\Phi_1$ and $\Phi_2$ that are orthogonal to each other. Each simple root is in one of them. Both contain simple roots: if $\Phi_2$ contained none, its elements would be orthogonal to a base of $E$. Write the root $\sigma = \alpha_1 + \dots + \alpha_n$ as $\sigma_1 + \sigma_2$, where $\sigma_k$ is the sum of the simple roots in $\Phi_k$. Both are nonzero by (B1). We may assume $\sigma \in \Phi_1$. Then $\sigma$ is orthogonal to $\Phi_2$, so $0 = (\sigma, \sigma_2) = (\sigma_2, \sigma_2) > 0$, a contradiction.

3. Let $\Delta = \Delta_1 \cup \Delta_2$ be the two parts. They are orthogonal. We claim that every positive root is a combination of $\Delta_1$ or a combination of $\Delta_2$. Otherwise take the partial sums in part 2 of @prop:rsys-add-simple for a root that is neither. The first partial sum is a simple root. So at some step we go from a root $\beta$ that is a combination of one part, say $\Delta_1$, to a root $\beta + \alpha$ with $\alpha \in \Delta_2$. In the string of $\beta$ along $\alpha$ we have $r = 0$, since $\beta - \alpha$ has coefficients of both signs. Also $\langle\beta, \alpha\rangle = 0$. So $q = r - 0 = 0$ by @prop:rsys-strings, and $\beta + \alpha$ is not a root. This is a contradiction. So $\Phi$ is the union of the roots in the span of $\Delta_1$ and the roots in the span of $\Delta_2$. The two sets are nonempty and orthogonal, and $\Phi$ is reducible.
:::

::: solution exr:dynk-rules
1. Let the cycle have $k$ vertices. It has at least $k$ joined pairs, and $2(u, u') \leq -1$ for each of them. So $(x, x) \leq k - k = 0$. But $x \neq 0$ since $U$ is independent. So there is no cycle.

2. Two vertices $v_i$ and $v_j$ with $j > i + 1$ are not joined, since there is no cycle. So $v = \sum v_i$ has $(v, v) = k - (k - 1) = 1$. By part 1 also each $u_j$ is joined to only one vertex of the chain, so $(v, u_j) = -\sqrt{m_j}/2$. We get
$$ (x, x) = 4(v, v) + 4\sum_j \sqrt{m_j}\,(v, u_j) + \Bigl(\sum_j \sqrt{m_j}\,u_j, \sum_j \sqrt{m_j}\,u_j\Bigr) . $$
The first term is $4$ and the second one is $-2\sum m_j$. Two different $u_j$ that are joined to the chain are not joined to each other, since this would close a cycle. So the last term is $\sum m_j$. Together $(x, x) = 4 - \sum m_j$. Since $x \neq 0$, this is positive, and $\sum m_j \leq 3$.

3. For $k = 1$ the chain is one vertex, and $\sum m_j$ is the number of edges at it. This is rule 4. In step 2 of the proof of @thm:dynk-diagrams we have two special places and a chain of single edges between them. At least two edges leave the chain at each end, or at least four edges leave its only vertex. So $\sum m_j \geq 4$, and part 2 gives the contradiction without a new admissible set.
:::

::: solution exr:dynk-highest-g2
We have $\langle\alpha_1, \alpha_2\rangle = -1$ and $\langle\alpha_2, \alpha_1\rangle = -3$. The string of $\alpha_2$ along $\alpha_1$ has $r = 0$ and $q = 3$. So $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$ and $3\alpha_1 + \alpha_2$ are roots. Let $\beta = 3\alpha_1 + \alpha_2$. Then $\langle\beta, \alpha_2\rangle = -3 + 2 = -1$, and $\beta - \alpha_2 = 3\alpha_1$ is not a root. So $q = 1$, and $\theta = 3\alpha_1 + 2\alpha_2$ is a root.

Now we test $\theta$. We have $\langle\theta, \alpha_1\rangle = 6 - 6 = 0$, and $\theta - \alpha_1 = 2(\alpha_1 + \alpha_2)$ is not a root. So $r = q = 0$, and $\theta + \alpha_1$ is not a root. We have $\langle\theta, \alpha_2\rangle = -3 + 4 = 1$. Here $\theta - \alpha_2$ is a root and $\theta - 2\alpha_2$ is not, so $r = 1$ and $q = 0$. So $\theta + \alpha_2$ is not a root. By @prop:dynk-highest, $\theta$ is the highest root.

There are $12$ roots, so the positive roots are $\alpha_1$, $\alpha_2$, $\alpha_1 + \alpha_2$, $2\alpha_1 + \alpha_2$, $3\alpha_1 + \alpha_2$ and $\theta$. Take $(\alpha_1, \alpha_1) = 2$, $(\alpha_2, \alpha_2) = 6$ and $(\alpha_1, \alpha_2) = -3$. Then $a\alpha_1 + b\alpha_2$ has the squared length $2a^2 - 6ab + 6b^2$. This is $2$ for $\alpha_1$, $\alpha_1 + \alpha_2$ and $2\alpha_1 + \alpha_2$, and $6$ for the other three. So $2\alpha_1 + \alpha_2$ is the highest short root.
:::

::: solution exr:dynk-so6
1. $\Lambda^4V$ is spanned by $e_1 \wedge e_2 \wedge e_3 \wedge e_4$, so $B$ is defined, and it is bilinear. We have $(v \wedge w) \wedge (v' \wedge w') = (v' \wedge w') \wedge (v \wedge w)$, because we move two vectors past two others and make four exchanges. So $B$ is symmetric. In the basis $e_i \wedge e_j$ with $i < j$, each vector has $B = \pm1$ with the vector of the two other indices and $B = 0$ with all others. So $B$ is not degenerate.

2. The matrix $x$ acts on $\Lambda^4V$ by the sum over the four factors, and this is multiplication by $\operatorname{tr}(x) = 0$. The action follows the product rule, so $x\omega \wedge \omega' + \omega \wedge x\omega' = x(\omega \wedge \omega') = 0$.

3. By part 2 the action gives a homomorphism from $\mathfrak{sl}_4$ to the algebra $\mathfrak{so}(\Lambda^2V, B)$ of the linear maps that satisfy the equation of part 2. Its kernel is an ideal. It is not all of $\mathfrak{sl}_4$, since $E_{12}(e_2 \wedge e_3) = e_1 \wedge e_3 \neq 0$. Since $\mathfrak{sl}_4$ is simple, the kernel is $0$. The space $\Lambda^2V$ has dimension $6$. Over $\mathbb{C}$ any two symmetric forms on it that are not degenerate differ by a change of basis, so $\mathfrak{so}(\Lambda^2V, B) \cong \mathfrak{so}_6$. Both algebras have dimension $15$, so the injective map is an isomorphism.
:::

::: solution exr:dynk-serre-sl3
We have $h_1 = E_{11} - E_{22}$ and $h_2 = E_{22} - E_{33}$. They are diagonal, so (S1) holds. For (S2) we compute $[E_{12}, E_{32}] = 0$ and $[E_{23}, E_{21}] = 0$. For (S3) we use $[h, E_{ij}] = (h_{ii} - h_{jj})E_{ij}$ for a diagonal matrix $h$. So $[h_1, e_1] = 2e_1$, $[h_1, e_2] = -e_2$, $[h_2, e_1] = -e_1$ and $[h_2, e_2] = 2e_2$. The $f_i$ have the opposite signs. For (S4) the exponent is $2$. We have $[e_1, e_2] = E_{13}$. Then $[E_{12}, E_{13}] = 0$ and $[E_{23}, E_{13}] = 0$. The transpose gives the relations for the $f_i$.

The elements generate $\mathfrak{sl}_3$: we get $E_{13} = [e_1, e_2]$ and $E_{31} = [f_2, f_1]$. With $e_1, e_2, f_1, f_2, h_1, h_2$ these are $8$ independent elements.
:::

::: solution exr:dynk-serre-so5
The roots of $B_2$ are $\pm\varepsilon_1 \pm \varepsilon_2$, $\pm\varepsilon_1$ and $\pm\varepsilon_2$. We use part 3 of @prop:rtsp-string: the bracket of two root spaces is the whole root space of the sum if the sum is a root. It is $0$ if the sum is neither a root nor $0$.

- $\alpha_1 + \alpha_2 = \varepsilon_1$ is a root, but $2\alpha_1 + \alpha_2 = 2\varepsilon_1 - \varepsilon_2$ is not. So $[e_1, [e_1, e_2]] = 0$.
- $\alpha_1 + 2\alpha_2 = \varepsilon_1 + \varepsilon_2$ is a root. So $[e_2, [e_2, e_1]] \neq 0$.
- $\alpha_1 + 3\alpha_2 = \varepsilon_1 + 2\varepsilon_2$ is not a root. So $[e_2, [e_2, [e_2, e_1]]] = 0$.

The element $h_1$ acts on $e_2$ by $\langle\alpha_2, \alpha_1\rangle = c_{21} = -1$, and $h_2$ acts on $e_1$ by $\langle\alpha_1, \alpha_2\rangle = c_{12} = -2$. In @ex:dynk-serre-sp4 the two numbers are $-2$ and $-1$. The algebras are isomorphic, but the isomorphism exchanges the numbers $1$ and $2$ of the simple roots.
:::

::: solution exr:dynk-diagrams
1. By rule 3 there are no cycles. Suppose that there are two of the following places: multiple edges, or vertices with three neighbors. As in the solution of part 3 of @exr:dynk-rules, the chain between two nearest places has at least four edges to other vertices, against part 2 of that exercise. So there is at most one such place. No vertex has four neighbors, by rule 4. If there is a triple edge, no other edge meets it by rule 4, and the graph is a pair. If there is a double edge, the graph is a chain. If there is a vertex with three neighbors, the graph is $T_{p,q,r}$. If there is no such place, it is a chain of single edges.

2. Let $x = \sum c_u u$ with single edges only. Then $2(x, u) = 2c_u - \sum c_{u'}$, where the sum is over the neighbors $u'$ of $u$. If all these numbers are $0$, then $(x, x) = \sum c_u(x, u) = 0$. So we need coefficients for which the coefficient of every vertex is half the sum of those of its neighbors. Let the arms start next to the center and go out to the end.

| Tree | Center | First arm | Second arm | Third arm |
| --- | --- | --- | --- | --- |
| $T_{3,3,3}$ | $3$ | $2, 1$ | $2, 1$ | $2, 1$ |
| $T_{4,4,2}$ | $4$ | $3, 2, 1$ | $3, 2, 1$ | $2$ |
| $T_{6,3,2}$ | $6$ | $5, 4, 3, 2, 1$ | $4, 2$ | $3$ |

At the centers we check $6 = 2 + 2 + 2$, $8 = 3 + 3 + 2$ and $12 = 5 + 4 + 3$. Along the arms the condition is clear.

3. Let the chain be $u_1, u_2, u_3, v_2, v_1$ with the double edge between $u_3$ and $v_2$. Put $x = u_1 + 2u_2 + 3u_3 + 2\sqrt2\,v_2 + \sqrt2\,v_1$. Then $(x, u_1) = 1 - 1 = 0$ and $(x, u_2) = 2 - \tfrac12 - \tfrac32 = 0$. At the double edge
$$ (x, u_3) = 3 - \tfrac12 \cdot 2 - \tfrac{\sqrt2}{2} \cdot 2\sqrt2 = 0, \qquad (x, v_2) = 2\sqrt2 - \tfrac{\sqrt2}{2} \cdot 3 - \tfrac12\sqrt2 = 0 . $$
Also $(x, v_1) = \sqrt2 - \tfrac12 \cdot 2\sqrt2 = 0$. So $(x, x) = 0$.

4. An admissible set is independent, so it contains no vector $x \neq 0$ of length $0$ in its span. By rule 1 the graph contains none of the four graphs of parts 2 and 3. Consider $T_{p,q,r}$ with $p \geq q \geq r \geq 2$. It does not contain $T_{3,3,3}$, so $r = 2$. It does not contain $T_{4,4,2}$, so $q \leq 3$. If $q = 3$, it does not contain $T_{6,3,2}$, so $p \leq 5$. So we have $T_{p,2,2}$, $T_{3,3,2}$, $T_{4,3,2}$ and $T_{5,3,2}$, which are $D_n$, $E_6$, $E_7$ and $E_8$. Now consider a chain with a double edge, with $p$ vertices on one side and $q \leq p$ on the other. It does not contain the chain of part 3, so $q = 1$ or $p = q = 2$. A chain with single edges is $A_n$.

A single edge has no arrow. The pair with a triple edge and the pair with a double edge have one diagram each, since the exchange of the vertices reverses the arrow. These are $G_2$ and $B_2$. For a chain with $n \geq 3$ vertices and the double edge at one end there are two arrows. The arrow toward the end of the chain gives $B_n$, and the arrow away from it gives $C_n$. The only isomorphism of the graph is the identity, so the two are different. For $p = q = 2$ the reversal of the chain exchanges the two arrows, so there is one diagram $F_4$.
:::

::: solution exr:dynk-cartan-determines
Let $C$ be the common Cartan matrix. Then $s_i(\alpha_j) = \alpha_j - c_{ji}\alpha_i$ and $s'_i(\alpha'_j) = \alpha'_j - c_{ji}\alpha'_i$. So $f(s_i(\alpha_j)) = s'_i(f(\alpha_j))$ for all $j$. The $\alpha_j$ form a basis, so $f \circ s_i = s'_i \circ f$.

By part 3 of @prop:rsys-add-simple a positive root is $\beta = w(\alpha_j)$ for a product $w = s_{i_1} \cdots s_{i_p}$. Let $w' = s'_{i_1} \cdots s'_{i_p}$. Then $f(\beta) = w'(\alpha'_j)$ is a root of $\Phi'$ by (R3). With the negatives we get $f(\Phi) \subseteq \Phi'$. The same argument for $f^{-1}$ gives $f(\Phi) = \Phi'$.

The map $s_\beta$ is $w s_j w^{-1}$, since $w$ keeps the inner product. In the same way $s'_{f(\beta)} = w' s'_j w'^{-1}$. From $f \circ w = w' \circ f$ we get $f \circ s_\beta = s'_{f(\beta)} \circ f$. For a root $\gamma$ we apply both sides to $\gamma$ and get
$$ f(\gamma) - \langle\gamma, \beta\rangle f(\beta) = f(\gamma) - \langle f(\gamma), f(\beta)\rangle f(\beta) . $$
So $\langle\gamma, \beta\rangle = \langle f(\gamma), f(\beta)\rangle$. For negative $\beta$ both sides change the sign. So $f$ is an isomorphism of root systems.
:::

::: solution exr:dynk-f4
1. We have $|T(x)|^2 = \tfrac14\bigl((x_1 + x_2)^2 + (x_1 - x_2)^2 + (x_3 + x_4)^2 + (x_3 - x_4)^2\bigr) = \tfrac12|x|^2$. The images of the long vectors are $T(\varepsilon_1 + \varepsilon_2) = \varepsilon_1$, $T(\varepsilon_1 - \varepsilon_2) = \varepsilon_2$, $T(\varepsilon_3 + \varepsilon_4) = \varepsilon_3$ and $T(\varepsilon_3 - \varepsilon_4) = \varepsilon_4$. For $i \in \{1, 2\}$ and $j \in \{3, 4\}$ all coordinates of $T(\pm\varepsilon_i \pm \varepsilon_j)$ are $\pm\tfrac12$. The map $T$ is injective, so these $16$ vectors have $16$ different images. So $T(\Phi_l) = \Phi_s$. A computation gives $T(T(x)) = \tfrac12x$. So $2T(\Phi_s) = 2T(T(\Phi_l)) = \Phi_l$.

2. Let $\Phi = \Phi_l \cup \Phi_s$. (R1) holds. The lengths are $1$ and $\sqrt2$, and all coordinates are rational. So if $v$ and $cv$ are in $\Phi$, then $c = \pm1$, and (R2) holds.

Let $\alpha$ be long. The reflection of $\varepsilon_i - \varepsilon_j$ exchanges two coordinates. The one of $\varepsilon_i + \varepsilon_j$ exchanges them and changes both signs. So $s_\alpha$ maps $\Phi_l$ and $\Phi_s$ to themselves. The pairing $\langle\beta, \alpha\rangle = (\beta, \alpha)$ is a sum or a difference of two coordinates of $\beta$, so it is an integer for $\beta \in \Phi$.

Let $\alpha$ be short, so $\alpha = T(\alpha')$ with $\alpha'$ long. The map $T$ multiplies all inner products by $\tfrac12$. So $s_\alpha = T s_{\alpha'} T^{-1}$ and $\langle\beta, \alpha\rangle = \langle T^{-1}(\beta), \alpha'\rangle$. By part 1, $T^{-1}(\Phi_s) = \Phi_l$ and $T^{-1}(\Phi_l) = 2\Phi_s$. The first case applies to $\alpha'$. So the pairings are integers, $s_\alpha(\Phi_s) = T s_{\alpha'}(\Phi_l) = T(\Phi_l) = \Phi_s$ and $s_\alpha(\Phi_l) = T s_{\alpha'}(2\Phi_s) = 2T(\Phi_s) = \Phi_l$. So (R3) and (R4) hold.

3. $\Phi_l$ is the root system $D_4$. It is irreducible and spans $\mathbb{R}^4$. If $\Phi$ were the union of two orthogonal nonempty parts, $\Phi_l$ would be contained in one of them. Then the other part would be orthogonal to $\mathbb{R}^4$, which is impossible. So $\Phi$ is irreducible, of rank $4$ with $48$ roots. The other types of rank $4$ have $20$, $32$, $32$ and $24$ roots. So the type is $F_4$.
:::

::: solution exr:dynk-e8
1. There are $9 \cdot 8 = 72$ vectors $\varepsilon_i - \varepsilon_j$ and $2 \cdot \binom93 = 168$ others, so there are $240$. Let $M$ be the set of the vectors $ch + a$ in $E$ with $c \in \mathbb{Z}$ and $a \in \mathbb{Z}^9$. It is closed under sums and differences. A vector of $M$ has the coordinate sum $0$, so $\sum a_i = -3c$, and $(h, a) = -c$. Also $(h, h) = 1$. For $x = ch + a$ and $y = dh + b$ in $M$ we get
$$ (x, y) = cd + c(h, b) + d(h, a) + (a, b) = cd - cd - cd + (a, b) = (a, b) - cd \in \mathbb{Z} . $$

Now let $(x, x) = 2$. Since $3h$ has integer coordinates, we may take $c \in \{0, 1, -1\}$. If $c = 0$, then $x$ has integer coordinates with the sum $0$ and the squared length $2$, so $x = \varepsilon_i - \varepsilon_j$. If $c = 1$, then $\sum a_i^2 = 3$ and $\sum a_i = -3$. So $\sum(a_i^2 + a_i) = 0$. Every term is an integer $\geq 0$, so $a_i \in \{0, -1\}$, and exactly three of them are $-1$. So $x = h - \varepsilon_i - \varepsilon_j - \varepsilon_k$. For $c = -1$ we get the negatives of these. So $\Psi$ is the set of all $x \in M$ with $(x, x) = 2$.

The axioms follow as for $E_8$ in the text. $\Psi$ is finite, spans $E$ and does not contain $0$. All vectors have the same length, so (R2) holds. We have $\langle\beta, \alpha\rangle = (\beta, \alpha) \in \mathbb{Z}$. The vector $s_\alpha(\beta) = \beta - (\beta, \alpha)\alpha$ is in $M$ and has the length $\sqrt2$, so it is in $\Psi$.

2. Let $\gamma \in E$ have the coordinates $\gamma_i = \tfrac53 - i$ for $i \leq 8$ and $\gamma_9 = \tfrac{68}{3}$. The sum is $\tfrac{40}{3} - 36 + \tfrac{68}{3} = 0$, so $(\gamma, h) = 0$. We compute the products with $\Psi$ up to sign.

- For $i < j \leq 8$: $(\gamma, \varepsilon_i - \varepsilon_j) = j - i$.
- For $i \leq 8$: $(\gamma, \varepsilon_9 - \varepsilon_i) = 21 + i$.
- For $i < j < k \leq 8$: $(\gamma, h - \varepsilon_i - \varepsilon_j - \varepsilon_k) = i + j + k - 5 \geq 1$.
- For $i < j \leq 8$: $(\gamma, h - \varepsilon_i - \varepsilon_j - \varepsilon_9) = i + j - 26 \leq -11$.

All are integers and not $0$. The seven vectors $\varepsilon_i - \varepsilon_{i+1}$ have the value $1$, and so has $h - \varepsilon_1 - \varepsilon_2 - \varepsilon_3$. By @lem:dynk-base-test these $8$ roots form a base. The first seven form a chain of single edges. The last root has the product $-1$ with $\varepsilon_3 - \varepsilon_4$ and $0$ with the other six. So the diagram is $T_{5,3,2}$ with the third vertex of the chain in the middle, and this is $E_8$.

3. The system of part 2 of @prop:dynk-exceptional-roots has a base with the same diagram. By @thm:dynk-cartan-determines the two systems are isomorphic.
:::

::: solution exr:dynk-octonions
We use the rules $x \times (y \times z) = (x \cdot z)y - (x \cdot y)z$ and $u \cdot (x \times u') = -x \cdot (u \times u')$. We also use, for every $3 \times 3$ matrix $A$,
$$ A^\mathsf{T}(v \times v') + Av \times v' + v \times Av' = \operatorname{tr}(A)\,(v \times v') . $$
We call this the trace rule. The product of the left side with a vector $v''$ is $\det(v, v', Av'') + \det(Av, v', v'') + \det(v, Av', v'')$, and this is $\operatorname{tr}(A)\det(v, v', v'')$.

*Part 1.* Let $X = (a, b, u, w)$, $X' = (a', b', u', w')$ and $XX' = (P, Q, U, W)$.

For $D_A$: the first two components of $D_A(X)X' + XD_A(X')$ are $Au \cdot w' - u \cdot A^\mathsf{T}w' = 0$ and $-A^\mathsf{T}w \cdot u' + w \cdot Au' = 0$. The third one is $A(au' + b'u) + A^\mathsf{T}w \times w' + w \times A^\mathsf{T}w'$. By the trace rule for $A^\mathsf{T}$ and $\operatorname{tr}(A) = 0$ it is $AU$. The fourth one is $-A^\mathsf{T}W$ in the same way.

For $D_x$ we compute $D_x(X)X' + XD_x(X')$.

- First component: $-(x \cdot w)a' + (a - b)x \cdot w' - a(x \cdot w') + u \cdot (x \times u')$. This is $-x \cdot (a'w + bw' + u \times u') = -x \cdot W$. The second component is $x \cdot W$ by a similar computation.
- Third component: $-(x \cdot w)u' + (a - b)b'x - (x \times u) \times w' + a(a' - b')x + (x \cdot w')u - w \times (x \times u')$. Here $(x \times u) \times w' = (x \cdot w')u - (u \cdot w')x$ and $w \times (x \times u') = (w \cdot u')x - (w \cdot x)u'$. What remains is $(aa' - bb' + u \cdot w' - w \cdot u')x = (P - Q)x$.
- Fourth component: $a'(x \times u) + (x \cdot w)w' + (a - b)(x \times u') - (x \cdot w')w + b(x \times u') + (a' - b')(u \times x)$. This is $x \times (au' + b'u) - \bigl((x \cdot w')w - (x \cdot w)w'\bigr) = x \times U$.

So $D_x$ is a derivation. The map $\tau(a, b, u, w) = (b, a, -w, -u)$ is an automorphism of $\mathbb{O}$ with $\tau^2 = 1$, by a look at the formula of the product. We have $\tau D_y \tau = D^y$. So $D^y$ is a derivation too.

*Part 2.* Let $D$ be a derivation. From $1 \cdot 1 = 1$ we get $D(1) = 0$. Let $D(p) = (\alpha, \beta, x, y)$. From $p^2 = p$ we get $D(p) = D(p)p + pD(p) = (\alpha, 0, 0, y) + (\alpha, 0, x, 0)$. So $\alpha = \beta = 0$. Since $D_x(p) = (0, 0, x, 0)$ and $D^y(p) = (0, 0, 0, y)$, the derivation $D' = D - D_x - D^y$ has $D'(p) = 0$, and also $D'(m) = D'(1) - D'(p) = 0$.

The vectors $(0, 0, u, 0)$ are those $X$ with $pX = X$ and $Xp = 0$. So $D'$ maps this space to itself, and $D'(0, 0, u, 0) = (0, 0, Au, 0)$ for a matrix $A$. In the same way $D'(0, 0, 0, w) = (0, 0, 0, Bw)$. The product of $(0, 0, u, 0)$ and $(0, 0, 0, w')$ is $(u \cdot w')p$. So $Au \cdot w' + u \cdot Bw' = 0$ for all $u, w'$, and $B = -A^\mathsf{T}$. The product of $(0, 0, u, 0)$ and $(0, 0, u', 0)$ is $(0, 0, 0, u \times u')$. So $-A^\mathsf{T}(u \times u') = Au \times u' + u \times Au'$. By the trace rule, $\operatorname{tr}(A) = 0$. So $D' = D_A$. If $D_A + D_x + D^y = 0$, we apply it to $p$ and get $x = y = 0$, and then $A = 0$. So the dimension is $8 + 3 + 3 = 14$.

*Part 3.* Let $\mathfrak{g} = \operatorname{Der}(\mathbb{O})$. By part 2 a derivation is determined by its value on $p$ and its action on the vectors $(0, 0, u, 0)$. We use this to find the brackets.

- $[D_A, D_{A'}] = D_{[A, A']}$. So the $D_A$ form a copy of $\mathfrak{sl}_3$.
- $[D_A, D_x] = D_{Ax}$. Both sides send $p$ to $(0, 0, Ax, 0)$. On $(0, 0, u, 0)$ the left side gives $-A^\mathsf{T}(x \times u) - x \times Au$ in the fourth component, and this is $Ax \times u$ by the trace rule. With $\tau$ we get $[D_A, D^y] = D^{-A^\mathsf{T}y}$, since $\tau D_A \tau = D_{-A^\mathsf{T}}$.
- $[D_x, D_{x'}]$ sends $p$ to $(0, 0, 0, 2x \times x')$. So it is $D^{2x \times x'} + D_B$ for some $B$.
- $[D_x, D^y] = D_B$ with $B = (x \cdot y)I - 3xy^\mathsf{T}$. It sends $p$ to $0$. On $(0, 0, u, 0)$ it gives $-2(y \cdot u)x - y \times (x \times u) = (x \cdot y)u - 3(y \cdot u)x$ in the third component.

Let $H$ be the set of the $D_A$ with a diagonal matrix $A$ of trace $0$, and let $a_1, a_2, a_3$ be its entries. Then $H$ is abelian of dimension $2$. It acts on $D_{E_{ij}}$ by $a_i - a_j$, on $D_{e_i}$ by $a_i$ and on $D^{e_i}$ by $-a_i$. These $6 + 3 + 3 = 12$ functions on $H$ are not $0$ and different from each other. So only the elements of $H$ commute with $H$. So $H$ is a maximal toral subalgebra, and $\mathfrak{g}$ is the sum of $H$ and $12$ lines with different functions.

Let $I \neq 0$ be an ideal. It is a sum of weight spaces of $H$. If it contained only elements of $H$, then for $h \neq 0$ in $I$ some function would have a value $\lambda(h) \neq 0$, and its line would be in $I$. So $I$ contains one of the $12$ lines. If it contains $D_{E_{ij}}$, it contains $[D_{E_{ij}}, D_{e_j}] = D_{e_i}$. If it contains some $D_{e_i}$, it contains all $D_x$ by the action of $\mathfrak{sl}_3$. Then it contains $[D_x, D^y]$ for all $x$ and $y$. For $x = e_i$, $y = e_j$ with $i \neq j$ this is $-3D_{E_{ij}}$, and for $i = j$ it is $D_B$ with $B = I_3 - 3E_{ii}$, where $I_3$ is the unit matrix. These span the copy of $\mathfrak{sl}_3$. Finally $[D_A, D^y] = D^{-A^\mathsf{T}y}$ gives all $D^y$. So $I = \mathfrak{g}$. If $I$ contains some $D^{e_i}$, the same argument applies after $\tau$. So $\mathfrak{g}$ is simple. It has rank $2$ and $12$ roots, so its type is $G_2$. By @thm:dynk-classification it is isomorphic to $\mathfrak{g}_2$.
:::

::: solution exr:dynk-gabriel
1. Let $K_1 = \ker f$ and $K_2 = \ker(g \circ f)$. Then $K_1 \subseteq K_2$. Choose $A$ and $B$ with $K_2 = K_1 \oplus A$ and $V_1 = K_2 \oplus B$. The map $f$ is injective on $A \oplus B$, and $f(A) \subseteq \ker g$. If $b \in B$ and $g(f(b)) = 0$, then $b \in K_2$ and $b = 0$. So $g$ is injective on $f(B)$, and $f(B) \cap \ker g = 0$. Choose $C$ with $\ker g = f(A) \oplus C$ and $D$ with $V_2 = \ker g \oplus f(B) \oplus D$. Then $g$ is injective on $f(B) \oplus D$. Choose $F$ with $V_3 = g(f(B)) \oplus g(D) \oplus F$. So the representation is the direct sum of the six representations
$$ \begin{gathered} K_1 \to 0 \to 0, \quad A \to f(A) \to 0, \quad B \to f(B) \to g(f(B)), \\ 0 \to C \to 0, \quad 0 \to D \to g(D), \quad 0 \to 0 \to F . \end{gathered} $$
All maps in them that are not $0$ by necessity are isomorphisms. A basis of $K_1$, $A$, $B$, $C$, $D$ or $F$ splits each of them into copies of one representation of the table.

2. In each of the six representations the spaces have dimension $0$ or $1$. Suppose that one of them is a direct sum of two. Then each vertex with the space $k$ belongs to one of the two summands. If two such vertices are joined, the map between them is not $0$, so they belong to the same summand. The vertices with the space $k$ follow each other without a gap. So they all belong to one summand, and the other one is $0$. The positive roots of $A_3$ are $\varepsilon_i - \varepsilon_j = \alpha_i + \dots + \alpha_{j-1}$ for $i < j \leq 4$. Their coefficients are the six dimension vectors.

3. Now let $f \colon V_1 \to V_2$ and $g \colon V_3 \to V_2$. Put $P = f(V_1)$, $Q = g(V_3)$ and $J = P \cap Q$. Choose $P'$, $Q'$ and $R$ with $P = J \oplus P'$, $Q = J \oplus Q'$ and $V_2 = J \oplus P' \oplus Q' \oplus R$. Choose in $V_1$ a complement of $\ker f$. The map $f$ sends it isomorphically to $J \oplus P'$, so it is $A_1 \oplus A_2$ with $f(A_1) = J$ and $f(A_2) = P'$. In the same way $V_3 = \ker g \oplus B_1 \oplus B_2$ with $g(B_1) = J$ and $g(B_2) = Q'$. So the representation is the sum of
$$ \begin{gathered} \ker f \to 0 \leftarrow 0, \quad 0 \to 0 \leftarrow \ker g, \quad 0 \to R \leftarrow 0, \\ A_2 \to P' \leftarrow 0, \quad 0 \to Q' \leftarrow B_2, \quad A_1 \to J \leftarrow B_1 . \end{gathered} $$
All maps are isomorphisms where both spaces are not $0$. In the last one we take a basis of $J$ and its preimages in $A_1$ and $B_1$. We get copies of six representations with the dimension vectors of the table. They are indecomposable by the argument of part 2.
:::

::: solution exr:dynk-compute
The function `FiniteType` of the Go package of this chapter does the search. It keeps a matrix when the new principal minors are positive. `Connected` tests whether the graph is connected, and `Canonical` finds a common form for all reorderings of a matrix. The counts are $1, 5, 15, 88$ and $1, 3, 3, 5$.

A reordering gives the same matrix exactly when it is a symmetry of the diagram. So a type has $n!$ divided by the number of symmetries as its number of matrices.

| Rank | Matrices for each type | Sum |
| --- | --- | --- |
| $2$ | $A_2$: $2/2$, $B_2$: $2$, $G_2$: $2$ | $5$ |
| $3$ | $A_3$: $6/2$, $B_3$: $6$, $C_3$: $6$ | $15$ |
| $4$ | $A_4$: $24/2$, $B_4$: $24$, $C_4$: $24$, $D_4$: $24/6$, $F_4$: $24$ | $88$ |
:::

::: solution exr:dynk-lean
```lean
import Mathlib

example (ι R M N : Type*) [CommRing R] [CharZero R] [IsDomain R] [Finite ι]
    [AddCommGroup M] [Module R M] [AddCommGroup N] [Module R N]
    (P : RootPairing ι R M N) [P.EmbeddedG2] [P.IsIrreducible] :
    Nat.card ι = 12 :=
  RootPairing.EmbeddedG2.card_index_eq_twelve P
```

The roots are numbered by the finite type `ι`, so `Nat.card ι` is the number of roots. The statement says that an irreducible root system with a pairing $-3$ has $12$ roots. By the classification it is $G_2$. In our proof this is step 1 of @thm:dynk-diagrams: no other edge meets a triple edge.
:::
