---
title: The realizability tripos
---

Kleene's rules from @sec:eftp-opening attach a set of realizers to a sentence. Here we attach a set of realizers to each statement about the elements of a set. The statements on a set then form a preorder that is a Heyting algebra up to equivalence, and quantifiers are adjoints, as in @def:intl-interpretation. In this section $\mathbb{A}$ is a nontrivial partial combinatory algebra.

## Predicates and the uniform order

A *predicate* on a set $X$ is a function $\phi : X \to \mathcal{P}(\mathbb{A})$. An element of $\phi(x)$ is a *realizer* of $\phi$ at $x$. For predicates $\phi, \psi$ on $X$ we write $\phi \vdash \psi$ if one element $c \in \mathbb{A}$ satisfies
$$ c \, a \in \psi(x) \quad \text{for all } x \in X \text{ and all } a \in \phi(x) . $$
We say that $c$ *realizes* $\phi \vdash \psi$. The relation is reflexive, by $\mathsf{i}$, and transitive, by $\lambda^* a . \, c' (c \, a)$. We write $\phi \dashv\vdash \psi$ when both $\phi \vdash \psi$ and $\psi \vdash \phi$ hold. For a function $f : Y \to X$ we put $f^* \phi = \phi \circ f$. If $c$ realizes $\phi \vdash \psi$, it also realizes $f^* \phi \vdash f^* \psi$.

The element $c$ must not depend on $x$. This uniformity carries the content. Under a pointwise order, with one $c_x$ for each $x$, we would get $\phi \vdash \psi$ exactly when $\phi(x) \ne \varnothing$ implies $\psi(x) \ne \varnothing$. Indeed, $c_x = \mathsf{k} \, b$ works for any $b \in \psi(x)$. Then the predicates on $X$ would be the subsets of $X$ up to equivalence, and the construction would give back the category of sets.

On predicates we define, pointwise in $x$:
$$ \begin{aligned} (\phi \wedge \psi)(x) &= \{ \mathsf{p} \, a \, b : a \in \phi(x), \ b \in \psi(x) \} , \\ (\phi \vee \psi)(x) &= \{ \mathsf{p} \, \mathsf{tt} \, a : a \in \phi(x) \} \cup \{ \mathsf{p} \, \mathsf{ff} \, b : b \in \psi(x) \} , \\ (\phi \Rightarrow \psi)(x) &= \{ c : c \, a \in \psi(x) \text{ for all } a \in \phi(x) \} . \end{aligned} $$
We write $\mathbb{A}$ and $\varnothing$ also for the constant predicates with these values. For $f : X \to Y$ and a predicate $\phi$ on $X$, we define predicates on $Y$ by
$$ \begin{aligned} (\exists_f \phi)(y) &= \textstyle\bigcup_{f(x) = y} \phi(x) , \\ (\forall_f \phi)(y) &= \{ c : c \, b \in \phi(x) \text{ for all } x \text{ with } f(x) = y \text{ and all } b \in \mathbb{A} \} . \end{aligned} $$
@fig:eftp-connectives shows the first three operations on small sets of realizers.

::: figure fig:eftp-connectives {fig=f10-eftp-connectives width=0.95}
The realizers of $\phi \wedge \psi$, $\phi \vee \psi$ and $\phi \Rightarrow \psi$ at one point. Here $\phi = \{a_1, a_2\}$ and $\psi = \{b_1, b_2, b_3\}$. A realizer of the conjunction is a pair. A realizer of the disjunction is a pair of a tag and a realizer of one side. A realizer of the implication is a program, drawn by its values on $\phi$.
:::

::: definition def:eftp-tripos (Tripos) {lean="none: this chapter has no Lean ties"}
A **tripos** on sets gives each set $X$ a preorder $P(X)$ and each function $f : Y \to X$ a monotone map $f^* : P(X) \to P(Y)$, with $(g f)^* = f^* g^*$ and $1^* = 1$, such that:

