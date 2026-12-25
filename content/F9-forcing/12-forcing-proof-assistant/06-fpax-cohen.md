---
title: Cohen's theorem in this form
---

Take a point $x$ of the space $2^{\omega_2 \times \omega}$. It is a table with $\omega_2$ rows and $\omega$ columns, filled with zeros and ones. Let $U_{\alpha, n}$ be the set of all tables with a $1$ in row $\alpha$ and column $n$. Now read a set of tables as a truth value. The value of "the number $n$ is in the real $\alpha$" is the set $U_{\alpha, n}$. When are the reals $\alpha$ and $\beta$ equal? The value is a set of tables in which the two rows agree everywhere. Such a set contains no nonempty open set, because an open set fixes finitely many places only. So the value is $0$. We have $\omega_2$ names of reals, and any two of them are different with the value $1$.

This is the first half of Cohen's proof. The second half is the same as in Section 6.3: the cardinals must stay cardinals.

## The algebra and its antichains

Let $X = 2^{\omega_2 \times \omega}$ with the product topology (@def:tych-cantor-cube), and let $\mathbb{B} = \operatorname{RO}(X)$. For a condition $p \in \operatorname{Fn}(\omega_2 \times \omega, 2)$ let $[p] = \{x \in X : p \subseteq x\}$. These sets are open and closed, they are nonempty, and they form a basis of the topology. We work in $\mathbf{V}$, and $\omega_1$ and $\omega_2$ are the cardinals of $\mathbf{V}$.

A complete Boolean algebra has the ccc if each set of nonzero elements with pairwise meet $0$ is countable. This is the ccc of the poset $\mathbb{B}^+$ (@def:cnch-ccc).

::: lemma lem:fpax-ccc (The algebra has the ccc)
The algebra $\mathbb{B} = \operatorname{RO}(2^{\omega_2 \times \omega})$ has the ccc.
:::

::: proof
Let $A \subseteq \mathbb{B}$ be a set of nonempty regular open sets, pairwise with empty intersection. For each $U \in A$ choose a condition $p_U$ with $[p_U] \subseteq U$. For $U \ne V$ we have $[p_U] \cap [p_V] = \emptyset$. So no function extends both conditions, and $p_U \perp p_V$. Hence $U \mapsto p_U$ is one-to-one, and its image is an antichain of $\operatorname{Fn}(\omega_2 \times \omega, 2)$. It is countable by @prop:cnch-ccc, the consequence of the Δ-system lemma.
:::

## Cardinals keep the value 1

In Section 6.3 the ccc gave a countable set of possible values for each value of a new function. The same lemma holds for values, and its proof is shorter, since there is no filter.

::: lemma lem:fpax-ccc-values (Few possible values)
Let $\mathbb{B}$ be a complete Boolean algebra with the ccc. Let $A$ and $B$ be sets, let $f$ be a $\mathbb{B}$-name, and let $c \le \lVert f \text{ is a function from } \check{A} \text{ to } \check{B} \rVert$. For $a \in A$ let
$$ F(a) = \{b \in B : c \wedge \lVert f(\check{a}) = \check{b} \rVert \ne 0\} . $$
Then $F(a)$ is countable.
:::

::: proof
For $b \in F(a)$ let $u_b = c \wedge \lVert f(\check{a}) = \check{b} \rVert$. Let $b \ne b'$. A function has only one value at a place, so $u_b \wedge u_{b'} \le \lVert \check{b} = \check{b}' \rVert = 0$ by @thm:fpax-boolean-soundness and @lem:fpax-check. So the $u_b$ are nonzero and pairwise disjoint. By the ccc there are only countably many.
:::

::: proposition prop:fpax-cardinals (Cardinals with the value 1)
Let $\mathbb{B}$ be a complete Boolean algebra with the ccc, and let $\kappa$ be an infinite cardinal. Then $\lVert \check{\kappa} \text{ is a cardinal} \rVert = 1$. The sentences "$\check{\omega}_1$ is the first uncountable cardinal" and "$\check{\omega}_2$ is the second uncountable cardinal" have the value $1$.
:::

