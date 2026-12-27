---
title: "Link: unitary operators and tensor products"
---

This section is for the readers of A2 Advanced Linear Algebra. The later chapters do not depend on it.

## Tensor products and complex amplitudes {#sec:bqpc-link-tensor link=A2}

In A2 the space of $m$ qubits is the tensor product $V \otimes \dots \otimes V$ of $m$ copies of the space $V$ of one qubit (@def:tp-tensor-product), and $\lvert x \rangle$ is the tensor $\lvert x_1 \rangle \otimes \dots \otimes \lvert x_m \rangle$. A product state is a pure tensor $\lvert \psi \rangle \otimes \lvert \varphi \rangle$. An entangled state is a state that is not pure, as in @pit:tp-not-pure. A gate $U$ on the first $k$ qubits is the map $U \otimes I$, with a Kronecker product as its matrix (@sec:tp-kronecker). In A2 the sign $\langle u, v \rangle$ is an inner product, and here it is the code of a pair.

A copy would send $\lvert \psi \rangle$ to $\lvert \psi \rangle \otimes \lvert \psi \rangle$. This map is not linear: for $2 \lvert \psi \rangle$ it gives a factor $4$.

The books on quantum computation take states with complex amplitudes $a_x$ and $\sum_x |a_x|^2 = 1$. The gates are unitary matrices (@def:cip-unitary), and a word $x$ has the probability $|a_x|^2$. One more qubit replaces the complex numbers.

::: proposition prop:bqpc-real (Real amplitudes are enough) {lean="none: a computation with blocks; Mathlib has no quantum states"}
For a square matrix $U = A + \mathrm{i} B$ with real matrices $A$ and $B$ let
$$ \widetilde U = \begin{pmatrix} A & -B \\ B & A \end{pmatrix} . $$
For a vector $\lvert \psi \rangle = \lvert a \rangle + \mathrm{i} \lvert b \rangle$ with real vectors $\lvert a \rangle$ and $\lvert b \rangle$ let $\lvert \widetilde \psi \rangle = \lvert 0 \rangle \lvert a \rangle + \lvert 1 \rangle \lvert b \rangle$, with one more qubit in front.

1. If $U$ is unitary, then $\widetilde U$ is orthogonal, and $\widetilde U \lvert \widetilde \psi \rangle = \lvert \widetilde \varphi \rangle$ for $\lvert \varphi \rangle = U \lvert \psi \rangle$.
2. A measurement of the old qubits of $\lvert \widetilde \psi \rangle$ has the same probabilities as the measurement of $\lvert \psi \rangle$.
:::

::: proof
We have $U \lvert \psi \rangle = (A \lvert a \rangle - B \lvert b \rangle) + \mathrm{i} (B \lvert a \rangle + A \lvert b \rangle)$. These two real vectors are the two halves of $\widetilde U \lvert \widetilde \psi \rangle$. The vector $\lvert \widetilde \psi \rangle$ has the same length as $\lvert \psi \rangle$, because $\sum_x (a_x^2 + b_x^2) = \sum_x |a_x + \mathrm{i} b_x|^2$. A unitary $U$ keeps lengths (@thm:cip-unitary-equivalent), so the real matrix $\widetilde U$ keeps the length of each real vector and is orthogonal. In the measurement of Part 2 the word $x$ has the probability $a_x^2 + b_x^2 = |a_x + \mathrm{i} b_x|^2$. The same holds for the sums over words, so also if we measure only some of the old qubits.
:::

A circuit with complex gates on $k$ qubits becomes a circuit with real gates on $k + 1$ qubits. All gates share the one new qubit. By @thm:bqpc-shi, which is stated, Hadamard gates and Toffoli gates approximate these real gates.

::: check chk:bqpc-link-unitary
1. The third Pauli gate is $Y = \begin{pmatrix} 0 & -\mathrm{i} \\ \mathrm{i} & 0 \end{pmatrix}$. Write down $\widetilde Y$.
2. Which vector $\lvert \widetilde \varphi \rangle$ belongs to $\lvert \varphi \rangle = \mathrm{i} \lvert \psi \rangle$? Does a measurement of the old qubits show the factor $\mathrm{i}$?
:::
