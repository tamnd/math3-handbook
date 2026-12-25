---
title: A model without choice
---

Take the table with rows $a_0, a_1, a_2, \dots$, one row for each natural number. Suppose that row $0$ starts with $1$ and row $1$ starts with $0$, and that we know nothing else. Now exchange the numbers $0$ and $1$ of the two rows. The new table is as good as the old one for $M$. The *set* of the rows has not changed at all. But the *list* $0 \mapsto a_0,\ 1 \mapsto a_1, \dots$ has changed. So a person who only accepts things that such exchanges cannot see will know the set of the rows, and will not know a list of it. This section turns the idea into a model $N$ of ZF. In $N$ the axiom of choice is false.

This section is harder than the ones before. On a first reading, take @thm:cnch-symmetric-zf without proof and read the proof of @thm:cnch-no-choice.

## Automorphisms move names

Recall from Section 4.8 that an automorphism of a poset is a bijection that keeps the order and $\mathbb{1}$. Let $\pi \in M$ be an automorphism of $\mathbb{P} \in M$. It moves a name if we apply it to all conditions, at all levels:
$$ \pi \tau = \{(\pi \sigma, \pi(p)) : (\sigma, p) \in \tau\} . $$ {#eq:cnch-action}
This is a definition by recursion, and it gives a map of $M^{\mathbb{P}}$ onto itself, with the inverse $\tau \mapsto \pi^{-1} \tau$. Since $\pi(\mathbb{1}) = \mathbb{1}$, we have $\pi \check{x} = \check{x}$ for each $x \in M$.

::: lemma lem:cnch-symmetry (Symmetry lemma)
Let $\pi \in M$ be an automorphism of $\mathbb{P}$, and let $G$ be generic on $\mathbb{P}$ over $M$.

1. $\pi[G]$ is generic over $M$, and $(\pi \tau)_{\pi[G]} = \tau_G$ for each name $\tau \in M^{\mathbb{P}}$. So $M[\pi[G]] = M[G]$.
2. Let $\varphi(\bar{x})$ be a formula and let $\bar{\tau}$ be names in $M^{\mathbb{P}}$. Then $p \Vdash \varphi(\bar{\tau})$ if and only if $\pi(p) \Vdash \varphi(\pi \bar{\tau})$.
:::

::: proof
*Part 1.* An automorphism in $M$ sends dense sets in $M$ to dense sets in $M$, so $\pi[G]$ is generic (Section 4.8). By induction on the level of $\tau$,
$$ (\pi \tau)_{\pi[G]} = \{(\pi \sigma)_{\pi[G]} : (\sigma, p) \in \tau,\ \pi(p) \in \pi[G]\} = \{\sigma_G : (\sigma, p) \in \tau,\ p \in G\} = \tau_G . $$

*Part 2.* Let $p \Vdash \varphi(\bar{\tau})$, and let $H$ be generic with $\pi(p) \in H$. Then $G = \pi^{-1}[H]$ is generic, and $p \in G$. So $\varphi(\bar{\tau}_G)$ is true in $M[G]$. By part 1 we have $M[H] = M[G]$ and $(\pi \bar{\tau})_H = \bar{\tau}_G$. So $\varphi((\pi \bar{\tau})_H)$ is true in $M[H]$. For the converse use $\pi^{-1}$.
:::

The exchange of coins in Section 4.8 is now a statement about truth: if $p$ says something about the names $\bar{\tau}$, then $\pi(p)$ says the same about the moved names.

## Rows without numbers

From here on $\mathbb{P} = \operatorname{Fn}(\omega \times \omega, 2)$, and $g = \bigcup G$ is the table. The row $n$ is now the set $a_n = \{k : g(n, k) = 1\}$. Let $A = \{a_n : n \in \omega\}$. The names are
$$ \dot{a}_n = \{(\check{k}, \{((n, k), 1)\}) : k \in \omega\} , \qquad \dot{A} = \{(\dot{a}_n, \mathbb{1}) : n \in \omega\} . $$
Let $\mathcal{G}$ be the set of all permutations of $\omega$ that move only finitely many numbers. It is in $M$. Each $\pi \in \mathcal{G}$ moves the rows of a condition: $\pi(p)$ has the value $p(n, k)$ at the place $(\pi(n), k)$. This is an automorphism of $\mathbb{P}$. Row $n$ of $p$ is row $\pi(n)$ of $\pi(p)$. So
$$ \pi \dot{a}_n = \dot{a}_{\pi(n)} , \qquad \pi \dot{A} = \dot{A} . $$

::: example ex:cnch-list-name (The set stays, the list moves)
Let $\pi$ exchange $0$ and $1$. The name $\dot{A}$ has the same entries before and after. Now look at the name $\dot{\ell} = \{(\operatorname{op}(\check{n}, \dot{a}_n), \mathbb{1}) : n \in \omega\}$. Its value is the list $n \mapsto a_n$. The name $\pi \dot{\ell}$ has the entry $(\operatorname{op}(\check{0}, \dot{a}_1), \mathbb{1})$, and its value is a list that starts with $a_1, a_0, a_2, a_3$. If $\pi$ exchanges two other numbers $n$ and $n'$, the name is moved as well. So no finite set of rows that we keep fixed can hold the list in place.
:::

For a finite set $E \subseteq \omega$ let $\operatorname{fix}(E)$ be the group of the $\pi \in \mathcal{G}$ with $\pi(n) = n$ for each $n \in E$.

::: definition def:cnch-symmetric (Hereditarily symmetric names)
A finite set $E \subseteq \omega$ is a *support* of a name $\tau \in M^{\mathbb{P}}$ if $\pi \tau = \tau$ for each $\pi \in \operatorname{fix}(E)$. A name $\tau$ is a **hereditarily symmetric name** if it has a support and each $\sigma \in \operatorname{dom}(\tau)$ is a hereditarily symmetric name. Let $\mathrm{HS}$ be the class of these names in $M$. The **symmetric submodel** of $M[G]$ is
$$ N = \{\tau_G : \tau \in \mathrm{HS}\} . $$
:::

@fig:cnch-symmetry shows a support with two rows. A name with this support can speak about the rows $0$ and $1$ one by one. About the other rows it can only say what is true for all of them in the same way.

::: figure fig:cnch-symmetry {fig=f9-cnch-symmetry width=0.9}
The rows of new reals. The support $E = \{0, 1\}$ is shaded. The permutation $\pi \in \operatorname{fix}(E)$ exchanges the rows $3$ and $5$. A name with the support $E$ is the same after the exchange.
:::

::: lemma lem:cnch-hs (Names in HS)
1. If $E$ is a support of $\tau$ and $\pi \in \mathcal{G}$, then $\pi[E]$ is a support of $\pi \tau$. If $\tau \in \mathrm{HS}$, then $\pi \tau \in \mathrm{HS}$.
2. For $x \in M$ and $n \in \omega$ the names $\check{x}$, $\dot{a}_n$ and $\dot{A}$ are in $\mathrm{HS}$, with the supports $\emptyset$, $\{n\}$ and $\emptyset$.
3. If $\sigma, \tau \in \mathrm{HS}$ have the supports $E$ and $F$, then $E \cup F$ is a support of $\operatorname{up}(\sigma, \tau)$ and of $\operatorname{op}(\sigma, \tau)$, and these names are in $\mathrm{HS}$.

So $M \subseteq N \subseteq M[G]$, and $A \in N$. The set $N$ is transitive.
:::

::: proof
*Part 1.* Let $\rho \in \operatorname{fix}(\pi[E])$. Then $\pi^{-1} \rho \pi \in \operatorname{fix}(E)$, so $\pi^{-1} \rho \pi \tau = \tau$ and $\rho (\pi \tau) = \pi \tau$. The second claim follows by induction on the level, since $\operatorname{dom}(\pi \tau) = \{\pi \sigma : \sigma \in \operatorname{dom}(\tau)\}$.

*Part 2.* This follows from the formulas for $\pi \check{x}$, $\pi \dot{a}_n$ and $\pi \dot{A}$, again by induction on the level.

*Part 3.* We have $\pi \operatorname{up}(\sigma, \tau) = \operatorname{up}(\pi \sigma, \pi \tau)$, and the same for $\operatorname{op}$. If $\pi$ fixes $E \cup F$, then it fixes $E$ and $F$.

An element of $\tau_G$ with $\tau \in \mathrm{HS}$ is $\sigma_G$ with $\sigma \in \operatorname{dom}(\tau) \subseteq \mathrm{HS}$. So $N$ is transitive.
:::

## ZF is true in the symmetric model

We need the forcing theorem for truth in $N$. For names $\bar{\tau}$ in $\mathrm{HS}$ let $p \Vdash_N \varphi(\bar{\tau})$ mean: for each generic $G$ with $p \in G$, the statement $\varphi(\bar{\tau}_G)$ is true in the model $N$ of this $G$.

::: lemma lem:cnch-truth-n (Forcing for the symmetric model)
Let $\varphi(\bar{x})$ be a formula, and let $\bar{\tau}$ be names in $\mathrm{HS}$.

1. $\varphi(\bar{\tau}_G)$ is true in $N$ if and only if some $p \in G$ satisfies $p \Vdash_N \varphi(\bar{\tau})$.
2. The relation $\Vdash_N$ for $\varphi$ is definable in $M$.
3. If $\pi \in \mathcal{G}$, then $p \Vdash_N \varphi(\bar{\tau})$ if and only if $\pi(p) \Vdash_N \varphi(\pi \bar{\tau})$.
:::

::: proof
*Parts 1 and 2.* The class $\mathrm{HS}$ is definable in $M$, by recursion on the level of a name. Change only clause 5 in @def:fnam-star: for $\forall x\, \varphi(x)$ ask $p \Vdash^* \varphi(\tau)$ for each $\tau \in \mathrm{HS}$. The clauses for $=$ and $\in$ use only names from the domains of the given names, and these are in $\mathrm{HS}$. So they stay as they are. The proof of @lem:fnam-star-truth goes through word for word. The step for the quantifier uses that the elements of the model are the values of the names over which clause 5 runs, and this is true for $N$ and $\mathrm{HS}$. Then the proofs of @thm:fnam-truth and @thm:fnam-definability give parts 1 and 2.

*Part 3.* Repeat the proof of part 2 of @lem:cnch-symmetry. By part 1 of @lem:cnch-hs, $\pi$ maps $\mathrm{HS}$ onto $\mathrm{HS}$. So $\{\tau_G : \tau \in \mathrm{HS}\} = \{(\pi \tau)_{\pi[G]} : \tau \in \mathrm{HS}\}$, and the filters $G$ and $\pi[G]$ give the same model $N$.
:::

::: theorem thm:cnch-symmetric-zf (The symmetric model satisfies ZF)
$N$ is a countable transitive model of ZF.
:::

::: proof
We follow the proof of @thm:fnam-zfc and check that each name there can be taken in $\mathrm{HS}$. Extensionality and foundation are true since $N$ is transitive, and infinity since $\omega \in M \subseteq N$. For pairing we have $\operatorname{up}(\sigma, \tau)$. For the rest let $\tau, \bar{\rho} \in \mathrm{HS}$, and let $E$ be one support for all of them, the union of their supports. Note that $\pi \in \operatorname{fix}(E)$ gives $\pi \tau = \tau$, so $\sigma \in \operatorname{dom}(\tau)$ implies $\pi \sigma \in \operatorname{dom}(\tau)$.

*Union.* Let $\nu = \{(\rho, \mathbb{1}) : \rho \in \operatorname{dom}(\sigma) \text{ for some } \sigma \in \operatorname{dom}(\tau)\}$. If $\pi \in \operatorname{fix}(E)$, then $\pi \rho \in \operatorname{dom}(\pi \sigma)$ and $\pi \sigma \in \operatorname{dom}(\tau)$. So $E$ is a support of $\nu$, and $\nu \in \mathrm{HS}$. As before, $\bigcup \tau_G \subseteq \nu_G$.

*Separation.* Let
$$ \nu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash_N \sigma \in \tau \wedge \varphi(\sigma, \bar{\rho})\} . $$
Let $\pi \in \operatorname{fix}(E)$ and $(\sigma, p) \in \nu$. By part 3 of @lem:cnch-truth-n, $\pi(p) \Vdash_N \pi \sigma \in \tau \wedge \varphi(\pi \sigma, \bar{\rho})$, since $\pi$ fixes $\tau$ and $\bar{\rho}$. So $(\pi \sigma, \pi(p)) \in \nu$. The same holds for $\pi^{-1}$, and so $\pi \nu = \nu$. Hence $\nu \in \mathrm{HS}$. Part 1 of the lemma gives $\nu_G = \{x \in \tau_G : \varphi(x, \bar{\rho}_G) \text{ is true in } N\}$, as in the proof for $M[G]$.

