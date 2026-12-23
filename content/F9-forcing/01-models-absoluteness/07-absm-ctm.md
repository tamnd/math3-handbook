---
title: Countable transitive models
---

Forcing starts from a set $M$ that is countable, transitive and a model of the axioms that we need. The word "countable" makes it possible to reach things outside $M$. The word "transitive" gives us the absoluteness of Sections 1.4 and 1.5. This section shows where such sets come from. From here on we work in ZFC again.

## Which axiom is hard?

Suppose that we want a countable transitive set in which pairing and infinity are true. This is easy. Start with $M_0 = \omega \cup \{\omega\}$, and let $M_{n+1}$ be $M_n$ with all pairs $\{a, b\}$ of elements of $M_n$ added. Each $M_n$ is countable and transitive. So $M = \bigcup_n M_n$ is countable and transitive, and pairing and infinity are true in it.

The same method seems to fail for the axiom of power set. If we add $\mathcal{P}(\omega)$ and stay transitive, then $M$ gets all subsets of $\omega$ and is uncountable. But the test of Section 1.3 does not ask for $\mathcal{P}(\omega)$. It asks for a set $p \in M$ that contains the subsets of $\omega$ *that are in $M$*. We may leave most subsets out, if we leave them out of the whole of $M$ in a consistent way. The next proof does this with three tools of F2 and F3.

## The theorem

::: definition def:absm-ctm (Countable transitive model)
Let $\Lambda$ be a set of sentences of set theory. A **countable transitive model** of $\Lambda$ is a countable transitive set $M$ such that each sentence of $\Lambda$ is true in $M$.
:::

::: theorem thm:absm-ctm (Countable transitive models of finite lists)
Let $\varphi_1, \dots, \varphi_n$ be sentences that ZFC proves. Then ZFC proves: there is a countable transitive set $M$ in which $\varphi_1, \dots, \varphi_n$ are true.
:::

This is again a scheme, with one theorem of ZFC for each finite list. @fig:absm-ctm shows the three steps of the proof.

::: figure fig:absm-ctm {fig=f9-absm-ctm width=0.95}
The three steps. Left: a stage $V_\beta$ in which the list is true. Middle: a countable elementary submodel $N$ of $V_\beta$. It has gaps, so it is not transitive. Right: the collapse closes the gaps and gives the countable transitive set $M$. The dashed lines show where three points of $N$ go.
:::

::: proof
We add the axiom of extensionality to the list if it is not there.

*Reflection.* By @thm:cum-reflection there is an ordinal $\beta$ such that $V_\beta$ reflects each $\varphi_i$. The sentences $\varphi_i$ are true, since ZFC proves them. So they are true in $V_\beta$.

*A countable submodel.* By the downward theorem of Löwenheim and Skolem (@thm:lsk-downward), there is a countable set $N$ with $(N, \in) \preccurlyeq (V_\beta, \in)$. So the sentences $\varphi_i$ are true in $N$.

*The collapse.* The relation $\in$ is well-founded on $N$ by the axiom of foundation. It is extensional on $N$, since the axiom of extensionality is true in $N$. By Mostowski's theorem (@thm:tfr-mostowski) there is a transitive set $M$ and an isomorphism $\pi$ from $(N, \in)$ to $(M, \in)$. An isomorphism keeps the truth of all sentences (@thm:fol-isomorphism-invariance). So the $\varphi_i$ are true in $M$. $M$ is countable, since $N$ is.
:::

In the second and the third step a formula is a code, and truth is satisfaction in a set. In the first step it is a formula in the scheme of reflection. @lem:absm-two-readings connects the two.

It is often useful that $M$ contains certain given sets. The collapse can move a set, but it does not move a set if all its elements, their elements, and so on, are in $N$.

::: lemma lem:absm-collapse (What the collapse fixes)
Let $N$ be a set such that extensionality is true in $(N, \in)$, and let $\pi: N \to M$ be its collapse.

1. $\pi(x) = \{\pi(y) : y \in x \cap N\}$ for each $x \in N$.
2. If $T \subseteq N$ is transitive, then $\pi(x) = x$ for each $x \in T$.
:::

