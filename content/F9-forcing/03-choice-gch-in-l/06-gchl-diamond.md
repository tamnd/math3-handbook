---
title: A guess for each subset
---

Somebody thinks of a subset $A$ of $\omega_1$ and shows it to us from below. At the time $\alpha$ we have seen $A \cap \alpha$. For each countable $\alpha$ we must write down a guess for $A \cap \alpha$ in advance, before we know which $A$ will come. There are $2^{\aleph_1}$ sets $A$ and only $\aleph_1$ guesses. Can one list of guesses be correct for each $A$ at many places?

This looks like too much. For a subset of $\omega$ and finite times it is impossible, as @sec:gchl-computing shows. But on $\omega_1$ the places can be limit ordinals, and there $\mathbf{L}$ has a list of guesses that never fails. R. B. Jensen found it in his study of Suslin's problem [@jensen1972].

## Jensen's principle

Recall that a [[club-set|club]] in $\omega_1$ is a closed and unbounded subset. A [[stationary-set|stationary set]] is a subset of $\omega_1$ that meets each club (@def:club-stationary).

::: definition def:gchl-diamond (The diamond principle)
A **diamond sequence** is a sequence $(A_\alpha : \alpha < \omega_1)$ with $A_\alpha \subseteq \alpha$ for each $\alpha$, such that for each $A \subseteq \omega_1$ the set
$$ \{\alpha < \omega_1 : A \cap \alpha = A_\alpha\} $$ {#eq:gchl-guess}
is stationary. The **diamond principle** $\Diamond$ says that a diamond sequence exists.
:::

The set $A_\alpha$ is the *guess* at $\alpha$. We say that the sequence *catches* $A$ at $\alpha$ if $A \cap \alpha = A_\alpha$. @fig:gchl-diamond shows a set $A$ and three guesses.

::: figure fig:gchl-diamond {fig=f9-gchl-diamond width=0.95}
A set $A \subseteq \omega_1$ (upper line) and the guesses $A_\alpha$ at three places. At $\alpha_1$ and $\alpha_3$ the guess is equal to $A \cap \alpha$, so $A$ is caught there. At $\alpha_2$ it is not. The principle $\Diamond$ says that the places where $A$ is caught meet each club, for each $A$.
:::

Why do we ask for a stationary set of places, and not for a club? One list cannot catch two sets on two clubs. If $A \ne B$ and $\gamma$ is in one of the sets and not in the other, then $A \cap \alpha \ne B \cap \alpha$ for all $\alpha > \gamma$. So the places where $A$ is caught and the places where $B$ is caught have only ordinals $\alpha \le \gamma$ in common. Two clubs always meet above $\gamma$. For stationary sets there is room for all.

::: example ex:gchl-even-guess (Even and odd ordinals)
Each ordinal has the form $\lambda + n$ with $\lambda = 0$ or $\lambda$ a limit, and $n \in \omega$. Let $E \subseteq \omega_1$ be the set of those with $n$ even, and $O$ the set of those with $n$ odd. The club filter on $\omega_1$ is not an ultrafilter (@thm:club-ulam). So there is a stationary set $S$ whose complement is stationary too. Let
$$ A_\alpha = \begin{cases} E \cap \alpha & \text{if } \alpha \in S, \\ O \cap \alpha & \text{if } \alpha \notin S . \end{cases} $$
This sequence catches $E$ at each $\alpha \in S$, and $O$ at each $\alpha \notin S$. Both sets of places are stationary. It catches the set $\{0\} \cup O$ at no place $\alpha \ge 2$. So it is not a diamond sequence.

With $\aleph_1$ many disjoint stationary sets we can catch $\aleph_1$ sets that are given in advance. ZFC gives such stationary sets (Section 9.7 of F3). The principle $\Diamond$ promises more: it catches all $2^{\aleph_1}$ subsets, and none of them is given in advance.
:::

## The proof in L

How can we find guesses for sets that we do not know? The idea is to guess the *first counterexample*. At each limit $\alpha$ we ask if some set escapes all the guesses that we have made so far. If there is one, we take the first one in the order $<_{\mathbf{L}}$ as the next guess. If at the end a set $A \subseteq \omega_1$ escapes, then we take the first such $A$ and look at it in a countable submodel. There it is cut off at some $\alpha$. The small world says that $A \cap \alpha$ is the first set that escapes below $\alpha$. So it was our guess at $\alpha$, and $A$ does not escape.

The proof has many details. On a first reading you can skip it. The idea above and the statement are enough for the rest of the chapter.

::: theorem thm:gchl-diamond (Jensen)
If $\mathbf{V} = \mathbf{L}$, then $\Diamond$ holds.
:::

::: proof
For a limit ordinal $\alpha \le \omega_1$ a set $C \subseteq \alpha$ is called a club in $\alpha$ if it is unbounded in $\alpha$ and contains each limit ordinal $\gamma < \alpha$ with $\sup(C \cap \gamma) = \gamma$. For a function $s$ on $\alpha$ whose values are pairs we consider this property of a pair $(A, C)$:
$$ P(\alpha, s, A, C) : \quad A \subseteq \alpha, \ C \text{ is a club in } \alpha, \text{ and } A \cap \gamma \ne A_\gamma \text{ for each } \gamma \in C , $$ {#eq:gchl-escape}
where $A_\gamma$ is the first component of $s(\gamma)$. It says that $A$ escapes the guesses of $s$ on the club $C$. All quantifiers in it are bounded, so it is absolute for transitive sets.

*Definition of the sequence.* We define $s(\alpha) = (A_\alpha, C_\alpha)$ for $\alpha < \omega_1$ by recursion.

- Let $\alpha$ be a limit ordinal. If there is a pair $(A, C)$ with $P(\alpha, s \restriction \alpha, A, C)$, let $(A_\alpha, C_\alpha)$ be the first such pair in the order $<_{\mathbf{L}}$. If there is none, let $A_\alpha = C_\alpha = \emptyset$.
- If $\alpha$ is $0$ or a successor, let $A_\alpha = C_\alpha = \emptyset$. These places will play no role.

We claim that $(A_\alpha : \alpha < \omega_1)$ is a diamond sequence. Suppose it is not. Then for some $A \subseteq \omega_1$ the set of the places where $A$ is caught is not stationary, so it is disjoint from a club $C$. This says that $P(\omega_1, s, A, C)$ holds. Let $(A, C)$ be the first pair with this property in the order $<_{\mathbf{L}}$.

*Everything is in $L_{\omega_2}$.* By @lem:gchl-subsets, $A, C \in L_{\omega_2}$. For a countable $\alpha$, each pair $(A', C')$ of subsets of $\alpha$ is in $H(\omega_1) = L_{\omega_1}$ (@exr:cstr-h-omega-one). The set $L_{\omega_2}$ satisfies ZF without the power set axiom and $\sigma$ (@prop:cstr-l-kappa). So we can do the recursion for $s$ inside $L_{\omega_2}$. In each step $L_{\omega_2}$ sees the same pairs as $\mathbf{V}$, it judges the property $P$ correctly, and it compares the pairs correctly by @prop:gchl-order-absolute. So the recursion gives the same function, and $s \in L_{\omega_2}$.

*Definability.* The ordinal $\omega_1$ can be defined in $L_{\omega_2}$ without parameters (@ex:gchl-collapse-omega-two). So the function $s$ can be defined there by its recursion. The pair $(A, C)$ is the first pair with $P(\omega_1, s, A, C)$, and $L_{\omega_2}$ is an initial segment of $<_{\mathbf{L}}$. So this pair can be defined in $L_{\omega_2}$ too.

*A countable submodel.* Let $X \preccurlyeq L_{\omega_2}$ be countable (@thm:lsk-downward). Then $\omega_1$, $s$, $A$ and $C$ are in $X$, since they can be defined. By @ex:gchl-collapse-omega-two, $\alpha = X \cap \omega_1$ is a countable limit ordinal, the collapse is $\pi : X \to L_\beta$, and
$$ \pi(\omega_1) = \alpha, \qquad \pi(A) = A \cap \alpha, \qquad \pi(C) = C \cap \alpha . $$

*The image of $s$.* The elements of $s$ are the pairs $(\gamma, s(\gamma))$ with $\gamma < \omega_1$. Such a pair is in $X$ exactly if $\gamma \in X$, which means $\gamma < \alpha$. For $\gamma < \alpha$ the set $s(\gamma) = (A_\gamma, C_\gamma)$ is in $X$, and $A_\gamma$ and $C_\gamma$ are subsets of $\gamma \subseteq X$. So $\pi$ does not move $A_\gamma$ and $C_\gamma$, and it does not move $s(\gamma)$ and $(\gamma, s(\gamma))$. So $\pi(s) = \{(\gamma, s(\gamma)) : \gamma < \alpha\} = s \restriction \alpha$.

*What $L_\beta$ says.* $L_{\omega_2}$ satisfies the sentence "$(A, C)$ is the first pair with $P(\omega_1, s, A, C)$". The map $\pi$ is an isomorphism from an elementary submodel. So $L_\beta$ satisfies
$$ (A \cap \alpha, C \cap \alpha) \text{ is the first pair with } P(\alpha, s \restriction \alpha, A \cap \alpha, C \cap \alpha) . $$
Is this also true in $\mathbf{V}$? The property $P$ is absolute. By @thm:gchl-condensation the sentence $\sigma$ is true in $L_\beta$, so $L_\beta$ has the correct order $<_{\mathbf{L}}$, and it is an initial segment. A smaller pair with the property $P$ would be in $L_\beta$, and $L_\beta$ would see it. So the statement is true in $\mathbf{V}$.

*The end.* The ordinal $\alpha$ is a limit ordinal. So by the definition of the sequence, $(A_\alpha, C_\alpha) = (A \cap \alpha, C \cap \alpha)$. In particular $A \cap \alpha = A_\alpha$. But $C \cap \alpha$ is a club in $\alpha$, so $C$ is unbounded in $\alpha$, and $\alpha \in C$ since $C$ is closed. By the choice of $C$ we have $A \cap \alpha \ne A_\alpha$. This is a contradiction.
:::

The two uses of the order are at different sizes. In the recursion we choose the first pair for a countable $\alpha$. In the proof by contradiction we choose the first pair for $\omega_1$. The condensation lemma compares the two choices. This would not work with an arbitrary choice function.

## From guesses to the continuum hypothesis

::: proposition prop:gchl-diamond-ch (Diamond implies CH)
If $\Diamond$ holds, then $2^{\aleph_0} = \aleph_1$.
:::

::: proof
Let $(A_\alpha : \alpha < \omega_1)$ be a diamond sequence and $x \subseteq \omega$. Then $x$ is also a subset of $\omega_1$. The set $\{\alpha < \omega_1 : \alpha \ge \omega\}$ is a club, so there is $\alpha \ge \omega$ with $x \cap \alpha = A_\alpha$. As $x \subseteq \omega \subseteq \alpha$, this says $x = A_\alpha$. So each real is in the list $(A_\alpha : \alpha < \omega_1)$, and there are at most $\aleph_1$ reals. By the theorem of Cantor there are at least $\aleph_1$.
:::

The proof uses the principle only for bounded sets $A$. For an unbounded $A$ the guesses say more: they say something about all subsets of $\omega_1$ at countable places. This is why $\Diamond$ is so useful for constructions in $\omega_1$ steps. Such a construction has to deal with $2^{\aleph_1}$ possible obstacles and has only $\aleph_1$ steps. With $\Diamond$ it deals at the step $\alpha$ with one guessed obstacle. The next section does this for Suslin's problem.

::: example ex:gchl-implications (A chain of implications)
We have proved in ZFC:
$$ \mathbf{V} = \mathbf{L} \ \Longrightarrow \ \Diamond \ \Longrightarrow \ 2^{\aleph_0} = \aleph_1 \ \Longrightarrow \ 2^{\aleph_0} < 2^{\aleph_1} . $$
The first arrow is @thm:gchl-diamond, the second one is @prop:gchl-diamond-ch. For the third one, $2^{\aleph_0} = \aleph_1 < 2^{\aleph_1}$ by the theorem of Cantor.

None of the arrows can be turned around in ZFC, if ZFC is consistent. For the first and the third one, forcing gives models: one with $\Diamond$ and a new real, and one with $2^{\aleph_0} = \aleph_2$ and $2^{\aleph_1} = \aleph_3$ (Chapters 6 to 8). For the second one, Jensen found a model of CH in which $\Diamond$ is false [@devlinjohnsbraten1974]. We do not prove this.
:::

@fig:gchl-implications draws the chain with two more consequences.

::: figure fig:gchl-implications {fig=f9-gchl-implications width=0.95}
What follows from $\mathbf{V} = \mathbf{L}$ in this chapter. Each arrow is an implication that ZFC proves, with the place of its proof. The weakest statements are on the right. GCH and $\Diamond$ both give CH, and $\Diamond$ also gives a Suslin tree.
:::

::: check chk:gchl-diamond
1. Let $(A_\alpha)$ be a diamond sequence. Change finitely many of the guesses. Is it still a diamond sequence? What if we change the guesses at all successor ordinals?
2. Why does the recursion in the proof of @thm:gchl-diamond carry the second components $C_\alpha$ along?
3. A sequence catches each $A \subseteq \omega_1$ at least once at a place $\alpha \ge \omega$. Does CH follow?
4. Where does the proof of @thm:gchl-diamond use that $\alpha$ is a limit ordinal?
:::
