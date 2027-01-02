---
title: Words and pairs of tableaux
---

A word is a finite sequence $w = w_1 w_2 \cdots w_n$ of positive integers, the letters of $w$. A permutation $w \in S_n$ is a word in which each of $1, \dots, n$ occurs once. This section inserts the letters of a word one after another, and it records the growth of the tableau in a second tableau.

## The two tableaux of a word

::: definition def:rskc-pq (Insertion tableau and recording tableau) {lean="none: Mathlib has no row insertion"}
Let $w = w_1 \cdots w_n$ be a word. Its *insertion tableau* is

$$ P(w) = \bigl( \cdots \bigl( (\varnothing \leftarrow w_1) \leftarrow w_2 \bigr) \cdots \bigr) \leftarrow w_n . $$

Its **recording tableau** $Q(w)$ has the same shape as $P(w)$. Its entry in a cell is $k$ if the insertion of $w_k$ created this cell.
:::

By @prop:rskc-insertion, $P(w)$ is a semistandard tableau, and its entries are the letters of $w$. The shapes of the tableaux $P(w_1 \cdots w_k)$ for $k = 0, 1, \dots, n$ grow by one cell at each step, and each new cell is a corner of the new shape. So they form a chain $\varnothing = \lambda^0 \subset \lambda^1 \subset \dots \subset \lambda^n$ in Young's lattice (@def:ptab-young-lattice). $Q(w)$ is the standard tableau of this chain in @prop:ptab-chains: the entry $k$ sits in the cell of $\lambda^k$ that is not in $\lambda^{k-1}$. In particular $Q(w)$ is a standard tableau with $n$ cells.

@fig:rskc-pairs shows the pairs of the six permutations in $S_3$. In the game of @sec:rskc-opening, $w = 3\,1\,4\,1\,5\,9\,2\,6$, with $P(w) = 1\,1\,2\,6 \mid 3\,4\,5\,9$ and $Q(w) = 1\,3\,5\,6 \mid 2\,4\,7\,8$.

## The bijection

::: theorem thm:rskc-robinson-schensted (The Robinson-Schensted correspondence) {lean="none: Mathlib has no row insertion"}
Let $n \ge 0$.

1. The map $w \mapsto (P(w), Q(w))$ is a bijection from the words of length $n$ to the pairs $(P, Q)$ of the same shape with $n$ cells. Here $P$ is a semistandard tableau and $Q$ is a standard tableau.
2. It maps $S_n$ onto the pairs $(P, Q)$ of standard tableaux of the same shape with $n$ cells.

The bijection in part 2 is the **Robinson-Schensted correspondence**.
:::

::: proof
Part 1, by induction on $n$. For $n = 0$ both sets have one element: the empty word and the pair of empty tableaux. Let $n \ge 1$. We match the pairs $(P, Q)$ with $n$ cells and the triples $(P', Q', x)$. In a triple, $(P', Q')$ is a pair with $n - 1$ cells and $x$ is a positive integer.

Start with $(P', Q', x)$. Let $P = P' \leftarrow x$ and let $c$ be the new cell. Let $Q$ be $Q'$ with the entry $n$ in the cell $c$. The cell $c$ is a corner of the shape of $P$ by @prop:rskc-insertion. Also $n$ is greater than all entries of $Q'$. So $Q$ is a standard tableau. Conversely, start with $(P, Q)$. The entry $n$ of $Q$ is its greatest entry, so no entry of $Q$ lies to its right or below it. Thus its cell $c$ is a corner. Reverse bumping from $c$ gives $P'$ and $x$, and $Q'$ is $Q$ without the cell $c$. By part 3 of @prop:rskc-insertion the two maps are inverse to each other.

By the definition, $P(w) = P(w_1 \cdots w_{n-1}) \leftarrow w_n$, and $Q(w)$ is $Q(w_1 \cdots w_{n-1})$ with $n$ in the new cell. So the map $w \mapsto (P(w), Q(w))$ is the composite of three bijections. The first takes $w$ to the pair $(w_1 \cdots w_{n-1}, w_n)$. The second applies the induction hypothesis to the first entry, and the third is the match above.

