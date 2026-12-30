---
title: The generic subobject
---

In this section $B$ is a nonempty set, and we work in the Cohen topos of $B$. Each place $(b, n)$ gives a truth value, "the condition puts $n$ in the $b$-th new set". These truth values define one subobject of $\hat{B} \times \hat{\mathbb{N}}$, so a family of subsets of $\hat{\mathbb{N}}$ with index $b$. We prove that the members of the family are new and pairwise distinct.

## A truth value for each place

For $b \in B$ and $n \in \mathbb{N}$ let
$$ U_{b, n} = \{ p : p(b, n) = 1 \} , \qquad V_{b, n} = \{ p : p(b, n) = 0 \} . $$
Both are down-sets. We claim that $U_{b, n}$ is dense below $q$ exactly when $q(b, n) = 1$. If $q(b, n) = 1$, then each $r \le q$ lies in $U_{b, n}$. If $q(b, n) = 0$, then no extension of $q$ lies in $U_{b, n}$. If $q$ is not defined at $(b, n)$, then $q \cup \{ (b, n) \mapsto 0 \}$ has no extension in $U_{b, n}$. So $U_{b, n}$ is a regular down-set, and in the same way so is $V_{b, n}$. By @thm:shfs-classifier, both are elements of $\Omega(\varnothing)$.

By part 3 of @prop:cotp-constant, $L \dashv \Gamma$, and $\Gamma(\Omega) = \Omega(\varnothing)$, since $\varnothing$ is the top of the poset. So the function $(b, n) \mapsto U_{b, n}$ from $B \times \mathbb{N}$ to $\Gamma(\Omega)$ corresponds to a map $\chi \colon L(B \times \mathbb{N}) \to \Omega$. Here $L(B \times \mathbb{N}) \cong \hat{B} \times \hat{\mathbb{N}}$. Let $G \rightarrowtail \hat{B} \times \hat{\mathbb{N}}$ be the subobject that $\chi$ classifies. Let $g \colon \hat{B} \to P\hat{\mathbb{N}}$ be its name (@def:etop-topos), so that $G = (g \times 1)^{-1}(\in)$. The subobject $G$ is the **generic subobject** of the Cohen topos. For $b \in B$, the element $g(\hat{b})$ of $P\hat{\mathbb{N}}$ is the *generic set* with index $b$.

::: theorem thm:cotp-generic (The generic subobject) {lean="none: this chapter has no Lean ties"}
In the Cohen topos of a nonempty set $B$:

1. $p \Vdash \hat{n} \in g(\hat{b})$ if and only if $p(b, n) = 1$, and $p \Vdash \neg (\hat{n} \in g(\hat{b}))$ if and only if $p(b, n) = 0$.
2. The map $g \colon \hat{B} \to P\hat{\mathbb{N}}$ is a mono.
3. For each $b \in B$ and each $A \subseteq \mathbb{N}$, each condition forces $g(\hat{b}) \neq \hat{A}$. So $j \colon \widehat{\mathcal{P}(\mathbb{N})} \to P\hat{\mathbb{N}}$ is not an epi.
:::

::: proof
*1.* The bijection of the adjunction sends $\chi$ to $\Gamma(\chi)$ composed with the unit. So $\chi$ sends the global element $\widehat{(b, n)}$ to $U_{b, n}$. By @thm:shfs-classifier, an element $x$ at $p$ lies in $G$ exactly when $\chi(x)$ is the maximal sieve on $p$. The restriction of $U_{b, n}$ to $p$ is $U_{b, n} \cap {\downarrow} p$, and it is maximal exactly when $p \in U_{b, n}$. So $p \Vdash \langle \hat{b}, \hat{n} \rangle \in G$ exactly when $p(b, n) = 1$. As $G = (g \times 1)^{-1}(\in)$, this is the first claim. By part 4 of @prop:cotp-truth, $p$ forces the negation exactly when no extension of $p$ has the value 1 at $(b, n)$. This holds exactly when $p(b, n) = 0$, since otherwise $p$ or $p \cup \{ (b, n) \mapsto 1 \}$ has the value 1.

*2.* We use part 5 of @cor:cotp-constants. Let $b \neq b'$, and suppose that $q \Vdash g(\hat{b}) = g(\hat{b}')$. The condition $q$ is finite, so there is an $n$ with $(b, n)$ and $(b', n)$ outside its domain. Let $r = q \cup \{ (b, n) \mapsto 1, (b', n) \mapsto 0 \}$. Then $r$ forces $g(\hat{b}) = g(\hat{b}')$, by part 1 of @prop:cotp-truth, so $g(\hat{b})$ and $g(\hat{b}')$ are equal at $r$. By part 1, $r \Vdash \hat{n} \in g(\hat{b})$, so $r \Vdash \hat{n} \in g(\hat{b}')$. This contradicts part 1, since $r(b', n) = 0$.

