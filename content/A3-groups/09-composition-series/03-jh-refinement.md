---
title: Refinements
---

The proof of @thm:jh-jordan-holder uses induction on $|G|$, so it needs a finite group. Otto Schreier found a proof that compares any two subnormal series, not only composition series, and works in every group. It puts more terms into both series until they have the same factors.

::: definition def:jh-refinement (Refinement)
A **refinement** of a subnormal series is a subnormal series that contains all the terms of the first one, in the same order, and possibly more terms between them.
:::

::: lean def:jh-refinement
:::

The series $\mathbb{Z}/12 \supseteq \langle 2 \rangle \supseteq \langle 4 \rangle \supseteq \{0\}$ is a refinement of $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$. A refinement may repeat a term, and then it has a trivial factor. Every series is a refinement of itself.

## The Zassenhaus lemma

The tool for comparing two series is a lemma about four subgroups. For subgroups $H$ and $N$ of a group with $N$ normal, $HN = \{hn : h \in H, n \in N\}$ is a subgroup (@thm:hom-second-isomorphism). In the lemma, $A^*$ is normal in $A$, and $A \cap B$ and $A \cap B^*$ are subgroups of $A$. So $A^*(A \cap B)$ and $A^*(A \cap B^*)$ are subgroups of $A$, and in the same way $B^*(A \cap B)$ and $B^*(A^* \cap B)$ are subgroups of $B$.

::: lemma lem:jh-zassenhaus (Zassenhaus lemma)
Let $A$ and $B$ be subgroups of a group $G$, and let $A^*$ be a normal subgroup of $A$ and $B^*$ a normal subgroup of $B$. Then $A^*(A \cap B^*)$ is normal in $A^*(A \cap B)$, $B^*(A^* \cap B)$ is normal in $B^*(A \cap B)$, and
$$ \frac{A^*(A \cap B)}{A^*(A \cap B^*)} \cong \frac{B^*(A \cap B)}{B^*(A^* \cap B)} . $$
:::

::: proof
Put $C = A \cap B$ and $D = (A^* \cap B)(A \cap B^*)$. For $c \in C$ and $x \in A \cap B^*$ we have $c x c^{-1} \in A$, and $c x c^{-1} \in B^*$ since $B^*$ is normal in $B$. So $A \cap B^*$ is normal in $C$. In the same way $A^* \cap B$ is normal in $C$, so $D$ is a subgroup of $C$, and it is normal in $C$ as a product of two normal subgroups.