*Power set.* Let $S \in M$ be the set of all $\mu \in \mathrm{HS}$ with $\mu \subseteq \operatorname{dom}(\tau) \times \mathbb{P}$, and let $\nu = S \times \{\mathbb{1}\}$. For $\pi \in \operatorname{fix}(E)$ and $\mu \in S$ we have $\pi \mu \in S$. So $E$ is a support of $\nu$, and $\nu \in \mathrm{HS}$. Let $x \in N$ with $x \subseteq \tau_G$, and let $x = \rho_G$ with $\rho \in \mathrm{HS}$. The name
$$ \mu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash_N \sigma \in \rho\} $$
has as a support the union of $E$ and a support of $\rho$, by the argument for separation. So $\mu \in S$, and $\mu_G = x$ as before. Hence $x \in \nu_G$.

*Replacement.* Suppose that for each $x \in \tau_G$ there is exactly one $y \in N$ such that $\varphi(x, y, \bar{\rho}_G)$ is true in $N$. In $M$ there is a set $S_0 \subseteq \mathrm{HS}$ with this property: if $\sigma \in \operatorname{dom}(\tau)$, $p \in \mathbb{P}$ and $p \Vdash_N \varphi(\sigma, \mu, \bar{\rho})$ for some $\mu \in \mathrm{HS}$, then this is true for some $\mu \in S_0$. This follows as before from replacement in $M$. Let $S = \{\pi \mu : \pi \in \mathcal{G},\ \mu \in S_0\}$ and $\nu = S \times \{\mathbb{1}\}$. Then $\emptyset$ is a support of $\nu$, and $\nu \in \mathrm{HS}$. As in the proof for $M[G]$, each of the sets $y$ is in $\nu_G$.
:::