*3.* Suppose that $q \Vdash g(\hat{b}) = \hat{A}$, and take $n$ with $(b, n)$ outside the domain of $q$. If $n \in A$, let $r = q \cup \{ (b, n) \mapsto 0 \}$. By part 6 of @cor:cotp-constants, $r \Vdash \hat{n} \in \hat{A}$, so $r \Vdash \hat{n} \in g(\hat{b})$, against part 1. If $n \notin A$, let $r = q \cup \{ (b, n) \mapsto 1 \}$. Then $r \Vdash \hat{n} \in g(\hat{b})$, so $r \Vdash \hat{n} \in \hat{A}$, against part 6 of @cor:cotp-constants. So no condition forces $g(\hat{b}) = \hat{A}$, and each condition forces its negation by part 4 of @prop:cotp-truth.

If $j$ were an epi, then $\forall v \; \exists a \; j(a) = v$ would be valid, by part 2 of @prop:intl-mono-epi. At $v = g(\hat{b})$, part 3 of @cor:cotp-constants would give a condition that forces $\hat{A} = g(\hat{b})$ for some $A$.
:::

Each condition fills finitely many cells of a table with rows $b \in B$ and columns $n \in \mathbb{N}$. The proofs of parts 2 and 3 use a cell outside the domain of $q$, as @fig:cotp-generic shows. Externally, no row of the table is ever complete. Internally, each row is a subset of $\hat{\mathbb{N}}$.

::: figure fig:cotp-generic {fig=f10-cotp-generic width=0.8}
Four rows $b_0, \dots, b_3$ and ten columns. A condition $p$ fills a few cells: dark for 1, framed white for 0. Three more cells, with a dashed frame, extend $p$. In column 6, row $b_0$ gets 1 and row $b_1$ gets 0, which keeps the two rows apart. In column 8, row $b_2$ gets 0 although 8 is even, which makes row $b_2$ differ from the even numbers. The program checks that these cells lie outside the domain of $p$ and that they have the stated effects.
:::

## Two computations

::: example ex:cotp-seven-eight (The truth value of "7 in and 8 out")
Fix $b$, and let $\gamma = g(\hat{b})$ and $\phi = (\hat{7} \in \gamma) \wedge \neg (\hat{8} \in \gamma)$. A conjunction is read at the condition itself, so by part 1 of @thm:cotp-generic, $p \Vdash \phi$ exactly when $p(b, 7) = 1$ and $p(b, 8) = 0$. By part 4 of @prop:cotp-truth, $p \Vdash \neg \phi$ exactly when no extension of $p$ has these two values, that is, when $p(b, 7) = 0$ or $p(b, 8) = 1$. The empty condition forces neither, so neither $\phi$ nor $\neg\phi$ is valid, and the truth value of $\phi$ lies strictly between $0$ and $1$. Still $\phi \vee \neg \phi$ is valid: the conditions defined at $(b, 7)$ and $(b, 8)$ are dense, and each of them forces $\phi$ or $\neg\phi$.
:::

::: example ex:cotp-infinite (The generic set is infinite and has no infinite old subset)
Let $\gamma = g(\hat{b})$. Each condition forces $\forall m \colon \hat{\mathbb{N}} \; \exists n \colon \hat{\mathbb{N}} \; (m < n \wedge n \in \gamma)$, where $<$ is $L(<)$. By parts 2 and 3 of @cor:cotp-constants we need, for each $m$, that the conditions $r$ with $r \Vdash \hat{m} < \hat{n} \wedge \hat{n} \in \gamma$ for some $n$ are dense. Given $q$, take $n > m$ with $(b, n)$ outside the domain of $q$, and let $r = q \cup \{ (b, n) \mapsto 1 \}$.

Now let $A \subseteq \mathbb{N}$ be infinite. Then each condition forces $\neg (\hat{A} \subseteq \gamma)$, where $\hat{A} \subseteq \gamma$ is $\forall n \, (n \in \hat{A} \Rightarrow n \in \gamma)$. Suppose that $q \Vdash \hat{A} \subseteq \gamma$. Take $n \in A$ with $(b, n)$ outside the domain of $q$, and let $r = q \cup \{ (b, n) \mapsto 0 \}$. Then $r$ forces $\hat{n} \in \hat{A}$, so it forces $\hat{n} \in \gamma$, against part 1 of @thm:cotp-generic.
:::

So $\gamma$ is infinite, yet it contains no infinite old set. In $\mathsf{Set}$ each infinite subset of $\mathbb{N}$ contains infinite subsets of all kinds. The topos is not lying: its infinite subsets of $\gamma$ are new sets too, such as $\gamma$ itself.

::: check chk:cotp-generic
Let $b \neq b'$. Describe the conditions that force $\hat{3} \in g(\hat{b}) \vee \hat{3} \in g(\hat{b}')$, and the conditions that force its negation. Is the sentence valid?
:::
