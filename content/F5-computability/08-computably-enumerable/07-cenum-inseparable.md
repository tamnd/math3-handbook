---
title: Inseparable sets
---

Two disjoint c.e. sets $A$ and $B$ give two programs, one that confirms membership in $A$ and one in $B$. If $A \cup B = \mathbb{N}$, @thm:cenum-complement makes $A$ decidable. If not, a decidable set might still separate them, putting all of $A$ on one side and all of $B$ on the other. This section shows that it need not.

::: definition def:cenum-inseparable (Recursively inseparable)
A decidable set $C$ *separates* disjoint sets $A, B \subseteq \mathbb{N}$ if $A \subseteq C$ and $B \cap C = \emptyset$. The sets $A$ and $B$ are **recursively inseparable** if no decidable set separates them.
:::

::: lean def:cenum-inseparable
:::

If $A$ is not decidable, then $A$ and $\overline{A}$ are recursively inseparable, since the only set that separates them is $A$. The interesting case is that of two c.e. sets whose union leaves out infinitely many numbers.

::: theorem thm:cenum-inseparable (Recursively inseparable c.e. sets)
The sets
$$ A = \{ e : \varphi_e(e) = 0 \}, \qquad B = \{ e : \varphi_e(e) = 1 \} $$
are c.e., disjoint and recursively inseparable.
:::

::: proof
$A$ is the domain of the function that runs $P_e$ on $e$ and halts if the output is $0$, and loops otherwise. So $A$ is c.e., and $B$ is c.e. in the same way. They are disjoint, since $\varphi_e(e)$ has at most one value. Suppose a decidable $C$ separates them. The function $\chi_C$ is total and computable; let $c$ be an index of it. If $c \in C$, then $\varphi_c(c) = 1$, so $c \in B$, which is disjoint from $C$. If $c \notin C$, then $\varphi_c(c) = 0$, so $c \in A \subseteq C$. Both cases are impossible.
:::

::: lean thm:cenum-inseparable
:::

The proof is the diagonal argument of @thm:halt-halting with a twist. The program $c$ is asked about itself, and the separating set predicts the opposite of what $c$ does. @fig:cenum-inseparable draws it. Neither $A$ nor $B$ is decidable: a decidable $A$ would separate them, and so would the complement of a decidable $B$.

::: figure fig:cenum-inseparable {fig=f5-cenum-inseparable width=0.85}
The sets $A = \{ e : \varphi_e(e) = 0 \}$ and $B = \{ e : \varphi_e(e) = 1 \}$ in $\mathbb{N}$, and a decidable set $C$ that contains $A$ and avoids $B$. The index $c$ of $\chi_C$ cannot be placed: inside $C$ it outputs $1$ on itself and so belongs to $B$, and outside $C$ it outputs $0$ and belongs to $A$.
:::

Chapter 9 uses such pairs for theories. If a consistent theory proves the sentences that say $e \in A$ for $e \in A$ and refutes them for $e \in B$, then its theorems would separate $A$ from $B$ if they were decidable. So the theory is undecidable, and if its axioms are c.e., it is incomplete. Chapter 9 also uses such a pair to prove Tennenbaum's theorem.

::: check chk:cenum-inseparable
1. Is $\{ e : \varphi_e(e) = 2 \}$ disjoint from $A$ and $B$? Is it c.e.?
2. Give a decidable set that separates the even numbers from $\{ 1 \}$.
3. Why is $A \cup B$ not decidable?
:::