Where does choice stop? In the proof for $M[G]$ we listed $\operatorname{dom}(\tau)$ in $M$ and wrote a name for a list of the values. In that name each $\sigma \in \operatorname{dom}(\tau)$ has its own number. A permutation moves $\sigma$ and does not move its number. So the name usually has no support.

## No list of the new reals

The argument shows that one name is bad. It does not yet show that $N$ has no list. For this we need the symmetry lemma.

::: theorem thm:cnch-no-choice (Cohen: choice fails in the symmetric model)
In $N$ the set $A$ is infinite, and there is no one-to-one function from $\omega$ into $A$. So the axiom of choice is false in $N$. The set of all reals of $N$ cannot be well-ordered in $N$.
:::

::: proof
The sets $a_n$ are pairwise different by @lem:cnch-rows. So $A$ is infinite.

Suppose that $f \in N$ is a one-to-one function from $\omega$ into $A$. Let $f = \dot{f}_G$ with $\dot{f} \in \mathrm{HS}$, and let $E$ be a support of $\dot{f}$. Since $E$ is finite and $f$ has infinitely many values, there are $m \in \omega$ and $n \notin E$ with $f(m) = a_n$. By part 1 of @lem:cnch-truth-n there is a condition $q \in G$ with
$$ q \Vdash_N \text{"} \dot{f} \text{ is a function and } \dot{f}(\check{m}) = \dot{a}_n \text{"} . $$
The condition $q$ is finite. So there is an $n' \notin E$ with $n' \ne n$ such that row $n'$ is empty in $q$. Let $\pi \in \mathcal{G}$ exchange $n$ and $n'$. Then $\pi \in \operatorname{fix}(E)$, so $\pi \dot{f} = \dot{f}$. Part 3 of the lemma gives
$$ \pi(q) \Vdash_N \text{"} \dot{f} \text{ is a function and } \dot{f}(\check{m}) = \dot{a}_{n'} \text{"} . $$

