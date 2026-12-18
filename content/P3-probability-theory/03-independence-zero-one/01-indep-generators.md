---
title: Independence tested on generators
---

In P1 two random variables are independent when each event about the first is independent of each event about the second. On a finite space this can be checked by counting. On a general space there are too many events to check, and this section shows that a small family of events is enough.

::: example ex:indep-two-dice (Two dice, all pairs of events)
Throw two fair dice, with the values $X$ and $Y$, on the $36$ equally likely outcomes $(x, y)$. An event about $X$ has the form $\{X \in a\}$ for a subset $a$ of $\{1, \ldots, 6\}$, so there are $2^6 = 64$ of them. In the same way there are $64$ events about $Y$. The program counts the pairs $(A, B)$ of an event about $X$ and an event about $Y$ with $\mathbb{P}(A \cap B) = \mathbb{P}(A) \, \mathbb{P}(B)$. It finds that all $4096$ pairs pass.

The sum $X + Y$ takes the values $2$ to $12$, so there are $2^{11} = 2048$ events about it. Of the $64 \cdot 2048 = 131072$ pairs of an event about $X$ and an event about $X + Y$, only 26320 pass. These include the pairs where one event is $\varnothing$ or $\Omega$, since those always pass. The two families are not independent: $\mathbb{P}(X = 6, X + Y = 2) = 0$, and $\mathbb{P}(X = 6) \, \mathbb{P}(X + Y = 2) = \frac16 \cdot \frac1{36}$.

Now take only the $6$ events $\{X \le i\}$ for $i = 1, \ldots, 6$ and the $6$ events $\{Y \le j\}$. For these $36$ pairs the check is one line: $\mathbb{P}(X \le i, Y \le j) = \frac{ij}{36} = \frac{i}{6} \cdot \frac{j}{6}$. The theorem of this section says that these $36$ pairs already give all $4096$.
:::

```go file=examples/P3/zeroone/zeroone.go region=dice
for a := 0; a < 64; a++ {
    for b := 0; b < 64; b++ {
        na, nb, nab := 0, 0, 0 // counts out of 36
        for x := range 6 {
            for y := range 6 {
                inA, inB := a>>x&1 == 1, b>>y&1 == 1
                if inA {
                    na++
                }
                if inB {
                    nb++
                }
                if inA && inB {
                    nab++
                }
            }
        }
        total++
        if 36*nab == na*nb { // P(A ∩ B) = P(A) P(B), times 36^2
            indep++
        }
    }
}
```

@fig:indep-generators draws an event of the product rule on the $36$ outcomes, and the rectangles $\{X \le i\} \cap \{Y \le j\}$, which form a π-system.

::: figure fig:indep-generators {fig=p3-indep-generators width=1.0 panels=2}
The $36$ outcomes of two dice. (a) The event $\{X \in \{2, 5\}\} \cap \{Y \in \{1, 3, 4\}\}$ has $6$ cells, and $\frac{6}{36} = \frac26 \cdot \frac36$. (b) The rectangles $\{X \le i\} \cap \{Y \le j\}$ for $(i, j) = (2, 2)$, $(4, 3)$ and $(6, 5)$. The intersection of two of them is again one of them, so they form a π-system, and their probabilities are $\frac{i}{6} \cdot \frac{j}{6}$.
:::

## Independent σ-algebras

Chapter 1 attached to each random element $X$ the σ-algebra $\sigma(X)$ of the events about $X$ (@def:pspace-generated). Independence is a property of these σ-algebras, and the definition is the definition of P1 for events, with one event from each σ-algebra.

