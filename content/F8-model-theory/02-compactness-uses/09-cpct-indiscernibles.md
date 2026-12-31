---
title: Sequences that look the same everywhere
---

Take rational numbers $a_0 < a_1 < a_2 < \cdots$. No formula in the language $\{<\}$ sees a difference between the pair $(a_0, a_1)$ and the pair $(a_5, a_{70})$. The theorem of Ramsey finds such sequences near each infinite sequence.

## Definition and examples

::: definition def:cpct-indiscernible (Indiscernible sequence)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure, $A \subseteq M$ and $I$ a linear order. Let $(a_i)_{i \in I}$ be a family of elements of $M$, or of tuples in $M$ of one fixed length. It is an **indiscernible sequence** over $A$ if
$$ \mathfrak{M} \models \varphi(a_{i_1}, \dots, a_{i_n}) \iff \mathfrak{M} \models \varphi(a_{j_1}, \dots, a_{j_n}) $$
for all $n$, all $\mathcal{L}(A)$-formulas $\varphi(x_1, \dots, x_n)$, and all $i_1 < \dots < i_n$ and $j_1 < \dots < j_n$ in $I$. Without "over $A$" we mean $A = \emptyset$.
:::

::: lean def:cpct-indiscernible
:::

The formula $x_1 = x_2$ shows that the members are all equal or all different. A constant sequence is indiscernible, but not interesting. The definition compares only tuples in increasing order. If the equivalence holds for all tuples of different indices, we say that the sequence is *indiscernible in each order*.

::: example ex:cpct-indiscernibles (Three examples and one failure)

1. Each increasing sequence in $(\mathbb{Q}, <)$ is indiscernible. By @thm:dfn-dlo-qe a formula is equivalent to one without quantifiers, and this one sees only the order of the entries. The sequence is not indiscernible in each order, because of the formula $x_1 < x_2$.
2. Let $V$ be a vector space over a field $K$, with one function symbol for each scalar. Each sequence $(b_i)$ of different elements of a basis is indiscernible in each order. If $(i_1, \dots, i_n)$ and $(j_1, \dots, j_n)$ are tuples of different indices, some permutation of the basis takes $b_{i_s}$ to $b_{j_s}$ for each $s$. It extends to a linear bijection (@thm:fld-free-on-basis). This is an automorphism of the structure, so it keeps the truth of each formula.
3. Let $(t_i)$ be different complex numbers that are together algebraically independent over $\mathbb{Q}$. In the field $\mathbb{C}$ they are indiscernible in each order. They belong to a transcendence basis $B$ (@thm:aclo-degree-invariant). A permutation of $B$ gives an automorphism of $\mathbb{Q}(B)$, and this extends to an automorphism of $\mathbb{C}$ (@thm:aclo-uniqueness).
4. In $(\mathbb{Z}, <)$ no infinite indiscernible sequence has different members. Let $a_0, a_1, a_2$ be members in the order of $I$. If exactly $d$ integers lie strictly between $a_0$ and $a_1$, then a formula says this, so the same is true for $a_1, a_2$ and for $a_0, a_2$. But three different integers cannot have equal distances.
:::

## The theorem

The last example shows that we must go to an elementary extension.

::: theorem thm:cpct-indiscernibles (Indiscernible sequences exist)
Let $\mathfrak{M}$ be an $\mathcal{L}$-structure, $A \subseteq M$, $(b_n)_{n \in \mathbb{N}}$ a sequence in $M$, and $I$ a linear order. Then there are an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$ and a sequence $(a_i)_{i \in I}$ in $N$ that is indiscernible over $A$, with the following property. If an $\mathcal{L}(A)$-formula $\varphi$ is true in $\mathfrak{M}$ of $(b_{m_1}, \dots, b_{m_n})$ for all $m_1 < \dots < m_n$, then it is true in $\mathfrak{N}$ of $(a_{i_1}, \dots, a_{i_n})$ for all $i_1 < \dots < i_n$ in $I$.
:::

