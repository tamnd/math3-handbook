---
title: Maximal Henkin theories
---

The second step of the plan repeats Lindenbaum's lemma of Chapter 4 for sentences of $\mathcal{L}^{+}$. We need the sentences in a list, the first-order form of maximal consistency, and the properties that maximality gives, now with two parts for the quantifiers.

## The sentences of the witness language are countable

::: lemma lem:henk-formulas-countable (The witness language is countable)
Let $\mathcal{L}$ be countable. Then $\mathcal{L}^{+}$ is countable, and so is the set of sentences of $\mathcal{L}^{+}$. So there is a list $\sigma_0, \sigma_1, \sigma_2, \dots$ in which each sentence of $\mathcal{L}^{+}$ occurs.
:::

::: proof
Since $\mathcal{L}$ is countable, there is an injective map $e$ from the logical symbols and the symbols of $\mathcal{L}$ to $\mathbb{N}$. Define a map $e^{+}$ on the symbols of $\mathcal{L}^{+}$ by recursion on the stages. An old symbol $s$ gets $e^{+}(s) = 2 e(s)$. A string $s_1 \cdots s_k$ of symbols of $\mathcal{L}_n$ gets the number $\gamma(e^{+}(s_1), \dots, e^{+}(s_k))$, where $\gamma$ is the injective map of @prop:card-finite-sequences, and we write $\langle \sigma \rangle$ for the number of the string $\sigma$. The witness $c_\sigma$ of a sentence $\sigma$ of $\mathcal{L}_n$ gets $e^{+}(c_\sigma) = 2 \langle \sigma \rangle + 1$. By induction on $n$, $e^{+}$ is injective on the symbols of $\mathcal{L}_n$, so $\sigma \mapsto \langle \sigma \rangle$ is injective on the strings of $\mathcal{L}_n$. Then $e^{+}$ is injective on $\mathcal{L}_{n + 1}$, since the even and odd numbers do not overlap. So $e^{+}$ is injective on $\mathcal{L}^{+}$, and $\mathcal{L}^{+}$ is countable. The map $\sigma \mapsto \langle \sigma \rangle$ on the sentences of $\mathcal{L}^{+}$ is injective as well, so the set of sentences is countable. It is infinite, since it contains $c = c$ for each of the infinitely many witnesses $c$.
:::

The proof makes no choices: the number of each symbol of $\mathcal{L}^{+}$ is given by a formula. This is important for @sec:henk-consequences, where a program must list the sentences.

## Maximal consistent theories with witnesses

::: definition def:henk-henkin-theory (Maximal consistent theory and Henkin theory)
Let $T$ be a theory in a language $\mathcal{L}'$. Then $T$ is a *maximal consistent theory* if $T$ is consistent and, for each sentence $\sigma$ of $\mathcal{L}'$ with $\sigma \notin T$, the theory $T \cup \{\sigma\}$ is inconsistent. A theory $T$ in $\mathcal{L}'$ is a **Henkin theory** if, for each sentence $\exists x \, \varphi$ of $\mathcal{L}'$, there is a constant symbol $c$ of $\mathcal{L}'$ with $T \vdash \exists x \, \varphi \to \varphi[c/x]$.
:::

::: lean def:henk-henkin-theory
:::

For each theory $T$ in $\mathcal{L}$, the theory $T \cup W$ in $\mathcal{L}^{+}$ is a Henkin theory, since each sentence $\exists x \, \varphi$ of $\mathcal{L}^{+}$ has its witness axiom in $W$. Each larger theory in $\mathcal{L}^{+}$ is a Henkin theory as well. The theory $T$ in $\mathcal{L}$ is usually not one: in $\mathcal{L} = \{P\}$ there are no constants at all.

::: proposition prop:henk-maximal-properties (Properties of maximal consistent Henkin theories)
Let $T^{*}$ be a maximal consistent Henkin theory in $\mathcal{L}'$. For all sentences $\sigma$ and $\tau$ of $\mathcal{L}'$, and each formula $\varphi$ of $\mathcal{L}'$ with no free variable other than $x$:

1. if $T^{*} \vdash \sigma$, then $\sigma \in T^{*}$;
2. $\bot \notin T^{*}$;
3. exactly one of $\sigma$ and $\neg \sigma$ lies in $T^{*}$;
4. $\sigma \wedge \tau \in T^{*}$ if and only if $\sigma \in T^{*}$ and $\tau \in T^{*}$;
5. $\sigma \vee \tau \in T^{*}$ if and only if $\sigma \in T^{*}$ or $\tau \in T^{*}$;
6. $\sigma \to \tau \in T^{*}$ if and only if $\sigma \notin T^{*}$ or $\tau \in T^{*}$;
7. $\exists x \, \varphi \in T^{*}$ if and only if $\varphi[t/x] \in T^{*}$ for some closed term $t$;
8. $\forall x \, \varphi \in T^{*}$ if and only if $\varphi[t/x] \in T^{*}$ for each closed term $t$.
:::

::: proof
Parts 1 to 6 have the proofs of @prop:psc-maximal-properties, with sentences in place of formulas. Those proofs use the rules of Chapter 3, cut and the facts of @prop:psc-consistent-iff, and these hold for theories (@sec:fnd-theories).

7. Let $\exists x \, \varphi \in T^{*}$. Since $T^{*}$ is a Henkin theory, $T^{*} \vdash \exists x \, \varphi \to \varphi[c/x]$ for a constant $c$, so ${\to}\mathrm{E}$ gives $T^{*} \vdash \varphi[c/x]$. By part 1, $\varphi[c/x] \in T^{*}$, and $c$ is a closed term. Conversely, let $\varphi[t/x] \in T^{*}$ for a closed term $t$. A closed term is substitutable for $x$, so ${\exists}\mathrm{I}$ gives $T^{*} \vdash \exists x \, \varphi$, and part 1 gives $\exists x \, \varphi \in T^{*}$.
8. If $\forall x \, \varphi \in T^{*}$, then ${\forall}\mathrm{E}$ with the term $t$ gives $T^{*} \vdash \varphi[t/x]$, and part 1 applies. Conversely, suppose that $\forall x \, \varphi \notin T^{*}$. By part 3, $\neg \forall x \, \varphi \in T^{*}$. By part 1 of @prop:fnd-quantifier-negation and part 1, $\exists x \, \neg \varphi \in T^{*}$. By part 7, $\neg \varphi[t/x] \in T^{*}$ for some closed term $t$, since $(\neg \varphi)[t/x] = \neg \varphi[t/x]$. By part 3, $\varphi[t/x] \notin T^{*}$.
:::

::: lean prop:henk-maximal-properties
:::

Parts 7 and 8 have the form of the clauses for $\exists$ and $\forall$ in the definition of satisfaction, with closed terms in place of elements. The witnesses are needed for part 7 in the direction from left to right. Part 8 then follows from part 7. Without witnesses, part 7 fails: in $\mathcal{L} = \{c, P\}$, the theory $\{\exists x \, P(x), \neg P(c)\}$ is consistent, and it has a maximal consistent extension that contains $\exists x \, P(x)$ and no sentence $P(t)$ (@exr:henk-no-witness).

## Lindenbaum's lemma with witnesses

