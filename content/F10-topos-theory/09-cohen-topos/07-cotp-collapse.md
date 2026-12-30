---
title: A topos where the hypothesis holds
---

The Cohen topos adds many new subsets of $\mathbb{N}$. A different poset adds no new subset of $\mathbb{N}$ at all, but adds a map from $\omega_1$ onto the old ones. In its topos $\mathsf{ICH}$ holds, whatever the size of $2^{\aleph_0}$ in $\mathsf{Set}$. The key is that the conditions are countable, so a countable chain of them has a lower bound.

## The collapse poset

::: definition def:cotp-collapse (Collapse topos) {lean="none: this chapter has no Lean ties"}
The *collapse poset* $\operatorname{Fn}(\omega_1, \mathcal{P}(\mathbb{N}), \omega_1)$ is the set of the partial functions $p$ from $\omega_1$ to $\mathcal{P}(\mathbb{N})$ with countable domain, with $q \le p$ when $q \supseteq p$. The topos $\mathsf{Sh}_{\neg\neg}(\operatorname{Fn}(\omega_1, \mathcal{P}(\mathbb{N}), \omega_1))$ is the **collapse topos**.
:::

Let $q_0 \ge q_1 \ge q_2 \ge \cdots$ be a chain of conditions. The union $q = \bigcup_n q_n$ is a function, since the $q_n$ agree where two of them are defined. Its domain is a countable union of countable sets, so it is countable by @thm:crd-union-bound. So $q$ is a condition below each $q_n$. A poset in which each descending sequence has a lower bound is *$\sigma$-closed*. The Cohen poset is not: the conditions $\{(b, i) \mapsto 0 : i < n\}$ have no common extension with finite domain.

All results of Section 9.3 except part 4 of @prop:cotp-constant hold for each nonempty poset, so they hold here.

::: lemma lem:cotp-closed (No new subsets of the natural numbers) {lean="none: this chapter has no Lean ties"}
In the collapse topos the map $j \colon \widehat{\mathcal{P}(\mathbb{N})} \to P\hat{\mathbb{N}}$ is an isomorphism.
:::

::: proof
By part 6 of @cor:cotp-constants, $j$ is a mono. For an epi we use part 2 of @prop:intl-mono-epi. By part 4 of @prop:cotp-truth, it is enough that $q \Vdash \exists a \; j(a) = X$ for each condition $q$ and each $X \in P\hat{\mathbb{N}}(q)$. By part 2 of @prop:cotp-truth and part 3 of @cor:cotp-constants, we must find, below each $q' \le q$, a condition $r$ that forces $j(\hat{A}) = X$ for some $A \subseteq \mathbb{N}$.

Let $r_0 = q'$. By part 5 of @prop:cotp-truth each $r_n$ has an extension that forces $\hat{n} \in X$ or $\neg (\hat{n} \in X)$. With the axiom of choice, take such an $r_{n+1} \le r_n$ for each $n$. Let $r$ be a lower bound of the chain, and let $A$ be the set of the $n$ with $r \Vdash \hat{n} \in X$. Let $n \notin A$. If $r_{n+1}$ forced $\hat{n} \in X$, then so would $r$, by part 1 of @prop:cotp-truth. So $r_{n+1}$ forces $\neg (\hat{n} \in X)$, and so does $r$. By part 6 of @cor:cotp-constants and part 4 of @prop:cotp-truth, $r$ forces $\hat{n} \in j(\hat{A})$ for $n \in A$ and $\neg (\hat{n} \in j(\hat{A}))$ for $n \notin A$. So $r$ forces $\hat{n} \in j(\hat{A}) \Leftrightarrow \hat{n} \in X$ for each $n$. By part 2 of @cor:cotp-constants, $r$ forces it for all $n \colon \hat{\mathbb{N}}$, and by extensionality (part 2 of @prop:intl-comprehension) $r$ forces $j(\hat{A}) = X$. So $j$ is an epi, and an isomorphism by @cor:shfs-balanced.
:::

The lemma says that the collapse topos has only the old subsets of $\mathbb{N}$. The proof decides the statements $n \in X$ one at a time, and the chain of decisions has a lower bound. @fig:cotp-collapse shows such a chain.

::: figure fig:cotp-collapse {fig=f10-cotp-collapse width=0.85}
Twelve places $0, \dots, 11$ of $\omega_1$ and four conditions $q_0 \ge q_1 \ge q_2 \ge q_3$, one per row. A letter in a cell stands for the subset of $\mathbb{N}$ that the condition puts at that place. Each row keeps the letters of the row above and adds a few, and $q_{n+1}$ decides "$n \in X$". The last row is the union $q$ of the chain. It is a function, it extends every row, and it has no place that no row has.
:::

## The generic map from omega one

