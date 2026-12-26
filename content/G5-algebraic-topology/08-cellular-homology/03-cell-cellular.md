---
title: Cellular homology
---

Let $X$ be a CW complex with the skeleta $X^0 \subseteq X^1 \subseteq \cdots$, and put $X^{-1} = \varnothing$. Let $J_k$ be the set of its $k$-cells, and for $\alpha \in J_k$ let $\Phi_\alpha \colon D^k \to X$ and $\varphi_\alpha \colon S^{k-1} \to X^{k-1}$ be the characteristic map and the attaching map of @def:cw-characteristic-map. The proof of @thm:shom-simplicial-singular in Chapter 7 used the pairs $(X^k, X^{k-1})$ of the skeleta of a Delta complex. The same pairs work for each CW complex, and they give the cellular chains.

Fix once for all a generator $\iota_k$ of $H_k(D^k, S^{k-1})$ for each $k \ge 1$. This group is infinite cyclic, since the sequence of the pair gives $H_k(D^k, S^{k-1}) \cong \tilde{H}_{k-1}(S^{k-1})$, as $D^k$ is contractible. For $k = 0$ let $\iota_0$ be the class of the point $D^0$.

::: lemma lem:cell-skeleta (The homology of the skeleta) {lean="none: the statement uses relative homology, which Mathlib does not have"}
Let $X$ be a CW complex.

1. The group $H_k(X^k, X^{k-1})$ is free abelian with the basis $e_\alpha = \Phi_{\alpha *}(\iota_k)$ for $\alpha \in J_k$, and $H_n(X^k, X^{k-1}) = 0$ for $n \neq k$.
2. $H_n(X^k) = 0$ for $n > k$.
3. For $n < k$ the inclusion $X^k \to X$ induces an isomorphism $H_n(X^k) \to H_n(X)$.
:::

::: proof
For part 1 let $k \ge 1$, since $X^0$ is a discrete set and the case $k = 0$ is @thm:shom-h0. Let $V$ be the union of $X^{k-1}$ and the images $\Phi_\alpha(\{ x : |x| \ge \frac{1}{2} \})$. Radial projection in each cell deformation retracts $V$ onto $X^{k-1}$, and it is continuous by @cor:htpy-quotient-homotopy. The set $V$ is closed, and its interior contains $X^{k-1}$, so $(X^k, X^{k-1})$ is a good pair (@def:exc-good-pair). So is the disjoint union of the pairs $(D^k_\alpha, S^{k-1}_\alpha)$ for $\alpha \in J_k$.

The maps $\Phi_\alpha$ give a map of pairs $\Phi$ from this disjoint union to $(X^k, X^{k-1})$. The space $X^k$ has the quotient topology from $X^{k-1} \sqcup \bigsqcup_\alpha D^k_\alpha$, by @def:cw-complex. So $X^k / X^{k-1}$ is the quotient of $\bigsqcup_\alpha D^k_\alpha$ in which all the boundary spheres are collapsed to one point, and $\Phi$ induces a homeomorphism of the two quotients. By @prop:exc-good-pair-quotient, $\Phi_*$ is an isomorphism on all $H_n$. A singular simplex has a path connected image, so the chains of a disjoint union are the direct sum of the chains of its pieces. So $H_n(X^k, X^{k-1})$ is the direct sum of copies of $H_n(D^k, S^{k-1})$, which is $\mathbb{Z} \iota_k$ for $n = k$ and $0$ for $n \neq k$ by @thm:exc-spheres.

For part 2 consider the sequence of the pair
$$ H_n(X^{k-1}) \to H_n(X^k) \to H_n(X^k, X^{k-1}) . $$
For $n > k$ the right group is $0$ by part 1, so the left map is onto. By induction, $H_n(X^k)$ is the image of $H_n(X^0)$, which is $0$ for $n > 0$.

