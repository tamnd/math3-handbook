---
title: Coins and collapse
---

Advice depends on the length of the input only. This section uses such words in two ways: once as good coins, and once as the answer to a quantifier.

## Good coins for all inputs

::: theorem thm:ckts-adleman (Adleman) {lean="none: Mathlib has neither circuits nor machines with coins"}
$\mathrm{BPP} \subseteq \mathrm{P/poly}$.
:::

This is [[adleman-theorem|**Adleman's theorem**]] [@adleman1978]. If the error is less than $2^{-n}$, then one word of coins is good for all $2^n$ inputs of length $n$. This word is the advice.

::: proof
Let $A \in \mathrm{BPP}$. The error of its machine is at most $\frac13 \leq \frac12 - n^{-3}$ for $n \geq 2$. By @thm:bppr-amplification with $c = 3$ and $d = 1$ there is a machine $M$ that runs in polynomial time and is wrong on each word of length $n \geq 2$ with probability less than $2^{-n}$. It uses $p(n)$ coins.

Fix $n \geq 2$ and choose $r \in \{0, 1\}^{p(n)}$ at random. By the union bound, $M(x, r)$ is wrong for at least one $x$ of length $n$ with probability less than $2^n \cdot 2^{-n} = 1$. So there is a word $r_n$ for which $M(x, r_n)$ is right for all $x$ of length $n$. Take $r_n$ as the advice. The set of all $\langle x, r \rangle$ such that $M(x, r)$ accepts is in $\mathrm{P}$. For the three words of length less than $2$ the machine uses a table. So $A \in \mathrm{P/poly}$ by @thm:ckts-advice.
:::

Most words $r$ are good if we make the error smaller still. But the proof gives no fast way to find one and to be sure of it. A generator as in @prop:ckts-generator would do more.

## Small circuits for SAT

Could advice help for $\mathrm{SAT}$ too? R. M. Karp and R. J. Lipton showed that then the hierarchy would stop [@karplipton1980]. This is the [[karp-lipton-theorem|**Karp-Lipton theorem**]].

::: theorem thm:ckts-karp-lipton (Karp and Lipton) {lean="none: Mathlib has no Boolean circuits and no polynomial hierarchy"}
If $\mathrm{NP} \subseteq \mathrm{P/poly}$, then $\mathrm{PH} = \Sigma_2^p$.
:::

A set in $\Pi_2^p$ says: for each $y$ there is a $z$. A small circuit can find $z$ from $y$, letter by letter. So we guess the circuit first and then ask for all $y$ if the $z$ that it finds is good (@fig:ckts-karp-lipton). A wrong circuit does no harm, since we test $z$ itself.

::: figure fig:ckts-karp-lipton {fig=d14-ckts-karp-lipton width=0.85}
Above, the word $z$ is guessed after $y$. Below, the circuit $C$ is guessed before $y$, and it computes $z$ from $x$ and $y$.
:::

::: proof
Let $\mathrm{NP} \subseteq \mathrm{P/poly}$ and $A \in \Pi_2^p$. There are a polynomial $q$ and a set $D \in \mathrm{P}$ such that, with $q = q(|x|)$,
$$ x \in A \iff \forall y \in \{0, 1\}^q \; \exists z \in \{0, 1\}^q \; \langle x, yz \rangle \in D . $$
*Questions of one length.* For a word $u$ with $|u| = i \leq q$ we ask if $u$ is the beginning of a good word $z$. Let $B$ be the set of all words
$$ \langle x, \; y \, u \, 1 \, 0^{q - i} \rangle \qquad \text{such that } \langle x, yz \rangle \in D \text{ for some } z \in \{0, 1\}^q \text{ that begins with } u . $$
Then $B \in \mathrm{NP}$. For fixed $n = |x|$ all these words have the length $m = 2n + 2q + 3$, whatever $i$ is. So there is a polynomial $p$ such that a circuit with $m$ inputs and at most $p(n)$ gates decides $B$ for the length $m$.

*The search.* Let $C$ be any circuit with $m$ inputs and at most $p(n)$ gates. Start with the empty word $u$. For $i = 1, \dots, q$ add a letter to $u$: the letter $1$ if $C(\langle x, y \, u 1 \, 1 \, 0^{q - i} \rangle) = 1$, and the letter $0$ otherwise. Let $z_C(x, y)$ be the word of length $q$ at the end. It is computed from $C$, $x$ and $y$ in polynomial time.

*The claim.* We have
$$ x \in A \iff \exists C \; \forall y \; \; \langle x, \, y \, z_C(x, y) \rangle \in D , $$ {#eq:ckts-karp-lipton}
where $C$ runs through the circuits with $m$ inputs and at most $p(n)$ gates. If the right side holds, then for each $y$ the word $z_C(x, y)$ is a good $z$, so $x \in A$. Conversely let $x \in A$, and let $C$ decide $B$ for the length $m$. Fix $y$. There is a good $z$, and the empty word is its beginning. If $u$ is the beginning of a good $z$, then so is the word with one more letter. If $C$ says yes, it is $u1$. If $C$ says no, then all good words that begin with $u$ begin with $u0$. So $z_C(x, y)$ is good.

*The level.* The codes of the circuits have one length, and this length can be computed from $n$ in polynomial time. So @eq:ckts-karp-lipton has the form $\exists \forall$ of @def:phie-hierarchy, by Part 1 of @prop:phie-rules. This shows $\Pi_2^p \subseteq \Sigma_2^p$, and @thm:phie-collapse gives $\mathrm{PH} = \Sigma_2^p$.
:::

The original proof asks a circuit for $\mathrm{SAT}$ and fixes one variable after the other. Then the formulas become shorter, and one needs a circuit for each length or a formula that is made longer again. The set $B$ avoids this.

::: example ex:ckts-karp-lipton (One input with four pairs of letters)
Let $x$ be the code of a formula, and let $\langle x, yz \rangle \in D$ if $y_1 y_2 z_1 z_2$ satisfies it. For
$$ (y_1 \vee z_1) \wedge (\neg y_1 \vee \neg z_1 \vee z_2) \wedge (y_2 \vee \neg z_2) $$
a right circuit $C$ finds $z = 10, 11, 00, 11$ for $y = 00, 01, 10, 11$. For $y = 10$ it says no to $u = 1$, because $z_1 = 1$ forces $z_2 = 1$, and the last clause forbids this. So all $y$ pass, and $x \in A$.

The circuit that always says yes gives $z = 11$ for all $y$. For $y = 00$ the last clause is false. So this circuit is no proof of $x \in A$.
:::

If the hierarchy does not stop at level $2$, then $\mathrm{SAT}$ has no circuits of polynomial size. So we expect that $\mathrm{SAT}$ needs large circuits, for the same reason for which we expect that the levels are different. Together the two theorems of this section show more: if $\mathrm{NP} \subseteq \mathrm{BPP}$, then $\mathrm{PH} = \Sigma_2^p$.

::: check chk:ckts-karp-lipton
1. Why is an error of $\frac13$ for each $x$ not enough for the union bound in the proof of @thm:ckts-adleman?
2. In @ex:ckts-karp-lipton, which questions does the search ask for $y = 01$, and what are the answers of a right circuit?
3. In the proof of @thm:ckts-karp-lipton, what goes wrong if we guess $C$ and trust its answer to "does $z$ exist", without the test in $D$?
:::
