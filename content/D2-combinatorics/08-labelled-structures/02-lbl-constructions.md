---
title: Labelled constructions
---

The product of Chapter 7 puts two objects side by side. For labelled objects this gives an object with two labels 1, two labels 2 and so on, which is not an object on $[n]$. The labelled product shares out the labels instead, and D1 already found its operation on series. This section defines it and builds the sequences, sets and cycles from it.

## The labelled product

::: definition def:lbl-labelled-product (Labelled product) {lean="none: this library has only the counting sequence of the labelled product, not the class of the pairs"}
Let $\mathcal{A}$ and $\mathcal{B}$ be labelled classes, and let $\alpha \in \mathcal{A}_k$ and $\beta \in \mathcal{B}_m$. A labelled product of $\alpha$ and $\beta$ is a pair $(\iota_S(\alpha), \iota_T(\beta))$, where $S$ and $T$ split $[k + m]$ into two sets with $\lvert S \rvert = k$ and $\lvert T \rvert = m$. The **labelled product** $\mathcal{A} \star \mathcal{B}$ is the class of all labelled products of the objects of $\mathcal{A}$ and $\mathcal{B}$, with the size $k + m$.
:::

A labelled product of $\alpha$ and $\beta$ is an object on $[k + m]$, so $\mathcal{A} \star \mathcal{B}$ is a labelled class. @fig:lbl-relabel shows one of the products of a cyclic permutation of size 3 and an edge of size 2.

::: figure fig:lbl-relabel {fig=d2-lbl-relabel width=0.9}
A labelled product. On the left, a cycle on $[3]$ and an edge on $[2]$, each in its own colour. The labels $\{2, 4, 5\}$ go to the cycle and $\{1, 3\}$ go to the edge, with the order kept in each part. On the right is the product, an object on $[5]$. The other 9 ways to choose the set of the cycle give the other 9 products.
:::

