---
title: The extension satisfies ZFC
---

Let $\dot{c}$ be the name of the new set $c \subseteq \omega$, and let $\varphi(n)$ say "$n$ is even and $n \in \dot{c}$". Is the set $\{n : \varphi(n) \text{ is true in } M[G]\}$ in $M[G]$? It is, if there is a name for it in $M$. We take $\{(\check{n}, p) : p \Vdash \varphi(\check{n})\}$. The forcing theorem says that this is an element of $M$ and that its value is right. This section does the same for each axiom of ZFC.

## A name for each axiom

::: theorem thm:fnam-zfc (ZFC in the generic extension)
1. Let $M$ be a countable transitive model of ZFC, let $\mathbb{P} \in M$ be a forcing poset, and let $G$ be generic on $\mathbb{P}$ over $M$. Then $M[G]$ is a countable transitive model of ZFC.
2. For each finite list $\Delta$ of axioms of ZFC there is a finite list $\Lambda$ of axioms of ZFC such that ZFC proves the following. Let $M$ be a countable transitive model of $\Lambda$, let $\mathbb{P} \in M$ be a forcing poset, and let $G$ be generic on $\mathbb{P}$ over $M$. Then all sentences of $\Delta$ are true in $M[G]$.
:::

*Plan of the proof.* By @thm:fnam-extension, $M[G]$ is countable and transitive. So @prop:absm-axiom-tests tells us for each axiom which set must be in $M[G]$. A set is in $M[G]$ as soon as we give a name for it in $M$. For most axioms the name is made of entries with the condition $\mathbb{1}$, and it may have a value that is too large. Separation, which we prove early, then cuts it down. @fig:fnam-comprehension shows the name for separation. The conditions at its entries are found with the forcing relation.

::: figure fig:fnam-comprehension {fig=f9-fnam-comprehension width=0.8}
The name for the subset $B$ that a formula $\varphi$ picks from $\{\sigma_G, \rho_G, \pi_G\}$. Each row is a name from the domain. The coloured part of a row is the set of the conditions that force "the value of this name is in $\tau_G$ and has the property $\varphi$". The entries of the new name are the pairs of a row and a condition in its coloured part. The generic filter meets the coloured parts of the first and the third row, so $B$ has the elements $\sigma_G$ and $\pi_G$.
:::

::: proof
*Extensionality and foundation.* They are true in every nonempty transitive set.

*Pairing.* For names $\sigma, \tau \in M^{\mathbb{P}}$ the name $\operatorname{up}(\sigma, \tau) = \{(\sigma, \mathbb{1}), (\tau, \mathbb{1})\}$ is in $M$, and its value is $\{\sigma_G, \tau_G\}$.

