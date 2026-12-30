---
title: Essential and uniform submodules
---

A submodule is essential when it meets every nonzero submodule. A module is uniform when all its nonzero submodules are essential. These two notions measure how far a module is from a direct sum.

## Essential submodules

::: definition def:gold-essential (Essential submodule) {lean="none: Mathlib has no essential submodules"}
Let $M$ be a module. A submodule $E$ of $M$ is an **essential submodule** of $M$ when $E \cap N \neq 0$ for every nonzero submodule $N$ of $M$. We then write $E \subseteq_e M$. An essential left ideal of $R$ is a left ideal that is essential in $R$ as a left module.
:::

Every nonzero submodule $N$ contains a submodule $Rx$ with $x \neq 0$. So $E \subseteq_e M$ exactly when $Rx \cap E \neq 0$ for every $x \neq 0$ in $M$, that is, when each $x \neq 0$ has a multiple $rx \neq 0$ in $E$. The module $M$ is always essential in itself. If $M \neq 0$, then $0$ is not essential in $M$. If $M = 0$, there is no nonzero submodule to test, and $0$ is essential in $0$.

::: example ex:gold-essential-z
Every nonzero subgroup $n\mathbb{Z}$ of $\mathbb{Z}$ is essential, since $nm \neq 0$ lies in $n\mathbb{Z} \cap m\mathbb{Z}$ for $m \neq 0$. In $\mathbb{Z}^2$ the subgroup $\mathbb{Z}(1, 1)$ is not essential: it meets $\mathbb{Z}(1, -1)$ only in $0$. A subgroup $W$ of $\mathbb{Z}^2$ of rank $2$ has a finite index $d$, so $d w \in W$ for every $w$. Thus $W$ meets every nonzero subgroup, and $W \subseteq_e \mathbb{Z}^2$.
:::

