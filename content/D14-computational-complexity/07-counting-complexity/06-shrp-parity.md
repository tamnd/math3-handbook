---
title: Odd and even
---

Take only the last binary digit of a count. The question "is the number of certificates odd?" has better rules than the question "is there a certificate?".

::: definition def:shrp-parity (The class ⊕P) {lean="none: Mathlib has no class of counting functions"}
The [[parity-p-class|**class ⊕P**]] is the set of all $A \subseteq \{0, 1\}^*$ for which there is an $f \in \mathrm{\#P}$ such that $x \in A$ if and only if $f(x)$ is odd. We write $\mathrm{\oplus P}$ in formulas.
:::

So $\mathrm{P} \subseteq \mathrm{\oplus P}$: take $f(x) = 1$ for $x \in A$ and $f(x) = 0$ otherwise. By @thm:shrp-sharp-sat each set in $\mathrm{\oplus P}$ is reducible to the set of the 3-CNFs with an odd number of satisfying assignments.

## Sums and products of counts

::: lemma lem:shrp-closure (Rules for #P) {lean="none: Mathlib has no class of counting functions"}
Let $f, g \in \mathrm{\#P}$, let $q$ be a polynomial, and let $h \colon \{0, 1\}^* \to \{0, 1\}^*$ be computable in polynomial time.

1. The functions $f + g$, $f \cdot g$ and $x \mapsto f(h(x))$ are in $\mathrm{\#P}$.
2. The functions
$$ x \mapsto \sum_{y \in \{0, 1\}^{q(|x|)}} f(\langle x, y \rangle) \qquad \text{and} \qquad x \mapsto \prod_{i=1}^{q(|x|)} f(\langle x, 1^i \rangle) $$
are in $\mathrm{\#P}$.
:::

::: proof
A certificate may have any length up to a fixed polynomial, since we can fill it up as in @sec:shrp-class. The sum and the product of two functions are @exr:shrp-sums. A certificate for $f(h(x))$ is a certificate of $f$ for the word $h(x)$. In Part 2 a certificate for the sum is a pair of a word $y$ and a certificate of $f$ for $\langle x, y \rangle$. A certificate for the product is a list with one certificate of $f$ for each $\langle x, 1^i \rangle$. The lists have polynomial length, and a machine checks them in polynomial time.
:::

The sum in Part 2 has $2^{q(|x|)}$ terms, but the product may have only polynomially many factors.

::: proposition prop:shrp-parity-rules (Rules for ⊕P) {lean="none: Mathlib has no class of counting functions"}
Let $A \in \mathrm{\oplus P}$, and let $q$ be a polynomial. Then these sets are in $\mathrm{\oplus P}$:

1. the complement of $A$;
2. the set of all $x$ such that $\langle x, 1^i \rangle \in A$ for all $i \in \{1, \dots, q(|x|)\}$;
3. the set of all $x$ such that $\langle x, 1^i \rangle \in A$ for some $i \in \{1, \dots, q(|x|)\}$.
:::

::: proof
Let $f$ belong to $A$. The number $f(x) + 1$ is odd if and only if $f(x)$ is even. This is Part 1. A product is odd if and only if all its factors are odd. So $\prod_i f(\langle x, 1^i \rangle)$ belongs to the set in Part 2. For Part 3 take
$$ 1 + \prod_{i=1}^{q(|x|)} \left( 1 + f(\langle x, 1^i \rangle) \right) . $$ {#eq:shrp-or}
It is odd if and only if one of the factors is even, and this means that one of the $f(\langle x, 1^i \rangle)$ is odd. All these functions are in $\mathrm{\#P}$ by @lem:shrp-closure.
:::

::: example ex:shrp-parity (Three counts)
For the counts $2, 6, 4$ the expression @eq:shrp-or is $1 + 3 \cdot 7 \cdot 5 = 106$, an even number. For the counts $2, 3, 4$ it is $1 + 3 \cdot 4 \cdot 5 = 61$, an odd number, because $3$ is odd.
:::

## One quantifier

If a set has two elements, parity does not see them. But random equations often leave one survivor, and the count is odd. If we try many systems of equations, then with high probability one of them does it, and @eq:shrp-or finds it.

::: lemma lem:shrp-quantifier (A quantifier becomes parity) {lean="none: a statement about a class of counting functions and random words"}
Let $C \in \mathrm{\oplus P}$, and let $p, q, a$ be polynomials with $q \geq 1$. There are a set $D \in \mathrm{\oplus P}$ and a polynomial $r$ with the following property. Let $x \in \{0, 1\}^n$ and $v \in \{0, 1\}^{p(n)}$. Then the two statements
$$ \exists y \in \{0, 1\}^{q(n)} \; \langle \langle x, v \rangle, y \rangle \in C \qquad \text{and} \qquad \langle \langle x, v \rangle, w \rangle \in D $$
are both true or both false for all $w \in \{0, 1\}^{r(n)}$ except a fraction of at most $2^{-a(n)}$.
:::

::: proof
Write $q = q(n)$, and put $\ell = 8 q \cdot a(n)$. If $a(n) = 0$, the claim is empty, since the fraction may be $1$. The word $w$ contains the coins for $\ell$ independent trials. Trial $i$ draws a number $k \in \{2, \dots, q + 1\}$ and $k$ random equations for $q$ bits, as in the proof of @thm:shrp-valiant-vazirani. At most $q + 2$ coins give the number $k$, and $(q + 1)^2$ coins are enough for the equations. So let $w$ have $r(n) = \ell \, (q + 2 + (q + 1)^2)$ letters. A trial does not have to use all its coins.

Let $f \in \mathrm{\#P}$ belong to $C$, let $S$ be the set of all $y$ of length $q$ with $\langle \langle x, v \rangle, y \rangle \in C$, and define
$$ g_i = \sum_{y} f(\langle \langle x, v \rangle, y \rangle) \qquad \text{over all } y \in \{0, 1\}^q \text{ that fulfil the equations of trial } i . $$
A term is odd exactly for $y \in S$. So $g_i$ has the same parity as the number of survivors of $S$ in trial $i$. Let $D$ be the set of all $\langle \langle x, v \rangle, w \rangle$ such that at least one $g_i$ is odd.

If $S$ is empty, all $g_i$ are even, for each $w$. If $S$ is not empty, trial $i$ leaves exactly one survivor with probability at least $\frac{1}{8q}$, and then $g_i$ is odd. The trials are independent, so all $g_i$ are even with probability at most
$$ \left( 1 - \tfrac{1}{8q} \right)^{\ell} \leq \exp \left( - \frac{\ell}{8q} \right) = \exp(-a(n)) \leq 2^{-a(n)} . $$

It remains to see that $D \in \mathrm{\oplus P}$. The function with the value $f(\langle \langle x, v \rangle, y \rangle)$ if $y$ fulfils the equations of trial $i$ of $w$, and $0$ otherwise, is in $\mathrm{\#P}$: a machine checks the equations and the certificate. By @lem:shrp-closure the sum $g_i$ over $y$ is in $\mathrm{\#P}$, as a function of $x$, $v$, $w$ and $1^i$. Part 3 of @prop:shrp-parity-rules gives the disjunction over $i$. The ranges in these rules are polynomials in the length of the whole word. So we let $y$ run through longer words and count only those that are a word of length $q(n)$, filled up with zeros. For $i > \ell$ we put $g_i = 0$.
:::

## Level by level

::: theorem thm:shrp-ph-parity (The hierarchy and parity) {lean="none: Mathlib has no polynomial hierarchy"}
Let $A \in \mathrm{PH}$, and let $a$ be a polynomial. There are a set $B \in \mathrm{\oplus P}$ and a polynomial $r$ such that for each $x$ the equivalence $x \in A \iff \langle x, w \rangle \in B$ holds for all words $w \in \{0, 1\}^{r(|x|)}$ except a fraction of at most $2^{-a(|x|)}$.

So $\mathrm{PH} \subseteq \mathrm{BPP}^{\mathrm{\oplus P}}$, and one question to the oracle is enough.
:::

The proof removes the quantifiers from the inside to the outside. At each level the coins must be good for all values of the outer variables at the same time.

::: proof
We show the claim for all sets in $\Sigma_k^p \cup \Pi_k^p$ and all polynomials $a$ by induction on $k$. For $k = 0$ the set $A$ is in $\mathrm{P}$. Let $B$ be the set of all $\langle x, w \rangle$ with $x \in A$ and $|w| = 1$. There is no error.

Let the claim hold for $k$. If it holds for $A$, then it holds for the complement of $A$, with the complement of $B$ (@prop:shrp-parity-rules). So let $A \in \Sigma_{k+1}^p$. We take the first quantifier away. By @def:phie-hierarchy and Part 1 of @prop:phie-rules there are a polynomial $q \geq 1$ and a set $A' \in \Pi_k^p$ such that for all $x$ of length $n$
$$ x \in A \iff \exists y \in \{0, 1\}^{q(n)} \; \langle x, y \rangle \in A' . $$

*The inner level.* Let $a'$ be the polynomial $a + q + 1$ with the absolute values of all coefficients. Then $a'(m) \geq a(n) + q(n) + 1$ for all $m \geq n$. The hypothesis for $A'$ and $a'$ gives a set $B' \in \mathrm{\oplus P}$. All words $z = \langle x, y \rangle$ have the length $2n + 2 + q(n) \geq n$. So the words $v$ that belong to them have one length $p(n)$. For each $y$ the statements $z \in A'$ and $\langle z, v \rangle \in B'$ disagree for at most the fraction $2^{-a(n) - q(n) - 1}$ of all $v$. There are $2^{q(n)}$ words $y$. By the union bound at most the fraction $2^{-a(n) - 1}$ of the $v$ is wrong for at least one $y$. For each other $v$ we have $x \in A$ if and only if there is a $y \in \{0, 1\}^{q(n)}$ with $\langle \langle x, y \rangle, v \rangle \in B'$.

*The outer quantifier.* Let $C$ be the set of all $\langle \langle x, v \rangle, y \rangle$ with $\langle \langle x, y \rangle, v \rangle \in B'$. It is in $\mathrm{\oplus P}$ by @lem:shrp-closure. @lem:shrp-quantifier with $C$ and the polynomial $a + 1$ gives $D \in \mathrm{\oplus P}$ and words $w$ of a length $r(n)$. Let $B$ be the set of all $\langle x, vw \rangle$ with $|v| = p(|x|)$, $|w| = r(|x|)$ and $\langle \langle x, v \rangle, w \rangle \in D$. For a random word $vw$ the first part is wrong with probability at most $2^{-a(n)-1}$, and for each good $v$ the second part is wrong with probability at most $2^{-a(n)-1}$. The sum is at most $2^{-a(n)}$.

*The class.* For $a = 2$ the error is at most $\frac14$. A machine chooses $w$ with its coins and asks if $\langle x, w \rangle \in B$.
:::

::: pitfall pit:shrp-parity-permanent (The permanent modulo 2 is easy)
Modulo $2$ there is no difference between $1$ and $-1$. So the permanent modulo $2$ is the determinant modulo $2$, and elimination finds it in polynomial time (@exr:shrp-mod-two). This does not put $\mathrm{\oplus P}$ into $\mathrm{P}$: the number $4^{3m} s$ of @thm:shrp-valiant is always even, and the parity of $s$ is lost.
:::

::: check chk:shrp-parity
1. A formula has $6$ satisfying assignments. After one random equation $3$ remain. What does the parity say before and after?
2. A product of $2^n$ factors $f_i$ is odd exactly if all factors are odd. Why does Part 2 of @prop:shrp-parity-rules still allow only polynomially many factors?
3. In the proof of @thm:shrp-ph-parity, why do we need one $v$ that is good for all $y$? Where would the proof fail with an error of $\frac13$ for each $y$?
:::
