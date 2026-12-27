---
title: Circuits of gates
---

## Gates

A [[quantum-gate|**quantum gate**]] on $k$ qubits is an orthogonal matrix with $2^k$ rows. To apply it to $k$ chosen qubits of a state of $m$ qubits means: for each value of the other $m - k$ letters, multiply the vector of the $2^k$ amplitudes that belong to this value with the matrix. This keeps the sum of the squares. So states go to states.

We use these gates, where $a, b, c \in \{0, 1\}$ and $\oplus$ is the sum modulo $2$.

1. The *Hadamard gate* $H$ is the quantum coin of @sec:bqpc-opening:
$$ H \lvert a \rangle = \tfrac{1}{\sqrt2} \bigl( \lvert 0 \rangle + (-1)^a \lvert 1 \rangle \bigr) , \qquad H = \tfrac{1}{\sqrt2} \begin{pmatrix} 1 & 1 \\ 1 & -1 \end{pmatrix} . $$
2. The *Toffoli gate* $T$ flips the third qubit if the first two are $1$: $T \lvert abc \rangle = \lvert a \, b \, (c \oplus ab) \rangle$.
3. The *controlled NOT* flips the second qubit if the first is $1$: $\lvert ab \rangle \mapsto \lvert a \, (b \oplus a) \rangle$.
4. The *Pauli gates* $X \lvert a \rangle = \lvert 1 \oplus a \rangle$ and $Z \lvert a \rangle = (-1)^a \lvert a \rangle$.

The gates 2 and 3 and the gate $X$ permute the words. Each gate of the list is its own inverse. On the circle of the states of one qubit, $H$ is a reflection (@fig:bqpc-circle).

::: figure fig:bqpc-circle {fig=d14-bqpc-circle width=0.55}
The states $\cos \alpha \lvert 0 \rangle + \sin \alpha \lvert 1 \rangle$ of one qubit. The gate $H$ is the reflection in the dashed line with the angle $\frac{\pi}{8}$. It exchanges $\lvert 0 \rangle$ with $\frac{1}{\sqrt2} (\lvert 0 \rangle + \lvert 1 \rangle)$, and $\lvert 1 \rangle$ with $\frac{1}{\sqrt2} (\lvert 0 \rangle - \lvert 1 \rangle)$.
:::

::: example ex:bqpc-toffoli (The Toffoli gate as a matrix)
In the order $000, 001, \dots, 111$ of the words the matrix of $T$ is the unit matrix with the last two rows exchanged:
$$ T = \begin{pmatrix} I_6 & 0 \\ 0 & X \end{pmatrix} , \qquad X = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
Here $I_6$ has six rows, for the words with $ab = 0$.
:::

A Toffoli gate with a first qubit $1$ is a controlled NOT, and with two first qubits $1$ it is $X$. But $T \lvert 000 \rangle = \lvert 000 \rangle$: Toffoli gates never make a $1$ from zeros. So our circuits get two qubits that start as $1$. From them a Toffoli gate makes further ones on qubits that start as $0$.

::: definition def:bqpc-circuit (Quantum circuit) {lean="none: Mathlib has no quantum circuits"}
A [[quantum-circuit|**quantum circuit**]] on $m$ qubits is a finite sequence of gates, each with a list of the different qubits to which we apply it. If nothing else is said, each gate is a Hadamard gate or a Toffoli gate. The *size* is the number of gates.
:::

For the linear map of a circuit $Q$ we also write $Q$. If we apply the inverse gates in the opposite order, we get the inverse map $Q^{-1}$. For Hadamard and Toffoli gates this is the same list of gates, read from the end.

A simulator needs only two loops. In the program the qubit $q$ is the bit $q$ of the index `x`, and `x | 1<<q` is the word with a $1$ at this place.

```go file=examples/D14/quantum/quantum.go region=gates
// State has the amplitudes of the basis states of some qubits. Qubit q is bit q of the index.
type State []float64

// Basis returns the basis state x of m qubits.
func Basis(m int, x uint64) State {
    s := make(State, 1<<m)
    s[x] = 1
    return s
}

// Hadamard applies a Hadamard gate to the qubit q.
func (s State) Hadamard(q int) {
    for x := range s {
        if y := x | 1<<q; y != x { // x has the letter 0 at the place q, and y has the letter 1
            s[x], s[y] = (s[x]+s[y])/math.Sqrt2, (s[x]-s[y])/math.Sqrt2
        }
    }
}

// Toffoli flips the qubit c in the basis states in which the qubits a and b are 1.
func (s State) Toffoli(a, b, c int) {
    for x := range s {
        if y := x | 1<<c; y != x && x>>a&1 == 1 && x>>b&1 == 1 {
            s[x], s[y] = s[y], s[x]
        }
    }
}
```

The vector has $2^m$ entries, so this simulation takes exponential space. It is good for about $25$ qubits.

## Classical circuits without garbage

A Boolean circuit loses information: from $a \wedge b = 0$ we cannot find $a$ and $b$. Toffoli gates cannot lose information. They keep the inputs, and they add the result to a further bit. The intermediate results are *garbage*. For a classical machine garbage does no harm. For us it does, since paths cancel only if they end in the same word, and garbage makes the words different. The solution is to compute, copy the result, and compute backwards (@fig:bqpc-uncompute).

::: figure fig:bqpc-uncompute {fig=d14-bqpc-uncompute width=1}
The circuit of @lem:bqpc-reversible. Each line stands for some qubits, and time runs from left to right. The first box fills the work qubits, the middle gates add the result to $y$, and the last box clears the work qubits.
:::