::: proof
Part 1 is the recursion of @thm:tfr-mostowski for the relation $\in$. For part 2 we use $\in$-induction. Let $x \in T$ and $\pi(y) = y$ for all $y \in x$. Since $T$ is transitive, $x \subseteq T \subseteq N$, so $x \cap N = x$. By part 1, $\pi(x) = \{\pi(y) : y \in x\} = x$.
:::

For example, let $N = \{0, 1, 2, \{2\}, \{0, \{2\}\}\}$. Here $T = \{0, 1, 2, \{2\}\}$ is transitive, and no element of $N$ has an element outside $N$. So $\pi$ is the identity. Now remove $1$: for $N' = \{0, 2, \{2\}, \{0, \{2\}\}\}$ we get $\pi(0) = 0$, $\pi(2) = \{\pi(0)\} = 1$, $\pi(\{2\}) = \{1\}$ and $\pi(\{0, \{2\}\}) = \{0, \{1\}\}$. The element $2$ has lost its element $1$, and it moves down.

::: corollary cor:absm-ctm-parameters (Models with given elements)
Let $\varphi_1, \dots, \varphi_n$ be sentences that ZFC proves, and let $\psi_1(\bar{x}), \dots, \psi_k(\bar{x})$ be formulas. ZFC proves: for each countable transitive set $T$ there is a countable transitive set $M$ with $T \subseteq M$ and $T \in M$, in which the $\varphi_i$ are true and such that $\psi_j^M(\bar{a}) \iff \psi_j(\bar{a})$ for all $\bar{a} \in T$ and all $j$.
:::

::: proof
In the proof above, let $\beta$ be larger than the rank of $T$ such that $V_\beta$ reflects also the $\psi_j$. The set $T' = T \cup \{T\}$ is countable and transitive, and $T' \subseteq V_\beta$. Choose $N$ with $T' \subseteq N$, as @thm:lsk-downward allows. By @lem:absm-collapse, $\pi$ is the identity on $T'$. So $T' \subseteq M$. For $\bar{a} \in T$ we have
$$ \psi_j(\bar{a}) \iff \psi_j^{V_\beta}(\bar{a}) \iff \psi_j^N(\bar{a}) \iff \psi_j^M(\pi(\bar{a})) , $$
and $\pi(\bar{a}) = \bar{a}$.
:::

So a countable transitive model can contain any given real, any given countable ordinal, and any other given hereditarily countable set. It cannot contain them all at the same time, since it is countable.

## Inside and outside

::: example ex:absm-two-views (The real line in a countable model)
Let $M$ be a countable transitive model of a list that contains extensionality, pairing, union, power set, infinity, and the finitely many axioms of separation that we use below. We compare what $M$ says about $\mathcal{P}(\omega)$ with what we know in $\mathbf{V}$.

*The power set.* By part 5 of @prop:absm-axiom-tests, the set $P = \mathcal{P}(\omega) \cap M$ is in $M$, and $M$ says that $P$ is the power set of $\omega$. In $\mathbf{V}$ the set $P$ is countable, since $M$ is. It is infinite, since it contains each $\{n\}$. So there is a bijection $g : \omega \to P$ in $\mathbf{V}$.

*A real outside $M$.* Let
$$ d = \{n \in \omega : n \notin g(n)\} . $$
Then $d \ne g(n)$ for each $n$, since $n$ is in exactly one of the two sets. So $d$ is not in $P$. But $d \subseteq \omega$, so $d \notin M$.

*The bijection is outside $M$.* If $g$ were in $M$, then $d$ would be in $M$ by separation in $M$, as "$n \notin g(n)$" is a $\Delta_0$ formula with the parameter $g$. So $g \notin M$. The same argument with any function $h \in M$ from $\omega$ into $P$ gives a set $d_h \in P$ that is not a value of $h$. So $M$ is right when it says that $P$ is uncountable. It means that no function in $M$ maps $\omega$ onto $P$.
:::

::: figure fig:absm-two-views {fig=f9-absm-two-views width=0.95}
The same set $P = \mathcal{P}(\omega) \cap M$ from inside and from outside. Left: the person in $M$ sees that each list $h$ in $M$ misses an element of $P$. Right: in $\mathbf{V}$ the bijection $g$, with dashed arrows, reaches all of $P$. The bijection $g$ and the diagonal set $d$ are outside the frame of $M$.
:::

