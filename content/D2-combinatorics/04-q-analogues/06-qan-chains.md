---
title: Chains of subspaces and q-counting
---

A permutation of $[n]$ is an ordering of the elements. The subsets $\varnothing \subset \{a_1\} \subset \{a_1, a_2\} \subset \dots \subset [n]$ formed by the first elements of an ordering $a_1 a_2 \cdots a_n$ form a chain of subsets, and the ordering can be read off from the chain. This section counts the chains of subspaces in the same way, and collects the analogies of the chapter into a dictionary.

## Maximal chains

The subspaces of $\mathbb{F}_p^n$, ordered by inclusion, form a partial order. Its [Hasse diagram]{.idx} has a row for each dimension, and an edge from $U$ up to $V$ when $U \subset V$ and $\dim V = \dim U + 1$. A [maximal chain]{.idx} of subspaces, also called a complete [flag]{.idx}, is a sequence
$$ \{\mathbf{0}\} = U_0 \subset U_1 \subset U_2 \subset \dots \subset U_n = \mathbb{F}_p^n \qquad \text{with } \dim U_i = i . $$
It is a path from the bottom to the top of the Hasse diagram. @fig:qan-chains draws the diagram for $\mathbb{F}_2^3$, with the 7 lines and the 7 planes of @fig:qan-fano in the middle rows.

::: figure fig:qan-chains {fig=d2-qan-chains width=1.0}
The subspaces of $\mathbb{F}_2^3$ ordered by inclusion. The second row holds the lines $\langle \mathbf{v} \rangle$ spanned by the nonzero vectors, and the third row holds the planes $\mathbf{a}^{\perp} = \{\mathbf{x} : a_1 x_1 + a_2 x_2 + a_3 x_3 = 0\}$. Each line lies in 3 planes. The coloured path is one of the $7 \cdot 3 = 21$ maximal chains.
:::

The subsets of $[n]$ have $n!$ maximal chains, one for each ordering. For subspaces the factorial becomes the $q$-factorial.

::: theorem thm:qan-maximal-chains (Maximal chains of subspaces) {lean="none: rests on thm:qan-subspace-count"}
The number of maximal chains of subspaces of $\mathbb{F}_p^n$ is $[n]_p!$.
:::

::: proof
Each ordered basis $(\mathbf{v}_1, \dots, \mathbf{v}_n)$ of $\mathbb{F}_p^n$ gives the maximal chain with $U_i = \operatorname{span}(\mathbf{v}_1, \dots, \mathbf{v}_i)$. Each maximal chain arises in this way: choose $\mathbf{v}_i$ in $U_i$ outside $U_{i-1}$ for each $i$. We count the ordered bases that give a fixed chain. The vector $\mathbf{v}_i$ must lie in $U_i$, which has $p^i$ vectors, and not in $U_{i-1}$, which has $p^{i-1}$. Any such choices give the chain, so each chain comes from
$$ \prod_{i=1}^{n} (p^i - p^{i-1}) = p^{\binom{n}{2}} (p - 1)^n $$
ordered bases. Divide the number of ordered bases @eq:qan-gl-order by this number.
:::

There is a second count, step by step up the chain. The lines of $\mathbb{F}_p^n$ give $[n]_p$ choices for $U_1$. Given $U_i$, the subspaces of dimension $i + 1$ that contain it number $[n - i]_p$ (@exr:qan-containing-line asks you to prove this). So the number of chains is $[n]_p [n - 1]_p \cdots [1]_p$. For $\mathbb{F}_2^3$ the factors are $7$, $3$ and $1$, as in @fig:qan-chains.

## q-multinomial coefficients

The multinomial coefficient $\binom{n}{k_1, \dots, k_r}$ counts the words with $k_j$ letters $j$ (@thm:multinomial-count). Its $q$-analogue comes next.

