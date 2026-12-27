---
title: Summary
---

- A state of $m$ qubits is a vector of length $1$ with a real amplitude for each word of length $m$. A measurement gives a word with the square of its amplitude as probability. Paths to the same word add their signs, and they can cancel.
- Let one fixed orthogonal map copy $\lvert \psi \rangle$ and $\lvert \varphi \rangle$, also with further qubits. Then $\lvert \psi \rangle = \pm \lvert \varphi \rangle$, or the two states are orthogonal (@prop:bqpc-no-cloning).
- A Boolean circuit with $s$ gates and $l$ outputs becomes a circuit of at most $8s + l$ Toffoli gates that adds the outputs to $l$ qubits and clears its work qubits (@lem:bqpc-reversible). A machine writes such circuits for each set in $\mathrm{P}$ (@thm:bqpc-classical).
- $\mathrm{BPP} \subseteq \mathrm{BQP}$ (@thm:bqpc-bpp). The error in the definition of $\mathrm{BQP}$ can be made at most $2^{-q(n)}$ for each polynomial $q$ (@prop:bqpc-amplify).
- The errors of orthogonal gates add up in the norm. If two states differ by at most $\varepsilon$, the probabilities of a set of results differ by at most $2 \varepsilon$ (@lem:bqpc-errors).
- With $h$ Hadamard gates the probability of the result $1$ is $2^{-h} (E - O)$, where $E$ and $O$ count pairs of paths (@lem:bqpc-paths). So $\mathrm{BQP} \subseteq \mathrm{PP} \subseteq \mathrm{PSPACE}$ (@thm:bqpc-pp).
- Simon's algorithm finds the hidden word of a function on $\{0, 1\}^n$ with $n + 2$ questions and with probability more than $\frac34$. A randomized algorithm that decides if this word is $0^n$, with probability at least $\frac23$ for each function, needs $q$ questions with $q (q - 1) \geq \frac23 (2^n - 1)$ (@thm:bqpc-simon). There is an oracle $A$ with $\mathrm{BQP}^A \not\subseteq \mathrm{BPP}^A$ (@cor:bqpc-simon-oracle).
- A circuit that decides with error at most $\frac13$ if one of $N$ places is marked or none, for each single mark, needs at least $\frac{1}{12} \sqrt N$ questions (@thm:bqpc-bbbv). There is an oracle $A$ with $\mathrm{NP}^A \not\subseteq \mathrm{BQP}^A$ (@cor:bqpc-np-oracle).
- A circuit with one question to $f$ and one to $g$ gives the result $0$ with probability $\frac12 (1 + \Phi(f, g))$ (@prop:bqpc-forrelation).
- Stated without proof: Hadamard and Toffoli gates approximate each real gate (@thm:bqpc-shi), $\mathrm{FACTOR} \in \mathrm{BQP}$ (@thm:bqpc-shor), and there is an oracle $A$ with $\mathrm{BQP}^A \not\subseteq \mathrm{PH}^A$ (@thm:bqpc-raz-tal).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $\lvert \psi \rangle$ | a state of some qubits | @sec:bqpc-qubits |
| $\lvert x \rangle$ | the basis state of the word $x$ | @sec:bqpc-qubits |
| $\lvert \psi \rangle \cdot \lvert \varphi \rangle$ | the scalar product of two states | @sec:bqpc-qubits |
| $\lvert \psi \rangle \lvert \varphi \rangle$ | the product of two states | @sec:bqpc-qubits |
| $H$ | the Hadamard gate | @sec:bqpc-circuits |
| $X$ | the Pauli gate that flips a letter | @sec:bqpc-circuits |
| $Z$ | the Pauli gate that changes the sign for the letter $1$ | @sec:bqpc-circuits |
| $x \oplus y$ | the sum of two words modulo $2$ in each place | @sec:bqpc-circuits |
| $\mathrm{BQP}$ | the sets that quantum circuits of polynomial size decide with an error of at most $\frac13$ | @sec:bqpc-class |
| $\lVert M \rVert$ | the largest length of $M v$ for vectors $v$ of length $1$ | @sec:bqpc-class |
| $E$ | the number of pairs of paths with the same end and equal signs | @sec:bqpc-simulation |
| $O$ | the number of pairs of paths with the same end and different signs | @sec:bqpc-simulation |
| $x \cdot y$ | for words, $x_1 y_1 + \dots + x_n y_n$ modulo $2$ | @sec:bqpc-simon |
| $V_s$ | the space of the words $y$ with $s \cdot y = 0$ | @sec:bqpc-simon |
| $\mathrm{BQP}^A$ | the class $\mathrm{BQP}$ for circuits with questions to $A$ | @sec:bqpc-simon |
| $\Phi(f, g)$ | the forrelation of $f$ and $g$ | @sec:bqpc-beyond |
