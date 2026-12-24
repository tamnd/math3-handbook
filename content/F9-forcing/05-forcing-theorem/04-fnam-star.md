---
title: The relation inside the model
---

Take the poset $\{\mathbb{1}, a, b\}$ and the name $\tau = \{(\emptyset, a), (\emptyset, b)\}$. The condition $\mathbb{1}$ forces $\emptyset \in \tau$, since each generic filter contains $a$ or $b$. But there is no entry $(\emptyset, \mathbb{1})$ in $\tau$. How can a person in $M$ see that $\mathbb{1}$ forces the statement, without the word "filter"?

The person looks at stronger conditions. Below $\mathbb{1}$ there is always a stronger condition with an entry that counts. The conditions $a$ and $b$ form a dense set. So we replace "for each generic filter" by "for a dense set of conditions".

## Definition

::: definition def:fnam-star (The relation ⊩*)
Let $\mathbb{P}$ be a forcing poset. For $p \in \mathbb{P}$, for $\mathbb{P}$-names $\sigma, \tau, \pi, \bar{\tau}$ and for formulas built with $=$, $\in$, $\neg$, $\wedge$ and $\forall$, the relation $p \Vdash^* \varphi(\bar{\tau})$ is defined by these clauses.

1. $p \Vdash^* \sigma = \tau$ if and only if for all $\pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$ and all $q \le p$ we have: $q \Vdash^* \pi \in \sigma$ if and only if $q \Vdash^* \pi \in \tau$.
2. $p \Vdash^* \pi \in \tau$ if and only if the set of the $q \le p$ with the following property is dense below $p$: there is an entry $(\sigma, r) \in \tau$ with $q \le r$ and $q \Vdash^* \pi = \sigma$.
3. $p \Vdash^* \neg \varphi(\bar{\tau})$ if and only if there is no $q \le p$ with $q \Vdash^* \varphi(\bar{\tau})$.
4. $p \Vdash^* \varphi(\bar{\tau}) \wedge \psi(\bar{\tau})$ if and only if $p \Vdash^* \varphi(\bar{\tau})$ and $p \Vdash^* \psi(\bar{\tau})$.
5. $p \Vdash^* \forall x\, \varphi(x, \bar{\tau})$ if and only if $p \Vdash^* \varphi(\tau, \bar{\tau})$ for each $\mathbb{P}$-name $\tau$.

For $\mathbb{P} \in M$ we read the definition in $M$. Then the names are those in $M^{\mathbb{P}}$.
:::

We read $\varphi \vee \psi$ as $\neg(\neg \varphi \wedge \neg \psi)$, $\varphi \to \psi$ as $\neg(\varphi \wedge \neg \psi)$ and $\exists x\, \varphi$ as $\neg \forall x\, \neg \varphi$. The definition uses no model and no filter. It makes sense for every poset in $\mathbf{V}$.

