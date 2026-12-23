---
title: Countable elementary submodels
---

In the last section a countable submodel was a step on the way to a transitive model. It is also a tool of its own. A countable set $X$ that behaves like the whole set $H(\theta)$ gives a small test case for each statement about sets of size $\aleph_1$. Chapters 7, 9 and 10 use this tool often.

## A set that is closed under all definitions

We take $H(\theta)$ in place of a stage $V_\beta$, for a regular uncountable $\theta$. By @thm:absm-h-kappa it is a model of ZFC without the power set axiom. This holds outright, for all axioms at the same time, and no finite list is needed.

Let $X \preccurlyeq H(\theta)$, that is, $(X, \in)$ is an elementary substructure of $(H(\theta), \in)$ (@def:lsk-elementary-substructure). We use this property mostly in one form. Let $b \in H(\theta)$ be the only element with $H(\theta) \models \varphi[a_1, \dots, a_n, b]$, where $a_1, \dots, a_n \in X$. Then $b \in X$. Indeed, $H(\theta) \models \exists y\, \varphi[a_1, \dots, a_n]$, so by the test of Tarski and Vaught (@thm:lsk-tarski-vaught) some $b' \in X$ satisfies $\varphi$, and $b' = b$. In words: *what can be defined in $H(\theta)$ from elements of $X$ is in $X$*.

::: example ex:absm-submodel-elements (What must be in $X$)
Let $X \preccurlyeq H(\theta)$. The empty set can be defined, so $0 \in X$. The successor of $n$ can be defined from $n$, so $1, 2, 3, \dots \in X$ by induction. The set $\omega$ is the least limit ordinal, so $\omega \in X$. Next come $\omega + 1$, $\omega + \omega$, $\omega^2$, the set of all finite subsets of $\omega$, and the function $n \mapsto n^2$. If $\theta > \omega_1$, then $\omega_1 \in X$: it is the least ordinal with no function from $\omega$ onto it. $H(\theta)$ is right about this, because it contains all functions from $\omega$ onto countable ordinals.

But if $X$ is countable, then most elements of $\omega_1$ are not in $X$. So $X$ is not transitive: $\omega_1 \in X$ and $\omega_1 \not\subseteq X$.
:::

::: proposition prop:absm-submodels (Countable elementary submodels)
Let $\theta$ be a regular uncountable cardinal, and let $X \preccurlyeq H(\theta)$ be countable.

1. $\omega \subseteq X$. If $a \in X$ is countable, then $a \subseteq X$.
2. $X \cap \omega_1$ is a countable limit ordinal. We write $\delta_X$ for it.
3. For each $p \in H(\theta)$, the set
$$ \{X \cap \omega_1 : X \preccurlyeq H(\theta), \ X \text{ countable}, \ p \in X\} $$
contains a club in $\omega_1$.
4. The collapse $M$ of $X$ is a countable transitive model of ZFC without the power set axiom. If $\theta > \omega_1$ and $\pi : X \to M$ is the isomorphism, then $\pi(\alpha) = \alpha$ for $\alpha < \delta_X$, and $\pi(\omega_1) = \delta_X = \omega_1^M$.
:::

::: proof
*Part 1.* The example gives $\omega \subseteq X$. Let $a \in X$ be countable and nonempty. There is a function from $\omega$ onto $a$. It is a countable subset of $H(\theta)$, so it is an element of $H(\theta)$, by part 3 of @lem:absm-h-kappa. So $H(\theta)$ satisfies "there is a function from $\omega$ onto $a$". By the test of Tarski and Vaught, some $f \in X$ is such a function. For each $n \in \omega$, $f(n)$ can be defined from $f$ and $n$, so $f(n) \in X$. So $a = \{f(n) : n \in \omega\} \subseteq X$.

*Part 2.* Let $\alpha \in X \cap \omega_1$. Then $\alpha$ is countable, so $\alpha \subseteq X$ by part 1. So $X \cap \omega_1$ is a transitive set of ordinals, and it is an ordinal. It is countable, as $X$ is. If $\alpha \in X$ then $\alpha + 1 \in X$, so it is a limit ordinal.