1. each $P(X)$ is a Heyting algebra up to $\dashv\vdash$, and each $f^*$ keeps its operations up to $\dashv\vdash$;
2. each $f^*$ has a left adjoint $\exists_f$ and a right adjoint $\forall_f$, and for each pullback square of sets $f g' = g f'$ we have $g^* \exists_f \dashv\vdash \exists_{f'} g'^*$ and $g^* \forall_f \dashv\vdash \forall_{f'} g'^*$;
3. there is a set $\Sigma$ and a *generic predicate* $\sigma \in P(\Sigma)$: for each $\phi \in P(X)$ there is $f : X \to \Sigma$ with $\phi \dashv\vdash f^* \sigma$.

The *realizability tripos* of $\mathbb{A}$ has $P(X) = \mathcal{P}(\mathbb{A})^X$ with the order $\vdash$.
:::

Part 2 is the Beck-Chevalley condition. "Heyting algebra up to $\dashv\vdash$" means that the quotient of $P(X)$ by $\dashv\vdash$ is a Heyting algebra; the operations need not be unique, only their classes are.

::: proposition prop:eftp-tripos (The realizability tripos) {lean="none: this chapter has no Lean ties"}
The realizability tripos of $\mathbb{A}$ is a tripos. The operations are $\wedge$, $\vee$, $\Rightarrow$, $\mathbb{A}$, $\varnothing$, $\exists_f$ and $\forall_f$ above, the operations commute with each $f^*$ as equal sets, and the generic predicate is the identity on $\Sigma = \mathcal{P}(\mathbb{A})$.
:::

::: proof
We name a realizer for each law. Let $\phi, \psi, \xi$ be predicates on $X$.

*Bounds.* $\mathsf{i}$ realizes $\phi \vdash \mathbb{A}$ and $\varnothing \vdash \phi$, since $\mathsf{i} \, a = a$ and $\varnothing$ has no elements.

*Conjunction.* $\mathsf{p}_0$ realizes $\phi \wedge \psi \vdash \phi$, and $\mathsf{p}_1$ realizes $\phi \wedge \psi \vdash \psi$. If $c$ realizes $\xi \vdash \phi$ and $c'$ realizes $\xi \vdash \psi$, then $\lambda^* a . \, \mathsf{p} \, (c \, a) \, (c' \, a)$ realizes $\xi \vdash \phi \wedge \psi$.

*Disjunction.* $\lambda^* a . \, \mathsf{p} \, \mathsf{tt} \, a$ realizes $\phi \vdash \phi \vee \psi$, and $\lambda^* b . \, \mathsf{p} \, \mathsf{ff} \, b$ realizes $\psi \vdash \phi \vee \psi$. If $c$ realizes $\phi \vdash \xi$ and $c'$ realizes $\psi \vdash \xi$, let $e = \lambda^* u . \, \operatorname{case}(\mathsf{p}_0 u, \ c \, (\mathsf{p}_1 u), \ c' \, (\mathsf{p}_1 u))$. By @prop:eftp-programs, $e \, (\mathsf{p} \, \mathsf{tt} \, a) \simeq c \, a$ and $e \, (\mathsf{p} \, \mathsf{ff} \, b) \simeq c' \, b$. So $e$ realizes $\phi \vee \psi \vdash \xi$. The case construction is lazy, so $c' \, a$ is never computed; it may have no value.

*Implication.* If $c$ realizes $\xi \wedge \phi \vdash \psi$, then $\lambda^* a \, b . \, c \, (\mathsf{p} \, a \, b)$ realizes $\xi \vdash \phi \Rightarrow \psi$, by @prop:eftp-combinatory-completeness. If $d$ realizes $\xi \vdash \phi \Rightarrow \psi$, then $\lambda^* u . \, d \, (\mathsf{p}_0 u) \, (\mathsf{p}_1 u)$ realizes $\xi \wedge \phi \vdash \psi$. These are the laws of a Heyting algebra, so part 1 holds. The operations are pointwise, so $f^*$ commutes with them as equal sets.

*Adjoints.* Let $f : X \to Y$, and let $\phi$ be on $X$ and $\psi$ on $Y$. An element $c$ realizes $\exists_f \phi \vdash \psi$ exactly when $c \, a \in \psi(f(x))$ for all $x$ and $a \in \phi(x)$, that is, exactly when $c$ realizes $\phi \vdash f^* \psi$. If $r$ realizes $f^* \psi \vdash \phi$, then $\lambda^* a \, b . \, r \, a$ realizes $\psi \vdash \forall_f \phi$: for $a \in \psi(y)$ the element $(\lambda^* a \, b . \, r \, a) \, a$ has a value, and it sends each $b$ to $r \, a \in \phi(x)$ for each $x$ over $y$. If $t$ realizes $\psi \vdash \forall_f \phi$, then $\lambda^* a . \, t \, a \, \mathsf{k}$ realizes $f^* \psi \vdash \phi$.

