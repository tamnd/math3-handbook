---
title: The continuum hypothesis fails
---

Now we put the pieces together. In the Cohen topos of a large set $B$, the old subsets of $\mathbb{N}$ form a subobject $X$ of $P\hat{\mathbb{N}}$. The subobject $X$ is too large for $\mathrm{C}(X)$, and the generic sets make $P\hat{\mathbb{N}}$ too large for $\mathrm{D}(X)$. Both bounds come from @thm:cotp-no-epi. At the end we show that the topos also satisfies the axiom of choice. So the failure of the hypothesis is not caused by a lack of choice.

## The theorem

We use soundness in this form. Let $\phi \vdash \psi$ be a sequent that is derivable in the logic of Chapter 6 from sequents that hold in the topos. If $p \Vdash \phi(x)$, then $p \Vdash \psi(x)$, since the meaning of $\phi$ lies below that of $\psi$ by @thm:intl-soundness.

::: theorem thm:cotp-ch-fails (The continuum hypothesis fails in the Cohen topos) {lean="none: this chapter has no Lean ties"}
Let $B$ be a set with $\lvert B \rvert > 2^{\aleph_0}$. In the Cohen topos of $B$ the sentence $\neg \mathsf{ICH}$ is valid. So $\mathsf{ICH}$ does not hold.
:::

::: proof
Let $X$ be the global element of $PP\hat{\mathbb{N}}$ that names the image of $j$. For each condition $p$ and each $u \in P\hat{\mathbb{N}}(p)$, we have $p \Vdash u \in X$ if and only if $p \Vdash \exists a \; j(a) = u$. In particular, each condition forces $j(\hat{A}) \in X$ for each $A \subseteq \mathbb{N}$.

By part 6 of @prop:cotp-truth, it is enough to show that no condition forces $\mathsf{ICH}$. Suppose that $p \Vdash \mathsf{ICH}$. By part 4 of @prop:cotp-truth, $p$ forces $\mathrm{C}(X) \vee \mathrm{D}(X)$. By part 3, some $r \le p$ forces $\mathrm{C}(X)$ or $\mathrm{D}(X)$.

