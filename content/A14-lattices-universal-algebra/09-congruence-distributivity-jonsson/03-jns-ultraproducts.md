---
title: Reduced products and ultraproducts
---

Jónsson's lemma replaces products by ultraproducts. F2 builds ultraproducts of structures (@def:lsk-ultraproduct). This section builds them again for algebras, through congruences of the product, because the proof of the lemma works inside the congruence lattice.

Fix a nonempty set $I$ and algebras $A_i$ for $i \in I$, and let $P = \prod_{i \in I} A_i$. As in F2, we write $a(i)$ for the coordinate $i$ of $a \in P$. For $a, b \in P$ put
$$ \lVert a = b \rVert = \{ i \in I : a(i) = b(i) \} , $$
the set of the coordinates where $a$ and $b$ agree. For $J \subseteq I$ put
$$ \theta_J = \{ (a, b) \in P^2 : J \subseteq \lVert a = b \rVert \} . $$

::: lemma lem:jns-theta-j (Agreement on a set of coordinates) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $J, K \subseteq I$.

1. $\theta_J$ is the kernel of the homomorphism $a \mapsto a|_J$ of $P$ onto $\prod_{i \in J} A_i$, so $\theta_J \in \operatorname{Con} P$.
2. $\theta_I = \Delta_P$ and $\theta_\varnothing = \nabla_P$.
3. If $J \subseteq K$, then $\theta_K \subseteq \theta_J$.
4. $\theta_{J \cup K} = \theta_J \cap \theta_K$.
:::

::: proof
(1) The operations of both products act coordinate by coordinate, so restriction to $J$ is a homomorphism. It is onto. Indeed, each element of $\prod_{i \in J} A_i$ extends to an element of $P$: choose one coordinate in $A_i$ for each $i \notin J$. Two elements have the same restriction exactly when they agree on $J$. A kernel is a congruence (@def:alc-kernel). For $J = \varnothing$ the target has one element, the empty family.

(2), (3) and (4) follow from the definition: $J \cup K \subseteq \lVert a = b \rVert$ holds exactly when $J$ and $K$ both lie in $\lVert a = b \rVert$.
:::

The proof of (1) chooses an element of $A_i$ for each $i \notin J$. This needs the axiom of choice, unless we already know an element of $P$. Later proofs use only the congruence property of $\theta_J$. It holds without choice, because it is the kernel of the restriction map into $\prod_{i \in J} A_i$, onto or not.

Recall from F3 that a filter on $I$ is a family $\mathcal{F}$ of subsets of $I$ with $I \in \mathcal{F}$ and $\varnothing \notin \mathcal{F}$ (@def:club-filter). It is closed under supersets and under intersections of two members. It is an ultrafilter when it contains $J$ or $I \setminus J$ for each $J \subseteq I$ (@def:club-ultrafilter).

::: proposition prop:jns-filter-congruence (The congruence of a filter) {lean="none: Mathlib has Filter.Germ at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $\mathcal{F}$ be a filter on $I$. The relation
$$ \theta_{\mathcal{F}} = \{ (a, b) \in P^2 : \lVert a = b \rVert \in \mathcal{F} \} $$
is a congruence of $P$, and $\theta_{\mathcal{F}} = \bigcup_{J \in \mathcal{F}} \theta_J$.
:::

::: proof
If $(a, b) \in \theta_J$ with $J \in \mathcal{F}$, then $\lVert a = b \rVert \supseteq J$ lies in $\mathcal{F}$. Conversely, if $J = \lVert a = b \rVert \in \mathcal{F}$, then $(a, b) \in \theta_J$. This proves the equality.

$\theta_{\mathcal{F}}$ is reflexive, since $\lVert a = a \rVert = I$, and it is symmetric. It is transitive, since $\lVert a = c \rVert \supseteq \lVert a = b \rVert \cap \lVert b = c \rVert$. Let $f$ be a basic operation of arity $r$, and let $(a_k, b_k) \in \theta_{\mathcal{F}}$ for $k = 1, \dots, r$. Then
$$ \lVert f(a_1, \dots, a_r) = f(b_1, \dots, b_r) \rVert \supseteq \lVert a_1 = b_1 \rVert \cap \dots \cap \lVert a_r = b_r \rVert , $$
and the right side lies in $\mathcal{F}$. For $r = 0$ the left side is $I$. So $\theta_{\mathcal{F}}$ is compatible.
:::

::: definition def:jns-reduced-product (Reduced product, ultraproduct) {lean="none: Mathlib has Filter.Product at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $\mathcal{F}$ be a filter on $I$. The *reduced product* of the $A_i$ by $\mathcal{F}$ is
$$ \prod_{i \in I} A_i / \mathcal{F} = P / \theta_{\mathcal{F}} , $$
and $[a]$ denotes the class of $a \in P$. When $\mathcal{U}$ is an ultrafilter on $I$, the reduced product $\prod_{i \in I} A_i / \mathcal{U}$ is an *ultraproduct*. When all $A_i$ equal one algebra $A$, it is an *ultrapower* $A^I / \mathcal{U}$. For a class $\mathcal{K}$ of algebras, $\mathsf{P}_{\mathrm{u}}(\mathcal{K})$ is the class of the algebras isomorphic to an ultraproduct $\prod_{i \in I} A_i / \mathcal{U}$ of members $A_i$ of $\mathcal{K}$. Here $I$ is a nonempty set.
:::

A filter on the empty set does not exist, since it would contain $\varnothing = I$. This is why $I$ is nonempty. An algebra is a structure whose language has no relation symbols. For such a structure, the relation $\sim_U$ of @def:lsk-ultraproduct is $\theta_{\mathcal{U}}$, and its operations are those of $P / \theta_{\mathcal{U}}$. So the two definitions give the same ultraproduct, and Łoś's theorem (@thm:lsk-los) applies to it.

As with the other operators, we write $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K})$ for $\mathsf{H}(\mathsf{S}(\mathsf{P}_{\mathrm{u}}(\mathcal{K})))$, so $\mathsf{H}$ acts last. Each ultraproduct is a quotient of a product, so $\mathsf{P}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{HP}(\mathcal{K})$ and $\mathsf{HSP}_{\mathrm{u}}(\mathcal{K}) \subseteq \mathsf{V}(\mathcal{K})$. A principal ultrafilter gives back a factor (@exr:jns-principal-filter), so $\mathcal{K} \subseteq \mathsf{P}_{\mathrm{u}}(\mathcal{K})$.