*Beck-Chevalley.* Let $P = \{ (x, z) : f(x) = g(z) \}$, with the projections $g'$ and $f'$. Both $(g^* \exists_f \phi)(z)$ and $(\exists_{f'} g'^* \phi)(z)$ are the union of the sets $\phi(x)$ over all $x$ with $f(x) = g(z)$. Both $(g^* \forall_f \phi)(z)$ and $(\forall_{f'} g'^* \phi)(z)$ are the set of the $c$ with $c \, b \in \phi(x)$ for all such $x$ and all $b$. So the two sides are equal sets. Each pullback square is iso to this one, and isos of sets change nothing.

*Generic predicate.* For $\phi$ on $X$, the function $\phi : X \to \mathcal{P}(\mathbb{A})$ itself has $\phi^* (1_{\mathcal{P}(\mathbb{A})}) = \phi$.
:::

The extra argument $b$ in $\forall_f$ matters when some fiber $f^{-1}(y)$ is empty. A simpler choice would be $\bigcap_{f(x) = y} \phi(x)$. Then a realizer of $\psi \vdash \forall_f \phi$ would need $c \, a$ to have a value for each $a \in \psi(y)$ also when the fiber over $y$ is empty. A program cannot tell which fibers are empty, and the step from $f^* \psi \vdash \phi$ to $\psi \vdash \forall_f \phi$ would fail. In $\mathcal{K}_1$, a pair of recursively inseparable sets gives an instance where it does fail [@rogers1967].

## Formulas in the tripos

The tripos interprets a first-order language with sorts. Each sort is a set and each function symbol is a function. Each relation symbol on $X$ is a predicate on $X$. A formula $\phi$ in a context $\vec{x}$ of sorts $X_1, \dots, X_n$ gets a predicate $[\![ \vec{x} . \phi ]\!]$ on $X_1 \times \dots \times X_n$, by the clauses of @def:intl-interpretation. Truth is $\mathbb{A}$ and falsity is $\varnothing$. The connectives are those above, the quantifiers are $\exists_\pi$ and $\forall_\pi$ along a projection $\pi$, and a term $t$ acts by reindexing along its function $[\![ t ]\!]$. A sequent $\phi \vdash_{\vec{x}} \psi$ *holds* if $[\![ \vec{x} . \phi ]\!] \vdash [\![ \vec{x} . \psi ]\!]$.

::: lemma lem:eftp-deduction (Soundness for the tripos) {lean="none: this chapter has no Lean ties"}
Let $T$ be a set of sequents without equality that hold in the realizability tripos. Each sequent that is derivable from $T$ by rules 1 and 3 to 6 of @def:intl-deduction holds.
:::

::: proof
By induction on the derivation. First, $[\![ \vec{y} . \phi[\vec{t}/\vec{x}] ]\!] = [\![ \vec{t} ]\!]^* [\![ \vec{x} . \phi ]\!]$ as sets, by induction on $\phi$. At the connectives this is the commutation of $f^*$ with them, and at a quantifier it is Beck-Chevalley for the pullback of a projection along $[\![ \vec{t} ]\!] \times 1$. So the substitution rule follows from the monotonicity of $f^*$, and the rest of rule 1 holds in each preorder. Rules 3, 4 and 5 are the realizers of the proof of @prop:eftp-tripos. In rule 6, $\psi$ in the larger context means $\pi^* \psi$, so the rule is the pair of adjunctions.
:::

So intuitionistic reasoning without equality is sound for realizers. We leave out equality here. In @sec:eftp-objects each set gets an equality predicate of its own, with realizers, and this gives the quotients that assemblies lack.

::: check chk:eftp-tripos
Let $\neg \phi = (\phi \Rightarrow \varnothing)$. Show that $\neg \phi(x)$ is $\mathbb{A}$ if $\phi(x) = \varnothing$ and is $\varnothing$ if not. Find a realizer of $\phi \vdash \neg \neg \phi$. Does the same reasoning give $\neg \neg \phi \vdash \phi$?
:::
