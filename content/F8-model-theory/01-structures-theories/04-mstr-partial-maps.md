---
title: Partial elementary maps
---

An elementary embedding is defined on a whole structure. Often we know only where some of the elements should go. This section shows that such a map can be extended if no formula forbids it and the target may grow.

## The definition

::: definition def:mstr-partial-elementary (Partial elementary map)
Let $\mathfrak{M}$ and $\mathfrak{N}$ be $\mathcal{L}$-structures and $A \subseteq M$. A map $f \colon A \to N$ is a **partial elementary map** from $\mathfrak{M}$ to $\mathfrak{N}$ if
$$ \mathfrak{M} \models \varphi(a) \iff \mathfrak{N} \models \varphi(f(a)) $$
for each $\mathcal{L}$-formula $\varphi(x)$ and each finite tuple $a$ in $A$. The formulas without free variables, with the empty tuple, are included.
:::

The formula $x = y$ shows that $f$ is injective. For $A = M$ the map is an elementary embedding. For $A = \emptyset$ only the sentences are left, so the empty map is partial elementary if and only if $\mathfrak{M} \equiv \mathfrak{N}$. If there is any partial elementary map between two structures, they are equivalent.

::: example ex:mstr-partial-maps (Three maps)
1. In $(\mathbb{Z}, <)$ the map with $0 \mapsto 0$ and $1 \mapsto 2$ keeps the order of its two points. But it is not partial elementary, since $\nu(0, 1)$ is true and $\nu(0, 2)$ is false. A map that respects only the atomic formulas is not enough.
2. If $\sigma$ is an automorphism of $\mathfrak{M}$, then the restriction of $\sigma$ to any set $A$ is a partial elementary map from $\mathfrak{M}$ to $\mathfrak{M}$.
3. Not each partial elementary map comes from an automorphism. In $(\mathbb{Q}, <)$ let $A$ be the set of the numbers $-1/n$ for $n \geq 1$, and choose rational numbers $b_1 < b_2 < \cdots$ with the limit $\sqrt{2}$. The map $-1/n \mapsto b_n$ keeps the order. By quantifier elimination (@thm:dfn-dlo-qe) it is partial elementary. An automorphism of $(\mathbb{Q}, <)$ that extends it would send $0$, the least upper bound of $A$ in $\mathbb{Q}$, to a least upper bound of the $b_n$ in $\mathbb{Q}$. There is none.
:::

## The extension theorem

::: theorem thm:mstr-extend-map (Extension of a partial elementary map)
Let $\mathfrak{M}$ and $\mathfrak{N}$ be $\mathcal{L}$-structures, let $A \subseteq M$, and let $f \colon A \to N$ be a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$. Then there are an elementary extension $\mathfrak{N}^*$ of $\mathfrak{N}$ and an elementary embedding $g \colon \mathfrak{M} \to \mathfrak{N}^*$ with $g(a) = f(a)$ for all $a \in A$.
:::

@fig:mstr-extend-map shows the situation. The proof has four steps, and each proof by compactness in this volume has the same four.

::: figure fig:mstr-extend-map {fig=f8-mstr-extend-map width=0.95}
The map $f$ is given on the small set $A$, and its values lie in $N$. The map $g$ is defined on all of $M$. It agrees with $f$ on $A$, and it may send other points to the new part of $N^*$, outside $N$. The picture shows only one point in $A$ and one outside $A$.
:::

::: proof
*Step 1, the new symbols.* Take the constants $c_b$ of $\mathcal{L}(N)$ for $b \in N$. Take one more constant $d_m$ for each $m \in M \setminus A$. For $m \in A$ we need no new constant, since the value of $g$ is known: let $d_m$ be the constant $c_{f(m)}$.

*Step 2, the sentences.* Let $\Sigma$ be the set of all sentences in $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{N})$ and all sentences $\varphi(d_m)$, where $\varphi(x)$ is an $\mathcal{L}$-formula, $m$ is a tuple in $M$, and $\mathfrak{M} \models \varphi(m)$. Here $d_m$ is the tuple of the constants of the entries of $m$.

