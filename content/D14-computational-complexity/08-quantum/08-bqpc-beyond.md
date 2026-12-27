---
title: Beyond the hierarchy?
---

Simon's problem compares $\mathrm{BQP}$ with machines that toss coins. Now we compare it with $\mathrm{NP}$ and with the hierarchy $\mathrm{PH}$, in a problem without an oracle and in one with an oracle.

## Factoring

Recall the set $\mathrm{FACTOR}$ of the pairs $\langle N, d \rangle$ of numbers in binary for which $N$ has a divisor $e$ with $1 < e \leq d$. It is in $\mathrm{NP} \cap \mathrm{coNP}$ (@prop:npcr-factoring).

::: theorem thm:bqpc-shor (Shor, stated) {lean="none: Mathlib has no quantum circuits; stated without a proof"}
$\mathrm{FACTOR} \in \mathrm{BQP}$.
:::

P. W. Shor's paper [@shor1997] gives a quantum algorithm with small error that finds the factors of a number with $n$ binary digits in a time polynomial in $n$. Like Simon's algorithm, it finds a hidden period from a function that takes equal values at equal distances. The proof belongs to C38 Quantum Computation. In a preprint of 25 September 2026 that is not refereed, OpenAI claims circuits of polynomial size over a fixed finite set of gates that find all factors with probability $1$ [@openai2026au]. No proof in this book uses the theorem or the claim.

## The forrelation of two functions

For Simon's problem an $\mathrm{NP}$ machine can guess two words with the same value. We want a problem in which also guesses do not help. Let $f, g : \{0, 1\}^n \to \{1, -1\}$ be two functions. Their [[forrelation|**forrelation**]] is the number
$$ \Phi(f, g) = 2^{-3n/2} \sum_{x, y \in \{0, 1\}^n} f(x) \, (-1)^{x \cdot y} \, g(y) . $$ {#eq:bqpc-forrelation}
It compares $g$ with the function that we get from $f$ with Hadamard gates on all qubits. The sum has $4^n$ terms.

::: proposition prop:bqpc-forrelation (Forrelation with two questions) {lean="none: Mathlib has no quantum circuits"}
Let $n \geq 1$.

1. $-1 \leq \Phi(f, g) \leq 1$ for all $f$ and $g$.
2. There is a circuit on $n + 1$ qubits that asks one controlled sign question to $f$ and one to $g$. Its other gates are $n + 2$ Hadamard gates and $n$ controlled Hadamard gates. It starts with $\lvert 0^{n+1} \rangle$, and the measurement of the control qubit gives $0$ with the probability $\frac12 (1 + \Phi(f, g))$.
:::

Here a sign question to $f$ multiplies $\lvert x \rangle$ with $f(x)$, and a gate that is controlled by the letter $c$ of a qubit acts only on the words with this value of $c$.

::: proof
Let $\lvert F \rangle = 2^{-n/2} \sum_x f(x) \lvert x \rangle$ and $\lvert G \rangle = 2^{-n/2} \sum_y g(y) \lvert y \rangle$. These are states. Let $\lvert \widehat F \rangle$ be the state that we get from $\lvert F \rangle$ with $H$ on each of the $n$ qubits. By @eq:bqpc-hadamard-all,
$$ \lvert \widehat F \rangle \cdot \lvert G \rangle = 2^{-n/2} \cdot 2^{-n/2} \cdot 2^{-n/2} \sum_{x, y} f(x) (-1)^{x \cdot y} g(y) = \Phi(f, g) . $$
Now Part 1 is the inequality of Cauchy and Schwarz (@thm:orth-cauchy-schwarz).

For Part 2 let the first qubit be the control qubit. After $H$ on all $n + 1$ qubits both halves of the vector are uniform. For the control letter $0$ the circuit asks $f$ and applies $H$ to each of the other $n$ qubits. For the control letter $1$ it asks $g$. Now the state is
$$ \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle \lvert \widehat F \rangle + \lvert 1 \rangle \lvert G \rangle \bigr) . $$
After a last Hadamard gate on the control qubit the part with the control letter $0$ is $\lvert 0 \rangle \, \frac12 ( \lvert \widehat F \rangle + \lvert G \rangle )$. The square of its length is $\frac14 (1 + 1 + 2 \Phi(f, g))$.
:::

