---
title: Kolmogorov automorphisms
---

In a Bernoulli shift the symbols from the time $n$ on know almost nothing about a fixed event, if $n$ is large. This property defines a class between the Bernoulli shifts and the mixing systems.

::: definition def:orn-k (Kolmogorov automorphism)
An invertible system $(X, \mathcal{B}, \mu, T)$ is a **Kolmogorov automorphism**, or K-automorphism, if there is a σ-algebra $\mathcal{K} \subseteq \mathcal{B}$ with three properties.

1. $T^{-1}\mathcal{K} \subseteq \mathcal{K}$.
2. The σ-algebras $T^n\mathcal{K}$ with $n \ge 0$ together generate $\mathcal{B}$ up to null sets.
3. Each set in $\bigcap_{n \ge 0} T^{-n}\mathcal{K}$ has the measure $0$ or $1$.
:::

For a two-sided shift the model is $\mathcal{K} = \sigma(x_0, x_1, x_2, \dots)$. Since $(\sigma x)_i = x_{i+1}$, we have $\sigma^{-n}\mathcal{K} = \sigma(x_n, x_{n+1}, \dots)$ and $\sigma^n\mathcal{K} = \sigma(x_{-n}, x_{-n+1}, \dots)$. So properties 1 and 2 hold. In Chapter 8, $\sigma^{-1}\mathcal{K}$ was the past $\xi_1^\infty$ of the partition by $x_0$. The third property says that the far end of the sequence decides nothing (@fig:orn-k).

::: figure fig:orn-k {fig=n16-orn-k width=0.95}
The σ-algebras $\sigma^n\mathcal{K}$ of a two-sided shift. A bar covers the places whose symbols the σ-algebra knows. As $n$ falls the bar moves to the right.
:::

::: theorem thm:orn-k-mixing (Bernoulli, Kolmogorov, mixing)
1. Each two-sided Bernoulli shift is a K-automorphism.
2. Each K-automorphism is mixing.
:::

::: proof
*Part 1.* For $\mathcal{K} = \sigma(x_0, x_1, \dots)$ the intersection in property 3 is the tail σ-algebra of the independent symbols $x_0, x_1, \dots$. By @thm:indep-kolmogorov-01 it has only sets of measure $0$ and $1$.

*Part 2.* Let $\mathcal{G}_j = T^{-j}\mathcal{K}$ for $j \ge 0$. These σ-algebras decrease, and by property 3 their intersection is trivial. Let $A \in \mathcal{B}$. The functions $\mathbb{E}[1_A \mid \mathcal{G}_j]$ form a [[backward-martingale|backward martingale]]. By @thm:mconv-backward they converge in $L^1$ to $\mu(A)$.

First let $B \in T^m\mathcal{K}$ for some $m \ge 0$. For $n \ge m$ the set $T^{-n}B$ lies in $\mathcal{G}_{n-m}$, so
$$ \lvert \mu(A \cap T^{-n}B) - \mu(A)\mu(B) \rvert = \Big\lvert \int_{T^{-n}B} \big( \mathbb{E}[1_A \mid \mathcal{G}_{n-m}] - \mu(A) \big) d\mu \Big\rvert \le \lVert \mathbb{E}[1_A \mid \mathcal{G}_{n-m}] - \mu(A) \rVert_1 . $$ {#eq:orn-k-bound}
This tends to $0$. Now let $B \in \mathcal{B}$ be any set and $\varepsilon > 0$. The σ-algebras $T^m\mathcal{K}$ increase with $m$. So by @lem:indep-approximation there are $m$ and $B' \in T^m\mathcal{K}$ with $\mu(B \mathbin{\triangle} B') < \varepsilon$. If we replace $B$ by $B'$, each of the two terms on the left changes by less than $\varepsilon$. So the upper limit of the left side is at most $2\varepsilon$.
:::

The bound in @eq:orn-k-bound is the same for all $B \in T^m\mathcal{K}$. Mixing speaks of one $B$ at a time.

## The part without entropy

::: definition def:orn-pinsker (Pinsker algebra)
Let $(X, \mathcal{B}, \mu, T)$ be an invertible system. Its **Pinsker algebra** is the family $\mathcal{P}(T)$ of the sets $B \in \mathcal{B}$ with $h_\mu(T, \{ B, B^c \}) = 0$.
:::