*Step 3, a finite part.* A finite part of $\Sigma$ contains finitely many sentences $\varphi(d_m)$. Let $a$ be a tuple of the elements of $A$ that occur in them, and let $e = (e_1, \dots, e_k)$ be the different elements of $M \setminus A$ that occur in them. The conjunction of these sentences has the form $\psi(d_a, d_e)$ with an $\mathcal{L}$-formula $\psi(x, y)$, and $\mathfrak{M} \models \psi(a, e)$.

*Step 4, a model of the finite part.* We have $\mathfrak{M} \models \exists y \, \psi(a, y)$. The map $f$ is partial elementary, so $\mathfrak{N} \models \exists y \, \psi(f(a), y)$. Choose a tuple $b = (b_1, \dots, b_k)$ in $N$ with $\mathfrak{N} \models \psi(f(a), b)$. In $\mathfrak{N}_N$ give the constant $d_{e_i}$ the value $b_i$, and give all other new constants any value. This structure is a model of $\operatorname{Diag}_{\mathrm{el}}(\mathfrak{N})$ and of $\psi(d_a, d_e)$, so it is a model of the finite part.

By compactness (@thm:lsk-compactness) the set $\Sigma$ has a model $\mathfrak{N}'$. By @prop:mstr-diagram, applied to $\mathfrak{N}$, we can rename the elements of $\mathfrak{N}'$ in such a way that its reduct $\mathfrak{N}^*$ to $\mathcal{L}$ is an elementary extension of $\mathfrak{N}$ and each $c_b$ has the value $b$. Let $g(m)$ be the value of $d_m$ in $\mathfrak{N}'$. If $\mathfrak{M} \models \varphi(m)$, then $\varphi(d_m) \in \Sigma$, so $\mathfrak{N}^* \models \varphi(g(m))$. If $\mathfrak{M} \models \neg \varphi(m)$, the same argument with $\neg \varphi$ gives $\mathfrak{N}^* \models \neg \varphi(g(m))$. So $g$ is an elementary embedding. For $a \in A$ the constant $d_a$ is $c_{f(a)}$, and its value is $f(a)$.
:::

The target must grow in general. The identity on $\mathbb{Q}$ is a partial elementary map from $(\mathbb{R}, <)$ to $(\mathbb{Q}, <)$, because $(\mathbb{Q}, <) \preccurlyeq (\mathbb{R}, <)$. No injective map sends all of $\mathbb{R}$ into $\mathbb{Q}$, so $\mathfrak{N}^*$ has to be larger than $\mathfrak{N} = (\mathbb{Q}, <)$. Chapter 7 finds structures $\mathfrak{N}$ that are rich enough, so that such maps extend without a change of the target.

::: corollary cor:mstr-common-extension (Common elementary extension)
Two $\mathcal{L}$-structures $\mathfrak{M}$ and $\mathfrak{N}$ are elementarily equivalent if and only if there is an elementary extension $\mathfrak{N}^*$ of $\mathfrak{N}$ with an elementary embedding of $\mathfrak{M}$ into $\mathfrak{N}^*$. If moreover $\mathfrak{N}$ is finite, then $\mathfrak{M}$ and $\mathfrak{N}$ are isomorphic.
:::

::: proof
If $\mathfrak{M} \equiv \mathfrak{N}$, the empty map is partial elementary, and @thm:mstr-extend-map with $A = \emptyset$ gives $\mathfrak{N}^*$ and $g$. Conversely, if they exist, then $\mathfrak{M} \equiv \mathfrak{N}^* \equiv \mathfrak{N}$. Now let $\mathfrak{N}$ have exactly $n$ elements. One sentence says this (@prop:fol-at-least-n), and it is also true in $\mathfrak{N}^*$ and in $\mathfrak{M}$. So $N^* = N$, and $g$ is an injective map between two sets with $n$ elements. Hence $g$ is an elementary embedding onto $\mathfrak{N}$, and this is an isomorphism.
:::

The result for finite structures holds for each language, also for an infinite one.

::: check chk:mstr-partial-maps
1. Is the map with $0 \mapsto 0$ and $2 \mapsto 1$ a partial elementary map from $(2\mathbb{Z}, <)$ to $(\mathbb{Z}, <)$?
2. Where does the proof of @thm:mstr-extend-map use that $f$ keeps formulas with quantifiers?
3. Let $\mathfrak{M}$ be infinite and $\mathfrak{N}$ finite. Can there be a partial elementary map from $\mathfrak{M}$ to $\mathfrak{N}$?
:::