::: proof
*First claim.* "$x$ is an ordinal" and "$x = \omega$" are $\Delta_0$. So by @lem:fpax-check the claim holds for $\kappa = \omega$, and for $\kappa > \omega$ the name $\check{\kappa}$ is an ordinal with the value $1$. Suppose that $\check{\kappa}$ is not a cardinal with some value $d \ne 0$. Then the value of "a function maps some $\delta \in \check{\kappa}$ onto $\check{\kappa}$" is at least $d$. This value is a join over the $\check{\delta}$ with $\delta < \kappa$ and over all names $g$. So there are a $\delta < \kappa$ and a name $g$ with
$$ c = \lVert g \text{ is a function from } \check{\delta} \text{ onto } \check{\kappa} \rVert \ne 0 . $$
Take the countable sets $F(a) \subseteq \kappa$ of @lem:fpax-ccc-values for $a \in \delta$. Their union has at most $|\delta| \cdot \aleph_0 < \kappa$ elements (@thm:crd-union-bound). So there is a $\gamma < \kappa$ in none of them. Since $g$ is onto,
$$ c \le \lVert \exists x \in \check{\delta}\ g(x) = \check{\gamma} \rVert = \bigvee_{a \in \delta} \lVert g(\check{a}) = \check{\gamma} \rVert . $$
But $c \wedge \lVert g(\check{a}) = \check{\gamma} \rVert = 0$ for each $a$, since $\gamma \notin F(a)$. By the law for joins, $c = 0$. This is a contradiction.

*Second claim.* Let $0 < \alpha < \omega_1$. In $\mathbf{V}$ there is a function $h$ from $\omega$ onto $\alpha$. "$h$ is a function from $\omega$ onto $\alpha$" is $\Delta_0$, so $\check{h}$ is a function from $\check{\omega}$ onto $\check{\alpha}$ with the value $1$. Hence, with the value $1$, each ordinal below $\check{\omega}_1$ is countable, and $\check{\omega}_1$ is an uncountable cardinal. In the same way each ordinal $\alpha$ with $0 < \alpha < \omega_2$ is the image of $\omega_1$, so between $\check{\omega}_1$ and $\check{\omega}_2$ there is no cardinal.
:::

The argument is that of Section 6.3 with one change. There the function $F$ was found in $M$, and $M$ was the place where countable unions are counted. Here everything is in $\mathbf{V}$ from the start, and "in $M[G]$" has become "with the value $c$".

## CH has the value 0