Recall that a Boolean circuit with $n$ inputs is a list of gates. Each gate applies one of the $16$ functions $\{0, 1\}^2 \to \{0, 1\}$ to two nodes, where a node is a constant, an input or an earlier gate. Some nodes are the outputs. For words $y$ and $z$ of the same length let $y \oplus z$ be the word of the sums modulo $2$.

::: lemma lem:bqpc-reversible (Reversible computation) {lean="none: Mathlib has no Boolean circuits and no quantum circuits"}
Let $C$ be a Boolean circuit with $n$ inputs, $s$ gates and $l$ outputs, and let $C(x) \in \{0, 1\}^l$ be the word of the outputs. There is a circuit $Q$ of at most $8s + l$ Toffoli gates on $n + l + s + 2$ qubits such that
$$ Q \, \lvert x \rangle \lvert y \rangle \lvert 0^s \rangle \lvert 11 \rangle = \lvert x \rangle \lvert y \oplus C(x) \rangle \lvert 0^s \rangle \lvert 11 \rangle $$ {#eq:bqpc-reversible}
for all $x \in \{0, 1\}^n$ and $y \in \{0, 1\}^l$.
:::

::: proof
*One gate.* Each function of two bits has the form $o(a, b) = c_0 \oplus c_1 a \oplus c_2 b \oplus c_3 ab$ with constants $c_i \in \{0, 1\}$. For take $c_0 = o(0, 0)$, $c_1 = o(1, 0) \oplus c_0$, $c_2 = o(0, 1) \oplus c_0$ and $c_3 = o(1,1) \oplus c_0 \oplus c_1 \oplus c_2$. Let $a$ and $b$ be the values of two different qubits, and let $e, e'$ be the last two qubits, which have the value $1$. Four Toffoli gates add the four terms to a work qubit: with the first two qubits $(e, e')$ for the term $1$, $(a, e)$ for $a$, $(b, e)$ for $b$ and $(a, b)$ for $ab$. We leave out the terms with $c_i = 0$. If the two nodes are equal, then $ab = a$, and if a node is a constant, the form becomes shorter. In these cases two gates are enough.

*The first part.* Let $Q_1$ do this for the gates of $C$ in their order, with the work qubit number $i$ for the gate number $i$. It has at most $4s$ gates. It changes $\lvert 0^s \rangle$ to $\lvert w \rangle$, where $w$ is the word of the values of all gates, and it changes no other qubit.

*The copy.* For each output, one Toffoli gate with the first qubits $(g, e)$ adds the value of the output to the qubit of $y$, where $g$ is the qubit of the output node. For the constant $1$ take $(e, e')$, and for the constant $0$ no gate.

*The last part.* Now apply $Q_1^{-1}$. The qubits that $Q_1$ reads or changes have the same values as after $Q_1$, since the copy changed only qubits of $y$. So $\lvert w \rangle$ goes back to $\lvert 0^s \rangle$.
:::

By linearity @eq:bqpc-reversible holds also for sums: $Q$ sends $\sum_x a_x \lvert x \rangle \lvert 0^l \rangle$ to $\sum_x a_x \lvert x \rangle \lvert C(x) \rangle$, together with the unchanged work qubits. A circuit computes $C$ "for all $x$ at once" in this sense. But a measurement shows only one of the words $x$ and its value.

## Circuits from machines

We need such circuits for all input lengths, and a machine must write them. In Chapter 6 a table of a run gives a circuit. We use one statement from there. For $D \in \mathrm{P}$ there is a machine that writes, from $1^m$ and in polynomial time, a Boolean circuit $C_m$ with $m$ inputs and with $C_m(u) = 1$ exactly if $u \in D$, for all $u \in \{0, 1\}^m$. It follows from @lem:ckts-table, since a machine with one tape decides $D$ in polynomial time.

::: theorem thm:bqpc-classical (Classical computation in quantum circuits) {lean="none: Mathlib has no classes defined by time and no quantum circuits"}
Let $D \in \mathrm{P}$, and let $p$ be a polynomial with values in $\{0, 1, 2, \dots\}$. A machine writes from $1^n$, in polynomial time, a number $w$ and a circuit $Q$ of Toffoli gates such that for all $x \in \{0, 1\}^n$, $r \in \{0, 1\}^{p(n)}$ and $b \in \{0, 1\}$
$$ Q \, \lvert x \rangle \lvert r \rangle \lvert b \rangle \lvert 0^w \rangle \lvert 11 \rangle = \lvert x \rangle \lvert r \rangle \lvert b \oplus d \rangle \lvert 0^w \rangle \lvert 11 \rangle , $$
where $d = 1$ if $\langle x, r \rangle \in D$ and $d = 0$ otherwise.
:::

::: proof
The word $\langle x, r \rangle$ has the length $m = 2n + 2 + p(n)$, and each of its letters is $0$, $1$, a letter of $x$ or a letter of $r$. The machine writes $C_m$ and replaces the inputs of $C_m$ by these nodes. This gives a circuit with $n + p(n)$ inputs and the same gates. Then it applies the construction of @lem:bqpc-reversible with $l = 1$. Here $w$ is the number of gates of $C_m$.
:::

::: check chk:bqpc-circuits
1. Apply $H$ to both qubits of $\lvert 00 \rangle$, and then a controlled NOT. What is the state? Is it entangled?
2. Which Toffoli gates does the proof of @lem:bqpc-reversible take for one gate $a \vee b$?
3. Leave out the last part in the proof of @lem:bqpc-reversible. Which state do we get from $\frac{1}{\sqrt2} (\lvert 00 \rangle + \lvert 11 \rangle)$ as input $x$, if $C$ has the one gate $x_1 \wedge x_2$, which is also the output?
:::