Define $f : A^* C \to C/D$ by $f(ac) = cD$ for $a \in A^*$ and $c \in C$. If $ac = a'c'$, then $a'^{-1} a = c' c^{-1}$ lies in $A^* \cap C = A^* \cap B$, which is part of $D$. So $c'D = cD$, and $f$ is well defined. For two elements $ac$ and $a'c'$,
$$ (ac)(a'c') = \bigl(a \cdot c a' c^{-1}\bigr) \cdot c c' , $$
and $c a' c^{-1} \in A^*$ since $c \in A$ and $A^*$ is normal in $A$. So $f((ac)(a'c')) = cc'D = f(ac) f(a'c')$, and $f$ is a homomorphism onto $C/D$.

The kernel of $f$ is the set of the $ac$ with $c \in D$. Write such a $c$ as $c = uv$ with $u \in A^* \cap B$ and $v \in A \cap B^*$. Then $ac = (au)v$ lies in $A^*(A \cap B^*)$. Conversely, an element $av$ with $a \in A^*$ and $v \in A \cap B^*$ has $f(av) = vD = D$, since $v \in D$. So the kernel is $A^*(A \cap B^*)$, which is therefore normal in $A^*C$, and the first isomorphism theorem (@thm:hom-first-isomorphism) gives
$$ A^*(A \cap B) / A^*(A \cap B^*) \cong (A \cap B)/D . $$
The subgroup $D$ does not change when we exchange $A$ with $B$ and $A^*$ with $B^*$. So the same argument gives $B^*(A \cap B)/B^*(A^* \cap B) \cong (A \cap B)/D$, and the two quotients are isomorphic.
:::

The picture of @fig:jh-butterfly gives the lemma its other name, the butterfly lemma. The proof shows that the two wings are isomorphic to the body $(A \cap B)/D$.

::: figure fig:jh-butterfly {fig=a3-jh-butterfly width=0.75}
The subgroups of the Zassenhaus lemma, each joined by a line to the larger subgroups next to it, with $D = (A^* \cap B)(A \cap B^*)$. The three thick lines are the left wing, the body and the right wing of the butterfly. Their three factor groups are isomorphic.
:::

## Schreier's theorem

::: theorem thm:jh-schreier (Schreier refinement theorem)
Any two subnormal series of a group have equivalent refinements.
:::

::: proof
Let $G = H_0 \supseteq \dots \supseteq H_m = \{e\}$ and $G = K_0 \supseteq \dots \supseteq K_n = \{e\}$ be subnormal series. For $0 \leq i < m$ and $0 \leq j \leq n$, and for $0 \leq j < n$ and $0 \leq i \leq m$, put
$$ H_{i,j} = H_{i+1} (H_i \cap K_j), \qquad K_{j,i} = K_{j+1} (K_j \cap H_i) . $$
Then $H_{i,0} = H_{i+1} H_i = H_i$ and $H_{i,n} = H_{i+1}$, and the $H_{i,j}$ decrease as $j$ grows. Apply @lem:jh-zassenhaus with $A = H_i$, $A^* = H_{i+1}$, $B = K_j$ and $B^* = K_{j+1}$. It says that $H_{i,j+1}$ is normal in $H_{i,j}$, that $K_{j,i+1}$ is normal in $K_{j,i}$, and that
$$ H_{i,j} / H_{i,j+1} \cong K_{j,i} / K_{j,i+1} . $$ {#eq:jh-schreier-match}
So the chain
$$ G = H_{0,0} \supseteq H_{0,1} \supseteq \dots \supseteq H_{0,n} = H_{1,0} \supseteq H_{1,1} \supseteq \dots \supseteq H_{m-1,n} = \{e\} $$
is a refinement of the first series of length $mn$. In the same way the $K_{j,i}$ give a refinement of the second series of length $nm$. By @eq:jh-schreier-match the factor of the first refinement in place $(i, j)$ is isomorphic to the factor of the second in place $(j, i)$. So the two refinements are equivalent.
:::

::: example ex:jh-schreier-z60 (Two series of $\mathbb{Z}/60$)
Take the series of orders $60, 10, 1$ and $60, 15, 3, 1$ of @fig:jh-refinement-grid. In $\mathbb{Z}/60$ the sum of the subgroups of orders $a$ and $b$ has order $\operatorname{lcm}(a, b)$, and their intersection has order $\gcd(a, b)$. Reading the orders of the terms $H_{i,j}$ row by row gives the refinement
$$ 60, \ 30, \ 30, \ 10, \ 5, \ 1, \ 1 $$
of the first series, with the factors $\mathbb{Z}/2, \{0\}, \mathbb{Z}/3, \mathbb{Z}/2, \mathbb{Z}/5, \{0\}$. The terms $K_{j,i}$ have the orders $60, 30, 15, 15, 3, 1, 1$, with the factors $\mathbb{Z}/2, \mathbb{Z}/2, \{0\}, \mathbb{Z}/5, \mathbb{Z}/3, \{0\}$. These are the same six factors, matched cell by cell in the grid.
:::

::: figure fig:jh-refinement-grid {fig=a3-jh-refinement-grid width=0.9}
Schreier's construction for the series $\mathbb{Z}/60 \supseteq \langle 6 \rangle \supseteq \{0\}$ and $\mathbb{Z}/60 \supseteq \langle 4 \rangle \supseteq \langle 20 \rangle \supseteq \{0\}$. The rows are the steps of the first series, the columns the steps of the second. The cell in row $i$ and column $j$ holds the factor $H_{i,j}/H_{i,j+1}$, which is isomorphic to $K_{j,i}/K_{j,i+1}$. The pale cells are trivial factors.
:::

## Jordan-Hölder for every group

::: corollary cor:jh-any-group (Jordan-Hölder for any group)
If a group $G$ has a composition series, then any two composition series of $G$ are equivalent.
:::

::: proof
Let $G_i$ be the terms of a composition series, and take a refinement of it. The term $M$ right after $G_i$ in the refinement is normal in $G_i$ and contains $G_{i+1}$. By @lem:jh-maximal-simple it is $G_i$ or $G_{i+1}$. Going on along the refinement, we see that every new term is equal to some $G_i$. So the nontrivial factors of the refinement are the factors of the composition series, and the others are trivial. By @thm:jh-schreier two composition series of $G$ have equivalent refinements. In the matching, a trivial factor goes to a trivial factor. Remove the trivial factors on both sides; what remains matches the factors of the two composition series.
:::

Some groups have no composition series at all.

::: proposition prop:jh-z-no-series (The integers)
The group $\mathbb{Z}$ has no composition series.
:::

::: proof
Suppose $\mathbb{Z} = G_0 \supseteq \dots \supseteq G_n = \{0\}$ is one. Then $n \geq 1$ since $\mathbb{Z} \neq \{0\}$, and the last factor $G_{n-1}/\{0\} \cong G_{n-1}$ is simple. By @thm:cos-subgroups-of-z, $G_{n-1} = m\mathbb{Z}$ for some $m \geq 1$, and $2m\mathbb{Z}$ is a normal subgroup of $m\mathbb{Z}$ other than $\{0\}$ and $m\mathbb{Z}$. So $G_{n-1}$ is not simple, a contradiction.
:::

The group $\mathbb{Z}$ has many subnormal series, such as $\mathbb{Z} \supseteq 4\mathbb{Z} \supseteq \{0\}$, with the factors $\mathbb{Z}/4$ and $4\mathbb{Z} \cong \mathbb{Z}$. Any refinement of it still ends in a step $m\mathbb{Z} \supseteq \{0\}$ with an infinite factor.

::: check chk:jh-refinement
1. Carry out Schreier's construction for $\mathbb{Z}/12 \supseteq \langle 4 \rangle \supseteq \{0\}$ and $\mathbb{Z}/12 \supseteq \langle 6 \rangle \supseteq \{0\}$, and match the factors.
2. Show that $\mathbb{Q}$ under addition has no composition series.
3. Take $A^* = \{e\}$, $B = G$ and $B^* = N$, a normal subgroup of $G$, in @lem:jh-zassenhaus. Show that the lemma gives the second isomorphism theorem.
:::
