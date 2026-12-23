---
title: Proper and not projective
---

## Quasi-projective morphisms

An affine scheme of finite type over a field is not projective in general, but it is an open part of a projective scheme.

::: definition def:prj-quasi-projective (Quasi-projective morphism) {lean="none: the definition uses projective morphisms, which this library has not stated yet"}
A morphism $X \to S$ is a **quasi-projective morphism** if for some $n \ge 0$ it is the composite of a quasi-compact immersion $X \to \mathbb{P}^n_S$ and the projection.
:::

If $S$ is locally Noetherian, then so is $\mathbb{P}^n_S$, and every immersion into it is quasi-compact. In general the condition is needed: with it a quasi-projective morphism is separated and of finite type. A scheme $\operatorname{Spec} A[t_1, \dots, t_n]/J$ is quasi-projective over $A$, by $\mathbb{A}^n_A = D_+(x_0) \subseteq \mathbb{P}^n_A$.

::: proposition prop:prj-quasi-proper (Quasi-projective and proper) {lean="none: the statement uses quasi-projective morphisms, which this library has not stated yet"}
A morphism $X \to S$ is projective if and only if it is quasi-projective and proper.
:::

::: proof
A projective morphism is proper by @thm:prj-projective-proper, and closed immersions are quasi-compact. Conversely let $i : X \to \mathbb{P}^n_S$ be an immersion over $S$ with $X$ proper over $S$. Since $\mathbb{P}^n_S$ is separated over $S$, the morphism $i$ is proper (@prop:vlc-proper-rules), so $i(X)$ is closed. By definition $i$ is a closed immersion into an open set $U$, followed by the inclusion of $U$. The sets $U$ and $\mathbb{P}^n_S \setminus i(X)$ form an open cover, and $i$ is a closed immersion over both. So $i$ is a closed immersion.
:::

## Chow's lemma

Is every proper morphism projective? No, but after a change of $X$ on a closed set without inner points the answer is yes. This is **Chow's lemma**.

::: theorem thm:prj-chow (Chow's lemma) {lean="none: stated here, not proved"}
Let $S$ be a Noetherian scheme and $X \to S$ a separated morphism of finite type. Then there are a scheme $X'$ that is quasi-projective over $S$, a proper surjective $S$-morphism $\pi : X' \to X$ and a dense open $U \subseteq X$ with $\pi^{-1}(U) \cong U$. If $X$ is proper over $S$, then $X'$ is projective over $S$.
:::

We do not prove the general case, see [@grothendieck1961a, Theorem 5.6.1] and [@stacksproject2026, Tag 0200]. The last sentence follows from the others by @prop:prj-quasi-proper, because $X' \to X \to S$ is then proper. @exr:prj-chow gives the proof for integral $X$. The idea is to cover $X$ by finitely many open sets that are quasi-projective over $S$, to embed their intersection in the product of the projective spaces, and to take the closure. The use of the lemma is always the same: prove a statement for projective morphisms with coordinates, then move it to $X$ along $\pi$.

## Hironaka's example

::: example ex:prj-hironaka (A proper scheme that is not projective)
Let $k$ be algebraically closed and $P = \mathbb{P}^3_k$. Take two smooth conics $C_1$ and $C_2$ in $P$ that meet in exactly two points $p_1$ and $p_2$, with different tangent lines there.

*The construction.* Over $P \setminus \{p_2\}$ we first blow up $C_1$, and then the strict transform of $C_2$. Over $P \setminus \{p_1\}$ we first blow up $C_2$, and then the strict transform of $C_1$. Over $P \setminus \{p_1, p_2\}$ the curves are disjoint, and the order has no effect. So the two parts glue to a scheme $X$ over $P$. It is proper over $P$, since this is local on $P$ (@prop:vlc-proper-rules) and blow-ups of ideals of finite type are proper. So $X$ is proper over $k$.

*The curves.* The fibre of $X$ over a general point of $C_i$ is a projective line $L_i$. Over $p_1$ the surface over $C_1$ comes first, and blowing up $C_2$ then changes one point of its fibre. So if a point of $C_1$ moves to $p_1$, the line $L_1$ moves to a union of a line $M_1$ and a line of the family $L_2$. Over $p_2$ the roles are exchanged, and $L_2$ moves to a union of a line $M_2$ and a line of the family $L_1$ (@fig:prj-hironaka).

*The contradiction.* Suppose that $X$ is a closed subscheme of some $\mathbb{P}^N_k$. Each curve in $X$ then has a degree, a positive integer. The degree does not change in such a family, so
$$ \deg L_1 = \deg M_1 + \deg L_2 , \qquad \deg L_2 = \deg M_2 + \deg L_1 . $$ {#eq:prj-hironaka}
The sum gives $\deg M_1 + \deg M_2 = 0$, which is not possible.
:::

::: figure fig:prj-hironaka {fig=g13-prj-hironaka width=0.95}
Left: the curves $C_1$ and $C_2$ in $\mathbb{P}^3$, with the order of the blow-ups at each point. Right: the lines over them. At $p_1$ the line $L_1$ breaks into $M_1$ and a line of the family $L_2$. At $p_2$ the line $L_2$ breaks into $M_2$ and a line of the family $L_1$.
:::

This is a picture and not a proof. We did not prove that the degree is constant in the two families, and we did not compute the fibres over $p_1$ and $p_2$. The example is due to Hironaka [@hironaka1962]. A variant with three lines in place of two conics is @exr:vspc-hironaka in G7. There the pieces are computed, and the degrees come from line bundles. The construction with two conics is also in the chapter on flatness of [@vakil2025].

One can show that $X \to P$ is projective over each small enough affine open set of $P$. The proof uses ample line bundles, which come in Chapter 9. If $X \to P$ were projective, then $X$ would be projective over $k$ by @prop:prj-segre. So "projective" is not local on the target, and "proper" is. For "quasi-projective" this is said in [@grothendieck1961a, Definition 5.3.1].

::: check chk:prj-chow
1. Is $\mathbb{P}^1_k \setminus \{0\} \to \operatorname{Spec} k$ quasi-projective? Is it projective?
2. Let $X$ be proper over $k$ and let $U \subseteq X$ be an open subscheme that is projective over $k$. Suppose that $X$ is connected and $U$ is not empty. What is $U$?
3. In @thm:prj-chow, what can you take for $X'$ if $X$ is quasi-projective over $S$?
4. Suppose that we blow up $C_1$ first over all of $P$. Which of the two equations @eq:prj-hironaka is then false, and what replaces it?
:::