::: example ex:bqpc-forrelation (Two bits)
Let $n = 2$ and $f(x) = (-1)^{x_1 x_2}$, so $f$ has the values $1, 1, 1, -1$. The $16$ terms of the sum for $\Phi(f, f)$ add up to $8$, so $\Phi(f, f) = 1$, and the result is $0$ with probability $1$. For the constant function $g = 1$ the sum is $4$, and $\Phi(f, g) = \frac12$. The result is $0$ with probability $\frac34$. The function `ForrelationTest` of our Go package runs the circuit and gives the same numbers.
:::

So $k$ rounds, with a fixed $k$, separate the pairs with $\Phi(f, g) \geq \frac35$ from the pairs with $|\Phi(f, g)| \leq \frac{1}{100}$. In the first case the probability of the result $0$ is at least $0.8$, and in the second case at most $0.505$. S. Aaronson and A. Ambainis proved that a randomized algorithm needs at least $c \, \frac{\sqrt N}{\log N}$ questions for this, with $N = 2^n$ and a constant $c > 0$ [@aaronsonambainis2018, Theorem 1].

## An oracle outside the hierarchy

::: theorem thm:bqpc-raz-tal (Raz and Tal, stated) {lean="none: Mathlib has no polynomial hierarchy and no quantum circuits; stated without a proof"}
There is a set $A$ with $\mathrm{BQP}^A \not\subseteq \mathrm{PH}^A$.
:::

Here $\mathrm{PH}^A$ is the union of the levels with the oracle $A$. R. Raz and A. Tal [@raztal2022] give a random choice of the inputs that a quantum algorithm tells from uniform inputs, with one question and with an advantage of order $\frac{1}{\log N}$. Boolean circuits of constant depth and quasi-polynomial size cannot do this. The step from such circuits to $\mathrm{PH}$ replaces the quantifiers by gates $\vee$ and $\wedge$ whose inputs are answers of the oracle. S. Aaronson had shown in 2010 that such an oracle follows from a conjecture about circuits of constant depth [@aaronson2010]. The theorem is about an oracle. It does not say that $\mathrm{BQP} \not\subseteq \mathrm{PH}$.

## What we have proved

@fig:bqpc-classes shows the inclusions that this book proves.

::: figure fig:bqpc-classes {fig=d14-bqpc-classes width=0.75}
The class $\mathrm{BQP}$ among the classes of this book. A line goes from a class up to a larger class. Each inclusion has a proof in Chapters 1 to 8.
:::

With $\mathrm{P} \subseteq \mathrm{BPP} \subseteq \mathrm{BQP} \subseteq \mathrm{PP} \subseteq \mathrm{PSPACE}$ a proof of $\mathrm{BPP} \neq \mathrm{BQP}$ would also prove $\mathrm{P} \neq \mathrm{PSPACE}$. The oracles show what a proof cannot look like. A statement *holds with every oracle* if it stays true when all its classes get the same oracle $A$, for each $A$.

1. $\mathrm{BQP} \subseteq \mathrm{BPP}$ does not hold with every oracle (@cor:bqpc-simon-oracle).
2. $\mathrm{NP} \subseteq \mathrm{BQP}$ does not hold with every oracle (@cor:bqpc-np-oracle).
3. $\mathrm{BQP} \subseteq \mathrm{PH}$ does not hold with every oracle, by the stated @thm:bqpc-raz-tal.
4. The opposite statements $\mathrm{BQP} \not\subseteq \mathrm{BPP}$ and $\mathrm{NP} \not\subseteq \mathrm{BQP}$ do not hold with every oracle. Take $A = \mathrm{TQBF}$. By @thm:phie-baker-gill-solovay $\mathrm{P}^A = \mathrm{NP}^A = \mathrm{PSPACE}$. A machine in polynomial space can go through all coins of a $\mathrm{PP}$ machine and decide its questions to $\mathrm{TQBF}$. So $\mathrm{BQP}^A \subseteq \mathrm{PP}^A \subseteq \mathrm{PSPACE} = \mathrm{P}^A$, and all these classes are equal.

The next chapter studies proofs that hold with every oracle.

::: check chk:bqpc-beyond
1. Let $n = 1$, $f = (1, 1)$ and $g = (1, -1)$, as values at $0$ and $1$. Compute $\Phi(f, g)$ and the probability of the result $0$.
2. How does an $\mathrm{NP}$ machine with an oracle for $f$ show that the hidden word in Simon's problem is not $0^n$?
3. In statement 4, why is $\mathrm{P}^A \subseteq \mathrm{BQP}^A$ for $A = \mathrm{TQBF}$?
:::