*Part 3.* We choose countable sets $X_\alpha \preccurlyeq H(\theta)$ for $\alpha < \omega_1$ by recursion. $X_0$ is any countable elementary submodel with $p \in X_0$ (@thm:lsk-downward). Let $X_{\alpha + 1}$ be a countable elementary submodel that contains $X_\alpha \cup \{\delta_{X_\alpha}\}$ as a subset. This is possible, as $\delta_{X_\alpha} < \omega_1 \le \theta$ is in $H(\theta)$. For a limit $\lambda$, let $X_\lambda = \bigcup_{\alpha < \lambda} X_\alpha$. This is a countable set. It is an elementary submodel by the test of Tarski and Vaught. Indeed, parameters $a_1, \dots, a_n \in X_\lambda$ are all in one $X_\alpha$. If $H(\theta) \models \exists y\, \varphi[a_1, \dots, a_n]$, then a witness exists already in $X_\alpha$.

Let $\delta_\alpha = X_\alpha \cap \omega_1$. Then $\delta_\alpha \in X_{\alpha + 1}$, so $\delta_\alpha < \delta_{\alpha + 1}$. For a limit $\lambda$ we have $\delta_\lambda = \bigcup_{\alpha < \lambda} \delta_\alpha$. So $\alpha \mapsto \delta_\alpha$ is a strictly increasing and continuous function from $\omega_1$ to $\omega_1$. Its range $C$ is unbounded, since $\delta_\alpha \ge \alpha$. It is closed: if $\gamma < \omega_1$ is a limit of elements $\delta_\alpha$ of $C$, let $\lambda$ be the supremum of these $\alpha$. It is a limit ordinal below $\omega_1$, and $\gamma = \delta_\lambda \in C$. So $C$ is a club, and it is a subset of the given set.

*Part 4.* All axioms of ZFC without power set are true in $H(\theta)$, so they are true in $X$ and in $M$. If $\alpha < \delta_X$, then $\alpha \in X$ and $\delta_X \subseteq X$ is transitive. So $\pi(\alpha) = \alpha$ by @lem:absm-collapse. By part 1 of that lemma, $\pi(\omega_1) = \{\pi(\alpha) : \alpha \in X \cap \omega_1\} = \delta_X$. $H(\theta)$ satisfies "$\omega_1$ is the first uncountable ordinal", and so $M$ satisfies this about $\pi(\omega_1)$.
:::

The proof of part 3 uses the axiom of choice, for the $\omega_1$ many choices of a submodel. The case $\theta = \omega_1$ is allowed. In this case all elements of $H(\theta)$ are countable, so by part 1 each countable $X \preccurlyeq H(\omega_1)$ is transitive.

::: figure fig:absm-collapse {fig=f9-absm-collapse width=0.95}
A countable $X \preccurlyeq H(\omega_3)$ and its collapse $M$. Upper line: the ordinals of $H(\omega_3)$, with the ordinals of $X$ as thick parts and dots. $X$ contains all ordinals below $\delta_X$, and no ordinal from $\delta_X$ up to $\omega_1$. Lower line: the ordinals of $M$. The gaps are closed, $\omega_1$ goes to $\delta_X$, and $\omega_2$ goes to the order type of $X \cap \omega_2$.
:::

In @fig:absm-collapse the ordinals of $X$ near $\omega_1$ are $\omega_1, \omega_1 + 1, \dots$ and all $\omega_1 + \beta$ with $\beta < \delta_X$. They go to $\delta_X, \delta_X + 1, \dots$ and $\delta_X + \beta$. So the ordinal $\omega_1 + \omega_1 \in X$ goes to $\delta_X + \delta_X$. The model $M$ is a small copy of a large set. All that $H(\omega_3)$ says about $\omega_1$ and $\omega_2$, $M$ says about two countable ordinals.

## Two uses

