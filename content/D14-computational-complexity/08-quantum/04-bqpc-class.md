---
title: The class BQP
---

## The definition

::: definition def:bqpc-bqp (The class BQP) {lean="none: Mathlib has no classes defined by time and no quantum circuits"}
A set $A \subseteq \{0, 1\}^*$ is in $\mathrm{BQP}$ if there is a deterministic machine in polynomial time that writes, for each $n \geq 0$ and from the input $1^n$,

1. a number $w \geq 0$ of *work qubits*,
2. a circuit $Q_n$ of Hadamard gates and Toffoli gates on $m = n + w + 2$ qubits,
3. the number of one qubit, the *output qubit*,

with the following property. For each $x \in \{0, 1\}^n$ start with the state $\lvert x \rangle \lvert 0^w \rangle \lvert 11 \rangle$, apply $Q_n$ and measure the output qubit. If $x \in A$, the result is $1$ with probability at least $\frac23$. If $x \notin A$, the result is $1$ with probability at most $\frac13$.
:::

This is the [[complexity-class-bqp|**class BQP**]]. The letters stand for bounded error, quantum and polynomial time. We say that the circuit *accepts* $x$ if the result is $1$, and $\Pr[Q_n(x) = 1]$ is the probability of this. Some remarks on the definition:

- The machine sees only $1^n$. So all words of length $n$ share one circuit, and $x$ enters as a basis state. The machine writes in polynomial time, and so $w$ and the size of $Q_n$ are at most polynomial in $n$.
- There is one measurement, at the end. This is no loss. In place of a measurement in the middle, a controlled NOT copies the qubit to a new qubit, which no later gate touches. By @def:bqpc-measurement the final probabilities are the same.
- The amplitudes are real, and all gates come from a set of two gates. @thm:bqpc-shi explains why this is enough.

A Toffoli gate makes a new qubit $1$ from a new qubit $0$ and the two qubits $1$. So a circuit can begin with as many ones as it needs.

## Coins

::: theorem thm:bqpc-bpp (Coins are quantum gates) {lean="none: Mathlib has no classes defined by time and no quantum circuits"}
$\mathrm{BPP} \subseteq \mathrm{BQP}$.
:::

::: proof
Let $M$ be a machine for $A \in \mathrm{BPP}$ that uses $p = p(n)$ coins, and let $D = \{ \langle x, r \rangle : |r| = p(|x|) , \; M(x, r) \text{ accepts} \}$. Then $D \in \mathrm{P}$. Take the circuit $Q$ of @thm:bqpc-classical, and put a Hadamard gate on each of the $p$ qubits of $r$ before it. Start with $r = 0^p$ and $b = 0$. After the Hadamard gates the state is
$$ 2^{-p/2} \sum_{r \in \{0, 1\}^p} \lvert x \rangle \lvert r \rangle \lvert 0 \rangle \lvert 0^w \rangle \lvert 11 \rangle . $$
Then $Q$ writes the bit $d$ of $\langle x, r \rangle$ over the qubit $b$. The output qubit is $b$. The probability of the result $1$ is $2^{-p}$ times the number of the $r$ with $\langle x, r \rangle \in D$. This is $\Pr[M(x) \text{ accepts}]$.
:::

With $p = 0$ the proof shows $\mathrm{P} \subseteq \mathrm{BQP}$, with a circuit of Toffoli gates and with no error. The circuit of the theorem never uses that amplitudes can be negative. The qubits of $r$ stay different for different paths, so nothing cancels.

## Small errors

What happens if a machine builds its gates with small mistakes? For a matrix $M$ let $\lVert M \rVert$ be the largest length of $M v$ for vectors $v$ of length $1$. For orthogonal matrices $\lVert M \rVert = 1$.

::: lemma lem:bqpc-errors (Errors add up) {lean="none: a sum of norms along a product; Mathlib has no such statement on gates"}
Let $U_1, \dots, U_s$ and $V_1, \dots, V_s$ be orthogonal matrices with $2^m$ rows and with $\lVert U_i - V_i \rVert \leq \varepsilon_i$.

1. $\lVert U_s \cdots U_1 - V_s \cdots V_1 \rVert \leq \varepsilon_1 + \dots + \varepsilon_s$.
2. Let $\lvert \psi \rangle$ and $\lvert \varphi \rangle$ be states with a difference of length at most $\varepsilon$. For each measurement, and for each set $S$ of results, the probabilities that the result is in $S$ differ by at most $2 \varepsilon$.
:::