::: example ex:jns-chains (An ultraproduct of finite chains)
For $n \geq 1$ let $C_n$ be the chain $\{1, \dots, n\}$ as a lattice, and let $\mathcal{U}$ be a nonprincipal ultrafilter on $\mathbb{N}_{\geq 1}$. Such an ultrafilter exists by the ultrafilter lemma applied to the filter of the cofinite sets (@thm:club-ultrafilter-exists), which uses the axiom of choice. By @prop:club-finite-principal it contains each cofinite set. Let $C = \prod_n C_n / \mathcal{U}$.

The sentence $\forall x \forall y\, (x \wedge y \approx x \;\text{or}\; x \wedge y \approx y)$ holds in each $C_n$. By Łoś's theorem it holds in $C$, so $C$ is a chain. For $k \geq 1$, the sentence that says "there are at least $k$ elements" holds in $C_n$ for all $n \geq k$. This is a cofinite set, so the sentence holds in $C$. So $C$ is an infinite chain, and $\mathsf{P}_{\mathrm{u}}$ produces algebras that are not in $\mathsf{I}(\{C_n : n \geq 1\})$.
:::

Finite algebras behave differently. The next proposition follows Burris and Sankappanavar [@burrissankappanavar1981, Chapter IV, Lemma 6.5, pp. 146-147], and it needs neither Łoś's theorem nor the axiom of choice.