*Separation.* Let $\varphi(x, \bar{y})$ be a formula, let $\tau, \bar{\rho}$ be names in $M^{\mathbb{P}}$, and let $B = \{x \in \tau_G : \varphi(x, \bar{\rho}_G) \text{ is true in } M[G]\}$. We need $B \in M[G]$. Let
$$ \nu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash \sigma \in \tau \wedge \varphi(\sigma, \bar{\rho})\} . $$ {#eq:fnam-separation}
By @thm:fnam-definability and separation in $M$ we have $\nu \in M$, and $\nu$ is a name. We show $\nu_G = B$. An element of $\nu_G$ is $\sigma_G$ with $(\sigma, p) \in \nu$ and $p \in G$. By the definition of forcing, $\sigma_G \in \tau_G$ and $\varphi(\sigma_G, \bar{\rho}_G)$ are true in $M[G]$. So $\sigma_G \in B$. Conversely, an element of $B$ is $\sigma_G$ for some $\sigma \in \operatorname{dom}(\tau)$. By @thm:fnam-truth some $p \in G$ forces $\sigma \in \tau \wedge \varphi(\sigma, \bar{\rho})$. So $(\sigma, p) \in \nu$ and $\sigma_G \in \nu_G$.

*Union.* For $\tau \in M^{\mathbb{P}}$ let $\nu = \{(\rho, \mathbb{1}) : \rho \in \operatorname{dom}(\sigma) \text{ for some } \sigma \in \operatorname{dom}(\tau)\}$. If $y \in x \in \tau_G$, then $x = \sigma_G$ with $\sigma \in \operatorname{dom}(\tau)$ and $y = \rho_G$ with $\rho \in \operatorname{dom}(\sigma)$. So $\bigcup \tau_G \subseteq \nu_G$.

*Power set.* Let $\tau \in M^{\mathbb{P}}$, and let $S$ be the set of all subsets of $\operatorname{dom}(\tau) \times \mathbb{P}$ that are in $M$. It is in $M$ by power set in $M$, and its elements are names. Let $\nu = S \times \{\mathbb{1}\}$. We claim that $\nu_G$ contains every $x \in M[G]$ with $x \subseteq \tau_G$. Let $x = \rho_G$ with $\rho \in M^{\mathbb{P}}$, and let
$$ \mu = \{(\sigma, p) \in \operatorname{dom}(\tau) \times \mathbb{P} : p \Vdash \sigma \in \rho\} . $$ {#eq:fnam-power}
Then $\mu \in S$, and $\mu_G \subseteq \rho_G$. If $y \in x$, then $y \in \tau_G$, so $y = \sigma_G$ with $\sigma \in \operatorname{dom}(\tau)$. By @thm:fnam-truth some $p \in G$ forces $\sigma \in \rho$, so $y \in \mu_G$. Hence $x = \mu_G \in \nu_G$. The name $\rho$ can be anywhere in $M$. The new name $\mu$ for the same set is in the fixed set $S$.

*Replacement.* Let $\varphi(x, y, \bar{z})$ be a formula and let $\tau, \bar{\rho}$ be names in $M^{\mathbb{P}}$. Suppose that for each $x \in \tau_G$ there is exactly one $y \in M[G]$ such that $\varphi(x, y, \bar{\rho}_G)$ is true in $M[G]$. We work in $M$. For $\sigma \in \operatorname{dom}(\tau)$ and $p \in \mathbb{P}$ let $\alpha(\sigma, p)$ be the least ordinal $\alpha$ such that some name $\pi \in V_\alpha$ has $p \Vdash \varphi(\sigma, \pi, \bar{\rho})$, and let $\alpha(\sigma, p) = 0$ if there is no such name. By replacement in $M$ these ordinals have an upper bound $\gamma$. Let $S$ be the set of all names in $V_\gamma$, where $V_\gamma$ is read in $M$, and let $\nu = S \times \{\mathbb{1}\}$.

Now let $x \in \tau_G$, let $x = \sigma_G$ with $\sigma \in \operatorname{dom}(\tau)$, and let $y = \pi_G$ be the set that belongs to it. Some $p \in G$ forces $\varphi(\sigma, \pi, \bar{\rho})$. So there is a name $\pi' \in S$ with $p \Vdash \varphi(\sigma, \pi', \bar{\rho})$. Then $\varphi(x, \pi'_G, \bar{\rho}_G)$ is true in $M[G]$, and $\pi'_G = y$ since $y$ is the only such set. So $y \in \nu_G$.

*Infinity.* We have $\omega \in M \subseteq M[G]$.

*Choice.* Let $\tau \in M^{\mathbb{P}}$. We show first that $M[G]$ contains a function $f$ on an ordinal $\alpha$ such that all elements of $\tau_G$ are values of $f$. By choice in $M$ there is a list $\operatorname{dom}(\tau) = \{\sigma_\xi : \xi < \alpha\}$ in $M$. Let
$$ \dot{f} = \{(\operatorname{op}(\check{\xi}, \sigma_\xi), \mathbb{1}) : \xi < \alpha\} . $$ {#eq:fnam-choice}
Its value is $f = \{(\xi, (\sigma_\xi)_G) : \xi < \alpha\}$, and each element of $\tau_G$ is some $(\sigma_\xi)_G$. Now let $A \in M[G]$ be a set of nonempty sets, and take such an $f$ for $\bigcup A$. For $x \in A$ let $h(x) = f(\xi)$ for the least $\xi$ with $f(\xi) \in x$. Then $h$ is a choice function, and $h \in M[G]$ by the axioms that we have proved.

*Part 2.* Look at the proof for one axiom $\delta$ of $\Delta$. It is a finite text. It uses finitely many axioms in $M$. Some of them serve the recursions that define names, values and $\Vdash^*$ for atomic formulas. Others give the dense sets in the forcing theorem, for the finitely many formulas that occur. The rest give the sets built above. Put all these axioms for all $\delta \in \Delta$ into $\Lambda$. Names, values and $M[G]$ then make sense for each transitive model $M$ of $\Lambda$, since $\Lambda$ contains the axioms for their recursions.
:::

The proof for separation in $M[G]$ uses separation and the forcing theorem in $M$. The proof for replacement uses replacement in $M$, and only the proof for choice uses choice in $M$. So if $M$ is a model of ZF, then $M[G]$ is a model of ZF.

::: pitfall
In part 2 the list $\Lambda$ is longer than $\Delta$. To get one case of separation in $M[G]$ we use other cases in $M$, with the formula "$p \Vdash^* \varphi(\bar{\tau})$" in place of $\varphi$. So "a model of $\Delta$ has an extension that is a model of $\Delta$" is not what we prove.
:::

We can now use all theorems of ZFC in $M[G]$. For example, in $M[G]$ the set $c$ of @ex:fnam-cohen-name has a complement, a characteristic function and a place in $\mathcal{P}(\omega)$, and we do not look for their names.

## Different posets, the same extension

A dense embedding carries generic filters from one poset to the other (@lem:fpos-dense-embedding). The extensions are then the same set.

::: proposition prop:fnam-dense-embedding (Dense embeddings and extensions)
Let $\mathbb{P}, \mathbb{Q} \in M$ be forcing posets and let $i: \mathbb{P} \to \mathbb{Q}$ be a dense embedding with $i \in M$.

1. If $G$ is generic on $\mathbb{P}$ over $M$ and $H = \{q \in \mathbb{Q} : i(p) \le q \text{ for some } p \in G\}$, then $M[G] = M[H]$.
2. If $H$ is generic on $\mathbb{Q}$ over $M$ and $G = i^{-1}[H]$, then $M[G] = M[H]$.

So $\mathbb{P}$ and $\mathbb{Q}$ have the same generic extensions of $M$.
:::

::: proof
*Part 1.* By @lem:fpos-dense-embedding, $H$ is generic on $\mathbb{Q}$ over $M$, and a transitive model of ZF that contains $M$ contains $G$ if and only if it contains $H$. The set $M[G]$ is a transitive model of ZF with $M \subseteq M[G]$ and $G \in M[G]$. So $H \in M[G]$, and part 4 of @thm:fnam-extension gives $M[H] \subseteq M[G]$. In the same way $M[G] \subseteq M[H]$.

*Part 2.* By part 3 of @lem:fpos-dense-embedding, $G$ is generic and $H$ is the filter that part 1 makes from $G$.
:::

For example, a poset $\mathbb{P}$ and the nonzero elements of its Boolean completion, computed in $M$, have the same generic extensions. The sequences in $2^{<\omega}$ and the conditions in $\operatorname{Fn}(\omega, 2)$ have the same extensions too. So we choose the poset that is easiest to work with.

::: check chk:fnam-zfc
1. Give the entries of the name $\nu$ in @eq:fnam-separation for $\mathbb{P} = \{\mathbb{1}, a, b\}$, $\tau = \{(\emptyset, \mathbb{1}), (\check{1}, a)\}$ and the formula "$x \ne \emptyset$".
2. In the proof for the power set, why do we not take the set of all names $\rho$ with $\mathbb{1} \Vdash \rho \subseteq \tau$?
3. Where does the proof for replacement use that $y$ is the only set with the property?
4. $M$ is a transitive model of ZF without choice. Which steps of the proof still work, and what is the result?
:::