Part 2. The entries of $P(w)$ are the letters of $w$. So $w$ is a permutation of $1, \dots, n$ if and only if each of $1, \dots, n$ occurs once in $P(w)$. For a semistandard tableau with $n$ cells, this holds if and only if it is standard.
:::

For the inverse map, repeat reverse bumping from the cell of the greatest entry of $Q$. Take $P = 1\,3 \mid 2$ and $Q = 1\,2 \mid 3$. The entry $3$ of $Q$ is in the cell $(2, 1)$. Reverse bumping takes $2$ out of this cell, and $2$ takes the place of $1$ in row $1$. So $w_3 = 1$, and we go on with $P = 2\,3$ and $Q = 1\,2$. Now the entry $2$ of $Q$ is in the cell $(1, 2)$, so $w_2 = 3$, and the rest is $w_1 = 2$. Thus $w = 2\,3\,1$, as in @fig:rskc-pairs.

Count both sides of part 2. The number of standard tableaux of shape $\lambda$ is $f^\lambda$, so

$$ \sum_{\lambda \vdash n} (f^\lambda)^2 = n! . $$ {#eq:rskc-sum-squares}

This is @cor:ptab-sum-squares again, now with a bijective proof. Part 1 with the letters $1, \dots, m$ counts the words in a similar way. By @def:schf-schur, the number of semistandard tableaux of shape $\lambda$ with entries at most $m$ is $s_\lambda(1, \dots, 1)$, with $m$ ones. So $m^n = \sum_{\lambda \vdash n} f^\lambda s_\lambda(1, \dots, 1)$.

## The first row

The first row of $P(w)$ is short when the letters of $w$ often go down. The next theorem makes this exact. A *weakly increasing subsequence* of $w$ is a sequence $w_{i_1} \le w_{i_2} \le \dots \le w_{i_k}$ with $i_1 < i_2 < \dots < i_k$, and $k$ is its length.

::: theorem thm:rskc-schensted (Schensted's theorem) {lean="none: Mathlib has no row insertion"}
Let $w$ be a word. The length of the first row of $P(w)$ is the greatest length of a weakly increasing subsequence of $w$. In particular, for $w \in S_n$ it is the greatest length of an increasing subsequence of $w$.
:::

::: proof
Let $1 \le s \le n$. Let $h(s)$ be the greatest length of a weakly increasing subsequence of $w$ that ends with the letter $w_s$ at the place $s$. Let $P_t = P(w_1 \cdots w_t)$. We prove by induction on $t$ the following claim. The first row of $P_t$ has the length $L_t = \max \{ h(s) : s \le t \}$. For each $j \le L_t$, its entry $P_t(1, j)$ is $w_s$, where $s$ is the last place $s \le t$ with $h(s) = j$.

For $t = 0$ the first row is empty and there is nothing to prove. Let $t \ge 1$, let $x = w_t$, and let $m = \max \{ h(s) : s < t, \ w_s \le x \}$, with $m = 0$ if no such $s$ exists. Then $h(t) = m + 1$. The first row of $P_{t-1}$ increases weakly, so its entries that are at most $x$ form an initial segment, in the columns $1, \dots, m'$. The letter $x$ goes into the column $m' + 1$ of row $1$. We show that $m' = m$.

First, $m' \ge m$. Let $m \ge 1$ and take $s < t$ with $w_s \le x$ and $h(s) = m$. Let $s'$ be the last place before $t$ with $h(s') = m$, so $P_{t-1}(1, m) = w_{s'}$ by the claim for $t - 1$. If $s' > s$, then $w_{s'} < w_s$, since otherwise $w_s \le w_{s'}$ would give $h(s') \ge m + 1$. So $P_{t-1}(1, m) = w_{s'} \le w_s \le x$, and the column $m$ lies in the initial segment. Second, $m' \le m$. If $m' \ge 1$, then $P_{t-1}(1, m') = w_s$ for a place $s < t$ with $h(s) = m'$ and $w_s \le x$. By the definition of $m$, $m' \le m$.

So $x$ goes into the column $m + 1 = h(t)$ of row $1$. It replaces the entry there, or it goes to the end of the row if $m = L_{t-1}$. The other entries of row $1$ do not change. After this step, $P_t(1, h(t)) = w_t$, and $t$ is the last place up to $t$ with this value of $h$. For all other $j$ the last place with $h = j$ is the same as before. This proves the claim for $t$. For $t = n$ the claim gives the theorem.
:::

For the cards of @sec:rskc-opening the numbers $h(1), \dots, h(8)$ are $1, 1, 2, 2, 3, 4, 3, 4$. The last places with $h = 1, 2, 3, 4$ are $2, 4, 7, 8$. Their letters $1, 1, 2, 6$ are the first row of $P(w)$, as the claim in the proof says. For a permutation, the insertion into row $1$ is the patience sorting of D1 (@alg:patience-sorting). A card goes on the leftmost pile whose top card is greater. The top cards of the piles are the entries of row $1$. The number of rows of $P(w)$ is the greatest length of a strictly decreasing subsequence. @thm:rskc-greene proves this as the case $k = 1$ of its second part.

## Descents

The recording tableau sees the descents of the word. A descent of $w$ is a place $i$ with $w_i > w_{i+1}$ (@def:pst-descent). A descent of a standard tableau $Q$ is a number $j$ such that $j + 1$ lies in a lower row than $j$ (@def:qsym-tableau-descent).

::: proposition prop:rskc-descents (Descents go to the recording tableau) {lean="none: Mathlib has no row insertion"}
For every word $w$ of length $n$, $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$. Hence $\operatorname{maj}(w) = \operatorname{maj}(Q(w))$, and

$$ \sum_{w \in S_n} q^{\operatorname{maj}(w)} = \sum_{\lambda \vdash n} f^\lambda \sum_{T \in \operatorname{SYT}(\lambda)} q^{\operatorname{maj}(T)} , \qquad h_1^n = \sum_{\lambda \vdash n} f^\lambda s_\lambda . $$ {#eq:rskc-h1n}
:::

::: proof
Let $1 \le i < n$ and $T = P(w_1 \cdots w_{i-1})$. The entries $i$ and $i + 1$ of $Q(w)$ are in the new cells of $T \leftarrow w_i$ and of $(T \leftarrow w_i) \leftarrow w_{i+1}$. If $w_i \le w_{i+1}$, part 1 of @lem:rskc-row-bumping puts $i + 1$ weakly above $i$, so $i$ is not a descent of $Q(w)$. If $w_i > w_{i+1}$, part 2 puts $i + 1$ strictly below $i$, so $i$ is a descent of $Q(w)$. This proves $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$, and the major index is the sum of the descents in both cases (@def:pst-major-index).

By @thm:rskc-robinson-schensted, for each $T \in \operatorname{SYT}(\lambda)$ exactly $f^\lambda$ permutations have $Q(w) = T$, one for each choice of $P(w)$. This gives the first formula. For the second, @eq:qsym-h1n gives $h_1^n = \sum_{w \in S_n} F_{n, \operatorname{Des}(w)}$. Replace $\operatorname{Des}(w)$ by $\operatorname{Des}(Q(w))$ and group the $w$ by their pair. Then

$$ h_1^n = \sum_{\lambda \vdash n} f^\lambda \sum_{T \in \operatorname{SYT}(\lambda)} F_{n, \operatorname{Des}(T)} = \sum_{\lambda \vdash n} f^\lambda s_\lambda $$

by @eq:qsym-schur.
:::

For the cards of @sec:rskc-opening, $\operatorname{Des}(3\,1\,4\,1\,5\,9\,2\,6) = \{1, 3, 6\}$. In $Q(w) = 1\,3\,5\,6 \mid 2\,4\,7\,8$ the entries $2$, $4$ and $7$ lie in row $2$, below $1$, $3$ and $6$, so $\operatorname{Des}(Q(w)) = \{1, 3, 6\}$ too. Our test program checked $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$ for all permutations with $n \le 7$. It also checked that $\operatorname{maj}(w)$ has the distribution $[n]!$ of @sec:qsym-major-index on $S_n$ for $n \le 7$.

::: check chk:rskc-robinson-schensted
1. Compute $P(w)$ and $Q(w)$ for $w = 4\,1\,3\,2$.
2. Check $\operatorname{Des}(w) = \operatorname{Des}(Q(w))$ for the word of item 1.
3. Find the permutation $w \in S_3$ with $P(w) = 1\,2 \mid 3$ and $Q(w) = 1\,3 \mid 2$ by reverse bumping.
:::
