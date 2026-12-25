---
title: Forcing and the hierarchy
---

A measurable cardinal decides if $\mathbf{V} = \mathbf{L}$. Does it also decide CH? In 1947 Kurt Gödel hoped that new axioms of this kind could do this [@godel1947]. For measurable cardinals the answer came soon after Cohen's work, from Azriel Lévy and Robert Solovay [@levysolovay1967], and it is no. The reason is that CH is a statement about small sets, and we can change it with a small poset.

## Small forcing keeps large cardinals

::: theorem thm:msbl-levy-solovay (Lévy and Solovay)
Let $M$ be a countable transitive model of ZFC. Let $\kappa$ be a measurable cardinal in $M$, and let $\mathbb{P} \in M$ be a poset with $|\mathbb{P}| < \kappa$ in $M$. Let $G$ be generic on $\mathbb{P}$ over $M$. Then $\kappa$ is a measurable cardinal in $M[G]$.
:::

::: proof
This is the hardest proof of the section. You can skip it on a first reading.

Let $U \in M$ be a nonprincipal $\kappa$-complete ultrafilter on $\kappa$ in $M$. In $M[G]$ the set $\kappa$ can have new subsets, so $U$ is perhaps no ultrafilter there. We take the filter that $U$ generates. In $M[G]$ let
$$ W = \{X \subseteq \kappa : A \subseteq X \text{ for some } A \in U\} . $$ {#eq:msbl-generated}
Then $\kappa \in W$ and $\emptyset \notin W$, and $W$ is closed under supersets and finite intersections. Each set in $U$ is infinite, so $W$ contains no set with one element.

*$W$ is an ultrafilter.* Let $X \in M[G]$ with $X \subseteq \kappa$, and let $\tau$ be a name for $X$. For $p \in \mathbb{P}$ let
$$ A^1_p = \{\xi < \kappa : p \Vdash \check{\xi} \in \tau\}, \qquad A^0_p = \{\xi < \kappa : p \Vdash \check{\xi} \notin \tau\} . $$ {#eq:msbl-decided}
By @thm:fnam-definability the map $p \mapsto (A^0_p, A^1_p)$ is in $M$. We show in $M$ that the set
$$ D = \{p \in \mathbb{P} : A^0_p \in U \text{ or } A^1_p \in U\} $$
is dense. Let $q \in \mathbb{P}$. By @cor:fnam-rules for each $\xi < \kappa$ there is an $r \le q$ that decides the statement $\check{\xi} \in \tau$. So
$$ \kappa = \bigcup_{r \le q} (A^0_r \cup A^1_r) . $$
This is a union of at most $2 \cdot |\mathbb{P}|$ sets. That is fewer than $\kappa$, since $\kappa$ is an infinite cardinal. So one of the sets is in $U$, and its $r \le q$ is in $D$. Since $G$ is generic, there is a $p \in G \cap D$. If $A^1_p \in U$, then $A^1_p \subseteq X$ by the truth theorem (@thm:fnam-truth), and $X \in W$. If $A^0_p \in U$, then $A^0_p \subseteq \kappa \setminus X$, and $\kappa \setminus X \in W$.

*$W$ is closed under fewer than $\kappa$ intersections.* In $M[G]$ let $\gamma < \kappa$ and $X_\alpha \in W$ for $\alpha < \gamma$. By choice in $M[G]$ there is a function $g : \gamma \to U$ with $g(\alpha) \subseteq X_\alpha$. Let $\dot{g}$ be a name for $g$, and let $p_0 \in G$ force that $\dot{g}$ is a function from $\check{\gamma}$ to $\check{U}$. We cannot find $g$ in $M$, but we can find few candidates for its values. In $M$ let
$$ \mathcal{A} = \{A \in U : p \Vdash \dot{g}(\check{\alpha}) = \check{A} \text{ for some } p \le p_0 \text{ and } \alpha < \gamma\} . $$
For given $p$ and $\alpha$ there is at most one such $A$ (@lem:fnam-decide). So $\mathcal{A}$ has at most $|\mathbb{P}| \cdot |\gamma| < \kappa$ elements. Since $U$ is $\kappa$-complete in $M$, the set $A^* = \bigcap \mathcal{A}$ is in $U$. By the truth theorem $g(\alpha) \in \mathcal{A}$ for each $\alpha < \gamma$. So $A^* \subseteq g(\alpha) \subseteq X_\alpha$ for each $\alpha < \gamma$, and $\bigcap_{\alpha < \gamma} X_\alpha \in W$.

*$\kappa$ is an uncountable cardinal in $M[G]$.* If in $M[G]$ there were a bijection between $\kappa$ and some $\gamma < \kappa$, then $\kappa$ would be a union of $\gamma$ sets with one element. The complements of these sets are in $W$ and have an empty intersection, against the last step. So $\kappa$ is a cardinal, and it is larger than $\omega$.
:::

So a small poset does not see $\kappa$. The proof cuts $\kappa$ into one part for each condition, and the ultrafilter chooses one of the parts.

::: corollary cor:msbl-ch (Measurable cardinals do not decide CH)
If ZFC with the axiom "there is a measurable cardinal" is consistent, then so are these two theories:

1. ZFC with "there is a measurable cardinal" and CH;
2. ZFC with "there is a measurable cardinal" and the negation of CH.
:::

::: proof
Let $\kappa$ be measurable in $M$. By @thm:msbl-inaccessible it is inaccessible in $M$. For theory 1 take $\operatorname{Fn}(\omega_1, 2, \omega_1)^M$. It has $2^{\aleph_0} < \kappa$ elements in $M$, and CH is true in $M[G]$ by @thm:cnch-force-ch. For theory 2 take $\operatorname{Fn}(\omega_2 \times \omega, 2)^M$. It has $\aleph_2 < \kappa$ elements, and CH is false in $M[G]$ by @thm:cnch-not-ch. By @thm:msbl-levy-solovay $\kappa$ is measurable in $M[G]$ in both cases.

The step from models to consistency is @thm:fnam-consistency, with the base theory ZFC and "there is a measurable cardinal", as Section 5.8 explains after that theorem.
:::

In the same way a measurable cardinal is consistent with $2^{\aleph_0} = \aleph_5$, if it is consistent at all.

## Larger cardinals

Elementary embeddings give a general recipe. Ask for an embedding $j : \mathbf{V} \to M$ with critical point $\kappa$, and ask that $M$ is closer to $\mathbf{V}$. A measurable cardinal has $V_{\kappa + 1} \subseteq M$, and in general nothing better.

::: definition def:msbl-large (Strong, Woodin and supercompact cardinals)
All embeddings are elementary embeddings of the universe into transitive classes.

1. $\kappa$ is a *strong cardinal* if for each ordinal $\lambda$ there is a $j : \mathbf{V} \to M$ with $\operatorname{crit}(j) = \kappa$, $j(\kappa) > \lambda$ and $V_\lambda \subseteq M$.
2. $\delta$ is a **Woodin cardinal** if it is a cardinal and for each $f : \delta \to \delta$ there are a $\kappa < \delta$ with $f(\alpha) < \kappa$ for all $\alpha < \kappa$ and a $j : \mathbf{V} \to M$ with $\operatorname{crit}(j) = \kappa$ and $V_{j(f)(\kappa)} \subseteq M$.
3. $\kappa$ is a **supercompact cardinal** if for each $\lambda \ge \kappa$ there is a $j : \mathbf{V} \to M$ with $\operatorname{crit}(j) = \kappa$ and $j(\kappa) > \lambda$ such that each sequence $(a_\alpha)_{\alpha < \lambda}$ of elements of $M$ is in $M$.
:::

"There is a $j$" speaks about classes. As for measurable cardinals, there are equal forms that speak about ultrafilters and systems of ultrafilters, which are sets [@kanamori2003]. Each supercompact cardinal is strong. Each supercompact cardinal is also a Woodin cardinal, and there are many Woodin cardinals below it. A Woodin cardinal does not have to be measurable itself, but there are many measurable cardinals below it.

Large cardinals are also behind each failure of the singular cardinals hypothesis (Section 8.8). Menachem Magidor started from a model with a supercompact cardinal and got a model in which $\aleph_\omega$ is a strong limit cardinal and $2^{\aleph_\omega} > \aleph_{\omega + 1}$ [@magidor1977]. In a second paper he used larger cardinals, and GCH fails for the first time at $\aleph_\omega$ [@magidor1977a]. Some large cardinals are necessary here. If $\mu$ is a singular strong limit cardinal with $2^\mu > \mu^+$, then there is an inner model with measurable cardinals [@mitchell1992].

How far can the recipe go? The best case would be $M = \mathbf{V}$. Kenneth Kunen proved that it is impossible.

::: theorem thm:msbl-kunen (Kunen)
There is no nontrivial elementary embedding $j : \mathbf{V} \to \mathbf{V}$.
:::

For a $j$ that is defined by a formula, as in @def:msbl-embedding, this is a schema of ZFC. The theorem in [@kunen1971] is stronger. It allows any class $j$, also one without a definition, if the axiom of replacement may be used for formulas that mention $j$. @exr:msbl-kunen leads through a proof of this form. All known proofs of this form use the axiom of choice. For a $j$ that is defined by a formula, ZF is enough [@suzuki1999]. It is not known if an embedding without a definition can exist in a model of ZF without choice.

## What the steps decide

@fig:msbl-hierarchy shows the ladder, and the table lists the first consequences. The *projective* sets are the sets that we get from Borel sets in the spaces $\mathbb{R}^n$ by finitely many projections and complements. Chapter 11 defines them, and it says what it means that a game is determined. The class $\mathbf{L}(\mathbb{R})$ is the one of @def:cstr-relative.

::: figure fig:msbl-hierarchy {fig=f9-msbl-hierarchy width=0.9}
The ladder of the large cardinals of this chapter. To the left of each step is its name, and to the right one thing that it gives. The hypothesis becomes stronger from step to step. At the top is Kunen's wall.
:::

::: example ex:msbl-ladder (First consequences for the reals)

| hypothesis | a consequence | source |
| --- | --- | --- |
| one inaccessible cardinal, in a model | another model of ZFC, in which each projective set is Lebesgue measurable | [@solovay1970] |
| one measurable cardinal | only countably many reals are in $\mathbf{L}$ | @thm:msbl-reals-of-l |
| one measurable cardinal | each game with an analytic set is determined | [@martin1970] |
| infinitely many Woodin cardinals | each projective game is determined | [@martinsteel1989] |
| one supercompact cardinal | each set of reals in $\mathbf{L}(\mathbb{R})$ is Lebesgue measurable | [@shelahwoodin1990] |

The first line is a statement about consistency: forcing builds the new model from the given one. The other lines are theorems in $\mathbf{V}$. None of the hypotheses in the table decides CH, since small forcing preserves all of them [@kanamori2003].
:::

So large cardinals do decide natural statements about the reals, if these have a simple definition. CH speaks about *all* sets of reals, and there the large cardinals of this list are silent.

## HOD, Ultimate L and exacting cardinals

This last part reports on open questions. We checked the sources on 25 December 2026.

$\mathbf{L}$ is too small for a measurable cardinal, and $\mathbf{L}[U]$ has only one. Is there an inner model that looks like $\mathbf{L}$, is close to $\mathbf{V}$, and has all large cardinals that $\mathbf{V}$ has? W. Hugh Woodin's program searches for such a model, called *Ultimate L* [@woodin2017]. It is connected with the class $\mathbf{HOD}$ of @thm:cstr-hod. Woodin proved a dichotomy: above a large enough cardinal, called extendible, $\mathbf{HOD}$ is either close to $\mathbf{V}$ or far from it. His *HOD conjecture* says, roughly, that ZFC with such a cardinal proves the first case. It is open.

In 2024 Juan P. Aguilera, Joan Bagaria and Philipp Lücke defined *exacting cardinals* [@aguilerabagarialucke2024]. They state that an exacting cardinal implies $\mathbf{V} \ne \mathbf{HOD}$. They also state that an exacting cardinal above an extendible one gives the second case of the dichotomy. So if ZFC with such a pair of cardinals is consistent, then the HOD conjecture is false. They prove the consistency of this theory from the consistency of some large cardinals in ZF that contradict the axiom of choice. Nobody knows if those are consistent. The paper is a preprint, and its page on arXiv named no journal on the day of our check.

::: check chk:msbl-hierarchy
1. In the proof of @thm:msbl-levy-solovay, which step fails for the collapse $\operatorname{Fn}(\omega, \kappa)$?
2. Let $\kappa$ be measurable in $M$. Let $n \ge 1$. Show that with two generic extensions, one after the other, we can get from $M$ to a model in which $\kappa$ is measurable and $2^{\aleph_0} = \aleph_n$.
3. Let $\kappa$ be a strong cardinal. Use $\lambda = \kappa + 2$ to show that there is a measurable cardinal below $\kappa$.
4. Let $j : \mathbf{V} \to M$ be the embedding for an ultrafilter on $\kappa$. Which condition in the definition of a supercompact cardinal does $j$ satisfy for $\lambda = \kappa$? Does it satisfy it for $\lambda = \kappa^+$?
:::
