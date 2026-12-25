---
title: Entropy as a function of a set
---

Let $X_1, \ldots, X_n$ be random variables with values in finite alphabets. We write $[n] = \{1, \ldots, n\}$. For a set $S \subseteq [n]$ let $X_S$ be the list of the variables $X_i$ with $i \in S$, in increasing order of the index. So $X_{\{1, 3\}} = (X_1, X_3)$ and $X_{[n]} = X^n$. For the empty set, $X_\emptyset$ is a constant: it has one value, the empty list.

Every set $S$ now has a number $H(X_S)$. For $n$ variables these are $2^n$ numbers, and this chapter asks which relations hold between them.

::: example ex:shea-table (Three bits)
Let $(X_1, X_2, X_3)$ be one of the four words $000$, $001$, $011$ and $111$, each with the chance $\frac14$. Then $X_2$ is a fair bit. The bits $X_1$ and $X_3$ have the chances $\frac14$ and $\frac34$ of the value 1. The pairs have three values with the chances $\frac12, \frac14, \frac14$ in some order. So the entropies are

| $S$ | $\emptyset$ | $\{1\}$ | $\{2\}$ | $\{3\}$ | $\{1, 2\}$ | $\{1, 3\}$ | $\{2, 3\}$ | $\{1, 2, 3\}$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $H(X_S)$ | 0 | 0.811 | 1 | 0.811 | 1.5 | 1.5 | 1.5 | 2 |

A larger set has a larger entropy. Also, the pairs $\{1, 2\}$ and $\{1, 3\}$ have $1.5 + 1.5 = 3$ together. Their union and their intersection have $2 + 0.811 = 2.811$, which is less.
:::

The last line of the example is a general law.

::: theorem thm:shea-submodular (Submodularity of entropy) {lean="none: not in Mathlib"}
Let $X_1, \ldots, X_n$ have values in finite alphabets, and let $S, T \subseteq [n]$.

1. $H(X_\emptyset) = 0$, and $H(X_S) \le H(X_T)$ if $S \subseteq T$.
2. $H(X_S) + H(X_T) \ge H(X_{S \cup T}) + H(X_{S \cap T})$.
3. The left side of part 2 minus the right side is $H(X_{S \setminus T} \mid X_{S \cap T}) - H(X_{S \setminus T} \mid X_T)$.
:::

Part 2 is the **submodularity of entropy**. @fig:shea-lattice shows it for the table above.

::: proof
*Part 1.* A constant has entropy 0. If $S \subseteq T$, then $X_S$ is a function of $X_T$, and @prop:entr-functions gives $H(X_S) \le H(X_T)$.

*Part 3.* The list $X_S$ and the pair $(X_{S \cap T}, X_{S \setminus T})$ determine each other, so they have the same entropy. The same holds for $X_{S \cup T}$ and the pair $(X_T, X_{S \setminus T})$. The chain rule (@thm:entr-chain-rule) gives
$$ H(X_S) = H(X_{S \cap T}) + H(X_{S \setminus T} \mid X_{S \cap T}) , \qquad H(X_{S \cup T}) = H(X_T) + H(X_{S \setminus T} \mid X_T) . $$
Subtract the second equation from the first one, and bring $H(X_T)$ and $H(X_{S \cap T})$ to the other side.

*Part 2.* The set $S \cap T$ is a part of $T$, so $X_T$ is the pair $(X_{S \cap T}, X_{T \setminus S})$. By part 2 of @thm:entr-conditioning the longer condition gives the smaller entropy. So the difference in part 3 is at least 0.
:::

::: figure fig:shea-lattice {fig=p5-shea-lattice width=0.8}
The sets $S = \{1, 2\}$ and $T = \{1, 3\}$ with their union and their intersection, and the entropies of @ex:shea-table. The two sets in the middle row have the sum 3. The top and the bottom have the sum 2.811.
:::

Three cases show what the theorem contains.

- If $S \subseteq T$, then $S \setminus T$ is empty. Both terms in part 3 are the entropy of a constant, and part 2 is the equation $H(X_S) + H(X_T) = H(X_T) + H(X_S)$. The case $S = T$ belongs here.
- If $S \cap T = \emptyset$, the condition $X_{S \cap T}$ is a constant and changes nothing. Part 2 is subadditivity, $H(X_S) + H(X_T) \ge H(X_S, X_T)$.
- If $S = K \cup \{i\}$ and $T = K \cup \{j\}$ with $i \ne j$ outside $K$, part 3 is $H(X_i \mid X_K) - H(X_i \mid X_K, X_j)$. The new variable $X_i$ adds no more to a larger set than to a smaller one.

The difference in part 3 has a name in Section 2.3. It is the conditional information $I(X_{S \setminus T}; X_{T \setminus S} \mid X_{S \cap T})$, by @eq:mutu-conditional-forms. So equality holds in part 2 exactly if $X_{S \setminus T}$ and $X_{T \setminus S}$ are independent given each value of $X_{S \cap T}$ that has a positive chance. In @ex:shea-table the pairs $\{1, 2\}$ and $\{2, 3\}$ give $1.5 + 1.5 = 2 + 1$. Here $X_1$ and $X_3$ are independent given $X_2$, because one of them is then sure.

## Shannon's inequalities

Take part 1 and part 2 for all sets $S$ and $T$, multiply them by nonnegative numbers and add them. We call each inequality that arises in this way one of *Shannon's inequalities*. For three variables one example is
$$ H(X_1, X_2) + H(X_1, X_3) + H(X_2, X_3) \ge 2 H(X_1, X_2, X_3) , $$
the inequality @eq:shea-three of the opening. To get it, use part 2 for $\{1, 2\}$ and $\{1, 3\}$, and then for $\{1\}$ and $\{2, 3\}$:
$$ H(X_{12}) + H(X_{13}) \ge H(X_{123}) + H(X_1) , \qquad H(X_1) + H(X_{23}) \ge H(X_{123}) . $$
Add the two lines and cancel $H(X_1)$. Here $X_{12}$ is short for $X_{\{1, 2\}}$.

Are there true inequalities that do not arise in this way? @sec:shea-beyond gives the answer. Until then we need nothing else.

::: pitfall pit:shea-supermodular (With the rest as a condition the inequality turns)
Submodularity says that a new variable adds no more to a larger set than to a smaller one. A condition that involves the *rest* of the variables behaves in the opposite way. For two bits $X_1 = X_2$ with $H(X_1) = 1$ we have $H(X_1 \mid X_2) = 0$ and $H(X_2 \mid X_1) = 0$, but $H(X_1, X_2) = 1$. So $S \mapsto H(X_S \mid X_{[n] \setminus S})$ is not subadditive. It equals $H(X_{[n]}) - H(X_{[n] \setminus S})$, and for this function all signs in part 2 turn.
:::

::: check chk:shea-submodular
1. Let $X_1$ and $X_2$ be independent fair bits and $X_3 = X_1 + X_2$ modulo 2. List the eight numbers $H(X_S)$. For which $S$ and $T$ is the difference in part 2 equal to 1?
2. Show with part 2 that $H(X_1, X_2, X_3) + H(X_2) \le H(X_1, X_2) + H(X_2, X_3)$.
3. Can $H(X_S) = H(X_T)$ hold for $S \subseteq T$ with $S \ne T$?
:::