::: theorem thm:lbl-product (The labelled product)
Let $\mathcal{A}$ and $\mathcal{B}$ be labelled classes. Then $\mathcal{A} \star \mathcal{B}$ has the exponential generating function $A(x) B(x)$. Its counting sequence is
$$ c_n = \sum_{k=0}^{n} \binom{n}{k} a_k b_{n-k} . $$ {#eq:lbl-product}
:::

::: proof
A labelled product determines $S$, as the set of labels of its first part, and it determines $\alpha$ and $\beta$, as the reductions of its two parts. So different triples $(\alpha, \beta, S)$ give different products. For $\lvert \alpha \rvert = k$ and $\lvert \beta \rvert = n - k$ there are $\binom{n}{k}$ choices of $S$, and this gives @eq:lbl-product. By @prop:gf-binomial-convolution, the sequence $c_n$ has the exponential generating function $A(x) B(x)$.
:::

::: lean thm:lbl-product
:::

The product is associative up to isomorphism. A product of $k$ objects shares out the labels into $k$ sets in a fixed order, and the product of $k$ classes has the series $A_1(x) \cdots A_k(x)$. The product with $\mathcal{U}$, the class of the urns, adds a set of labels that carry no structure. For example, a permutation is a derangement of some set of labels together with an urn of fixed points, so $\mathcal{P} \cong \mathcal{D} \star \mathcal{U}$. This is the equation $1/(1 - x) = D(x) \exp x$ that D1 used for the derangements.

## Sequences

Let $\mathcal{A}$ be a labelled class with $a_0 = 0$. The class $\operatorname{SEQ}_k(\mathcal{A})$ is the product $\mathcal{A} \star \dots \star \mathcal{A}$ with $k$ factors, and $\operatorname{SEQ}(\mathcal{A})$ is the sum of these classes over all $k \ge 0$. By @thm:lbl-product its series is $\sum_k A(x)^k = 1/(1 - A(x))$, as for the unlabelled sequences. The condition $a_0 = 0$ makes the sum finite in each size, as in @thm:smb-sequence.

The permutations in one-line notation are the sequences of atoms. Indeed, $\operatorname{SEQ}_n(\mathcal{Z})$ has one object for each way to put the labels $1, \dots, n$ on $n$ atoms in a row, and $1/(1 - x)$ is the series of $\mathcal{P}$. The nonempty urns $\mathcal{U}_{\ge 1}$ have the series $\exp x - 1$, and $\operatorname{SEQ}(\mathcal{U}_{\ge 1})$ is the class of the ordered set partitions, the partitions of $[n]$ into blocks in a given order. Their series is
$$ \frac{1}{1 - (\exp x - 1)} = \frac{1}{2 - \exp x} , $$ {#eq:lbl-fubini}
with the counts $1, 1, 3, 13, 75, 541$ for $n \le 5$. They are the [Fubini numbers]{.idx}, the sums over $k$ of the surjection counts $\operatorname{Sur}(n, k)$ of D1.

## Sets and cycles

The objects of $\operatorname{SEQ}_k(\mathcal{A})$ have a first part, a second part and so on. Many structures have parts with no order, such as the cycles of a permutation or the blocks of a set partition.

::: definition def:lbl-set-construction (Labelled sets and cycles) {lean="none: this library has only the counting sequences of the set and cycle constructions, not the classes of objects"}
Let $\mathcal{A}$ be a labelled class with $a_0 = 0$, and let $k \ge 0$. An object $(\gamma_1, \dots, \gamma_k)$ of $\operatorname{SEQ}_k(\mathcal{A})$ has the parts $\gamma_1, \dots, \gamma_k$.

1. The class $\operatorname{SET}_k(\mathcal{A})$ has the sets $\{\gamma_1, \dots, \gamma_k\}$ of the parts of these objects. The **set construction** $\operatorname{SET}(\mathcal{A})$ is the sum of these classes over $k \ge 0$.
2. For $k \ge 1$, the class $\operatorname{CYC}_k(\mathcal{A})$ has the objects of $\operatorname{SEQ}_k(\mathcal{A})$ up to rotation, so that $(\gamma_1, \dots, \gamma_k)$ and $(\gamma_{j+1}, \dots, \gamma_k, \gamma_1, \dots, \gamma_j)$ give the same cycle. The **labelled cycle construction** $\operatorname{CYC}(\mathcal{A})$ is the sum of these classes over $k \ge 1$.
:::

The parts of a labelled object have label sets that do not meet, and each is nonempty because $a_0 = 0$. So the parts are $k$ different objects. This is the fact behind the next theorem, and it fails for unlabelled objects, where two parts can be equal.

::: theorem thm:lbl-set-cycle (Sets and cycles) {lean="none: needs `exp` and `log` of power series under `subst` (no `log` in Mathlib)"}
Let $\mathcal{A}$ be a labelled class with $a_0 = 0$. Then
$$ \operatorname{SET}_k(\mathcal{A})(x) = \frac{A(x)^k}{k!} , \qquad \operatorname{CYC}_k(\mathcal{A})(x) = \frac{A(x)^k}{k} , $$
and so
$$ \operatorname{SET}(\mathcal{A})(x) = \exp A(x) , \qquad \operatorname{CYC}(\mathcal{A})(x) = \log \frac{1}{1 - A(x)} . $$ {#eq:lbl-set-cycle}
:::

::: proof
Let $\{\gamma_1, \dots, \gamma_k\}$ be an object of $\operatorname{SET}_k(\mathcal{A})$. Its parts are $k$ different objects, so exactly $k!$ sequences of $\operatorname{SEQ}_k(\mathcal{A})$ give it, one for each order of the parts. All these sequences have the same size. So $\operatorname{SET}_k(\mathcal{A})$ has $1/k!$ times as many objects of each size as $\operatorname{SEQ}_k(\mathcal{A})$, and its series is $A(x)^k/k!$.

For a cycle, a rotation by $j$ with $0 < j < k$ moves the part $\gamma_1$ to another place. The new sequence has a different part in the first place, so it is a different sequence. So exactly $k$ sequences give each cycle, and $\operatorname{CYC}_k(\mathcal{A})$ has the series $A(x)^k/k$. The sums over $k$ are the series @eq:smb-exp-log with $A(x)$ in place of $A$.
:::

@fig:lbl-dictionary sets the labelled constructions beside the unlabelled ones of Chapter 7. The sum and the sequence have the same operations in both columns. The multiset and the cycle of Chapter 7 need the series $B(x^k)$ for the objects that repeat. In the labelled column no object repeats, and only the term with $k = 1$ is left.

::: figure fig:lbl-dictionary {fig=d2-lbl-dictionary width=1.0}
The two dictionaries side by side. Each row names a construction, with the operation on ordinary generating functions in the unlabelled column and the operation on exponential generating functions in the labelled column. The labelled operations are the terms with $k = 1$ of the unlabelled ones, coloured in both columns.
:::

## First examples

The dictionary gives the series of the classes of @sec:lbl-classes from the atom.

1. An urn of size $n$ is a set of $n$ atoms, so $\mathcal{U} = \operatorname{SET}(\mathcal{Z})$ and $U(x) = \exp x$.
2. A cyclic permutation is a cycle of atoms, so $\mathcal{K} = \operatorname{CYC}(\mathcal{Z})$ and $K(x) = \log \frac{1}{1 - x}$.
3. A permutation is the set of its cycles, by the [[cycle-decomposition|cycle decomposition]] and its uniqueness (@thm:cycle-decomposition-unique). So $\mathcal{P} \cong \operatorname{SET}(\operatorname{CYC}(\mathcal{Z}))$, and $\exp \log \frac{1}{1 - x} = \frac{1}{1 - x}$ by @lem:smb-exp-log.
4. A set partition is a set of nonempty urns, its blocks. So $\mathcal{S} = \operatorname{SET}(\mathcal{U}_{\ge 1})$, and
$$ \sum_{n \ge 0} B_n \frac{x^n}{n!} = \exp \bigl( \exp x - 1 \bigr) . $$ {#eq:lbl-bell-egf}

The series @eq:lbl-bell-egf is the sum that @exr:gf-bell-egf of D1 found term by term, now in one line. Its derivative is $\exp x \exp(\exp x - 1)$, by part 2 of @lem:smb-exp-log, and the coefficients give the recurrence $B_{n+1} = \sum_k \binom{n}{k} B_k$ of D1.

::: check chk:lbl-constructions
1. How many objects of size 5 has $\mathcal{Z} \star \mathcal{K}$, and what are they?
2. Use @eq:lbl-fubini to compute the number of ordered set partitions of $[4]$, and check it as $\sum_k \operatorname{Sur}(4, k)$.
3. Describe the permutations with exactly 2 cycles by a construction, and find their number for $n = 4$.
:::
