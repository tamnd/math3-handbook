---
title: The axioms in a transitive class
---

To show that a class $M$ is a model of ZFC, we must check each axiom in $M$. For a transitive class each axiom becomes a question about which sets are in $M$. This section gives the list of questions, and it answers them for one important family of sets, the sets $H(\kappa)$.

## What transitivity gives

A class $M$ is transitive if $x \in M$ and $y \in x$ imply $y \in M$ (@def:zrel-transitive for sets). So a transitive class contains all the elements of its elements. The sentence "for each $z \in x$, …" then means the same in $M$ and in $\mathbf{V}$ when $x \in M$: each $z \in x$ is in $M$ already. By this remark the following statements mean the same in a transitive class $M$ as in $\mathbf{V}$, for elements $x, y, z$ of $M$:

- $x \subseteq y$, that is, $\forall z \in x\, (z \in y)$;
- $x = \emptyset$, that is, $\forall z \in x\, (z \ne z)$;
- $z = \{x, y\}$, and $y = \bigcup x$, and $y = x \cup \{x\}$.

Section 1.4 proves this for each formula in which all quantifiers have the form $\exists z \in x$ or $\forall z \in x$. That proof does not use this section.

::: proposition prop:absm-axiom-tests (Tests for the axioms)
Let $M$ be a nonempty transitive class.

1. Extensionality and foundation are true in $M$.
2. Separation is true in $M$ if and only if, for each formula $\varphi(x, \bar{p})$ and all $A, \bar{p} \in M$, the set $\{x \in A : \varphi^M(x, \bar{p})\}$ is in $M$. It is enough that each subset of each element of $M$ is in $M$.
3. Pairing is true in $M$ if and only if for all $a, b \in M$ there is $c \in M$ with $a \in c$ and $b \in c$.
4. Union is true in $M$ if and only if for each $A \in M$ there is $u \in M$ with $\bigcup A \subseteq u$.
5. Power set is true in $M$ if and only if for each $A \in M$ there is $p \in M$ with $\mathcal{P}(A) \cap M \subseteq p$.
6. Replacement is true in $M$ if and only if this holds for each formula $\psi(x, y, \bar{p})$ and all $A, \bar{p} \in M$: if for each $x \in A$ there is exactly one $y \in M$ with $\psi^M(x, y, \bar{p})$, then some $B \in M$ contains all these $y$.
7. If $\omega \in M$, then infinity is true in $M$. If infinity and separation are true in $M$, then $\omega \in M$.
8. Choice is true in $M$ if and only if each set $A \in M$ of nonempty sets has a choice function $f \in M$.

If separation is true in $M$ too, then the sets in parts 3 to 5 can be taken exact: the conditions are $\{a, b\} \in M$, $\bigcup A \in M$ and $\mathcal{P}(A) \cap M \in M$.
:::

::: proof
*Part 1.* Let $x, y \in M$ have the same elements in $M$. All elements of $x$ and $y$ are in $M$, so $x$ and $y$ have the same elements, and $x = y$. For foundation, let $x \in M$ be nonempty. Foundation in $\mathbf{V}$ gives $y \in x$ with $y \cap x = \emptyset$. Then $y \in M$, and no $z \in M$ is in both $y$ and $x$.

*Parts 2 to 6.* Each of these axioms says that for given sets there is a set with a certain property. In each case we relativize the axiom and simplify it. For part 2, the relativized axiom asks for $b \in M$ such that for all $x \in M$: $x \in b$ if and only if $x \in A$ and $\varphi^M(x, \bar{p})$. As $b \subseteq M$ and $A \subseteq M$, the set $b$ is $\{x \in A : \varphi^M(x, \bar{p})\}$. Part 3 has no quantifier except those that range over $M$. For part 4, the relativized axiom asks for $u \in M$ with: for all $y, x \in M$, if $x \in y \in A$ then $x \in u$. Since $M$ is transitive, "$x, y \in M$" follows from $x \in y \in A$. For part 5, the axiom asks for $p \in M$ that contains each $x \in M$ with $x \subseteq A$. Part 6 is the relativized axiom.