*The conditions $q$ and $\pi(q)$ are compatible.* In all rows except $n$ and $n'$ they are equal. Row $n$ is empty in $\pi(q)$, since row $n'$ was empty in $q$. Row $n'$ is empty in $q$. So $r = q \cup \pi(q)$ is a function, and it extends both.

Let $H$ be generic with $r \in H$. In the symmetric model of $H$ the value of $\dot{f}$ at $m$ is equal to the row $n$ and to the row $n'$ of the table of $H$. But two rows are different. This contradiction shows that $f$ does not exist.

If the axiom of choice were true in $N$, there would be a well-order of $A$ in $N$, and an infinite well-ordered set has a one-to-one map from $\omega$ into it. A well-order of all reals of $N$ would give one of $A$, since $A \subseteq \mathcal{P}(\omega)$.
:::

A set $X$ is a **Dedekind-finite set** if there is no one-to-one function from $\omega$ into $X$. Each finite set is Dedekind-finite. In ZFC the converse is true. In ZF it can fail, and $A$ is an example. Suppose that each *countable* family of nonempty sets had a choice function in $N$. We could choose for each $n$ a one-to-one function from $n$ into $A$, and write these finite lists one after the other. Without the repetitions this would be a one-to-one function from $\omega$ into $A$. So even countable choice is false in $N$.