::: proof
*Part 1.* Replace one matrix after the other. The difference is
$$ \sum_{i=1}^{s} U_s \cdots U_{i+1} \, (U_i - V_i) \, V_{i-1} \cdots V_1 . $$
All factors other than $U_i - V_i$ are orthogonal and keep lengths. So the term number $i$ has a norm of at most $\varepsilon_i$.

*Part 2.* Let $P$ be the map that keeps the amplitudes of the words whose result is in $S$ and replaces the others by $0$. The two probabilities are $\bigl| P \lvert \psi \rangle \bigr|^2$ and $\bigl| P \lvert \varphi \rangle \bigr|^2$. For the lengths $a$ and $b$ of these two vectors we have $a, b \leq 1$, and $|a - b| \leq \varepsilon$ by the triangle inequality. So $|a^2 - b^2| = |a - b| (a + b) \leq 2 \varepsilon$.
:::

So a circuit with $s$ gates tolerates an error of $\frac{1}{100 s}$ in each gate: the probability of acceptance changes by at most $\frac{1}{50}$. The errors only add, although the vector has $2^m$ entries.

Which sets of gates give the same class? The following theorem is from Y. Shi's paper [@shi2003, Theorem 1.1]. We state it without a proof, and no proof in this book uses it.

::: theorem thm:bqpc-shi (Shi, stated) {lean="none: Mathlib has no quantum circuits; stated without a proof"}
Let $U$ be an orthogonal matrix with $2^k$ rows, and let $\varepsilon > 0$. There are $r \geq 0$, a state $\lvert e \rangle$ of $r$ qubits and a circuit $Q$ of Hadamard gates and Toffoli gates on $k + r$ qubits with the following property. For all states $\lvert \psi \rangle$ of $k$ qubits, $Q \lvert \psi \rangle \lvert e \rangle$ and $(U \lvert \psi \rangle) \lvert e \rangle$ have a difference of length at most $\varepsilon$. A circuit of the same two gates makes $\lvert e \rangle$ from a basis state.
:::

The theorem speaks about real matrices. At the end of the chapter we replace complex gates by real ones, with one more qubit.

## Error reduction

::: proposition prop:bqpc-amplify (Error reduction) {lean="none: Mathlib has no classes defined by time and no quantum circuits"}
Let $A \in \mathrm{BQP}$, and let $q$ be a polynomial with values in $\{1, 2, \dots\}$. Then there are circuits as in @def:bqpc-bqp whose error is at most $2^{-q(n)}$ in place of $\frac13$, for all $n$.
:::

::: proof
Let $k = 18 q(n)$. The new circuit makes $2k$ new ones, and with controlled NOTs it makes $k$ copies of the word $x$ on new qubits. Then it applies $Q_n$ to each of $k$ separate groups of qubits. Each group has a copy of $x$, its own $w$ zeros and two ones. The state is now a product of $k$ states as in @eq:bqpc-product, together with some qubits in basis states.

The set of the pairs $\langle x, r \rangle$ for which $r$ has more ones than zeros is in $\mathrm{P}$. So by @thm:bqpc-classical a circuit of Toffoli gates finds out if more than $\frac{k}{2}$ of the $k$ output qubits are $1$, and it writes the answer to a new qubit. This is the new output qubit. Toffoli gates permute the words. So the probability of the answer $1$ is the sum of $a_z^2$ over the words $z$ before this step with a majority of ones. This is the probability that more than $\frac{k}{2}$ of $k$ independent measurements give $1$.

Each measurement is wrong with probability at most $\frac13$. If the majority is wrong, then at least $\frac{k}{2}$ measurements are wrong. This is at least $\frac{k}{6}$ more than the mean. By Hoeffding's inequality (@thm:hoeffding), the probability is at most
$$ \exp \Bigl( - \frac{2 (k/6)^2}{k} \Bigr) = e^{-k/18} = e^{-q(n)} < 2^{-q(n)} . $$
:::

Measuring at the end was enough, although $k$ results take part in the vote. This is as for the coins: Toffoli gates act on the words, and the squares of the amplitudes move with the words.

::: check chk:bqpc-class
1. For $n = 0$ there is one word $x$, the empty word. What must the circuit $Q_0$ do if this word is in $A$?
2. In a circuit with $1000$ gates each gate has an error of at most $10^{-6}$ in the norm. By how much can the probability of acceptance change?
3. Give circuits without any gate for the set of the words that begin with $1$. What do you do for $n = 0$?
:::