The same test decides which left ideals of $M_2(\mathbb{Z})$ are essential. For a subgroup $W$ of $\mathbb{Z}^2$ let
$$ L_W = \{ A \in M_2(\mathbb{Z}) : \text{both rows of } A \text{ lie in } W \} . $$ {#eq:gold-lw}

::: example ex:gold-left-ideals-m2z
We claim that every left ideal $L$ of $R = M_2(\mathbb{Z})$ is $L_W$ for exactly one subgroup $W$ of $\mathbb{Z}^2$, and that $L_W \subseteq_e R$ exactly when $W$ has rank $2$.

A matrix $XA$ has rows that are integer combinations of the rows of $A$, so $L_W$ is a left ideal. Let $L$ be a left ideal, and let $W$ be the set of rows of the matrices in $L$. The matrix $E_{ik} A$ has the row $k$ of $A$ as its row $i$ and $0$ as its other row. If $w$ is a row of $A \in L$ and $w'$ is a row of $A' \in L$, then $E_{1k} A + E_{1k'} A'$ lies in $L$ with first row $w + w'$, for suitable $k$ and $k'$. So $W$ is a subgroup, and $L \subseteq L_W$. Conversely, each matrix of $L_W$ is a sum of two matrices $E_{ik} A$ with $A \in L$, so it lies in $L$. Thus $L = L_W$, and $W$ is determined by $L$ as the set of its rows.

Rows show that $L_W \cap L_{W'} = L_{W \cap W'}$. If $W$ has rank $2$, it meets every nonzero $W'$ by @ex:gold-essential-z, so $L_W$ meets every nonzero left ideal. If $W$ has rank at most $1$, there is $w' \neq 0$ with $W \cap \mathbb{Z} w' = 0$, and $L_W \cap L_{\mathbb{Z} w'} = 0$.
:::

@fig:gold-essential shows an essential subgroup of $\mathbb{Z}^2$ and the first point where it meets three lines, next to a subgroup that is not essential.

::: figure fig:gold-essential {fig=a18-gold-essential width=0.9}
Left: the subgroup $W$ of the points $(x, y)$ with $x \equiv y \pmod 3$ meets each of the lines $\mathbb{Z}(1, 0)$, $\mathbb{Z}(0, 1)$ and $\mathbb{Z}(1, -1)$ in a nonzero point. Right: the line $\mathbb{Z}(1, 1)$ meets the line $\mathbb{Z}(1, -1)$ only in $0$, so it is not essential.
:::

## Complements

::: proposition prop:gold-complement (Complements) {lean="none: Mathlib has no essential submodules"}
Let $N$ be a submodule of a module $M$. Then $M$ has a submodule $C$ that is maximal among the submodules $C'$ with $N \cap C' = 0$. For each such $C$, the sum $N + C$ is direct and $N \oplus C \subseteq_e M$.
:::

::: proof
Let $\mathcal{S}$ be the set of submodules $C'$ of $M$ with $N \cap C' = 0$, ordered by inclusion. It contains $0$. The union of a chain in $\mathcal{S}$ is a submodule, and it meets $N$ in $0$, since each element of the union lies in one member of the chain. By [[zorns-lemma|Zorn's lemma]] (A2, @thm:fld-zorn), $\mathcal{S}$ has a maximal element $C$.

The sum $N + C$ is direct since $N \cap C = 0$. Suppose that a submodule $X \neq 0$ has $X \cap (N \oplus C) = 0$. We show that $(C + X) \cap N = 0$. Let $n = c + x$ with $n \in N$, $c \in C$, $x \in X$. Then $x = n - c$ lies in $X \cap (N \oplus C) = 0$, so $n = c \in N \cap C = 0$. Moreover $C + X \neq C$, since $X \neq 0$ and $X \cap C = 0$. So $C + X$ lies in $\mathcal{S}$ and is larger than $C$, a contradiction. Thus $N \oplus C$ meets every nonzero submodule.
:::

A submodule $C$ as in @prop:gold-complement is a complement of $N$. It need not be unique, and $N \oplus C$ need not be $M$ (@chk:gold-essential). The proof uses Zorn's lemma, so it makes a choice of $C$.

## Rules for essential submodules

::: proposition prop:gold-essential-rules (Rules for essential submodules) {lean="none: Mathlib has no essential submodules"}
Let $M$ be a module.

1. If $E \subseteq F$ are submodules of $M$, then $E \subseteq_e M$ exactly when $E \subseteq_e F$ and $F \subseteq_e M$.
2. If $E \subseteq_e M$ and $E' \subseteq_e M$, then $E \cap E' \subseteq_e M$.
3. If $f \colon M' \to M$ is a homomorphism of modules and $E \subseteq_e M$, then $f^{-1}(E) \subseteq_e M'$. In particular, if $E$ is an essential left ideal of $R$ and $r \in R$, then the left ideal $\{ s \in R : sr \in E \}$ is essential.
4. If $M = M_1 \oplus \cdots \oplus M_k$ and $E_i \subseteq_e M_i$ for each $i$, then $E_1 \oplus \cdots \oplus E_k \subseteq_e M$.
:::

::: proof
1. Let $E \subseteq_e M$. A nonzero submodule $N$ of $F$ is a nonzero submodule of $M$, so $N \cap E \neq 0$, and $E \subseteq_e F$. For a nonzero submodule $N$ of $M$, the module $N \cap F$ contains $N \cap E \neq 0$, so $F \subseteq_e M$. Conversely, let $E \subseteq_e F \subseteq_e M$ and $N \neq 0$. Then $N \cap F$ is a nonzero submodule of $F$, so $N \cap E = (N \cap F) \cap E \neq 0$.
2. For $N \neq 0$ the submodule $N \cap E$ is not $0$, so $(N \cap E) \cap E' \neq 0$.
3. Let $N'$ be a nonzero submodule of $M'$. If $f(N') = 0$, then $N' \subseteq f^{-1}(E)$, and $N' \cap f^{-1}(E) = N' \neq 0$. Otherwise $f(N')$ is a nonzero submodule of $M$, so it has an element $f(x) \neq 0$ in $E$, with $x \in N'$. Then $x \neq 0$ lies in $N' \cap f^{-1}(E)$. For the second claim apply this to the homomorphism $s \mapsto sr$ of left modules from $R$ to $R$: the inverse image of $E$ is $\{ s : sr \in E \}$.
4. Let $p_i \colon M \to M_i$ be the projection. By part 3, $p_i^{-1}(E_i) = M_1 \oplus \cdots \oplus E_i \oplus \cdots \oplus M_k$ is essential in $M$. The intersection of these $k$ submodules is $E_1 \oplus \cdots \oplus E_k$, and it is essential by part 2.
:::

## Uniform modules

::: definition def:gold-uniform (Uniform module) {lean="none: Mathlib has no uniform modules"}
A module $U$ is a **uniform module** when $U \neq 0$ and $A \cap B \neq 0$ for any two nonzero submodules $A$ and $B$ of $U$.
:::

So $U$ is uniform exactly when $U \neq 0$ and every nonzero submodule of $U$ is essential in $U$. A nonzero submodule of a uniform module is uniform. The modules $\mathbb{Z}$ and $\mathbb{Q}$ are uniform over $\mathbb{Z}$. So is $\mathbb{Z}/p^k$ for a prime $p$ and $k \geq 1$, since its nonzero subgroups form a chain. The group $\mathbb{Z}/6$ is not uniform: $2\mathbb{Z}/6 \cap 3\mathbb{Z}/6 = 0$. A commutative domain $D$ is uniform over itself, since $0 \neq ab \in aD \cap bD$ for $a, b \neq 0$.

::: example ex:gold-columns
In $R = M_2(\mathbb{Z})$ let $L_1 = L_{\mathbb{Z}(1,0)}$ and $L_2 = L_{\mathbb{Z}(0,1)}$, the matrices that are $0$ outside the first column and outside the second column. By @ex:gold-left-ideals-m2z the left ideals inside $L_1$ are the $L_{n\mathbb{Z}(1,0)}$ with $n \geq 0$, and two of them with $n, m \neq 0$ meet in $L_{nm\mathbb{Z}(1,0)} \neq 0$. So $L_1$ is uniform, and so is $L_2$. Moreover $R = L_1 \oplus L_2$.
:::

::: check chk:gold-essential

1. Is $6\mathbb{Z}$ essential in $\mathbb{Z}$? Is $\mathbb{Z} \oplus 0$ essential in $\mathbb{Z}^2$?
2. Show that $\mathbb{Z}/9$ is uniform and $\mathbb{Z}/10$ is not.
3. Show that $\mathbb{Z}(1, 0)$ and $\mathbb{Z}(1, -1)$ are both complements of $N = \mathbb{Z}(1, 1)$ in $\mathbb{Z}^2$. Is $N \oplus \mathbb{Z}(1, -1)$ equal to $\mathbb{Z}^2$?
:::