*Is this a definition?* The first two clauses call each other, so we must check that this ends. Put clause 2 into clause 1. To decide $\sigma = \tau$ we ask questions about $\pi \in \sigma$ and $\pi \in \tau$ with $\pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. Each of them asks questions $\pi = \rho$, where $\rho$ is in $\operatorname{dom}(\sigma)$ or $\operatorname{dom}(\tau)$. So the question for $(\sigma, \tau)$ calls only pairs $(\pi, \rho)$ of names from $\operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$. The larger of the two levels becomes smaller:
$$ \max(\operatorname{level}(\pi), \operatorname{level}(\rho)) < \max(\operatorname{level}(\sigma), \operatorname{level}(\tau)) . $$ {#eq:fnam-levels}
Hence the relation "is called by" between pairs of names is well-founded, and the pairs that one pair calls form a set. By part 1 of @thm:absm-recursion there is exactly one class function that sends $(\sigma, \tau)$ to the set $\{p : p \Vdash^* \sigma = \tau\}$. Clause 2 then defines $\Vdash^*$ for $\in$, and the clauses 3 to 5 follow the build of the formula. @fig:fnam-star shows the recursion.

::: figure fig:fnam-star {fig=f9-fnam-star width=0.85}
The recursion for equality. The question for the pair $(\sigma, \tau)$ asks about membership of the names $\pi$ from the two domains, and each of these questions asks about equality of two names from the domains. The levels go down, so the recursion ends at the empty name.
:::

The recursion for $=$ and $\in$ is one definition. The clauses 3 to 5 are a recursion on formulas outside the theory: for each formula $\varphi$ we get another formula, "$p \Vdash^* \varphi(\bar{\tau})$", with the free variables $p$, $\bar{\tau}$ and the poset. Its quantifier in clause 5 runs over all names. Section 5.5 says why there cannot be one formula for all $\varphi$.

::: example ex:fnam-star-computation (A computation with three conditions)
Let $\mathbb{P} = \{\mathbb{1}, a, b\}$, $\tau = \{(\emptyset, a)\}$ and $\check{1} = \{(\emptyset, \mathbb{1})\}$. Which conditions satisfy $p \Vdash^* \tau = \check{1}$?

*Level 0.* For $\sigma = \tau = \emptyset$ clause 1 asks nothing. So every condition satisfies $p \Vdash^* \emptyset = \emptyset$.

*Membership.* The condition $q$ satisfies $q \Vdash^* \emptyset \in \tau$ if and only if $\{q' \le q : q' \le a\}$ is dense below $q$. This is true for $q = a$. It is false for $q = b$, and for $q = \mathbb{1}$, since $b$ has no extension below $a$. All conditions satisfy $q \Vdash^* \emptyset \in \check{1}$.

*Equality.* The only $\pi$ is $\emptyset$. For $p = a$ the two membership statements agree for all $q \le a$. For $p = b$ and $p = \mathbb{1}$ they do not agree at $q = b$. So only $a$ satisfies $p \Vdash^* \tau = \check{1}$, as the table in Section 5.1 says.
:::

## Rules

::: lemma lem:fnam-star-rules (Rules for ⊩*)
Let $\varphi$ be a formula and let $\bar{\tau}$ be $\mathbb{P}$-names. We write $\varphi$ for $\varphi(\bar{\tau})$.

1. If $p \Vdash^* \varphi$ and $q \le p$, then $q \Vdash^* \varphi$.
2. If the set $\{q \le p : q \Vdash^* \varphi\}$ is dense below $p$, then $p \Vdash^* \varphi$.
3. Either $p \Vdash^* \varphi$, or some $q \le p$ satisfies $q \Vdash^* \neg \varphi$.
4. No $p$ satisfies both $p \Vdash^* \varphi$ and $p \Vdash^* \neg \varphi$.
:::

So a condition satisfies $p \Vdash^* \varphi$ unless a stronger condition says the opposite.

::: proof
We prove parts 1 and 2 by induction on the formula, and first for $\in$.

*Membership.* For $q \le p$ let $E_q$ be the set in clause 2 for the condition $q$. Then $E_q = \{s \in E_p : s \le q\}$. If $E_p$ is dense below $p$, then $E_q$ is dense below $q$. This is part 1. For part 2 let $s \le p$. There is a $q \le s$ with $q \Vdash^* \pi \in \tau$, and so there is a $t \le q$ in $E_q \subseteq E_p$. Hence $E_p$ is dense below $p$.

*Equality.* Part 1 is clear, since clause 1 speaks about all $q \le p$. For part 2 let $D = \{s \le p : s \Vdash^* \sigma = \tau\}$ be dense below $p$. Let $\pi \in \operatorname{dom}(\sigma) \cup \operatorname{dom}(\tau)$ and $q \le p$ with $q \Vdash^* \pi \in \sigma$. We must show $q \Vdash^* \pi \in \tau$. For each $s \le q$ there is a $t \le s$ with $t \in D$. By part 1 for $\in$ we have $t \Vdash^* \pi \in \sigma$, and $t \in D$ gives $t \Vdash^* \pi \in \tau$. So the set of these $t$ is dense below $q$, and part 2 for $\in$ gives $q \Vdash^* \pi \in \tau$. The other direction is the same.

*Negation.* Part 1 is clear from clause 3. For part 2 let $D = \{q \le p : q \Vdash^* \neg \varphi\}$ be dense below $p$. Suppose that some $q \le p$ satisfies $q \Vdash^* \varphi$. Take $r \le q$ in $D$. Then $r \Vdash^* \varphi$ by part 1 for $\varphi$, against $r \Vdash^* \neg \varphi$.

*Conjunction and $\forall$.* Both parts go from the parts of the formula to the formula. If $\{q \le p : q \Vdash^* \forall x\, \varphi(x)\}$ is dense below $p$, then for each name $\tau$ the larger set $\{q \le p : q \Vdash^* \varphi(\tau)\}$ is dense below $p$. So $p \Vdash^* \varphi(\tau)$ for each $\tau$.

*Parts 3 and 4.* Suppose that $p \Vdash^* \varphi$ is false. By part 2 there is a $q \le p$ such that no $r \le q$ satisfies $r \Vdash^* \varphi$. This says $q \Vdash^* \neg \varphi$. Part 4 is clause 3 with $q = p$.
:::

::: lemma lem:fnam-star-derived (The other logical signs)
With the same letters we have:

1. $p \Vdash^* \varphi \vee \psi$ if and only if $\{q \le p : q \Vdash^* \varphi \text{ or } q \Vdash^* \psi\}$ is dense below $p$;
2. $p \Vdash^* \varphi \to \psi$ if and only if each $q \le p$ with $q \Vdash^* \varphi$ satisfies $q \Vdash^* \psi$;
3. $p \Vdash^* \exists x\, \varphi(x)$ if and only if $\{q \le p : q \Vdash^* \varphi(\tau) \text{ for some name } \tau\}$ is dense below $p$.
:::

::: proof
*Part 1.* The left side says that no $q \le p$ satisfies both $q \Vdash^* \neg \varphi$ and $q \Vdash^* \neg \psi$. Suppose this, and let $q \le p$. One of the two fails at $q$, say the first. Then some $r \le q$ satisfies $r \Vdash^* \varphi$. So the set is dense below $p$. For the converse let the set be dense below $p$, and let $q \le p$ satisfy both. Some $r \le q$ is in the set, against part 4 of @lem:fnam-star-rules.

*Part 2.* The left side says that no $q \le p$ satisfies $q \Vdash^* \varphi$ and $q \Vdash^* \neg \psi$. Suppose this, and let $q \le p$ with $q \Vdash^* \varphi$. No $r \le q$ satisfies $r \Vdash^* \neg \psi$, so $q \Vdash^* \psi$ by part 3 of @lem:fnam-star-rules. The converse follows from part 4.

*Part 3.* The proof is that of part 1, with one statement $\varphi(\tau)$ for each name $\tau$ in place of the two statements.
:::

::: remark rem:fnam-kripke (The same word in intuitionistic logic)
Kripke's models of intuitionistic logic [@kripke1965] use the word "forces" too. There $p$ is a stage of knowledge, and $q \le p$ is a later stage. The clause for negation is the same: $p$ forces $\neg \varphi$ if no later stage forces $\varphi$. But there a stage forces $\varphi \vee \psi$ only if it forces one of the two, and it forces $\exists x\, \varphi$ only if it has a witness. So $\varphi \vee \neg \varphi$ can fail. Here "dense below $p$" is enough, and this makes the logic classical: by part 3 of @lem:fnam-star-rules each condition satisfies $p \Vdash^* \varphi \vee \neg \varphi$.
:::

::: check chk:fnam-star
1. Let $\mathbb{P} = \{\mathbb{1}, a, b\}$. Use the clauses to find all $p$ with $p \Vdash^* \{(\emptyset, a)\} = \{(\emptyset, b)\}$ and all $p$ with $p \Vdash^* \neg\, (\{(\emptyset, a)\} = \{(\emptyset, b)\})$.
2. Show that $p \Vdash^* \sigma = \sigma$ for every name. Conclude: if $(\sigma, r) \in \tau$ and $p \le r$, then $p \Vdash^* \sigma \in \tau$.
3. Show that $p \Vdash^* \neg \neg \varphi$ if and only if $p \Vdash^* \varphi$.
:::
