---
title: Fibre products exist
---

## The affine case

For rings the pullback goes over into a pushout, and the pushout of commutative rings is the tensor product.

::: lemma lem:fpr-affine (Fibre products of affine schemes)
Let $R \to A$ and $R \to B$ be ring homomorphisms. Then $\operatorname{Spec}(A \otimes_R B)$ is a fibre product of $\operatorname{Spec} A$ and $\operatorname{Spec} B$ over $\operatorname{Spec} R$. The projections belong to $a \mapsto a \otimes 1$ and $b \mapsto 1 \otimes b$.
:::

::: proof
Let $T$ be a scheme and $\Gamma = \Gamma(T, \mathcal{O}_T)$. By @thm:aff-adjunction a pair of morphisms $T \to \operatorname{Spec} A$ and $T \to \operatorname{Spec} B$ is a pair of homomorphisms $\alpha : A \to \Gamma$ and $\beta : B \to \Gamma$. The morphisms agree over $\operatorname{Spec} R$ exactly when $\alpha$ and $\beta$ agree on $R$. By part 3 of @thm:tnsm-algebra such pairs correspond to the homomorphisms $\gamma : A \otimes_R B \to \Gamma$ with $\gamma(a \otimes 1) = \alpha(a)$ and $\gamma(1 \otimes b) = \beta(b)$. By @thm:aff-adjunction again, these are the morphisms $T \to \operatorname{Spec}(A \otimes_R B)$ with the right composites.
:::

::: lean lem:fpr-affine
:::

The test scheme $T$ is any scheme here. So the affine scheme $\operatorname{Spec}(A \otimes_R B)$ has the universal property in the category of all schemes. The next lemma cuts fibre products into pieces.

::: lemma lem:fpr-open (Open pieces of a fibre product) {lean="none: the proof is long and is left to a later pass"}
Let $P = X \times_S Y$ with the projections $p$ and $q$ exist. Let $U \subseteq X$ and $V \subseteq Y$ be open subschemes. Then the open subscheme $p^{-1}(U) \cap q^{-1}(V)$ of $P$, with the restrictions of $p$ and $q$, is a fibre product of $U$ and $V$ over $S$. In particular $p^{-1}(U) = U \times_S Y$.
:::

::: proof
Let $a : T \to U$ and $b : T \to V$ be morphisms that agree over $S$. As morphisms to $X$ and $Y$ they give exactly one $h : T \to P$ with $p \circ h = a$ and $q \circ h = b$. The image of $h$ lies in $p^{-1}(U) \cap q^{-1}(V)$. So $h$ is the same as a morphism to this open subscheme (@sec:lrs-open).
:::

## The two gluings

::: theorem thm:fpr-existence (Fibre products exist)
Let $f : X \to S$ and $g : Y \to S$ be morphisms of schemes.

1. The fibre product $X \times_S Y$ exists.
2. Let $W = \operatorname{Spec} R$ be an affine open set of $S$. Let $U = \operatorname{Spec} A$ and $V = \operatorname{Spec} B$ be affine open sets of $X$ and $Y$ with $f(U) \subseteq W$ and $g(V) \subseteq W$. Then $p^{-1}(U) \cap q^{-1}(V)$ is the affine open set $\operatorname{Spec}(A \otimes_R B)$ of $X \times_S Y$. The sets of this form cover $X \times_S Y$.
:::

::: proof
*Step 1. Gluing over a cover of $X$.* Let $X = \bigcup_i X_i$ be an open cover for which all fibre products $P_i = X_i \times_S Y$ exist, with projections $p_i$ and $q_i$. We show that $X \times_S Y$ exists. Put $X_{ij} = X_i \cap X_j$ and $P_{ij} = p_i^{-1}(X_{ij})$, an open subscheme of $P_i$.