*Part 7.* Each $n \in \omega$ is in $M$ if $\omega \in M$. The statement "$I$ is inductive" says that some $e \in I$ is empty and that for each $x \in I$ some $y \in I$ equals $x \cup \{x\}$. So it means the same in $M$ and in $\mathbf{V}$, and $\omega$ is inductive in $M$. Conversely, let $I \in M$ be inductive in $M$. Then $I$ is inductive, and $\omega \subseteq I$. The natural numbers are the transitive sets that are linearly ordered by $\in$ and in which each nonempty element, and also the set itself if it is nonempty, is a successor. All quantifiers in this statement range over the elements of the set or over elements of these. So separation in $M$, for the set $I$, gives $\omega \in M$.

*Part 8.* "$f$ is a choice function for $A$" is a statement about the pairs in $f$, their coordinates and the elements of $A$. All of them are in $M$ when $f$ and $A$ are, so the statement means the same in $M$.

The last sentence of the proposition follows from part 2: $\{a, b\}$ is cut out of $c$, $\bigcup A$ out of $u$, and $\mathcal{P}(A) \cap M$ out of $p$.
:::

The proof uses foundation in $\mathbf{V}$ twice: for the axiom itself in part 1, and in part 7, where it makes a linear order by $\in$ a well-order. Section 1.6 works without this axiom and needs other arguments at both points.

In parts 5 and 6 the class $M$ occurs twice, and this is where a model can differ from $\mathbf{V}$. For power set, $M$ needs a set that contains the subsets of $A$ *that $M$ has*, and not all subsets. For replacement, the function $x \mapsto y$ is given by a formula that is read in $M$.

::: example ex:absm-v4-tests (The axioms in $V_4$)
The set $V_4$ has 16 elements, the subsets of $V_3$, and it is transitive.

- Separation is true: a subset of a subset of $V_3$ is a subset of $V_3$.
- Pairing is false. If $a \in c \in V_4$, then $a \in V_3$. So for $a = V_3$ no $c \in V_4$ contains $a$.
- Union is true: for $A \in V_4$ we have $\bigcup A \subseteq V_2$, and $u = V_2$ is in $V_4$.
- Power set is false: all 16 subsets of $A = V_3$ are in $V_4$, and no element of $V_4$ has 16 elements.
- Replacement is false. Let $A = 1 = \{0\}$ and let $\psi(x, y)$ be $y = p$, with the parameter $p = V_3$. The set $B$ must contain $V_3$, and no element of $V_4$ does.
- Infinity is false.
- Choice is false. The set $A = \{\{1\}\}$ is in $V_4$, and its choice function is $\{(\{1\}, 1)\}$. The pair $(\{1\}, 1)$ has rank 4, so it is not even in $V_4$.

The last answer depends on the form of the axiom of choice. Another form asks for a set that meets each member of a family of disjoint nonempty sets in exactly one element. This form is true in $V_4$, since such a set can be found inside $\bigcup A$. The proof that the two forms are equivalent uses ordered pairs, and $V_4$ does not have enough of them.
:::

::: figure fig:absm-axiom-table {fig=f9-absm-axiom-table width=0.95}
The axioms of ZFC in five transitive sets. A filled disc means that the axiom is true in the set, and an empty square means that it is false. In the last column $\kappa$ is an inaccessible cardinal. The column of $V_4$ comes from a program, and the text proves the others.
:::

@fig:absm-axiom-table collects the answers for five sets. The columns of $V_\omega$, $V_{\omega + \omega}$ and $V_\kappa$ are in F3: @thm:zfc-hf-model, @prop:cum-zermelo-model and @thm:cum-inaccessible-model. The column of $H(\omega_1)$ is the next topic.

## The sets built from fewer than $\kappa$ sets

The stages $V_\alpha$ limit the rank of a set. We can also limit the number of sets that we need to build it. The transitive closure $\operatorname{TC}(x)$ is the set of the elements of $x$, their elements, and so on (@def:cum-transitive-closure).