::: theorem thm:fpax-cohen (Cohen's theorem with Boolean values)
Let $\mathbb{B} = \operatorname{RO}(2^{\omega_2 \times \omega})$. In $\mathbf{V}^{\mathbb{B}}$ the sentence $2^{\aleph_0} \ge \aleph_2$ has the value $1$, and CH has the value $0$.
:::

::: proof
*Names for reals.* The sets $U_{\alpha, n}$ are open and closed, so they are in $\mathbb{B}$. For $\alpha < \omega_2$ let $c_\alpha = \{(\check{n}, U_{\alpha, n}) : n < \omega\}$. By @lem:fpax-check, $\lVert \check{n} \in c_\alpha \rVert = \bigvee_m U_{\alpha, m} \wedge \lVert \check{n} = \check{m} \rVert = U_{\alpha, n}$. Also $\lVert c_\alpha \subseteq \check{\omega} \rVert = 1$.

*Different rows.* Let $\alpha \ne \beta$ and $u = \lVert c_\alpha = c_\beta \rVert$. For each $n$, part 5 of @prop:fpax-bvm-equality gives $u \wedge U_{\alpha, n} \le U_{\beta, n}$ and $u \wedge U_{\beta, n} \le U_{\alpha, n}$. So each table $x \in u$ satisfies $x(\alpha, n) = x(\beta, n)$, for all $n$. Suppose that $u \ne \emptyset$. Then $[p] \subseteq u$ for some condition $p$. Since $p$ is finite, there is an $n$ such that $(\alpha, n)$ and $(\beta, n)$ are not in $\operatorname{dom}(p)$. So some $x \in [p]$ has $x(\alpha, n) = 0$ and $x(\beta, n) = 1$, a contradiction. Hence $u = 0$.

*One function.* Let
$$ C = \{(\operatorname{op}(\check{\alpha}, c_\alpha), 1) : \alpha < \omega_2\} . $$
As in the proof of the axiom of choice, $C$ is a function on $\check{\omega}_2$ with the value $1$. Its values are subsets of $\check{\omega}$. It is one-to-one with the value $1$, because $\lVert c_\alpha = c_\beta \rVert = 0$ for $\alpha \ne \beta$.

*The end.* By @prop:fpax-cardinals, $\check{\omega}_2$ is the second uncountable cardinal with the value $1$. So "there is a one-to-one function from the second uncountable cardinal into $\mathcal{P}(\omega)$" has the value $1$. This sentence is $2^{\aleph_0} \ge \aleph_2$, and with the axioms of ZFC it implies $\neg$CH. By @thm:fpax-bvm-zfc and @thm:fpax-boolean-soundness, $\lVert \neg \mathrm{CH} \rVert = 1$. So $\lVert \mathrm{CH} \rVert = 0$.
:::

::: corollary cor:fpax-cohen (CH is not provable)
If ZFC is consistent, then ZFC does not prove CH.
:::

::: proof
The proof of @thm:fpax-cohen is a proof in ZFC, and $0 \ne 1$ in $\mathbb{B}$. Use @cor:fpax-independence.
:::

This is the same theorem as one half of @thm:cnch-independence. Which steps have disappeared? There is no $M$, no $G$ and no definability of forcing in $M$. Which steps have stayed? The Δ-system lemma, the counting of possible values and the finite conditions that see only finitely many places. These are the mathematics of Cohen's theorem. The rest is the way to speak about it.

::: figure fig:fpax-cohen-map {fig=f9-fpax-cohen-map width=0.95}
The lemmas of the proof and the sections where they stand. The left column is the chain for the cardinals. It begins with the Δ-system lemma, as in Chapter 6. The right column is the logic, which is the same for every other sentence.
:::

## A map of the project in Lean 3

Han and van Doorn [@han2020] formalized this proof in Lean 3. The project has the name Flypitch. We read its public repository [@flypitch2024] on 25 December 2026 at the commit `d72904c`. It has 24 files with 21,722 lines. The table names the files that belong to the steps of this chapter.

| files | lines | content | where in this volume |
|---|---|---|---|
| `fol`, `zfc`, `zfc_expanded` | 3779 | formulas, derivations, the axioms | Section 12.3 |
| `pSet_ordinal` | 1391 | ordinals as trees | Section 12.2 |
| `bfol` | 1238 | soundness with values | @thm:fpax-boolean-soundness |
| `bvm`, `bvm_extras`, `bvm_extras2` | 6015 | names, their values, the axioms | Sections 12.4 and 12.5 |
| `regular_open_algebra`, `cantor_space` | 1168 | the algebra and its ccc | @lem:fpax-ccc |
| `set_theory` | 713 | the Δ-system lemma | @lem:cnch-delta-system |
| `forcing` | 567 | $\omega_2$ different reals, $\neg$CH | @thm:fpax-cohen |
| `collapse`, `forcing_CH` | 1561 | a second algebra, for CH | Section 6.6 |
| `summary` | 96 | the final statement | @def:fpax-independence-statement |

The file `forcing` with the proof of the theorem is one of the smaller ones. Most of the work is in the model of names: more than 6,000 lines for statements such as "$x$ is a function" or "$x$ is an ordinal", whose values must be computed.

For the other half, "ZFC does not prove $\neg$CH", the project does not use $\mathbf{L}$. It takes a second algebra, for the poset of the countable partial functions from $\omega_1$ to $\mathcal{P}(\omega)$, and shows that CH has the value $1$. There each decreasing sequence of conditions $p_0 \ge p_1 \ge \cdots$ has a lower bound, so no new real appears. Section 6.6 does the same with a model $M[G]$. So a project that has built the names once can use them twice.

::: check chk:fpax-cohen
1. In the proof of @thm:fpax-cohen, where would the argument stop for the space $2^{\omega_2 \times 5}$, with five columns?
2. What is the value of "$\check{0} \in c_\alpha$ or $\check{0} \in c_\beta$"? Is there a table in it with $x(\alpha, 0) = 0$?
3. Suppose that $2^{\aleph_0} = \aleph_5$ in $\mathbf{V}$. What do we know about $2^{\aleph_0}$ in $\mathbf{V}^{\mathbb{B}}$?
4. Which lemma of this section fails for the poset $\operatorname{Fn}(\omega, \omega_1)$, and what is the value of "$\check{\omega}_1$ is countable" for its completion?
:::