@fig:absm-two-views shows the two views. This effect is known as Skolem's paradox, after the logician who pointed it out in 1922. There is no contradiction. "Uncountable" is a $\Pi_1$ notion, and it needs to go only down.

What does the table of $g$ look like? Suppose that the list starts with the even numbers, the set $\{0, 1\}$, the primes and $\omega$:

| $n$ | $g(n)$ | is $n \in g(n)$? | is $n \in d$? |
|---|---|---|---|
| 0 | even numbers | yes | no |
| 1 | $\{0, 1\}$ | yes | no |
| 2 | prime numbers | yes | no |
| 3 | $\omega$ | yes | no |
| 4 | $\{0, 1, 2\}$ | no | yes |

So $d = \{4, \dots\}$. The set $d$ depends on the list $g$ of all reals of $M$, and nothing in $M$ gives this list. In Chapter 4 we build such a set $d$ with much more care. A set that is only different from all $g(n)$ can destroy the axioms when we add it to $M$. For example, a set $d$ can code a bijection from $\omega$ onto the ordinals of $M$, and no transitive model of replacement with the same ordinals can contain it.

## The ordinals of a model

::: proposition prop:absm-height (The height of a model)
Let $M$ be a countable transitive set in which the axioms of ZF hold, or a finite list of them that is long enough for the proof. Let $\alpha = M \cap \mathbf{Ord}$.

1. $\alpha$ is a countable limit ordinal larger than $\omega$. It is the least ordinal that is not in $M$.
2. $M \subseteq V_\alpha$, and $V_\beta^M = V_\beta \cap M$ for each $\beta < \alpha$.
3. The least ordinal in $M$ that $M$ calls uncountable is a countable ordinal $\omega_1^M$ with $\omega < \omega_1^M < \alpha$.
:::

::: proof
*Part 1.* "$x$ is an ordinal" is absolute, so $\alpha$ is the set of all ordinals that are in $M$. It is transitive, since $M$ is, and a transitive set of ordinals is an ordinal. It is countable, since $M$ is. If $\beta \in M$, then $\beta \cup \{\beta\} \in M$ by pairing and union in $M$. So $\alpha$ is a limit. $\omega \in M$ by part 7 of @prop:absm-axiom-tests. As $\alpha \notin \alpha$, $\alpha$ is not in $M$, and all smaller ordinals are.

*Part 2.* The rank is absolute by @prop:absm-recursive-notions. So $\operatorname{rank}(x) \in M$ for $x \in M$, which gives $\operatorname{rank}(x) < \alpha$ and $x \in V_\alpha$. $V_\beta$ is the set of all $x$ with $\operatorname{rank}(x) < \beta$. In $M$ this gives $\{x \in M : \operatorname{rank}(x) < \beta\} = V_\beta \cap M$.

*Part 3.* The theorem of Hartogs (@thm:crd-hartogs) is true in $M$, if the list has the axioms of its proof. So $M$ has an ordinal that it calls uncountable. All ordinals in $M$ are below $\alpha$, so they are countable. $\omega_1^M > \omega$, since $M$ contains the identity on $\omega$.
:::

@fig:absm-ctm shows $\alpha$ as the height of $M$. The part $V_\beta \cap M$ of a stage is much smaller than $V_\beta$ as soon as $\beta > \omega$: the set $V_{\omega + 1} \cap M$ is countable. For $\beta \le \omega$ nothing is lost, and $V_\omega \subseteq M$.

A true cardinal in $M$ is a cardinal in the sense of $M$, by @cor:absm-sigma-one. But $M$ has only the true cardinals $0, 1, 2, \dots$ and $\omega$. All the other cardinals of $M$, as $\omega_1^M$, $\omega_2^M$ and so on, are countable ordinals that $M$ takes for cardinals.

## Why not all axioms at one time?

The theorem gives a model for each finite list. Can we have one model for the whole infinite list of the axioms of ZFC? For a set $M$ this is a single sentence, by Section 1.2. ZFC does not prove it.

