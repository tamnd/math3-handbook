---
title: What is known for small depth
---

This book proves no lower bound for the circuits of $\mathrm{SAT}$ that is larger than a constant times $n$. For weaker circuits there are strong lower bounds. This section states two of them. The volume on circuits and proofs (D24) proves them, and the volume on Boolean functions (D9) has the tools from Fourier analysis.

## Parity needs more than constant depth

In this section, $\mathrm{AC}^0$ and $\mathrm{NC}^1$ also stand for the classes without the condition of uniformity. So the lower bounds hold for every family of circuits.

Consider first a disjunction of conjunctions of inputs and negations. A conjunction that does not contain $x_i$ keeps its value if $x_i$ changes, but the parity changes. So each conjunction that is ever true contains all $n$ variables and is true for one $x$ only. The parity of $n \geq 1$ bits therefore needs $2^{n-1}$ conjunctions. More layers save much, but not enough.

::: theorem thm:ckts-parity (Parity is not in AC⁰) {lean="none: stated only; Mathlib has no Boolean circuits"}
Let $d \geq 2$, and allow gates $\neg$ and gates $\wedge$ and $\vee$ with any number of nodes. There is a constant $\varepsilon > 0$ such that for all large $n$ each circuit of depth $d$ for the parity of $n$ bits has more than $2^{\varepsilon n^{1/(d-1)}}$ gates. So the parity is not in $\mathrm{AC}^0$.
:::

M. Ajtai, and M. Furst, J. Saxe and M. Sipser, showed that polynomial size is not possible [@ajtai1983; @furstsaxesipser1984]. The bound of the theorem is due to J. Håstad [@hastad1986]. The idea is to fix most inputs at random. Then with high probability the two lowest layers become so simple that one can exchange $\wedge$ and $\vee$ and join two layers. After $d - 2$ rounds nearly nothing is left of the circuit, but the parity of the remaining inputs is still a parity.

Since the parity is in $\mathrm{NC}^1$, we have $\mathrm{AC}^0 \neq \mathrm{NC}^1$. For depth $3$ the bound of the theorem is $2^{\varepsilon \sqrt n}$. In a manuscript of 23 September 2026, not refereed on 25 December 2026, OpenAI claims a set in $\mathrm{P}$ with a larger bound [@openai2026ao]. A disjunction of conjunctions of disjunctions for this set is said to need more than $2^{c \sqrt n}$ gates, for each constant $c$ and all large $n$.

## Circuits without negations

A function is *monotone* if a change of an input from $0$ to $1$ never changes the value from $1$ to $0$. Circuits whose gates are only $\wedge$ and $\vee$ compute exactly the monotone functions. The question "does this graph have a clique with $k$ vertices" is monotone in the edges.

::: theorem thm:ckts-clique (Razborov) {lean="none: stated only; Mathlib has no Boolean circuits"}
There are numbers $k(n)$ and a constant $c > 0$ with the following property. Let $n$ be large, and let a circuit with gates $\wedge$ and $\vee$ only decide if a graph with $n$ vertices has a clique with $k(n)$ vertices. Then it has more than $n^{c \log n}$ gates.
:::

A. A. Razborov proved this in 1985 [@razborov1985]. If the same were true for circuits with negations, then $\mathrm{P} \neq \mathrm{NP}$ would follow. But negations help. Razborov's method also gives a lower bound larger than each polynomial for perfect matchings in bipartite graphs, and this problem has an algorithm with polynomial time [@razborov1985a]. So the theorem cannot be carried over to all circuits.

## The whole picture

@fig:ckts-classes shows the classes of this chapter:
$$ \mathrm{AC}^0 \subseteq \mathrm{NC}^1 \subseteq \mathrm{L} \subseteq \mathrm{NL} \subseteq \mathrm{AC}^1 \subseteq \mathrm{NC}^2 \subseteq \mathrm{NC} \subseteq \mathrm{P} \subseteq \mathrm{BPP} \subseteq \mathrm{P/poly} . $$ {#eq:ckts-chain}
All classes but the last one are the uniform ones here. The first inclusion is strict by @thm:ckts-parity. The last one is strict because of the undecidable sets in $\mathrm{P/poly}$ (@prop:ckts-tally). For none of the inclusions from $\mathrm{NC}^1$ to $\mathrm{BPP}$ does this book decide if it is strict.

::: figure fig:ckts-classes {fig=d14-ckts-classes width=0.95}
The chain @eq:ckts-chain. The two signs $\neq$ mark the inclusions that are strict by @thm:ckts-parity and @prop:ckts-tally.
:::

::: check chk:ckts-small-depth
1. Give a circuit of depth $2$ for the parity of $3$ bits, with negations of the inputs for free. How many conjunctions does it have?
2. Show that a circuit whose gates are only $\wedge$ and $\vee$ computes a monotone function.
3. Which inclusion of @eq:ckts-chain would be strict if $\mathrm{CVP} \notin \mathrm{NC}$?
:::
