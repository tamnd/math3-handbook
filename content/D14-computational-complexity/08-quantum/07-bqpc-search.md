---
title: The limit for search
---

A nondeterministic machine finds a certificate among $2^n$ words. A quantum circuit has all $2^n$ words in one state. Does it find the certificate too? We ask it as a question about an oracle: a function $f$ on $N$ places is $1$ at one place, and we want this *marked* place.

## Four places, one question

It is useful to have the answer in the sign. A *sign question* to $f : \{0, 1\}^n \to \{0, 1\}$ is the gate $\lvert x \rangle \mapsto (-1)^{f(x)} \lvert x \rangle$. We get it from a question of @def:bqpc-query with the target qubit in the state $H \lvert 1 \rangle$:
$$ \lvert x \rangle \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle - \lvert 1 \rangle \bigr) \mapsto \lvert x \rangle \tfrac{1}{\sqrt2} \bigl( \lvert f(x) \rangle - \lvert 1 \oplus f(x) \rangle \bigr) = (-1)^{f(x)} \lvert x \rangle \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle - \lvert 1 \rangle \bigr) . $$ {#eq:bqpc-sign}
In the other direction take a sign question that is controlled by a qubit $b$, that is, $\lvert x \rangle \lvert b \rangle \mapsto (-1)^{b f(x)} \lvert x \rangle \lvert b \rangle$. With a Hadamard gate on $b$ before and after it, this is the question of @def:bqpc-query, because $HZH = X$ (@exr:bqpc-hadamard).

::: example ex:bqpc-four (The marked place among four)
Let $N = 4$, with the marked word $11$. Two Hadamard gates give the amplitudes $\frac12, \frac12, \frac12, \frac12$. A sign question changes them to
$$ \tfrac12 , \quad \tfrac12 , \quad \tfrac12 , \quad -\tfrac12 . $$
Their mean is $\frac14$. Now we reflect each amplitude at the mean: $a$ goes to $2 \cdot \frac14 - a$. This gives $0, 0, 0, 1$. So a measurement shows $11$ with probability $1$, after one question. A classical algorithm may need three questions.
:::

The reflection at the mean is a map that we can build. Let $\lvert u \rangle = 2^{-n/2} \sum_x \lvert x \rangle$. The mean of the amplitudes $a_x$ is $2^{-n/2} \, (\lvert u \rangle \cdot \lvert \psi \rangle)$. So the reflection is $\lvert \psi \rangle \mapsto 2 (\lvert u \rangle \cdot \lvert \psi \rangle) \lvert u \rangle - \lvert \psi \rangle$. It keeps $\lvert u \rangle$ and multiplies all vectors orthogonal to $\lvert u \rangle$ with $-1$. We get it with $H$ on each qubit, then the sign $-1$ for all words $x \neq 0^n$, and $H$ on each qubit again.

*Grover's algorithm* [@grover1996] begins with $\lvert u \rangle$ and repeats a step of two gates: the sign question and the reflection at the mean. Both are reflections of the plane that contains $\lvert u \rangle$ and the marked basis vector, and together they turn this plane by a fixed angle (@fig:bqpc-grover).

::: figure fig:bqpc-grover {fig=d14-bqpc-grover width=1}
Left, one step for $N = 16$ in the plane with the marked vector $\lvert w \rangle$ as the vertical axis. The question reflects $\lvert u \rangle$ in the horizontal axis, and the second gate reflects in the line of $\lvert u \rangle$. The result is a rotation by $2 \theta$. Right, the probability of the marked place after $t$ steps, for $N = 1024$.
:::

```go file=examples/D14/quantum/grover.go region=grover
// Grover returns the probability of the marked word after t steps of Grover's algorithm for the
// 2^n words of n bits.
func Grover(n, t int, marked uint64) float64 {
    psi := Basis(n, 0)
    all := func() {
        for q := range n {
            psi.Hadamard(q)
        }
    }
    all()
    for range t {
        psi.Sign(func(x uint64) bool { return x == marked }) // the question
        all()
        psi.Sign(func(x uint64) bool { return x != 0 })
        all()
    }
    return psi[marked] * psi[marked]
}
```

After $t$ steps the marked place has the probability $\sin^2 ((2t + 1) \theta)$ with $\sin \theta = \frac{1}{\sqrt N}$ (@exr:bqpc-grover). For $N = 1024$ and $t = 25$ the program and the formula give $0.99946$. In general about $\frac{\pi}{4} \sqrt N$ questions are enough. After more steps the probability falls again. A classical search in a random order needs about $\frac{N}{2}$ questions on average.

## No algorithm is much better

::: theorem thm:bqpc-bbbv (Bennett, Bernstein, Brassard and Vazirani) {lean="none: Mathlib has no quantum circuits"}
Let $S \subseteq \{0, 1\}^n$ have $N \geq 1$ elements. Take a circuit that asks a function $\{0, 1\}^n \to \{0, 1\}$ at most $T$ times. Between the questions it may use all orthogonal gates that do not depend on the function, on any number of further qubits. A question may be controlled by another qubit. Let $\lvert \varphi \rangle$ be the last state for the function that is $0$ everywhere, and for $x \in S$ let $\lvert \varphi^x \rangle$ be the last state for the function that is $1$ only at $x$.

1. $\displaystyle \sum_{x \in S} \bigl| \lvert \varphi^x \rangle - \lvert \varphi \rangle \bigr|^2 \leq 4 T^2$.
2. Suppose that the circuit accepts with probability at least $\frac23$ for each function with one mark $x \in S$, and with probability at most $\frac13$ for the function without a mark. Then $T \geq \frac{1}{12} \sqrt N$.
:::

This is the [[bbbv-theorem|**hybrid lower bound for quantum search**]] [@bennett1997a]. The idea is to look at the run without a mark and to ask how much each question looks at the place $x$. All places share one vector of length $1$ in each question. So there is a place at which the run hardly looks, and a mark at this place makes little difference. We change the answers one question after the other; the runs between the two are the hybrids.

::: proof
*The weights.* Let $\lvert \varphi_i \rangle$ be the state before the question number $i$ in the run without a mark. Let $w_i(x)$ be the sum of the squares of its amplitudes for the basis words that ask $f(x)$ in this question, with the control letter $1$. The parts for different $x$ have no common word, so
$$ \sum_{x \in S} w_i(x) \leq 1 \qquad (1 \leq i \leq T) . $$ {#eq:bqpc-weights}

*One question.* Without a mark the question changes nothing. With the mark $x$ it changes only the part of the vector that asks $f(x)$. This part has the length $\sqrt{w_i(x)}$ before and after the question. So for $\lvert \varphi_i \rangle$ the two answers give states with a difference of length at most $2 \sqrt{w_i(x)}$.

*The hybrids.* For $0 \leq i \leq T$ let $\lvert h_i \rangle$ be the last state if the first $i$ questions are answered without a mark, and the later ones with the mark $x$. Then $\lvert h_0 \rangle = \lvert \varphi^x \rangle$ and $\lvert h_T \rangle = \lvert \varphi \rangle$. The runs for $h_{i-1}$ and $h_i$ are equal up to the question number $i$, and both reach it in the state $\lvert \varphi_i \rangle$. After it they use the same orthogonal maps, which keep the length of the difference. So $\lvert h_{i-1} \rangle$ and $\lvert h_i \rangle$ have a difference of length at most $2 \sqrt{w_i(x)}$. By the triangle inequality and the inequality of Cauchy and Schwarz (@thm:orth-cauchy-schwarz),
$$ \bigl| \lvert \varphi^x \rangle - \lvert \varphi \rangle \bigr|^2 \leq \Bigl( \sum_{i=1}^{T} 2 \sqrt{w_i(x)} \Bigr)^2 \leq 4 T \sum_{i=1}^{T} w_i(x) . $$
The sum over $x \in S$ and @eq:bqpc-weights give Part 1.

*Part 2.* By Part 1 there is an $x \in S$ for which the two last states have a difference of length at most $\frac{2T}{\sqrt N}$. By @lem:bqpc-errors the probabilities of acceptance differ by at most $\frac{4T}{\sqrt N}$. They differ by at least $\frac13$, so $T \geq \frac{1}{12} \sqrt N$.
:::

The bound and Grover's algorithm agree up to a constant factor. The place $x$ is chosen after the circuit. For a fixed $x$ there is a circuit that asks only $f(x)$.

Now take the $2^n$ words of length $n$ as places. A circuit that only asks needs at least $\frac{1}{12} \, 2^{n/2}$ questions. In this sense a quantum computer does not try all certificates at once. The theorem says nothing about an algorithm that reads a formula and uses its form.

## NP and BQP with an oracle

::: corollary cor:bqpc-np-oracle (NP and BQP with an oracle) {lean="none: Mathlib has no classes defined by time and no quantum circuits"}
There is a decidable set $A$ with $\mathrm{NP}^A \not\subseteq \mathrm{BQP}^A$. This holds also if the machine that writes the circuits may ask $A$.
:::

::: proof
We use the set $L_A = \{ 1^n : A \text{ contains a word of length } n \}$ of @sec:phie-two-oracles. It is in $\mathrm{NP}^A$ for each $A$. Let $W_1, W_2, \dots$ be a list of the deterministic oracle machines with clocks that write circuits, with polynomials $p_i$ as time bounds. Let $n_0 = 0$ and $A_0 = \emptyset$. In stage $i \geq 1$ choose the least $n = n_i$ with
$$ n > n_{i-1} , \qquad n > p_j(n_j) \ \text{ for all } j < i , \qquad 144 \, p^2 < 2^n - p \ \text{ for } p = p_i(n) . $$
Run $W_i$ on $1^n$ with the oracle $A_{i-1}$. It asks at most $p$ words. If the result is not a circuit as in @def:bqpc-query, let $A_i = A_{i-1}$. If it is one, let $\varrho$ be the probability that the circuit accepts $1^n$ with the oracle $A_{i-1}$. The set $A_{i-1}$ has no word of length $n$.

*The case $\varrho > \frac13$.* Let $A_i = A_{i-1}$.

*The case $\varrho \leq \frac13$.* Let $S$ be the set of the words of length $n$ that $W_i$ did not ask. It has at least $2^n - p$ elements. The circuit has at most $p$ questions. Those to words of other lengths do not depend on what we do now, so they count as gates between the questions to words of length $n$. By Part 1 of @thm:bqpc-bbbv and @lem:bqpc-errors there is an $x \in S$ such that the circuit accepts $1^n$ with the oracle $A_{i-1} \cup \{x\}$ with probability at most
$$ \varrho + \frac{4 p}{\sqrt{2^n - p}} < \tfrac13 + \tfrac13 = \tfrac23 . $$
Let $A_i = A_{i-1} \cup \{x\}$ for the first such $x$.

*The end.* Let $A$ be the union of all $A_i$. The later stages add only words of length more than $p_i(n_i)$. Neither $W_i$ on $1^{n_i}$ nor its circuit asks such a word, because each qubit of a question costs at least one step of writing. So with the oracle $A$ the machine $W_i$ writes the same circuit, and it accepts $1^{n_i}$ with the same probability as in stage $i$. If $1^{n_i} \notin L_A$, this is more than $\frac13$, and if $1^{n_i} \in L_A$, it is less than $\frac23$. So no $W_i$ shows $L_A \in \mathrm{BQP}^A$. The probabilities are fractions that one can compute exactly by @eq:bqpc-pairs, so each stage is finite and $A$ is decidable.
:::

So a proof of $\mathrm{NP} \subseteq \mathrm{BQP}$ that stays valid with every oracle would contradict the corollary.

::: check chk:bqpc-search
1. Let $N = 4$ and do a second step of Grover's algorithm in @ex:bqpc-four. What is now the probability of the marked word?
2. Where does the proof of @thm:bqpc-bbbv use that $x$ is chosen after the circuit?
3. A circuit finds one marked place among $2^{40}$ with the probabilities of Part 2. How many questions does it need at least?
:::