::: definition def:absm-h-kappa (Hereditary cardinality)
The **hereditary cardinality** of a set $x$ is the cardinal $|{\operatorname{TC}(x)}|$. For an infinite cardinal $\kappa$, let
$$ H(\kappa) = \{x : |{\operatorname{TC}(x)}| < \kappa\} . $$ {#eq:absm-h-kappa}
The elements of $H(\omega_1)$ are the *hereditarily countable* sets.
:::

For example, $\operatorname{TC}(\{\omega_1\}) = \{\omega_1\} \cup \omega_1$. So the set $\{\omega_1\}$ has one element, and its hereditary cardinality is $\aleph_1$. It is not in $H(\omega_1)$. Each subset of $\omega$ is in $H(\omega_1)$, and so is each countable ordinal. For $\kappa = \omega$ we get nothing new: $H(\omega) = V_\omega$ (@exr:absm-h-omega).

::: lemma lem:absm-h-kappa (Properties of $H(\kappa)$)
Let $\kappa$ be an infinite cardinal.

1. $H(\kappa) \subseteq V_\kappa$. In particular, $H(\kappa)$ is a set.
2. $H(\kappa)$ is transitive, it contains each subset of each of its elements, and $H(\kappa) \cap \mathbf{Ord} = \kappa$.
3. If $\kappa$ is regular, then $x \in H(\kappa)$ if and only if $x \subseteq H(\kappa)$ and $|x| < \kappa$.
:::

::: proof
*Part 1.* We first show that for each set $x$ and each $\beta < \operatorname{rank}(x)$, some $y \in \operatorname{TC}(x)$ has rank $\beta$. We use $\in$-induction (@thm:cum-epsilon-induction). Let $\beta < \operatorname{rank}(x) = \sup\{\operatorname{rank}(y) + 1 : y \in x\}$. Some $y \in x$ has $\beta \le \operatorname{rank}(y)$. If $\beta = \operatorname{rank}(y)$, then $y$ is the set that we want. If $\beta < \operatorname{rank}(y)$, then the hypothesis gives it in $\operatorname{TC}(y) \subseteq \operatorname{TC}(x)$. So the rank maps a subset of $\operatorname{TC}(x)$ onto the ordinal $\operatorname{rank}(x)$, and $|\operatorname{rank}(x)| \le |{\operatorname{TC}(x)}|$. If $x \in H(\kappa)$, then $|\operatorname{rank}(x)| < \kappa$, so $\operatorname{rank}(x) < \kappa$ and $x \in V_\kappa$.

*Part 2.* If $y \in x$ or $y \subseteq x$, then $\operatorname{TC}(y) \subseteq \operatorname{TC}(x)$. This gives the first two claims. For an ordinal, $\operatorname{TC}(\alpha) = \alpha$, and $|\alpha| < \kappa$ exactly when $\alpha < \kappa$.

*Part 3.* If $x \in H(\kappa)$, then $x \subseteq H(\kappa)$ by part 2, and $|x| \le |{\operatorname{TC}(x)}| < \kappa$. Conversely, let $x \subseteq H(\kappa)$ with $|x| < \kappa$. We have $\operatorname{TC}(x) = x \cup \bigcup_{y \in x} \operatorname{TC}(y)$. The cardinals $|{\operatorname{TC}(y)}|$ for $y \in x$ are fewer than $\kappa$ ordinals below $\kappa$. As $\kappa$ is regular, they are bounded by some cardinal $\mu < \kappa$ (@lem:cof-bounded); for $\kappa = \omega$ take a natural number. Then $|{\operatorname{TC}(x)}| \le |x| + |x| \cdot \mu < \kappa$, by @thm:crd-union-bound.
:::

::: theorem thm:absm-h-kappa (The model $H(\kappa)$)
Let $\kappa$ be a regular uncountable cardinal. Then each axiom of ZFC except the power set axiom is true in $H(\kappa)$.
:::

::: proof
Write $H$ for $H(\kappa)$. It is a nonempty transitive set, so we can use @prop:absm-axiom-tests, with @lem:absm-h-kappa.

*Extensionality and foundation* are part 1 of the proposition. *Separation* is true since $H$ contains each subset of each of its elements. *Pairing:* for $a, b \in H$, the set $\{a, b\}$ is a subset of $H$ with at most two elements, so it is in $H$. *Union:* if $A \in H$, then $\operatorname{TC}(\bigcup A) \subseteq \operatorname{TC}(A)$, so $\bigcup A \in H$. *Infinity:* $\operatorname{TC}(\omega) = \omega$ is countable, and $\kappa$ is uncountable, so $\omega \in H$.

*Replacement.* Let $A \in H$, and let $\psi^H$ define a function that sends each $x \in A$ to a set $F(x) \in H$. By replacement in $\mathbf{V}$, the set $B = \{F(x) : x \in A\}$ exists. It is a subset of $H$, and $|B| \le |A| < \kappa$. By part 3 of the lemma, $B \in H$.

*Choice.* Let $A \in H$ be a set of nonempty sets. By choice in $\mathbf{V}$ there is a choice function $f$ for $A$. It is a set of pairs $(X, f(X))$ with $X \in A$ and $f(X) \in X$. Both coordinates are in $H$, so each pair is in $H$ by the step for pairing, used twice. Also $|f| = |A| < \kappa$. So $f \in H$.
:::

The proof uses that $\kappa$ is regular for replacement and for choice. It uses choice in $\mathbf{V}$ at two places: for the union bound in the lemma, and for the last step. In the theorem all the axioms are treated in the same way for each formula. So, by the second meaning of Section 1.2, ZFC proves the single sentence "$(H(\kappa), \in)$ is a model of ZFC without the power set axiom".

::: example ex:absm-h-singular (A singular cardinal)
Let $\kappa = \aleph_\omega$, which has cofinality $\omega$. Parts 1 and 2 of the lemma still hold. The set $\{\omega_n : n \in \omega\}$ is a countable subset of $H(\aleph_\omega)$. Its transitive closure contains each $\omega_n$ as a subset, so it has size $\aleph_\omega$, and the set is not in $H(\aleph_\omega)$. The function $n \mapsto \omega_n$ can be defined in $H(\aleph_\omega)$: a bijection between ordinals below $\aleph_\omega$ is a set of size less than $\aleph_\omega$ of pairs of such ordinals. So $H(\aleph_\omega)$ has it, and has the same infinite cardinals $\omega_0, \omega_1, \dots$ as $\mathbf{V}$. So replacement is false in $H(\aleph_\omega)$. The proof of the theorem still gives the axioms of extensionality, foundation, separation, union and infinity, and a direct count gives pairing and choice.
:::

## When the power set axiom is true

In $H(\omega_1)$ the power set axiom is false. Each subset of $\omega$ is hereditarily countable, so $\mathcal{P}(\omega) \subseteq H(\omega_1)$. A set $p \in H(\omega_1)$ with $\mathcal{P}(\omega) \subseteq p$ would be countable, and $\mathcal{P}(\omega)$ is not. The general case is the same count.

::: proposition prop:absm-h-kappa-power (Power set in $H(\kappa)$)
Let $\kappa$ be a regular uncountable cardinal. The power set axiom is true in $H(\kappa)$ if and only if $\kappa$ is inaccessible. In this case $H(\kappa) = V_\kappa$. So $H(\kappa)$ is a model of ZFC exactly if $\kappa$ is inaccessible.
:::

::: proof
Let the axiom be true in $H(\kappa)$, and let $\mu < \kappa$ be a cardinal. Then $\mu \in H(\kappa)$, and all subsets of $\mu$ are in $H(\kappa)$. So there is $p \in H(\kappa)$ with $\mathcal{P}(\mu) \subseteq p$, and $2^\mu \le |p| < \kappa$. So $\kappa$ is a strong limit, and it is inaccessible (@def:cum-inaccessible).

Conversely, let $\kappa$ be inaccessible, and let $A \in H(\kappa)$. Each subset of $A$ is in $H(\kappa)$, and there are $2^{|A|} < \kappa$ of them. So $\mathcal{P}(A) \in H(\kappa)$ by part 3 of @lem:absm-h-kappa.

It remains to show that $V_\kappa \subseteq H(\kappa)$ for an inaccessible $\kappa$. If $x \in V_\kappa$, then $x \in V_\alpha$ for some $\alpha < \kappa$, and $\operatorname{TC}(x) \subseteq V_\alpha$, since $V_\alpha$ is transitive. In the proof of @thm:cum-inaccessible-model we saw that $|V_\alpha| < \kappa$. So $x \in H(\kappa)$.
:::

The word "regular" cannot be left out of the last sentence of the proposition. If there is an inaccessible cardinal, then there is also a singular $\kappa$ such that $V_\kappa = H(\kappa)$ is a model of ZFC. @exr:absm-least-model finds one of cofinality $\omega$. In such a model no function from $\omega$ onto a cofinal subset of $\kappa$ can be defined, and so replacement does not notice that $\kappa$ is singular.

::: check chk:absm-axioms
1. Let $M = \{0, 1, 2, \dots\} = \omega$. Which of the axioms of pairing, union and separation are true in $M$?
2. Is $\mathbb{R}$ in $H(\omega_1)$? Is each real number, as a cut of rational numbers, in $H(\omega_1)$?
3. Which axiom is true in $H(\omega_1)$ and false in $V_{\omega + \omega}$? Give a set that shows it.
:::