::: lean thm:cpct-indiscernibles
:::

In particular, if the $b_n$ are different, then so are the $a_i$.

::: proof
*Step 1, the new symbols.* Take the names of the elements of $M$ and a new constant $d_i$ for each $i \in I$.

*Step 2, the sentences.* Let $\Sigma$ be the union of three sets:

1. the elementary diagram $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{M})$;
2. all $\varphi(d_{i_1}, \dots, d_{i_n})$ with $i_1 < \dots < i_n$, for the $\mathcal{L}(A)$-formulas $\varphi$ that are true of all increasing tuples from $(b_n)$;
3. all $\varphi(d_{i_1}, \dots, d_{i_n}) \leftrightarrow \varphi(d_{j_1}, \dots, d_{j_n})$ with $i_1 < \dots < i_n$, $j_1 < \dots < j_n$ and an $\mathcal{L}(A)$-formula $\varphi$.

*Step 3, a finite part.* It contains finitely many constants $d_i$, with the indices $i_1 < \dots < i_q$. Let $\varphi_1, \dots, \varphi_p$ be the formulas in its sentences of the third kind, and let $\varphi_s$ have $n_s$ variables.

*Step 4, a model of the finite part.* Let $k \geq 1$ be at least as large as each $n_s$. Color a set $\{m_1 < \dots < m_k\}$ of natural numbers by the set of all $s$ with
$$ \mathfrak{M} \models \varphi_s(b_{m_1}, \dots, b_{m_{n_s}}) . $$
There are at most $2^p$ colors. By @thm:cpct-infinite-ramsey there is an infinite homogeneous set $H$. Let $m_1 < \dots < m_{n_s}$ be in $H$. We can add larger elements of $H$ until there are $k$. So the common color of the $k$-subsets of $H$ decides if $\varphi_s$ is true of $(b_{m_1}, \dots, b_{m_{n_s}})$, and the answer is the same for all increasing tuples in $H$. Now let $h_1 < \dots < h_q$ be elements of $H$, and give $d_{i_1}, \dots, d_{i_q}$ the values $b_{h_1}, \dots, b_{h_q}$. Then $\mathfrak{M}_M$ with these values satisfies the finite part: the second kind by the choice of the formulas, the third kind by the choice of $H$.

By compactness $\Sigma$ has a model. By @prop:mstr-diagram we can take it as an elementary extension $\mathfrak{N}$ of $\mathfrak{M}$, and $a_i$ is the value of $d_i$.
:::

If the $b_n$ are tuples of one fixed length, the same proof works with a tuple of constants $d_i$.

::: example ex:cpct-far-apart (Numbers that move apart)
Let $\mathfrak{M} = (\mathbb{N}, <)$, $b_n = n$ and $I = \mathbb{Z}$. The theorem gives an elementary extension with elements $\cdots < a_{-1} < a_0 < a_1 < \cdots$. As in the fourth part of @ex:cpct-indiscernibles, two of them never have a finite distance. So there are infinitely many elements between $a_i$ and $a_{i + 1}$, although the distance of $b_n$ and $b_{n + 1}$ is 1. The new sequence keeps what is true of all increasing tuples of the old one, but not what is true of neighbors.
:::

Chapter 11 goes one step further. It builds models in which each element is the value of a term at such a sequence, and then the automorphisms of $I$ give automorphisms of the model.

::: check chk:cpct-indiscernibles

1. Is the sequence $1, 2, 3, \dots$ indiscernible in $(\mathbb{Q}, <)$? And in $(\mathbb{Q}, <, +)$?
2. A sequence is indiscernible over $A$, and $A' \subseteq A$. Is it indiscernible over $A'$? Can a member of a sequence with different members lie in $A$, if $I$ has at least two elements?
3. Where does the proof of @thm:cpct-indiscernibles use that $k$ is at least as large as each $n_s$?
:::