::: proposition prop:orn-pinsker (An invariant σ-algebra)
$\mathcal{P}(T)$ is a σ-algebra that contains the null sets, and $T^{-1}\mathcal{P}(T) = \mathcal{P}(T)$.
:::

::: proof
The definition gives null sets and complements. Let $B_1, \dots, B_n \in \mathcal{P}(T)$, and let $\eta$ be the join of the partitions $\{ B_i, B_i^c \}$. By @eq:kse-subadditive, applied to the blocks of each length, $h_\mu(T, \eta) \le \sum_i h_\mu(T, \{ B_i, B_i^c \}) = 0$. The partition by $B_1 \cup \dots \cup B_n$ is coarser than $\eta$, so its entropy is $0$ too.

Now let $B = \bigcup_{i \ge 1} B_i$ and $D_n = B_1 \cup \dots \cup B_n$. By part 3 of @prop:kse-rate the partition by $B$ has at most the entropy $0 + H(\{ B, B^c \} \mid \{ D_n, D_n^c \})$. This number is a continuous function of the measures of $B \cap D_n$, $B \setminus D_n$ and $B^c$. As $n \to \infty$ it tends to its value for $D_n = B$, which is $0$. For the last claim, $T$ and $T^{-1}$ preserve $\mu$, so $B$, $T^{-1}B$ and $TB$ give partitions with the same $h_\mu(T, \cdot)$.
:::

For a K-automorphism this σ-algebra is trivial, and the converse holds. We state this without proof.

::: theorem thm:orn-rokhlin-sinai (Rokhlin and Sinai; stated)
Let $T$ be an invertible system on a standard space. Then $T$ is a K-automorphism exactly if $\mathcal{P}(T)$ has only sets of measure $0$ and $1$. In other words, $h_\mu(T, \xi) > 0$ for each finite partition $\xi$ with $H(\xi) > 0$ [@rokhlinsinai1961].
:::

## Which systems are Bernoulli?

We state the following results without proof.

- Each mixing two-sided Markov shift with finitely many states is isomorphic to a Bernoulli shift (Friedman and Ornstein [@friedmanornstein1970]).
- Each ergodic automorphism of the torus $\mathbb{T}^d$ is isomorphic to a Bernoulli shift (Katznelson [@katznelson1971]). So the cat map and the shift of any law with the entropy $\log \frac{3 + \sqrt 5}{2}$ are the same system.
- Two Bernoulli shifts with finitely many symbols and the same entropy have an isomorphism that is finitary in both directions (Keane and Smorodinsky [@keanesmorodinsky1979]). @exr:orn-finitary defines this word.
- A K-automorphism need not be Bernoulli. Take a fair coin $x$ and an independent fair coin $z$ with signs, and let $R(z, x) = (\sigma z, \sigma^{z_0}x)$. So a walker with the steps $z_i$ reads the scenery $x$. This skew product is a K-automorphism [@denhollandersteif2006, Theorem 2.1] and is not isomorphic to a Bernoulli shift (Kalikow [@kalikow1982]).

@fig:orn-hierarchy shows the classes, with a system in each gap.

::: figure fig:orn-hierarchy {fig=n16-orn-hierarchy width=0.95}
Classes of invertible systems, each inside the next. Outside the innermost box, the system on the right lies in its class but not in the smaller one.
:::

In the figure the rotation is not weakly mixing by @thm:wmx-eigenfunctions, and Chacon's map is not mixing by @thm:wmx-chacon. The time-one map of the horocycle flow on a compact surface of constant negative curvature is mixing [@marcus1978] and has entropy $0$ [@paternain2006, Section 1]. So by @thm:orn-rokhlin-sinai it is not a K-automorphism.

::: check chk:orn-k
1. Is an irrational rotation a K-automorphism?
2. Let $T$ be the product of a Bernoulli shift and an irrational rotation. Name a set in $\mathcal{P}(T)$ of measure $\frac12$.
3. Let $\mathcal{B}$ have a set of measure $\frac12$. Which of the three properties fails for $\mathcal{K} = \mathcal{B}$?
:::
