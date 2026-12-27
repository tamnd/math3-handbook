---
title: Categorical in one uncountable size
---

The first step of the plan compares two models of the same uncountable size. One of them has few types, by the last section. If $T$ is not ω-stable, the other has many.

::: theorem thm:mcat-omega-stable (Categorical implies ω-stable)
Let $T$ be a complete theory with infinite models in a countable language. If $T$ is $\kappa$-categorical for some uncountable cardinal $\kappa$, then $T$ is ω-stable.
:::

::: proof
Suppose that $T$ is not ω-stable. By @def:morr-omega-stable there are a model $\mathfrak{M}$ of $T$ and a countable set $A \subseteq M$ such that $S_1(A)$ is uncountable. Choose $\aleph_1$ different types $p_\xi \in S_1(A)$ for $\xi < \omega_1$.

*A model with many types.* By part 2 of @prop:mtyp-realize some elementary extension of $\mathfrak{M}$ contains a realization $c_\xi$ of $p_\xi$ for every $\xi < \omega_1$. It has an elementary extension of size at least $\kappa$ (@thm:lsk-upward). In this extension the set $A \cup \{c_\xi : \xi < \omega_1\}$ has size $\aleph_1 \leq \kappa$. By @thm:mstr-downward it lies in an elementary substructure $\mathfrak{N}_1$ of size exactly $\kappa$. Types do not change (@rem:mtyp-extension-types), so the elements of $N_1$ have at least $\aleph_1$ different types over the countable set $A$.

*A model with few types.* The cardinal $\kappa$ is a well-order. By @thm:mcat-ehrenfeucht-mostowski $T$ has an Ehrenfeucht-Mostowski model $\mathfrak{N}_2$ over $\kappa$, and $\lvert N_2 \rvert = \kappa$. By @thm:mcat-few-types the elements of $N_2$ have only countably many different types over each countable subset of $N_2$.

*They are not isomorphic.* An isomorphism $h \colon \mathfrak{N}_1 \to \mathfrak{N}_2$ maps $A$ to a countable set $h(A)$. Elements with different types over $A$ go to elements with different types over $h(A)$. So $N_2$ would contain $\aleph_1$ types over $h(A)$. This is false, so $T$ has two models of size $\kappa$ that are not isomorphic.
:::

The proof uses that $\kappa$ is uncountable at one point: the set of the realizations $c_\xi$ must fit into a model of size $\kappa$. For $\kappa = \aleph_0$ the statement is false. The theory of dense orders is $\aleph_0$-categorical and not ω-stable.

::: example ex:mcat-not-stable (Two theories that are nowhere categorical above ℵ₀)

1. *Dense orders.* There are $2^{\aleph_0}$ types over $\mathbb{Q}$ (@ex:morr-stable-examples). So $\operatorname{DLO}$ is not $\kappa$-categorical for any uncountable $\kappa$. This agrees with the last row of @fig:mcat-opening, and this time no two orders had to be built by hand.
2. *The group $(\mathbb{Z}, +)$.* For a set $P$ of primes consider the formulas $\exists y \, (x = p y)$ for $p \in P$ and $\neg \exists y \, (x = p y)$ for the primes $p \notin P$. Here $p y$ is the sum $y + \dots + y$ with $p$ terms. Any finitely many of them have a common solution in $\mathbb{Z}$, the product of the finitely many $p \in P$ that occur. So for each $P$ there is a type in $S_1(\emptyset)$ with these formulas, and $\lvert S_1(\emptyset) \rvert = 2^{\aleph_0}$. Hence $\operatorname{Th}(\mathbb{Z}, +)$ is not $\kappa$-categorical for any uncountable $\kappa$.
:::

The converse of the theorem is false. The next theory is ω-stable, and in the table its uncountable entries are larger than $1$.

::: example ex:mcat-two-classes (Two infinite classes)
Let $T$ be the theory of an equivalence relation $E$ with exactly two classes, both infinite. Let $A$ be a countable subset of a model, and let $\mathfrak{N}$ be an elementary extension that realizes all types in $S_1(A)$ (@prop:mtyp-realize). Let $c, c' \in N \setminus A$ lie in the same class. The transposition of $c$ and $c'$ is an automorphism of $\mathfrak{N}$ that fixes $A$, so $c$ and $c'$ have the same type over $A$. Hence $\lvert S_1(A) \rvert \leq \lvert A \rvert + 2$, and $T$ is ω-stable. But $T$ has the two models of size $\aleph_1$ that @ex:mcat-size-table describes.
:::

In this example one class can stay countable while the other class grows. Sections 11.5 and 11.6 study this in general. First we collect what an ω-stable theory gives us.

**What we have now.** Let $T$ be ω-stable. By @thm:morr-totally-transcendental each formula with parameters has an ordinal as its Morley rank, and $T$ is $\kappa$-stable for each infinite $\kappa$. So over a set of size $\kappa$ there are at most $\kappa$ types.

::: check chk:mcat-omega-stable

1. Why does the proof take exactly $\aleph_1$ of the types in $S_1(A)$, and not all of them?
2. Is the theory of $(\mathbb{N}, +, \cdot)$ categorical in some uncountable size?
3. The theory of two infinite classes is ω-stable. Which step of the plan must fail for it?
:::