::: theorem thm:henk-lindenbaum (Lindenbaum's lemma for Henkin theories)
Let $\mathcal{L}$ be countable, and let $T$ be a consistent theory in $\mathcal{L}$. Then there is a maximal consistent Henkin theory $T^{*}$ in $\mathcal{L}^{+}$ with $T \cup W \subseteq T^{*}$.
:::

::: proof
By @thm:henk-witness-conservative, $T \cup W$ is consistent. Let $\sigma_0, \sigma_1, \dots$ be the list of @lem:henk-formulas-countable, and define theories $T_n$ in $\mathcal{L}^{+}$ by recursion:
$$ T_0 = T \cup W, \qquad T_{n + 1} = \begin{cases} T_n \cup \{\sigma_n\} & \text{if } T_n \cup \{\sigma_n\} \text{ is consistent}, \\ T_n & \text{otherwise}. \end{cases} $$
Let $T^{*}$ be the union of all $T_n$. The proof of @thm:psc-lindenbaum shows, word for word, that $T^{*}$ is consistent and maximal. A derivation of $\bot$ from $T^{*}$ has finitely many open assumptions, so they all lie in one $T_N$. And a sentence $\sigma_n \notin T^{*}$ was not added at step $n$, so $T_n \cup \{\sigma_n\} \subseteq T^{*} \cup \{\sigma_n\}$ is inconsistent. Since $W \subseteq T^{*}$, the theory $T^{*}$ is a Henkin theory.
:::

The witnesses are all present from the start, so the recursion is the one of Chapter 4 with no change. @fig:henk-enumeration follows its first steps for a small theory.

::: example ex:henk-enumeration (The first steps of the recursion)
Let $\mathcal{L} = \{P\}$ with a unary relation symbol $P$, and let $T = \{\exists x \, P(x), \exists x \, \neg P(x)\}$. Write $a$ and $b$ for the witnesses of $\exists x \, P(x)$ and $\exists x \, \neg P(x)$. From $T \cup W$, ${\to}\mathrm{E}$ gives $P(a)$ and $\neg P(b)$. Suppose that the list of sentences of $\mathcal{L}^{+}$ starts with $a = b$, $P(a)$, $P(b)$, $\forall x \, P(x)$ and $\exists x \, (x = a)$.

- $a = b$ is not added: from $a = b$ and $P(a)$, ${=}\mathrm{E}$ gives $P(b)$, and with $\neg P(b)$ this gives $\bot$.
- $P(a)$ is added, since $T_1 \vdash P(a)$ already.
- $P(b)$ is not added, since $T_2 \vdash \neg P(b)$.
- $\forall x \, P(x)$ is not added: ${\forall}\mathrm{E}$ with the term $b$ gives $P(b)$.
- $\exists x \, (x = a)$ is added, by ${=}\mathrm{I}$ and ${\exists}\mathrm{I}$. Its witness $d$ is a constant of $\mathcal{L}_2$, and the witness axiom gives $d = a$.

The sentences that are not added still get decided: their negations come later in the list and are added then. In the term model of the next section, $a$ and $d$ will name the same element, and $b$ another one.
:::

::: figure fig:henk-enumeration {fig=f2-henk-enumeration width=0.95}
The first five steps of the proof of @thm:henk-lindenbaum for $T = \{\exists x \, P(x), \exists x \, \neg P(x)\}$. The theory starts as $T \cup W$. Each sentence of the list is added (filled mark) or skipped (hollow mark). The reason is on its right: a sentence is skipped when the theory so far derives its negation. When $\exists x \, (x = a)$ enters, its witness $d$ and the axiom from $W$ give $d = a$.
:::

The recursion is a definition, and it is not a program. To decide whether $T_n \cup \{\sigma_n\}$ is consistent, we would have to know that no derivation of $\bot$ exists, and a search through derivations cannot show this in general. So $T^{*}$ exists, but we cannot compute it in general. @sec:henk-consequences returns to this point.

::: check chk:henk-maximal
1. Let $T^{*}$ be as in @ex:henk-enumeration. Is $\exists x \, \neg (x = a) \in T^{*}$? Name a closed term $t$ with $\neg (t = a) \in T^{*}$.
2. Show that a maximal consistent theory contains $\sigma \vee \neg \sigma$ for each sentence $\sigma$, with part 5 of @prop:henk-maximal-properties and part 3.
3. In the proof of part 8, which direction used that $T^{*}$ is a Henkin theory?
:::