*A club contains the point $\delta_X$.* Let $C \in X$ be a club in $\omega_1$. We show that $\delta_X \in C$. For each $\beta < \delta_X$ we have $\beta \in X$, and $H(\theta)$ satisfies "there is $\gamma \in C$ with $\gamma \ge \beta$". So there is such a $\gamma$ in $X$, and $\beta \le \gamma < \delta_X$. So $C$ is unbounded in $\delta_X$. As $C$ is closed, $\delta_X \in C$. Notice that we proved this with no work on $C$ itself. If $X$ contains countably many clubs $C_0, C_1, \dots$, then $\delta_X$ is in all of them. This gives a new proof that their intersection is not empty (@thm:club-club-filter).

*A set of pairs is thinned out.* The next example shows how a proof by a submodel goes. Its general form is the $\Delta$-system lemma of Chapter 6.

::: example ex:absm-submodel-proof (Uncountably many finite sets)
Let $A$ be an uncountable set of subsets of $\omega_1$ with two elements. We show that there is an uncountable $B \subseteq A$ and a set $r$ with $a \cap b = r$ for all $a \ne b$ in $B$. So the elements of $B$ meet in the same set $r$, with 0 elements or 1 element.

Take a countable $X \preccurlyeq H(\omega_2)$ with $A \in X$, and let $\delta = X \cap \omega_1$. Since $A$ is uncountable and $X$ is countable, there is $a \in A$ with $a \notin X$. Let $r = a \cap \delta$. If both elements of $a$ were below $\delta$, they would be in $X$, and $a$ would be in $X$. So $r$ has at most one element. Also $r \in X$, as it is a finite subset of $X$. For each $\beta < \delta$ the set $a$ shows that this is true in $H(\omega_2)$:

> there is $a' \in A$ with $r \subseteq a'$ and all elements of $a' \setminus r$ above $\beta$, and $a' \ne r$.

The parameters $A$, $r$, $\beta$ are in $X$. So "for each $\beta < \omega_1$ there is such an $a'$" is true in $X$: each $\beta$ in $X \cap \omega_1$ has one in $H(\omega_2)$, and then also in $X$. By elementarity it is true in $H(\omega_2)$ for all $\beta < \omega_1$. Now choose $a_\alpha \in A$ by recursion on $\alpha < \omega_1$. Take $a_\alpha \supseteq r$ with all elements of $a_\alpha \setminus r$ above all elements of the sets $a_\gamma$ with $\gamma < \alpha$. Then $B = \{a_\alpha : \alpha < \omega_1\}$ has the property.

We never chose the set $r$. The one set $a$ outside $X$ showed it to us.
:::

The method has three steps in each proof. Put the given objects into $X$. Look at one object outside $X$, or at the ordinal $\delta_X$. Then say what $X$ knows about it, and use elementarity to go back to $H(\theta)$.

## Which $\theta$?

The set $H(\theta)$ must be so large that it contains the objects of the proof, and that it is right about them. For the statement "$C$ is a club in $\omega_1$", $\theta = \omega_2$ is enough: $C$, $\omega_1$ and all countable ordinals are in $H(\omega_2)$, and the statement is $\Delta_0$ with these parameters. For the statement "$\kappa$ is a cardinal", $H(\kappa^+)$ is enough. All functions between ordinals below $\kappa^+$ are elements of $H(\kappa^+)$. For a statement about $\mathcal{P}(\kappa)$ we need $\theta > 2^\kappa$. A text often says "let $\theta$ be large enough". It means that all sets of the proof, and their power sets as far as the proof uses them, are in $H(\theta)$.

One statement is never available: we cannot put $H(\theta)$ into $X$, as $H(\theta) \notin H(\theta)$. For this reason a proof can need two cardinals $\theta < \theta'$ with $H(\theta) \in H(\theta')$.

::: check chk:absm-elementary-submodels
1. Let $X \preccurlyeq H(\omega_2)$ be countable. Is $\delta_X \in X$? Is $\mathcal{P}(\omega) \in X$?
2. Let $X \preccurlyeq H(\omega_2)$ be countable, and let $f \in X$ be a function from $\omega_1$ into $\omega_1$. Show that $f(\alpha) < \delta_X$ for each $\alpha < \delta_X$.
3. What is the collapse of a countable $X \preccurlyeq H(\omega_1)$?
:::