For $\alpha < \omega_1$ and $A \subseteq \mathbb{N}$ let $V_{\alpha, A} = \{ p : p(\alpha) = A \}$. As in Section 9.4, $V_{\alpha, A}$ is dense below $q$ exactly when $q(\alpha) = A$, so it is a regular down-set. Let $F \rightarrowtail \hat{\omega}_1 \times \widehat{\mathcal{P}(\mathbb{N})}$ be the subobject whose classifying map corresponds to $(\alpha, A) \mapsto V_{\alpha, A}$ under $L \dashv \Gamma$. As in part 1 of @thm:cotp-generic, $p \Vdash \langle \hat{\alpha}, \hat{A} \rangle \in F$ exactly when $p(\alpha) = A$.

::: theorem thm:cotp-ch-holds (The continuum hypothesis holds in the collapse topos) {lean="none: this chapter has no Lean ties"}
In the collapse topos:

1. $F$ is the graph of an epi $f_0 \colon \hat{\omega}_1 \to \widehat{\mathcal{P}(\mathbb{N})}$, and $f = j f_0 \colon \hat{\omega}_1 \to P\hat{\mathbb{N}}$ has a section $k$.
2. $\mathsf{ICH}$ holds.
:::

::: proof
*1.* We use part 2 of @cor:cotp-constants for the variables of constant type. For each $\alpha$, the conditions defined at $\alpha$ are dense, and such a $p$ forces $\langle \hat{\alpha}, \widehat{p(\alpha)} \rangle \in F$. If $A \neq A'$, no condition forces both $\langle \hat{\alpha}, \hat{A} \rangle \in F$ and $\langle \hat{\alpha}, \hat{A}' \rangle \in F$. So each condition forces $\exists ! y \; \langle \hat{\alpha}, y \rangle \in F$, and @thm:intl-unique-choice gives a map $f_0$ with graph $F$. For each $A$ and $q$, the domain of $q$ is countable, so some $\alpha < \omega_1$ is outside it. Then $q \cup \{ \alpha \mapsto A \}$ forces $\langle \hat{\alpha}, \hat{A} \rangle \in F$. So $\forall y \, \exists x \, \langle x, y \rangle \in F$ is valid, and $f_0$ is an epi by @prop:intl-mono-epi. By @lem:cotp-closed, $f$ is an epi, and @thm:cotp-choice gives a section $k$, with $f k = 1$.

*2.* For each $\beta < \omega_1$ the set $\{ \delta : \delta \le \beta \}$ is countable and not empty. With choice, take $e \colon \omega_1 \times \mathbb{N} \to \omega_1$ such that $n \mapsto e(\beta, n)$ maps onto it for each $\beta$. We choose $e$ outside the topos and use it inside as the map $L(e)$. In $\mathsf{Set}$ these sentences are true, with $\le$ the order of $\omega_1$:
$$ \begin{aligned} &\forall \beta \; \forall \delta \; \bigl( \delta \le \beta \Rightarrow \exists n \; e(\beta, n) = \delta \bigr) , \\ &\forall \beta \; \forall \delta \; ( \delta \le \beta \vee \beta \le \delta ) . \end{aligned} $$
By part 4 of @cor:cotp-constants, they are valid in the topos for $L(e)$ and $L(\le)$. The topos is Boolean, so excluded middle holds by @prop:intl-excluded-middle. We derive $\mathsf{ICH}$ from these facts and $f k = 1$, and soundness (@thm:intl-soundness) finishes the proof.

Fix $X \colon PP\hat{\mathbb{N}}$. By excluded middle, $\exists \beta \; \forall u \in X \; k(u) \le \beta$ or its negation holds.

*Bounded case.* Take such a $\beta$, and let $R = \{ \langle n, u \rangle : u \in X \wedge k(u) = e(\beta, n) \}$ by comprehension (@prop:intl-comprehension). If $\langle n, u \rangle, \langle n, u' \rangle \in R$, then $k(u) = k(u')$, so $u = f k(u) = f k(u') = u'$. If $u \in X$, then $k(u) \le \beta$, so $k(u) = e(\beta, n)$ for some $n$, and $\langle n, u \rangle \in R$. So $R$ witnesses $\mathrm{C}(X)$.

*Unbounded case.* By excluded middle and the second sentence, each $\beta$ has some $u \in X$ with $\beta \le k(u)$. Let $S = \{ \langle \langle u, n \rangle, v \rangle : u \in X \wedge v = f(e(k(u), n)) \}$. It is single-valued and defined on all of $X \times \hat{\mathbb{N}}$. Let $v \colon P\hat{\mathbb{N}}$, and take $u \in X$ with $k(v) \le k(u)$. The first sentence gives $n$ with $e(k(u), n) = k(v)$, so $f(e(k(u), n)) = f k(v) = v$. So $S$ witnesses $\mathrm{D}(X)$.
:::

The name *collapse* comes from set theory. There the same poset makes $2^{\aleph_0}$ equal to $\aleph_1$, since it adds a map from $\omega_1$ onto the old reals and adds no new reals. Here part 1 says this inside the topos, and part 2 needs no cardinal arithmetic at all. Choice, through the section $k$, replaces the well-order of the reals that a proof in $\mathsf{Set}$ would use.

::: check chk:cotp-collapse
Why does the proof of @lem:cotp-closed fail for the Cohen poset? Point to the step that uses the lower bound of the chain.
:::