*Case $\mathrm{C}(X)$.* By part 3 of @prop:cotp-truth there are $r' \le r$ and $R \in P(\hat{\mathbb{N}} \times P\hat{\mathbb{N}})(r')$ such that $r'$ forces $\mathrm{Sv}(R)$ and $\forall u \, (u \in X \Leftrightarrow \exists n \; \langle n, u \rangle \in R)$. Apply @thm:cotp-no-epi at $r'$ with $S = \mathbb{N}$, $Y = P\hat{\mathbb{N}}$, the family $y_A = j(\hat{A})$ for $A \in T = \mathcal{P}(\mathbb{N})$, and $\psi(x, y) = (\langle x, y \rangle \in R)$. The family satisfies the hypothesis by item 1 after @thm:cotp-no-epi, and $r'$ forces that $\psi$ is single-valued, since it forces $\mathrm{Sv}(R)$. For each $A$, $r'$ forces $j(\hat{A}) \in X$ and so forces $\exists n \; \langle n, j(\hat{A}) \rangle \in R$. So $T_{r'} = \mathcal{P}(\mathbb{N})$, and $2^{\aleph_0} \le \aleph_0 \cdot \aleph_0 = \aleph_0$. This is false by Cantor's theorem.

*Case $\mathrm{D}(X)$.* In the same way there are $r' \le r$ and $S$ at the stage $r'$ such that $r'$ forces $\mathrm{Sv}(S)$ and
$$ \forall v \; \exists u \; \exists n \; \bigl( u \in X \wedge \langle \langle u, n \rangle, v \rangle \in S \bigr) . $$
Let $W = \mathcal{P}(\mathbb{N}) \times \mathbb{N}$, so that $\lvert W \rvert = 2^{\aleph_0}$ and $\hat{W} \cong \widehat{\mathcal{P}(\mathbb{N})} \times \hat{\mathbb{N}}$ by part 3 of @prop:cotp-constant. Let
$$ \psi(w, v) = \exists a \; \exists n \; \bigl( w = \langle a, n \rangle \wedge \langle \langle j(a), n \rangle, v \rangle \in S \bigr) , $$
with $w \colon \hat{W}$ and $v \colon P\hat{\mathbb{N}}$. From $\mathrm{Sv}(S)$ one derives that $\psi$ is single-valued, since $\langle a, n \rangle = \langle a', n' \rangle$ gives $a = a'$ and $n = n'$. From the display and the meaning of $X$ one derives $\forall v \; \exists w \; \psi(w, v)$. By soundness, $r'$ forces both. Apply @thm:cotp-no-epi at $r'$ with $S = W$, the family $y_b = g(\hat{b})$ for $b \in T = B$, and this $\psi$. The family satisfies the hypothesis by item 2 after @thm:cotp-no-epi, and $T_{r'} = B$. So $\lvert B \rvert \le 2^{\aleph_0} \cdot \aleph_0 = 2^{\aleph_0}$, against the choice of $B$.

Both cases are impossible, so no condition forces $\mathsf{ICH}$.
:::

The proof never builds a map in the topos. It only counts, outside, the values that one condition can force. @fig:cotp-between shows the objects of the proof and two missing epis of the same kind.

The proof also gives a witness. The two cases show that no condition forces $\mathrm{C}(X)$ and that no condition forces $\mathrm{D}(X)$. So $\neg \mathrm{C}(X) \wedge \neg \mathrm{D}(X)$ is valid for the global element $X$ of the old sets. Inside the topos $X$ is not countable, and $P\hat{\mathbb{N}}$ is not an image of $X \times \hat{\mathbb{N}}$. In this sense the old sets lie strictly between $\hat{\mathbb{N}}$ and $P\hat{\mathbb{N}}$.

::: figure fig:cotp-between {fig=f10-cotp-between width=0.9}
The chain of monos $\hat{\mathbb{N}} \rightarrowtail \widehat{\mathcal{P}(\mathbb{N})} \rightarrowtail \hat{B} \rightarrowtail P\hat{\mathbb{N}}$ in the Cohen topos of $B = \mathcal{P}(\mathcal{P}(\mathbb{N}))$, where the last arrow is $g$. Above each of the first three objects stands the size of the set that it comes from: $\beth_0$, $\beth_1$ and $\beth_2$. Two crossed arrows mark missing epis. None runs from $\hat{\mathbb{N}}$ onto $\widehat{\mathcal{P}(\mathbb{N})}$, and none from $\widehat{\mathcal{P}(\mathbb{N})}$ onto $\hat{B}$. Both follow from @thm:cotp-no-epi, as in @exr:cotp-no-epi-reals. The proof of @thm:cotp-ch-fails makes the same two counts for the image $X$ of $j$ and for $X \times \hat{\mathbb{N}}$.
:::

## Numbers glued from old numbers

The topos has more natural numbers than $\mathsf{Set}$ has, in the sense of global elements. Each of them is locally an old number, by part 2 of @prop:cotp-constant.

::: example ex:cotp-glued (A number that is 3 or 5)
Fix $b$, and let $\gamma = g(\hat{b})$. Let $D$ be the set of the conditions that are defined at $(b, 7)$, a dense sieve on $\varnothing$. Let $f(q) = 3$ if $q(b, 7) = 1$, and $f(q) = 5$ if $q(b, 7) = 0$. Then $f(r) = f(q)$ for $r \le q$ in $D$, so $x = [D, f]$ is a global element of $\hat{\mathbb{N}}$ by part 1 of @prop:cotp-constant. It is not equal to any $\hat{n}$. Below each condition that is not defined at $(b, 7)$ both values $3$ and $5$ occur, so $f$ is constant on no dense sieve on $\varnothing$. Still each condition forces
$$ (x = \hat{3} \wedge \hat{7} \in \gamma) \vee (x = \hat{5} \wedge \neg (\hat{7} \in \gamma)) . $$
The topos does not know which old number $x$ is, but it knows that $x$ is one of two.
:::

## The axiom of choice holds

A topos of sheaves need not satisfy the axiom of choice. @ex:intl-group-choice gives a Boolean topos in which an epi has no section. The topos of sheaves on a poset for the dense topology behaves better.

::: theorem thm:cotp-choice (Choice in the sheaves on a poset) {lean="none: this chapter has no Lean ties"}
Let $P$ be a poset whose elements form a set. Each epi of $\mathsf{Sh}_{\neg\neg}(P)$ has a section. So $\mathsf{Sh}_{\neg\neg}(P)$ satisfies the external and the internal axiom of choice (@def:intl-choice).
:::

::: proof
*Step 1: maps extend to the closure.* Let $F$ and $Z$ be sheaves, let $A \subseteq F$ be a subpresheaf, and let $\varphi \colon A \to Z$ be a map. We claim that $\varphi$ has exactly one extension $\bar{\varphi} \colon \overline{A} \to Z$. Let $y \in \overline{A}(p)$. The set $D_y$ of the $q \le p$ with $y|_q \in A(q)$ is a dense sieve on $p$. The elements $\varphi(y|_q)$ for $q \in D_y$ form a matching family, since $\varphi$ is natural. Let $\bar{\varphi}(y)$ be its amalgamation in $Z$. For $p' \le p$, both $\bar{\varphi}(y)|_{p'}$ and $\bar{\varphi}(y|_{p'})$ amalgamate the same family on the dense sieve $D_{y|_{p'}}$. So they are equal, and $\bar{\varphi}$ is natural. Each extension agrees with $\varphi$ on $D_y$, so it equals $\bar{\varphi}$ because $Z$ is separated.

*Step 2: Zorn's lemma.* Let $e \colon X \to Y$ be an epi. Consider the pairs $(U, s)$ of a subsheaf $U \subseteq Y$ and a map $s \colon U \to X$ with $e s(y) = y$ for each $y$. Order them by extension. For a chain of pairs, the union $V$ of the subsheaves is a subpresheaf, and the maps $s$ glue to a map on $V$. By step 1 this map extends to $\overline{V}$, which is a subsheaf by @prop:shfs-subsheaves. The extension still satisfies $e s(y) = y$: both $e \bar{s}$ and the inclusion of $\overline{V}$ extend the inclusion of $V$ into $Y$. So each chain has an upper bound, and for the empty chain we take $V = \varnothing$. By Zorn's lemma there is a maximal pair $(U, s)$.

*Step 3: the maximal pair is total.* Suppose that $U \neq Y$. The topos is Boolean, so $U$ has a complement $\neg U$ with $U \vee \neg U = Y$. If $\neg U$ had no elements at any stage, then $\neg U \le U$ and $U = Y$. So there is $y \in (\neg U)(p)$ for some $p$. By part 2 of @thm:shfs-epi, $e$ is locally surjective, so there are $q \le p$ and $x \in X(q)$ with $e(x) = y|_q$. The empty presheaf is a sheaf, since the empty sieve on a condition is not dense. So $U \wedge \neg U$ is empty, and $y|_r \notin U(r)$ for each $r \le q$.

Let $W$ be the union of $U$ and the subpresheaf with the element $y|_r$ at each $r \le q$ and no elements elsewhere. Define $s'$ on $W$ as $s$ on $U$, and by $s'(y|_r) = x|_r$ for $r \le q$. This is well defined, as the two parts of $W$ are disjoint. Here we use that $P$ is a poset: there is at most one arrow $r \to q$, so $y|_r$ has one preimage $x|_r$. Then $s'$ is natural, and $e s'(y|_r) = e(x)|_r = y|_r$. By step 1, $s'$ extends to $\overline{W}$, as in step 2. The pair $(\overline{W}, \bar{s}')$ is strictly above $(U, s)$, since $y|_q \in \overline{W}(q)$ and $y|_q \notin U(q)$. This contradicts maximality. So $U = Y$, and $s$ is a section of $e$.