*The transition maps.* By @lem:fpr-open both $P_{ij}$ and $P_{ji}$ are fibre products of $X_{ij}$ and $Y$ over $S$. So there is exactly one isomorphism $\varphi_{ij} : P_{ij} \to P_{ji}$ with
$$ p_j \circ \varphi_{ij} = p_i , \qquad q_j \circ \varphi_{ij} = q_i . $$ {#eq:fpr-transition}

*The cocycle condition.* Put $X_{ijl} = X_i \cap X_j \cap X_l$. Then $P_{ij} \cap P_{il} = p_i^{-1}(X_{ijl})$. By @eq:fpr-transition the isomorphism $\varphi_{ij}$ sends this set onto $p_j^{-1}(X_{ijl}) = P_{ji} \cap P_{jl}$. On $P_{ij} \cap P_{il}$ we have two morphisms to $p_l^{-1}(X_{ijl})$, namely $\varphi_{jl} \circ \varphi_{ij}$ and $\varphi_{il}$. By @eq:fpr-transition both have the composite $p_i$ with $p_l$ and the composite $q_i$ with $q_l$. The target is a fibre product of $X_{ijl}$ and $Y$, so the two morphisms are equal.

*The glued scheme.* By @thm:schm-glue there is a scheme $P$ with isomorphisms $\psi_i$ from $P_i$ to open subschemes that cover $P$. Moreover, $\psi_i(P_{ij}) = \psi_i(P_i) \cap \psi_j(P_j)$, and $\psi_i = \psi_j \circ \varphi_{ij}$ on $P_{ij}$. By @eq:fpr-transition and part 2 of that theorem the $p_i$ glue to a morphism $p : P \to X$, and the $q_i$ glue to $q : P \to Y$. We have $f \circ p = g \circ q$, since this holds on each piece. Moreover,
$$ p^{-1}(X_i) = \psi_i(P_i) . $$ {#eq:fpr-preimage}
The inclusion $\supseteq$ holds by construction. Conversely, let $z = \psi_j(w)$ with $p(z) \in X_i$. Then $p_j(w) \in X_{ij}$, so $w \in P_{ji}$ and $z \in \psi_j(P_{ji}) \subseteq \psi_i(P_i)$.

*The universal property.* Let $a : T \to X$ and $b : T \to Y$ agree over $S$. The open sets $T_i = a^{-1}(X_i)$ cover $T$. For each $i$ there is exactly one $h_i : T_i \to P_i$ with $p_i \circ h_i = a|_{T_i}$ and $q_i \circ h_i = b|_{T_i}$. If $h : T \to P$ has the composites $a$ and $b$, then $h(T_i) \subseteq p^{-1}(X_i) = \psi_i(P_i)$. So $h|_{T_i} = \psi_i \circ h_i$ by the uniqueness of $h_i$. Hence there is at most one $h$.

It remains to show that the morphisms $\psi_i \circ h_i$ agree on overlaps. On $T_i \cap T_j = a^{-1}(X_{ij})$ the morphisms $\varphi_{ij} \circ h_i$ and $h_j$ go to $P_{ji}$. They have the same composites with $p_j$ and with $q_j$, so they are equal. Thus $\psi_i \circ h_i = \psi_j \circ \varphi_{ij} \circ h_i = \psi_j \circ h_j$ there. By @prop:lrs-glue-morphisms the $\psi_i \circ h_i$ glue to a morphism $h : T \to P$. The equations $p \circ h = a$ and $q \circ h = b$ hold on each $T_i$, so they hold on $T$.

*Step 2. $S$ and $Y$ are affine.* Take an affine open cover of $X$. For its members the fibre products exist by @lem:fpr-affine. So $X \times_S Y$ exists by Step 1.

*Step 3. $S$ is affine.* Take an affine open cover of $Y$, with members $Y_j$. By Step 2 the products $X \times_S Y_j$ exist. The definition is symmetric in $X$ and $Y$. So $X \times_S Y$ exists by Step 1 with the roles of $X$ and $Y$ exchanged.

*Step 4. $S$ is any scheme.* Take an affine open cover $S = \bigcup_i S_i$, and let $X_i = f^{-1}(S_i)$ and $Y_i = g^{-1}(S_i)$. By Step 3 the product $X_i \times_{S_i} Y_i$ exists. It is a fibre product of $X_i$ and $Y$ over $S$. Indeed, let $a : T \to X_i$ and $b : T \to Y$ agree over $S$. Then $g(b(T)) = f(a(T)) \subseteq S_i$, so $b(T) \subseteq Y_i$. Hence these pairs are the pairs of morphisms to $X_i$ and $Y_i$ that agree over $S_i$. The sets $X_i$ cover $X$, and Step 1 gives $X \times_S Y$.

*Part 2.* By @lem:fpr-open the open subscheme $p^{-1}(U) \cap q^{-1}(V)$ is $U \times_S V$. This is $U \times_W V$, because two morphisms to $W$ are equal when they are equal as morphisms to $S$. By @lem:fpr-affine it is $\operatorname{Spec}(A \otimes_R B)$. Let $z \in X \times_S Y$. Choose $W$ around $f(p(z)) = g(q(z))$, and then $U$ in $f^{-1}(W)$ around $p(z)$ and $V$ in $g^{-1}(W)$ around $q(z)$. Then $z \in p^{-1}(U) \cap q^{-1}(V)$.
:::

::: lean thm:fpr-existence
:::

The construction never looks at a tensor product after Step 2 (@fig:fpr-gluing). All pieces agree on the overlaps because each piece is the solution of a universal problem, and such a solution is unique. No transition map is chosen.

::: figure fig:fpr-gluing {fig=g13-fpr-gluing width=0.95}
The two gluings for an affine base. Left: products of affine schemes, one for each pair $(X_i, Y_j)$. Middle: for a fixed $Y_j$ the pieces are glued to $X \times_S Y_j$. Right: these strips are glued to $X \times_S Y$.
:::

## First examples

::: example ex:fpr-affine-spaces (Products of affine and projective spaces)
1. For a ring $A$ we have $A[x_1, \dots, x_m] \otimes_A A[y_1, \dots, y_n] = A[x_1, \dots, x_m, y_1, \dots, y_n]$, by the monomials as bases. So $\mathbb{A}^m_A \times_A \mathbb{A}^n_A = \mathbb{A}^{m + n}_A$.
2. In the same way $\mathbb{A}^n_{\mathbb{Z}} \times \operatorname{Spec} A = \mathbb{A}^n_A$. This formula has a meaning for each scheme $S$, so we define
$$ \mathbb{A}^n_S = \mathbb{A}^n_{\mathbb{Z}} \times_{\mathbb{Z}} S , \qquad \mathbb{P}^n_S = \mathbb{P}^n_{\mathbb{Z}} \times_{\mathbb{Z}} S . $$ {#eq:fpr-spaces}
For $S = \operatorname{Spec} A$ the second one is the scheme of @def:schm-projective-space. The pieces of $\mathbb{P}^n_{\mathbb{Z}}$ give the pieces of $\mathbb{P}^n_A$, with the same transition maps. The $S$-morphisms $T \to \mathbb{A}^n_S$ are the $n$-tuples of functions on $T$.
3. The scheme $\mathbb{P}^1_k \times_k \mathbb{P}^1_k$ over a field $k$ is covered by four affine planes $U_i \times_k U_j$, with the coordinates $t$ or $1/t$ and $u$ or $1/u$.
:::

::: example ex:fpr-open-intersection (Preimages and intersections)
Let $f : X \to S$ be a morphism and $V \subseteq S$ an open subscheme. By @lem:fpr-open, applied to $X \times_S S = X$, the product $X \times_S V$ is the open subscheme $f^{-1}(V)$. If $X = U$ is another open subscheme of $S$, then $U \times_S V = U \cap V$. So the preimage of an open set and the intersection of two open sets are fibre products. In @exr:fpr-basic-intersection you see this in the rings.
:::

::: check chk:fpr-existence
1. Where does the proof use that $T$ is any scheme, and not only an affine one?
2. Let $S = S_1 \cup S_2$ be a disjoint union of two open subschemes, $X \to S$ with image in $S_1$ and $Y \to S$ with image in $S_2$. What is $X \times_S Y$?
3. Let $X$ and $Y$ be glued from $m$ and $n$ affine open sets, over an affine base. How many affine open sets does the proof use for $X \times_S Y$?
4. Find the global functions of $\mathbb{A}^1_k \times_k \mathbb{P}^1_k$.
:::