::: definition def:indep-sigma-algebras (Independent σ-algebras)
Let $(\Omega, \mathcal{F}, \mathbb{P})$ be a probability space and let $(\mathcal{F}_i)_{i \in I}$ be a family of sub-σ-algebras of $\mathcal{F}$. The family is a family of **independent σ-algebras** when for each finite set $J \subseteq I$ and each choice of events $A_j \in \mathcal{F}_j$ for $j \in J$,
$$ \mathbb{P}\Big( \bigcap_{j \in J} A_j \Big) = \prod_{j \in J} \mathbb{P}(A_j) . $$ {#eq:indep-product-rule}
Random elements $(X_i)_{i \in I}$ are independent when the σ-algebras $\sigma(X_i)$ are independent. Classes of events $(\mathcal{C}_i)_{i \in I}$, each a subset of $\mathcal{F}$, are independent when @eq:indep-product-rule holds for each finite $J$ and each choice $A_j \in \mathcal{C}_j$.
:::

For random variables this is the definition of [[independent-random-variables]] in P1, @def:independent-random-variables, since $\sigma(X)$ is the family of the events $\{X \in B\}$ for Borel sets $B$. For events, $A_1, A_2, \ldots$ are mutually independent in the sense of @def:mutually-independent exactly when the σ-algebras $\{\varnothing, A_i, A_i^c, \Omega\}$ are independent, by @prop:cp-independent-complements. The index set $I$ can be infinite, but each condition involves only finitely many events.

## A π-system is enough

The rectangles of @ex:indep-two-dice form a π-system: the intersection of two of them is again one of them. Chapter 1 showed that a probability is fixed by its values on a π-system that generates the σ-algebra (@thm:pspace-law-unique). The same argument, with the π-λ theorem of N6 (@thm:salg-pi-lambda), proves that independence is fixed on a π-system.

::: theorem thm:indep-pi-system (Independence is checked on π-systems)
Let $(\mathcal{P}_i)_{i \in I}$ be classes of events, each a π-system. If the classes $\mathcal{P}_i$ are independent, then the σ-algebras $\sigma(\mathcal{P}_i)$ are independent.
:::

::: proof
Fix a finite set $J \subseteq I$. We show @eq:indep-product-rule for $A_j \in \sigma(\mathcal{P}_j)$, $j \in J$, and we replace the classes $\mathcal{P}_j$ by their σ-algebras one at a time.

Fix $j_0 \in J$ and events $A_j \in \mathcal{P}_j$ for $j \in J \setminus \{j_0\}$, and put $C = \bigcap_{j \ne j_0} A_j$. Let $\mathcal{D}$ be the class of the events $A$ with $\mathbb{P}(A \cap C) = \mathbb{P}(A) \prod_{j \ne j_0} \mathbb{P}(A_j)$. Then:

1. $\Omega \in \mathcal{D}$, since the classes $\mathcal{P}_j$ with $j \in J \setminus \{j_0\}$ satisfy @eq:indep-product-rule, as a smaller finite family;
2. if $A \in \mathcal{D}$, then $\mathbb{P}(A^c \cap C) = \mathbb{P}(C) - \mathbb{P}(A \cap C)$, and step 1 gives $\mathbb{P}(C) = \prod_{j \ne j_0} \mathbb{P}(A_j)$, so $A^c \in \mathcal{D}$;
3. if $A_1, A_2, \ldots$ are disjoint and in $\mathcal{D}$, then $A = \bigcup_n A_n \in \mathcal{D}$, by countable additivity on both sides.

So $\mathcal{D}$ is a Dynkin system, or λ-system (@def:salg-dynkin). It contains the π-system $\mathcal{P}_{j_0}$ by the hypothesis. By the π-λ theorem, $\mathcal{D}$ contains $\sigma(\mathcal{P}_{j_0})$.

So the classes $\sigma(\mathcal{P}_{j_0})$ and $\mathcal{P}_j$ for $j \ne j_0$ are independent. Each class is still a π-system, so the same step applies to the next index of $J$. After $|J|$ steps each $\mathcal{P}_j$ is replaced by $\sigma(\mathcal{P}_j)$.
:::

The hypothesis is needed for each finite subfamily, and not only for the whole family $J$. In step 1 of the proof the smaller family gives $\Omega \in \mathcal{D}$. If $\Omega$ lies in each $\mathcal{P}_i$, as for the rectangles, the condition for the whole family contains the conditions for the smaller ones.

The events $\{X \le x\}$, $x \in \mathbb{R}$, form a π-system that generates $\sigma(X)$. So the theorem gives the criterion of P1 for independence in terms of distribution functions, @exr:indep-joint-cdf: real random variables $X_1, \ldots, X_n$ are independent if and only if
$$ \mathbb{P}(X_1 \le x_1, \ldots, X_n \le x_n) = \prod_{k=1}^{n} \mathbb{P}(X_k \le x_k) \quad \text{for all } x_1, \ldots, x_n \in \mathbb{R} . $$
For the coin tosses of Chapter 1, the cylinders $\{X_1 = b_1, \ldots, X_n = b_n\}$ have the probability $2^{-n}$, so $\mathbb{P}(X_1 = b_1, \ldots, X_n = b_n) = \prod_{i \le n} \mathbb{P}(X_i = b_i)$. For a subfamily $J \subseteq \{1, \ldots, n\}$, sum over the values of the coordinates outside $J$, and the product rule holds for $J$ too. Each class $\{\varnothing, \{X_i = 0\}, \{X_i = 1\}, \Omega\}$ is a π-system that generates $\sigma(X_i)$. So by the theorem the tosses of the three models of @prop:pspace-three-models are independent.

## Blocks of an independent family

An independent sequence can be cut into blocks, as in the monkey example of P1 (@ex:cp-monkey). Each block gives a σ-algebra. The next theorem says that these σ-algebras are again independent. It is used in almost every proof of this chapter.

@fig:indep-grouping shows such blocks for twelve variables.

::: figure fig:indep-grouping {fig=p3-indep-grouping width=1.0}
The variables $X_1, \ldots, X_{12}$ of an independent sequence, cut into the blocks $\{1, 2, 3\}$, $\{4, 5\}$, $\{6, \ldots, 9\}$ and $\{10, 11, 12\}$. Each block generates a σ-algebra. By @thm:indep-grouping the four σ-algebras are independent.
:::

::: theorem thm:indep-grouping (Grouping lemma)
Let $(\mathcal{F}_i)_{i \in I}$ be independent σ-algebras, and let $(I_k)_{k \in K}$ be disjoint subsets of $I$. Put $\mathcal{G}_k = \sigma\big(\bigcup_{i \in I_k} \mathcal{F}_i\big)$. Then the σ-algebras $(\mathcal{G}_k)_{k \in K}$ are independent.
:::

::: proof
Let $\mathcal{P}_k$ be the class of the finite intersections $A_{i_1} \cap \cdots \cap A_{i_m}$ with distinct indices $i_1, \ldots, i_m$ in $I_k$ and $A_{i_l} \in \mathcal{F}_{i_l}$. The intersection of two such sets is again one, after the sets with the same index are joined, since each $\mathcal{F}_i$ is closed under intersections. So $\mathcal{P}_k$ is a π-system, and it generates $\mathcal{G}_k$, because it contains each $\mathcal{F}_i$ with $i \in I_k$.

Take a finite set $L \subseteq K$ and a set $B_k \in \mathcal{P}_k$ for each $k \in L$. Each $B_k$ is an intersection of events from distinct $\mathcal{F}_i$ with $i \in I_k$, and the blocks $I_k$ are disjoint. So all these events come from distinct σ-algebras, and @eq:indep-product-rule for the $\mathcal{F}_i$ gives
$$ \mathbb{P}\Big( \bigcap_{k \in L} B_k \Big) = \prod_{k \in L} \prod_{l} \mathbb{P}(A_{i_l}) = \prod_{k \in L} \mathbb{P}(B_k) . $$
So the classes $\mathcal{P}_k$ are independent, and @thm:indep-pi-system finishes the proof.
:::

A function of a block is measurable for the σ-algebra of the block. So for an independent sequence $X_1, X_2, \ldots$, the variables $X_1 + X_2 + X_3$, $\max(X_4, X_5)$ and $\limsup_n X_n$ are independent, since they use the disjoint blocks $\{1, 2, 3\}$, $\{4, 5\}$ and $\{6, 7, \ldots\}$. The last variable needs the infinite block: $\limsup_n X_n$ does not depend on $X_1, \ldots, X_5$, and it is measurable for $\sigma(X_6, X_7, \ldots)$.

::: pitfall pit:indep-overlap (Blocks must be disjoint)
The blocks $\{1, 2\}$ and $\{2, 3\}$ share the place $2$, and the grouping lemma says nothing about them. For fair bits $B_1, B_2, B_3$, the sums $B_1 + B_2$ and $B_2 + B_3$ are not independent: $\mathbb{P}(B_1 + B_2 = 2, B_2 + B_3 = 0) = 0$, and each factor is $\frac14$. The run events of @sec:indep-borel-cantelli overlap in this way, and their proof must treat the overlaps.
:::

::: check chk:indep-generators
1. On two dice, are the events $\{X \text{ is even}\}$ and $\{X + Y = 7\}$ independent? Are the σ-algebras $\sigma(X)$ and $\sigma(\mathbf{1}\{X + Y = 7\})$ independent?
2. Why does @thm:indep-pi-system need each $\mathcal{P}_i$ to be a π-system? Give two classes that are independent, while their σ-algebras are not. Hint: use the three events of the XOR example in P1.
3. For an independent sequence $X_1, X_2, \ldots$, are $\sum_{n \ge 1} X_{2n}$ and $\sum_{n \ge 1} X_{2n - 1}$ independent, when both series converge?
:::
