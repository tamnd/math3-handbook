---
title: Sums over paths
---

How much can a classical machine say about a quantum circuit? The vector of the amplitudes is too long to write down. But each amplitude is a sum over paths, and one path is short.

## The paths of a circuit

Take a circuit $Q$ of Hadamard gates and Toffoli gates that starts with the word $z_0$. Let $h$ be the number of its Hadamard gates. A word $y \in \{0, 1\}^h$ gives a *path*, that is, a sequence of words. It begins with $z_0$ and the sign $+1$, and it follows the gates.

- A Toffoli gate permutes the words, and the path goes from $z$ to the image of $z$.
- At the Hadamard gate number $i$ let $a$ be the letter of the current word at the qubit of the gate. The path replaces $a$ by $y_i$, and it multiplies the sign by $(-1)^{a y_i}$.

Let $e(y)$ be the last word of the path, and let $\sigma(y) \in \{1, -1\}$ be its sign. A machine finds both from $y$ and $Q$ in polynomial time.

::: lemma lem:bqpc-paths (Amplitudes are sums over paths) {lean="none: Mathlib has no quantum circuits"}
At the end of $Q$ the word $z$ has the amplitude
$$ 2^{-h/2} \sum_{y : \, e(y) = z} \sigma(y) . $$
Let $q$ be a qubit. Among the pairs $(y, y')$ of words with the same end $e(y) = e(y')$, for which the letter of this end at $q$ is $1$, let $E$ be the number of pairs with $\sigma(y) = \sigma(y')$ and $O$ the number of pairs with $\sigma(y) \neq \sigma(y')$. A measurement of $q$ at the end gives $1$ with the probability
$$ 2^{-h} (E - O) . $$ {#eq:bqpc-pairs}
:::

::: proof
We use induction over the number of gates. With no gate there is one path, the empty word $y$, with the end $z_0$ and the sign $1$. A Toffoli gate moves the amplitudes and the ends in the same way. A Hadamard gate sends a word with the letter $a$ to the two words with the letters $b = 0$ and $b = 1$, with the factor $\frac{1}{\sqrt2} (-1)^{ab}$. This is the rule for the paths with one further letter $b$ in $y$. The map is linear, so the first formula follows.

The square of the sum in the first formula is $\sum \sigma(y) \sigma(y')$ over all pairs with $e(y) = e(y') = z$. A pair adds $1$ if the signs are equal, and $-1$ if not. We take the sum over all $z$ with the letter $1$ at $q$.
:::

The pairs come from the square. In a machine with coins one path accepts. Here two paths must meet, and each path meets itself.

::: example ex:bqpc-eight-paths (Eight paths)
Start with $\lvert 000 \rangle$. Apply $H$ to the first qubit, $H$ to the second qubit, a Toffoli gate that flips the third qubit if the first two are $1$, and $H$ to the first qubit again. A path has the letters $y_1, y_2, y_3$. Its end is the word with the letters $y_3$, $y_2$ and $y_1 y_2$, and its sign is $(-1)^{y_1 y_3}$. @fig:bqpc-sum shows the eight paths. The amplitudes are $\frac{1}{\sqrt8}$ times
$$ 000 : 2 , \qquad 100 : 1 - 1 = 0 , \qquad 010 : 1 , \qquad 011 : 1 , \qquad 110 : 1 , \qquad 111 : -1 . $$
Now measure the first qubit. The two paths to $100$ give two pairs with equal signs and two pairs with different signs. The paths to $110$ and to $111$ give one pair each. So $E = 4$, $O = 2$, and the result is $1$ with probability $\frac18 (4 - 2) = \frac14$.
:::

::: figure fig:bqpc-sum {fig=d14-bqpc-sum width=1}
The paths of @ex:bqpc-eight-paths. Each Hadamard gate splits a path in two. At the last gate a dashed line has the factor $-1$. The two paths to $100$ cancel.
:::

## BQP is in PP

The number $E - O$ is a difference of two counts. A machine that accepts with a majority of its coins can compare such a difference with a threshold: it gives the pairs of $E$ more accepting coins than usual, and the pairs of $O$ fewer.

::: theorem thm:bqpc-pp (Adleman, DeMarrais and Huang) {lean="none: Mathlib has no classes defined by time and no quantum circuits"}
$\mathrm{BQP} \subseteq \mathrm{PP}$. So $\mathrm{BQP} \subseteq \mathrm{PSPACE}$.
:::

::: proof
Let $A \in \mathrm{BQP}$ with the circuits $Q_n$. On an input $x$ of length $n$ the machine $M$ writes $Q_n$. If $Q_n$ has no Hadamard gate, $M$ adds one, on a further qubit. This does not change the output qubit. So $h \geq 1$. Now $M$ tosses $2h + 2$ coins and reads them as two words $y, y' \in \{0, 1\}^h$ and two letters $c$ and $d$.

*The case $d = 0$.* The machine follows the paths $y$ and $y'$ from the start word $x \, 0^w \, 11$. If $e(y) = e(y')$ and the output letter of this word is $1$, then $M$ accepts for equal signs and rejects for different signs. For all other pairs $M$ accepts exactly if $c = 1$. So a pair of $E$ has two accepting values of $c$, a pair of $O$ has none, and each other pair has one. The number of accepted words $(y, y', c)$ is
$$ 2 E + (4^h - E - O) = 4^h + (E - O) . $$

*The case $d = 1$.* Of the $2 \cdot 4^h$ words $(y, y', c)$ the machine accepts exactly $4^h - 2^{h-1}$. For this it reads $y y'$ as a binary number, and it accepts if $c = 0$ and this number is at least $2^{h-1}$. Here we need $h \geq 1$.

*Together.* Of the $4 \cdot 4^h$ words, $M$ accepts $2 \cdot 4^h + (E - O) - 2^{h-1}$. This is more than half of them exactly if $E - O > 2^{h-1}$. By @eq:bqpc-pairs this means $\Pr[Q_n(x) = 1] > \frac12$. If $x \in A$, the probability is at least $\frac23$, and if $x \notin A$, it is at most $\frac13$. So $x \in A$ exactly if $M$ accepts with a probability above $\frac12$, and $A \in \mathrm{PP}$. The second sentence follows from $\mathrm{PP} \subseteq \mathrm{PSPACE}$ (@prop:bppr-pp).
:::

L. Adleman, J. DeMarrais and M.-D. Huang published this bound in 1997 [@adlemandemarrais1997]. The proof uses less than the definition of $\mathrm{BQP}$ gives. It needs only that the probability lies above $\frac12$ for $x \in A$ and not above $\frac12$ for $x \notin A$. For such circuits without a gap the theorem is an equality (@exr:bqpc-threshold).

The bound also holds for each oracle. If a gate permutes the words, a path passes through it as through a Toffoli gate, and $M$ can ask the oracle for the image. We return to this at the end of the next section.

What does the bound say about $\mathrm{NP}$ and $\mathrm{PH}$? The class $\mathrm{PP}$ contains $\mathrm{NP}$, and by Toda's theorem (@thm:shrp-toda, @exr:shrp-pp-oracle) $\mathrm{PH} \subseteq \mathrm{P}^{\mathrm{PP}}$. So the theorem gives no relation between $\mathrm{BQP}$ and $\mathrm{NP}$: both lie in $\mathrm{PP}$. The next sections compare the classes with oracles.

::: check chk:bqpc-simulation
1. In @ex:bqpc-eight-paths measure the third qubit. What are $E$ and $O$, and what is the probability of the result $1$?
2. A circuit has no Hadamard gate, and the output letter at the end is $1$. What are $h$, $E$ and $O$ before and after the proof of @thm:bqpc-pp adds a gate?
3. Where does the proof of @thm:bqpc-pp use the numbers $\frac23$ and $\frac13$?
:::