A section $s$ of $e$ gives the section $s^A$ of $e^A$, so the internal axiom holds too, as in @sec:intl-choice.
:::

::: example ex:cotp-two-pieces (A section glued from two pieces)
Take $\gamma$ and $x$ from @ex:cotp-glued, and let $Z$ be the subobject of $\hat{\mathbb{N}}$ with
$$ Z = \{ z : (z = \hat{3} \wedge \hat{7} \in \gamma) \vee (z = \hat{5} \wedge \neg (\hat{7} \in \gamma)) \} . $$
A condition $p$ with $p(b, 7) = 1$ has only the element $\hat{3}$ in $Z(p)$, and one with $p(b, 7) = 0$ has only $\hat{5}$. These conditions are dense, so $Z \to 1$ is an epi. Over the truth value $U_{b, 7}$ of Section 9.4 it has the section with the constant value $\hat{3}$. This is a pair $(U, s)$ of step 2, and its complement $\neg U$ is $V_{b, 7}$. Step 3 takes the condition $q = \{ (b, 7) \mapsto 0 \}$ and the element $\hat{5}$ of $Z(q)$. The down-set of $q$ is all of $V_{b, 7}$, so $W = U_{b, 7} \cup V_{b, 7}$. Now $W$ contains exactly the conditions that are defined at $(b, 7)$. It does not contain $\varnothing$, but it is dense, so $\overline{W} = 1$. Step 1 extends the section to all of $1$, and the result is the global element $x$.
:::

For a group $G$ the topos of $G$-sets is also a topos of sheaves, on a category with one object. Step 3 fails there. The one object has many arrows to itself, and $y \cdot g = y \cdot g'$ does not give $x \cdot g = x \cdot g'$. In the Cohen topos, choice and the failure of $\mathsf{ICH}$ hold together. But the topos is not a model of ETCS, since it is not well-pointed. Section 9.8 repairs this, and Section 9.9 gives the independence.

::: check chk:cotp-failure
In the proof of @thm:cotp-ch-fails, where does the case $\mathrm{D}(X)$ use $\lvert B \rvert > 2^{\aleph_0}$? Which step fails if $B$ is countable?
:::
