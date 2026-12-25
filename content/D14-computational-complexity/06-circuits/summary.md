---
title: Summary
---

- For $A \subseteq \{0, 1\}^*$ the following are equivalent: circuits of polynomial size decide $A$, and a machine decides $A$ in polynomial time with an advice word of polynomial length that depends only on $|x|$ (@thm:ckts-advice). The class of these sets is $\mathrm{P/poly}$.
- If $T(n) \geq n + 1$, then each set in $\mathrm{DTIME}(T)$ has circuits with $O(T \log T)$ gates (@thm:ckts-from-machines). $\mathrm{CVP}$ is P-complete (@thm:ckts-cvp).
- If $\mathrm{E}$ contains a set that needs more than $2^{\varepsilon n}$ gates for one $\varepsilon > 0$ and all large $n$, then $\mathrm{BPP} = \mathrm{P}$ (@thm:ckts-impagliazzo-wigderson, stated).
- For $n \geq 6$ more than half of all functions of $n$ variables need more than $2^n / (2n)$ gates (@thm:ckts-shannon). For $n \geq 1$ each one has a circuit with at most $13 \cdot 2^n / n$ gates (@prop:ckts-upper).
- $\mathrm{BPP} \subseteq \mathrm{P/poly}$ (@thm:ckts-adleman). If $\mathrm{NP} \subseteq \mathrm{P/poly}$, then $\mathrm{PH} = \Sigma_2^p$ (@thm:ckts-karp-lipton). If $\mathrm{EXP} \subseteq \mathrm{P/poly}$, then $\mathrm{EXP} = \Sigma_2^p$ (@thm:ckts-meyer).
- For each $k \geq 1$ some set in $\Sigma_2^p$ has no circuits with at most $c \, n^k + c$ gates, for any $c$ (@thm:ckts-kannan).
- $\mathrm{NC}^1 \subseteq \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{AC}^1 \subseteq \mathrm{NC}^2$ (@thm:ckts-nl-nc). If one P-complete set is in $\mathrm{NC}$, then $\mathrm{P} = \mathrm{NC}$ (@prop:ckts-p-complete).
- A circuit of depth $D$ without gates $\oplus$ and $\leftrightarrow$ has a branching program of width $5$ and length at most $4^D$ (@thm:ckts-barrington). Permutations in a solvable group do not give such a proof (@prop:ckts-solvable).

## Symbols

| Symbol | Meaning | Section |
| --- | --- | --- |
| $C(x)$ | the value of the output of the circuit $C$ for the word $x$ | @sec:ckts-classes |
| $u \oplus v$ | the gate that gives $1$ if exactly one of its two bits is $1$ | @sec:ckts-opening |
| $u \leftrightarrow v$ | the gate that gives $1$ if its two bits are equal | @sec:ckts-opening |
| $\mathrm{P/poly}$ | the sets that circuits of polynomial size decide | @sec:ckts-classes |
| $\mathrm{CVP}$ | the pairs of a circuit $C$ and a word $x$ with $C(x) = 1$ | @sec:ckts-machines |
| $G_n$ | the function of a generator that gives words of length $n$ | @sec:ckts-machines |
| $N(n, S)$ | the number of lists of $S$ gates for $n$ inputs | @sec:ckts-counting |
| $S_n$ | the largest size of a function of $n$ variables | @sec:ckts-counting |
| $L_k$ | Kannan's set for the exponent $k$ | @sec:ckts-kannan |
| $\mathrm{NC}^i$ | the sets with log-space uniform circuits of depth $O((\log n)^i)$ | @sec:ckts-depth |
| $\mathrm{NC}$ | the union of the classes $\mathrm{NC}^i$ for $i \geq 1$ | @sec:ckts-depth |
| $\mathrm{AC}^i$ | the sets with log-space uniform circuits of depth $O((\log n)^i)$, with gates $\wedge$ and $\vee$ with any number of nodes | @sec:ckts-depth |
| $M_j$ | the table of the pairs of configurations with a path of at most $2^j$ steps | @sec:ckts-depth |
| $(v_t, g_t, h_t)$ | an instruction of a branching program: apply $g_t$ if $v_t = 1$, and $h_t$ if $v_t = 0$ | @sec:ckts-barrington |
| $A_5$ | the group of the $60$ even permutations of five points | @sec:ckts-barrington |