::: proposition prop:jns-finite-ultraproduct (Ultraproducts of finitely many finite algebras) {lean="none: Mathlib has the instance FirstOrder.Language.Ultraproduct.structure on Filter.Product at commit fc4f59e577f; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $\mathcal{K} = \{B_1, \dots, B_r\}$ be a finite set of finite algebras. Then each member of $\mathsf{P}_{\mathrm{u}}(\mathcal{K})$ is isomorphic to some $B_k$.
:::

::: proof
Let $C = \prod_{i \in I} A_i / \mathcal{U}$ with all $A_i \in \mathcal{K}$. The sets $J_k = \{ i \in I : A_i = B_k \}$ cover $I$. By @prop:club-ultrafilter-char (3) and induction on $r$, some $J_k$ lies in $\mathcal{U}$. Fix it, and write $B = B_k$ and $J = J_k$. Then $I \setminus J \notin \mathcal{U}$, since $J \cap (I \setminus J) = \varnothing$.

Fix one element $e_l \in B_l$ for each $l \leq r$; these are finitely many choices. For $b \in B$ let $\hat{b} \in P$ have $\hat{b}(i) = b$ for $i \in J$, and $\hat{b}(i) = e_l$ when $i \notin J$ and $A_i = B_l$. Define $d \colon B \to C$ by $d(b) = [\hat{b}]$.

$d$ is a homomorphism. Let $f$ be a basic operation of arity $n$ and $b_1, \dots, b_n \in B$. The elements $f(\hat{b}_1, \dots, \hat{b}_n)$ and $\widehat{f(b_1, \dots, b_n)}$ of $P$ agree on $J \in \mathcal{U}$. So they have the same class, and $f(d(b_1), \dots, d(b_n)) = d(f(b_1, \dots, b_n))$.

$d$ is injective. If $b \ne b'$, then $\lVert \hat{b} = \hat{b}' \rVert \subseteq I \setminus J$, so it does not lie in $\mathcal{U}$.

$d$ is onto. Let $a \in P$. For $b \in B$ put $S_b = \{ i \in J : a(i) = b \}$. These finitely many sets cover $J \in \mathcal{U}$, so some $S_b$ lies in $\mathcal{U}$, as before. Now $\lVert a = \hat{b} \rVert \supseteq S_b$, so $[a] = d(b)$.
:::

Łoś's theorem gives a second proof of surjectivity. A first-order sentence $\sigma$ says that there are exactly $|B|$ elements, and it holds in $A_i$ for all $i \in J$. So $|C| = |B|$, and the injective map $d$ is onto.

The last tool of this section finds an ultrafilter inside a given family of sets. Its proof uses Zorn's lemma.

::: lemma lem:jns-ultrafilter-inside (An ultrafilter inside a family) {lean="none: Mathlib has the structure Ultrafilter at commit fc4f59e577f, but not this lemma; the tie waits for Math3/A14/Ch09Jonsson.lean"}
Let $I$ be a nonempty set, and let $W$ be a family of subsets of $I$ with these properties:

(i) $I \in W$;

(ii) if $J \in W$ and $J \subseteq K \subseteq I$, then $K \in W$;

(iii) if $J \cup K \in W$, then $J \in W$ or $K \in W$.

Then there is an ultrafilter $\mathcal{U}$ on $I$ with $\mathcal{U} \subseteq W$.
:::

::: proof
If $\varnothing \in W$, then $W$ is the set of all subsets of $I$, by (ii). Then the principal ultrafilter at any point of $I$ lies in $W$.

Let $\varnothing \notin W$. Let $\Phi$ be the set of the filters $\mathcal{F}$ on $I$ with $\mathcal{F} \subseteq W$, ordered by inclusion. We apply Zorn's lemma (@thm:cho-zorn), which uses the axiom of choice. The family $\{I\}$ is a filter, since $I \ne \varnothing$, and it lies in $W$ by (i). It is an upper bound of the empty chain. Let $\mathcal{C}$ be a nonempty chain in $\Phi$. Its union contains $I$, not $\varnothing$, and it is closed under supersets. Two members of the union lie in one filter of $\mathcal{C}$, so their intersection lies in the union. So the union is a filter inside $W$, an upper bound of $\mathcal{C}$. Zorn's lemma gives a maximal element $\mathcal{F}$ of $\Phi$.

We show that $\mathcal{F}$ is an ultrafilter. Let $J \subseteq I$. Suppose first that $J \cap F \in W$ for all $F \in \mathcal{F}$. Let $\mathcal{G}$ be the family of the sets $K \subseteq I$ with $K \supseteq J \cap F$ for some $F \in \mathcal{F}$. Then $\mathcal{G} \subseteq W$ by (ii), so $\varnothing \notin \mathcal{G}$. Also $I \in \mathcal{G}$, $\mathcal{G}$ is closed under supersets, and $(J \cap F) \cap (J \cap F') = J \cap (F \cap F')$ shows that it is closed under intersections. So $\mathcal{G} \in \Phi$. It contains $\mathcal{F}$, so $\mathcal{G} = \mathcal{F}$ by maximality. Hence $J \in \mathcal{F}$, as $J \supseteq J \cap I$. In the same way, if $(I \setminus J) \cap F \in W$ for all $F \in \mathcal{F}$, then $I \setminus J \in \mathcal{F}$.

Suppose that neither case holds. Then there are $F_1, F_2 \in \mathcal{F}$ with $J \cap F_1 \notin W$ and $(I \setminus J) \cap F_2 \notin W$. Put $F = F_1 \cap F_2 \in \mathcal{F} \subseteq W$. Then $F = (J \cap F) \cup ((I \setminus J) \cap F)$, so (iii) puts $J \cap F$ or $(I \setminus J) \cap F$ in $W$. By (ii), $J \cap F_1$ or $(I \setminus J) \cap F_2$ lies in $W$, a contradiction.
:::

@fig:jns-ultrafilter shows a small case. Burris and Sankappanavar state the lemma in this form and prove it with a maximal ideal [@burrissankappanavar1981, Chapter IV, Lemma 6.6, p. 147].

::: figure fig:jns-ultrafilter {fig=a14-jns-ultrafilter width=0.6}
The subsets of $I = \{1, 2, 3\}$. The shaded sets are the sets that meet $\{1, 2\}$, and they form the family $W$. It satisfies (i), (ii) and (iii) of @lem:jns-ultrafilter-inside, but it is not a filter, since $\{1\} \cap \{2\} = \varnothing$. The ultrafilter of the sets that contain $1$, drawn in bold, lies inside $W$.
:::

::: check chk:jns-ultraproducts

1. Let $I = \{1, 2\}$ and $\mathcal{F} = \{I\}$. Describe $\theta_{\mathcal{F}}$ and $\prod_{i \in I} A_i / \mathcal{F}$.
2. In @fig:jns-ultrafilter, find a second ultrafilter inside $W$. Is the ultrafilter of the sets that contain $3$ inside $W$?
:::