::: definition def:qan-q-multinomial (q-multinomial coefficient)
Let $k_1, \dots, k_r \ge 0$ have the sum $n$. The **q-multinomial coefficient** is
$$ \binom{n}{k_1, \dots, k_r}_q = \frac{[n]_q!}{[k_1]_q! \, [k_2]_q! \cdots [k_r]_q!} . $$ {#eq:qan-q-multinomial}
:::

::: lean def:qan-q-multinomial
:::

For $r = 2$ it is the Gaussian binomial coefficient $\binom{n}{k_1}_q$. Cancel the factorials in the product of Gaussian binomials:
$$ \binom{n}{k_1, \dots, k_r}_q = \binom{k_1 + k_2}{k_2}_q \binom{k_1 + k_2 + k_3}{k_3}_q \cdots \binom{n}{k_r}_q . $$ {#eq:qan-multinomial-product}
So the $q$-multinomial coefficient is a polynomial with nonnegative integer coefficients, and its value at $q = 1$ is the multinomial coefficient. The two meanings of the Gaussian binomial carry over.

::: proposition prop:qan-multinomial-meaning (Two meanings of the q-multinomial) {lean="none: rests on the words and the subspace counts with flags"}
Let $k_1, \dots, k_r \ge 0$ have the sum $n$.

1. Over the words $u$ with $k_j$ letters $j$ for each $j$, $\sum_u q^{\operatorname{inv}(u)} = \binom{n}{k_1, \dots, k_r}_q$.
2. The number of chains $\{\mathbf{0}\} = V_0 \subset V_1 \subset \dots \subset V_r = \mathbb{F}_p^n$ of subspaces with $\dim V_j - \dim V_{j-1} = k_j$ for each $j$ is $\binom{n}{k_1, \dots, k_r}_p$.
:::

::: proof
Both parts go by induction on $r$, and the case $r = 1$ is $1 = 1$. For part 1, mark the places of the largest letter $r$ in $u$ by ones and the other places by zeros. This gives a word $u' \in W(n, k_r)$, and deleting the letters $r$ from $u$ gives a word $u''$ with $k_j$ letters $j$ for $j < r$. The pair $(u', u'')$ determines $u$. An inversion of $u$ with two letters below $r$ is an inversion of $u''$. An inversion with one letter $r$ is a letter $r$ before a smaller letter, which is an inversion of $u'$. So $\operatorname{inv}(u) = \operatorname{inv}(u') + \operatorname{inv}(u'')$, and @thm:qan-inversions-of-words and the induction hypothesis give $\binom{n}{k_r}_q \binom{n - k_r}{k_1, \dots, k_{r-1}}_q$. This is @eq:qan-multinomial-product.

For part 2, choose $V_{r-1}$ first: a subspace of dimension $n - k_r$, in $\binom{n}{n - k_r}_p = \binom{n}{k_r}_p$ ways by @thm:qan-subspace-count. The rest of the chain is a chain in $V_{r-1}$, which has a basis of $n - k_r$ vectors and so behaves as $\mathbb{F}_p^{n - k_r}$. By the induction hypothesis there are $\binom{n - k_r}{k_1, \dots, k_{r-1}}_p$ choices for it.
:::

With all $k_j = 1$, part 1 is @eq:qan-factorial-inversions and part 2 is @thm:qan-maximal-chains.

## The dictionary

@fig:qan-dictionary collects the analogies of the chapter. On the left is the finite set $[n]$ with its subsets, and on the right is the space $\mathbb{F}_q^n$ with its subspaces. Each count on the right is a polynomial in $q$, and at $q = 1$ it becomes the count on the left.

::: figure fig:qan-dictionary {fig=d2-qan-dictionary width=1.0}
The dictionary from sets to subspaces. Each row pairs an object or a rule for the set $[n]$ with its analogue for the space $\mathbb{F}_q^n$. The counts on the right become those on the left at $q = 1$.
:::

The rows follow a pattern. The size of a set becomes the dimension of a subspace. The number $n$ of elements becomes the number $[n]_q$ of lines. A union of sets becomes a sum of subspaces. The rule $|A \cup B| + |A \cap B| = |A| + |B|$ becomes @thm:dimension-of-sum. The $n!$ orderings of a set become the $[n]_q!$ maximal chains.

The dictionary is not perfect. A subset $A$ of $[n]$ has one complement, the set $[n] \setminus A$. A subspace $U$ of dimension $k$ has many complements, the subspaces $W$ of dimension $n - k$ with $U \cap W = \{\mathbf{0}\}$. Their number is $q^{k(n - k)}$, the leading term of $\binom{n}{k}_q$ (@exr:qan-containing-line). So the operations that use complements, such as inclusion and exclusion, change form. Chapter 9 compares the two orders through their Möbius functions.

A reading of the dictionary pretends that the left column is the case of a field with one element, and many results about finite fields have a version for sets in this sense. There is no field with one element, but the pattern guides the search for $q$-analogues. D5 uses the right column directly: a linear code is a subspace of $\mathbb{F}_q^n$, and the counts of this chapter count codes.

::: check chk:qan-chains
1. How many maximal chains of subspaces does $\mathbb{F}_3^3$ have?
2. Compute $\binom{4}{1, 2, 1}_q$ by @eq:qan-multinomial-product, and check its value at $q = 1$.
3. Count the chains $\{\mathbf{0}\} \subset V_1 \subset \mathbb{F}_2^3$ with $\dim V_1 = 2$, and compare with part 2 of @prop:qan-multinomial-meaning.
:::