::: corollary cor:cnch-ac (Choice is independent of ZF)
If ZF is consistent, then ZF proves neither the axiom of choice nor its negation.
:::

::: proof
By @thm:gchl-consistency, ZFC is consistent. So ZF does not prove the negation of choice. Suppose that ZF proves the axiom of choice. The proof uses a finite list $\Delta$ of axioms of ZF. The proof of @thm:cnch-symmetric-zf for the axioms in $\Delta$, and the proof of @thm:cnch-no-choice, use finitely many axioms of ZFC in $M$. By @thm:absm-ctm there is a countable transitive model $M$ of these axioms. In its symmetric model $N$ all axioms of $\Delta$ are true and choice is false. This is absurd. So ZFC proves a contradiction, against the first sentence.
:::

::: pitfall
In $M[G]$ the set $A$ is countable: the list $n \mapsto a_n$ is there. In $N$ it is uncountable, since there is no such list. But it is not "large" in $N$. No infinite countable set fits into it. Sizes of sets in a model without choice are not all comparable.
:::

::: check chk:cnch-symmetric
1. Let $\pi$ exchange $0$ and $1$, and let $q = \{((0, 0), 1), ((1, 0), 0), ((2, 5), 1)\}$. Find $\pi(q)$. Are $q$ and $\pi(q)$ compatible? Why is this no problem for the proof of @thm:cnch-no-choice?
2. Give the smallest supports of the names $\operatorname{up}(\dot{a}_2, \dot{a}_7)$ and $\{(\dot{a}_n, \mathbb{1}) : n \ge 3\}$.
3. Is the set $\{a_n : n \text{ is even}\}$ equal to $\tau_G$ for the name $\tau = \{(\dot{a}_n, \mathbb{1}) : n \text{ is even}\}$? Has this name a support?
4. Suppose that we allow only the support $E = \emptyset$ in @def:cnch-symmetric. Is the name $\dot{A}$ still hereditarily symmetric?
:::