::: proposition prop:absm-no-model (No proof of a model of ZFC)
1. If ZFC is consistent, then ZFC does not prove that there is a set $M$ with a relation $E$ such that $(M, E)$ is a model of ZFC.
2. Let $T$ be ZFC with the sentence $\mathrm{Con}(\text{ZFC})$. If $T$ is consistent, then $T$ does not prove that there is a transitive set that is a model of ZFC.
:::

::: proof
*Part 1.* If a theory has a model, then it is consistent, and ZFC proves this fact. So a proof of the existence of a model of ZFC gives a proof of $\mathrm{Con}(\text{ZFC})$ in ZFC. By Gödel's second theorem (@thm:inc-second), ZFC is then inconsistent. That theorem is stated for theories in the language of arithmetic. It applies to ZFC through the arithmetical sentences that ZFC proves about $\omega$, as in @cor:cum-not-finite.

*Part 2.* We work in $T$. Suppose that $M$ is a transitive set that is a model of ZFC. The sentence $\mathrm{Con}(\text{ZFC})$ says that no natural number is the code of a proof of a contradiction from ZFC. It is true, since we work in $T$. All its quantifiers are bounded by $\omega$ or $V_\omega$, and by @prop:absm-recursive-notions both sets and the codes of formulas and proofs mean the same in $M$. So $\mathrm{Con}(\text{ZFC})$ is true in $M$, and $M$ is a model of $T$. So if $T$ proves that such an $M$ exists, then $T$ proves that $T$ has a model, and $T$ proves its own consistency. By @thm:inc-second again, $T$ is inconsistent.
:::

So the existence of a transitive model of ZFC is a stronger assumption than the consistency of ZFC. A model of ZFC exists as soon as ZFC is consistent (@thm:henk-completeness), but its relation $E$ need not be well-founded. With an inaccessible cardinal there is a countable transitive model of all of ZFC (@exr:absm-inaccessible-ctm).

## What "let $M$ be a countable transitive model of ZFC" means

Books on forcing start their proofs with the words "Let $M$ be a countable transitive model of ZFC", and we do the same from Chapter 4 on. It is not a new axiom. It is a short way to speak, and it stands for this:

> We fix a finite list $\Lambda$ of axioms of ZFC. It contains the axioms that the argument uses in $M$, and it is long enough. Let $M$ be a countable transitive model of $\Lambda$. Such an $M$ exists by @thm:absm-ctm.

Each argument is a finite text, so it uses finitely many axioms in $M$. We do not print the list, since it is long and nobody learns from it. But nothing is left open, as each proof shows which axioms it uses.

Why is this enough to prove that a sentence such as $\neg$CH is consistent with ZFC? Here is the plan, which Section 5.8 carries out. Suppose that ZFC with $\neg$CH is inconsistent. A proof of a contradiction uses only finitely many axioms $\sigma_1, \dots, \sigma_k$ of ZFC, and $\neg$CH. The theory of forcing will give, for these $\sigma_i$, a finite list $\Lambda$ and a proof in ZFC of this statement: each countable transitive model $M$ of $\Lambda$ has an extension $M[G]$ in which $\sigma_1, \dots, \sigma_k$ and $\neg$CH are true. By @thm:absm-ctm, ZFC proves that there is such an $M$. So ZFC proves that there is a set in which $\sigma_1, \dots, \sigma_k, \neg$CH are all true. But these sentences lead to a contradiction, and no set is a model of them. So ZFC is inconsistent.

This is the argument of @thm:absm-relative-consistency, with a new model for each finite part of the theory. Again it turns a proof of a contradiction in one theory into a proof of a contradiction in the other. No step assumes that a transitive model of all of ZFC exists.

::: check chk:absm-ctm
1. Which of the three steps in the proof of @thm:absm-ctm needs that extensionality is in the list?
2. Let $N = \{0, \{0\}, \omega\}$. Find the collapse $\pi(\omega)$. Is $N$ an elementary submodel of some $V_\beta$?
3. $M$ is a countable transitive model of a long list. Does $M$ contain each finite set of natural numbers? Each set of natural numbers that a program can list?
4. A student says: "ZFC proves each of its axioms, and for each finite list of axioms ZFC proves that there is a model. By compactness ZFC proves that ZFC has a model." Where is the error?
:::