For part 3, the sequence of the pair $(X^{m+1}, X^m)$ gives
$$ H_{n+1}(X^{m+1}, X^m) \to H_n(X^m) \to H_n(X^{m+1}) \to H_n(X^{m+1}, X^m) . $$
For $m \ge k > n$ both outer groups are $0$ by part 1. So $H_n(X^k) \to H_n(X^m)$ is an isomorphism for all $m \ge k$. If $X$ has finite dimension $N$, take $m = N$, and $X^N = X$. In general, a singular chain of $X$ is a finite sum of simplices with compact images. By @thm:cw-compact-finite each compact set meets finitely many cells, so the chain lies in some skeleton $X^m$. So each cycle of $X$ lies in some $X^m$, and a cycle of $X^k$ that bounds in $X$ bounds in some $X^m$. Hence $H_n(X^k) \to H_n(X)$ is onto and injective.
:::

## The cellular chain complex

The sequences of the pairs $(X^k, X^{k-1})$ fit together in the diagram of @fig:cell-cellular-diagram. Let $\partial_k \colon H_k(X^k, X^{k-1}) \to H_{k-1}(X^{k-1})$ be the boundary map of the pair $(X^k, X^{k-1})$, and let $j_k \colon H_k(X^k) \to H_k(X^k, X^{k-1})$ be the map of the inclusion. Put
$$ d_k = j_{k-1} \circ \partial_k \colon H_k(X^k, X^{k-1}) \to H_{k-1}(X^{k-1}, X^{k-2}) . $$ {#eq:cell-dk}
Then $d_{k-1} d_k = j_{k-2} \, (\partial_{k-1} \, j_{k-1}) \, \partial_k = 0$, since $\partial_{k-1} \, j_{k-1}$ is the composite of two consecutive maps in the sequence of the pair $(X^{k-1}, X^{k-2})$.

::: figure fig:cell-cellular-diagram {fig=g5-cell-cellular-diagram width=0.95}
The diagram that defines the cellular boundary. The horizontal row is the cellular chain complex, with $d_{n+1} = j_n \partial_{n+1}$ and $d_n = j_{n-1} \partial_n$. The diagonal pieces are parts of the sequences of the pairs $(X^{n+1}, X^n)$, $(X^n, X^{n-1})$ and $(X^{n-1}, X^{n-2})$. The groups $H_n(X^{n-1})$ and $H_{n-1}(X^{n-2})$ are $0$, and $H_n(X^{n+1}) \cong H_n(X)$.
:::

::: definition def:cell-cellular-complex (Cellular chain complex) {lean="none: the definition uses relative homology, which Mathlib does not have"}
Let $X$ be a CW complex. The **cellular chain complex** of $X$ is the chain complex with the groups $C^{\mathrm{CW}}_k(X) = H_k(X^k, X^{k-1})$ and the boundary maps $d_k$ of @eq:cell-dk, with $d_0 = 0$. Its homology $H^{\mathrm{CW}}_k(X)$ is the **cellular homology** of $X$.
:::

By @lem:cell-skeleta, $C^{\mathrm{CW}}_k(X)$ is free abelian on the $k$-cells. For a finite complex it is $\mathbb{Z}^{c_k}$, with $c_k$ the number of $k$-cells. So cellular homology is computed from integer matrices, as in Chapter 6, but with one row and one column for each cell and not for each simplex.

::: theorem thm:cell-cellular-singular (Cellular and singular homology agree) {lean="none: the statement uses the cellular chain complex, which this library has not defined yet"}
For each CW complex $X$ and each $n \ge 0$, $H^{\mathrm{CW}}_n(X) \cong H_n(X)$.
:::

::: proof
We read the diagram of @fig:cell-cellular-diagram. By part 2 of @lem:cell-skeleta, $H_n(X^{n-1}) = 0$, so the sequence of the pair $(X^n, X^{n-1})$ shows that $j_n$ is injective. In the same way $j_{n-1}$ is injective, since $H_{n-1}(X^{n-2}) = 0$.

First, $\ker d_n = \ker (j_{n-1} \partial_n) = \ker \partial_n$, since $j_{n-1}$ is injective. By exactness at $H_n(X^n, X^{n-1})$, $\ker \partial_n = \operatorname{im} j_n$. As $j_n$ is injective, it maps $H_n(X^n)$ isomorphically onto $\ker d_n$.

Second, $\operatorname{im} d_{n+1} = j_n(\operatorname{im} \partial_{n+1})$. So $j_n$ induces an isomorphism
$$ H_n(X^n) / \operatorname{im} \partial_{n+1} \to \ker d_n / \operatorname{im} d_{n+1} = H^{\mathrm{CW}}_n(X) . $$
Third, the sequence of the pair $(X^{n+1}, X^n)$ reads
$$ H_{n+1}(X^{n+1}, X^n) \xrightarrow{\partial_{n+1}} H_n(X^n) \to H_n(X^{n+1}) \to H_n(X^{n+1}, X^n) = 0 . $$
So $H_n(X^{n+1}) \cong H_n(X^n) / \operatorname{im} \partial_{n+1}$. Last, $H_n(X^{n+1}) \cong H_n(X)$ by part 3 of @lem:cell-skeleta. Putting the four isomorphisms together gives $H^{\mathrm{CW}}_n(X) \cong H_n(X)$.
:::

Two facts follow at once. If $X$ has dimension $N$, then $H_n(X) = 0$ for $n > N$, since $C^{\mathrm{CW}}_n(X) = 0$. And if $X$ has $c_n$ cells of dimension $n$, then $H_n(X)$ is generated by at most $c_n$ elements, as a quotient of a subgroup of $\mathbb{Z}^{c_n}$. A complex with no two cells in neighbouring dimensions has all its cellular boundaries $0$. So if all cells have even dimension, $H_n(X)$ is free on the $n$-cells.

## The boundary by degrees

The definition of $d_k$ uses homology, and a formula in terms of the attaching maps is needed for computation. For $\beta \in J_{k-1}$, let $S^{k-1}_\beta = D^{k-1} / S^{k-2}$, with the generator of $H_{k-1}$ given by $\iota_{k-1}$ under @prop:exc-good-pair-quotient. Let
$$ q_\beta \colon X^{k-1} \to X^{k-1} / (X^{k-1} \setminus e_\beta) \cong S^{k-1}_\beta $$
collapse everything outside the open cell $e_\beta$ to one point. The homeomorphism comes from $\Phi_\beta$, as in the proof of @lem:cell-skeleta. Give $S^{k-1} = \partial D^k$ the generator $\partial \iota_k$ of $\tilde{H}_{k-1}(S^{k-1})$.

::: theorem thm:cell-boundary-formula (The cellular boundary formula) {lean="none: the statement uses the cellular chain complex, which this library has not defined yet"}
Let $X$ be a CW complex, and let $\alpha \in J_k$.

1. For $k \ge 2$, $d_k(e_\alpha) = \sum_{\beta \in J_{k-1}} d_{\alpha \beta} \, e_\beta$, where $d_{\alpha \beta}$ is the degree of the map $q_\beta \circ \varphi_\alpha \colon S^{k-1} \to S^{k-1}_\beta$. Only finitely many of the $d_{\alpha \beta}$ are nonzero.
2. For $k = 1$, choose $\iota_1$ with $\partial \iota_1 = [1] - [-1]$ in $\tilde{H}_0(S^0)$. Then $d_1(e_\alpha) = \varphi_\alpha(1) - \varphi_\alpha(-1)$, the end point minus the starting point.
:::

::: proof
For part 1 consider the diagram
$$ \begin{array}{ccccc} H_k(D^k, S^{k-1}) & \xrightarrow{\Phi_{\alpha *}} & H_k(X^k, X^{k-1}) & & \\ \downarrow \partial & & \downarrow \partial_k & & \\ \tilde{H}_{k-1}(S^{k-1}) & \xrightarrow{\varphi_{\alpha *}} & \tilde{H}_{k-1}(X^{k-1}) & \xrightarrow{q_*} & \tilde{H}_{k-1}(X^{k-1} / X^{k-2}) \end{array} $$
with $q$ the quotient map. The square commutes, since $\Phi_\alpha$ is a map of pairs that restricts to $\varphi_\alpha$ on $S^{k-1}$. The left map is an isomorphism, as $D^k$ is contractible. By @prop:exc-good-pair-quotient, $q_*$ is $j_{k-1}$ followed by the isomorphism $H_{k-1}(X^{k-1}, X^{k-2}) \cong \tilde{H}_{k-1}(X^{k-1} / X^{k-2})$. So $d_k(e_\alpha)$ corresponds to $q_* \varphi_{\alpha *}(\partial \iota_k)$.

The map $q_\beta$ factors through $X^{k-1} / X^{k-2}$, as $X^{k-2}$ lies outside $e_\beta$. Let $\bar{q}_\beta \colon X^{k-1} / X^{k-2} \to S^{k-1}_\beta$ be the induced map. The composite $\bar{q}_\beta \circ q \circ \Phi_\gamma$ on $(D^{k-1}, S^{k-2})$ is constant for $\gamma \neq \beta$, and it is the quotient map onto $S^{k-1}_\beta$ for $\gamma = \beta$. So $\bar{q}_{\beta *}$ sends the class of $e_\gamma$ to $0$ for $\gamma \neq \beta$ and to the generator for $\gamma = \beta$. It reads off the coefficient of $e_\beta$. Applied to $q_* \varphi_{\alpha *}(\partial \iota_k)$, it gives $(q_\beta \circ \varphi_\alpha)_*(\partial \iota_k) = d_{\alpha \beta}$ times the generator. The image $\varphi_\alpha(S^{k-1})$ is compact, so it meets only finitely many cells (@thm:cw-compact-finite). For the other $\beta$, $q_\beta \circ \varphi_\alpha$ is constant, and $d_{\alpha \beta} = 0$.

For part 2, $\partial_1(e_\alpha) = \varphi_{\alpha *}([1] - [-1]) = [\varphi_\alpha(1)] - [\varphi_\alpha(-1)]$ in $H_0(X^0)$, and $j_0$ is the identity of $H_0(X^0)$.
:::

The integer $d_{\alpha \beta}$ is often found with @lem:cell-local-sum. Choose a point $y$ in the open cell $e_\beta$ whose preimage under $\varphi_\alpha$ is finite. Suppose that $q_\beta \circ \varphi_\alpha$ maps a neighbourhood $U$ of each preimage $x$ homeomorphically onto a neighbourhood $V$ of $y$. Then it maps the local group $H_{k-1}(U, U \setminus x)$ isomorphically onto $H_{k-1}(V, V \setminus y)$, so each preimage contributes $+1$ or $-1$. For a $2$-cell attached along a word, the preimages of a point inside the edge $x$ are the places where the word reads $x$ or $x^{-1}$. Each $x$ contributes $+1$ and each $x^{-1}$ contributes $-1$, and this is the count of @sec:cell-examples.

::: check chk:cell-cellular
1. Show that a CW complex whose cells all have odd dimension at least $3$, together with one $0$-cell, has all its cellular boundaries $0$.
2. A finite graph is a CW complex of dimension $1$. Use part 2 of @thm:cell-boundary-formula to show that its cellular complex is the simplicial complex of Chapter 6 when the graph is a simplicial complex.
3. A CW complex $X$ has $c_0 = 1$, $c_1 = 3$, $c_2 = 3$ and no other cells. What are the largest possible ranks of $H_1(X)$ and $H_2(X)$?
:::
