---
title: The standard basis
---

The polytabloids span $S^\lambda$, but there are $n!$ of them and they are far from independent. This section shows that the polytabloids of the standard tableaux form a basis. Independence comes from an order on tabloids, and spanning comes from relations that rewrite any polytabloid.

## Dominance for tabloids

For a tabloid $\{t\}$ of shape $\lambda$ and $k = 1, \dots, n$, let $m_{ik}(t)$ be the number of entries $\le k$ in the first $i$ rows of $\{t\}$. We say that $\{s\}$ dominates $\{t\}$, and write $\{s\} \trianglerighteq \{t\}$, if $m_{ik}(s) \ge m_{ik}(t)$ for all $i$ and $k$. If all these numbers agree, then each row holds the same numbers, so $\{s\} = \{t\}$. So this is a partial order, and we write $\{s\} \triangleright \{t\}$ when $\{s\} \trianglerighteq \{t\}$ and $\{s\} \ne \{t\}$. Small numbers in high rows make a tabloid large. @fig:ytab-dominance-tabloids shows the order on the six tabloids of shape $(2, 2)$.

::: figure fig:ytab-dominance-tabloids {fig=a8-ytab-dominance-tabloids width=0.95}
The dominance order on the six tabloids of shape $(2, 2)$, with the larger tabloids higher and an edge for each cover. The tabloid $\{12|34\}$ is the largest and $\{34|12\}$ the smallest. The tabloids $\{14|23\}$ and $\{23|14\}$ are not comparable.
:::

::: lemma lem:ytab-dominance-tabloids (Dominance for tabloids) {lean="none: the statement is a combinatorial fact about partitions and fillings, whose proof is long and left to a later pass"}
Let $t$ be a Young tableau of shape $\lambda$.

1. If $k < l$ and $k$ lies in a lower row of $\{t\}$ than $l$, then $(k\ l)\{t\} \triangleright \{t\}$.
2. If $t$ is standard and $q \in C_t$ with $q \ne 1$, then $\{qt\} \triangleleft \{t\}$.
:::

::: proof
1. Let $l$ lie in row $a$ and $k$ in row $b$, with $a < b$, and put $s = (k\ l)t$. For $r < k$ and for $r \ge l$, the entries $\le r$ lie in the same rows of $s$ and $t$. For $k \le r < l$, the entry $k$ moves from row $b$ up to row $a$, and the other entries $\le r$ stay. So $m_{ir}(s) = m_{ir}(t) + 1$ for $a \le i < b$, and $m_{ir}(s) = m_{ir}(t)$ for the other $i$.
2. Call two numbers of a column of a tableau an inversion if the larger one lies above the smaller one. We prove the claim for $s = qt$ by induction on the number of inversions of $s$. The columns of $s$ hold the same sets as the columns of $t$. If $s$ has no inversion, its columns increase, so $s = t$ and $q = 1$. Otherwise some column of $s$ has two adjacent boxes with $l$ above $k$ and $k < l$. Swapping them gives $s' = (k\ l)s = (k\ l)q\,t$, with $(k\ l)q \in C_t$ and one inversion fewer. By part 1, $\{s\} \triangleleft \{s'\}$. By induction, $\{s'\} \trianglelefteq \{t\}$, with equality when $s' = t$. So $\{s\} \triangleleft \{t\}$.
:::

So for a standard $t$, the tabloid $\{t\}$ occurs in $e_t$ with the coefficient $1$, and every other tabloid of $e_t$ lies strictly below it.

## Garnir relations

For a set $A$ of numbers, let $S_A$ be the group of the permutations of $A$ that fix all other numbers.

::: proposition prop:ytab-garnir (Garnir relations) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
Let $t$ be a Young tableau of shape $\lambda$. Let $A$ be a set of numbers in column $j$ of $t$ and $B$ a set of numbers in column $j + 1$, with $|A| + |B| > \lambda'_j$. Let $\pi$ run over a set of representatives of the left cosets of $S_A \times S_B$ in $S_{A \cup B}$. Then
$$ \sum_\pi \varepsilon(\pi)\, e_{\pi t} = 0 . $$ {#eq:ytab-garnir}
:::

::: proof
Put $G = S_{A \cup B}$ and $G^- = \sum_{\sigma \in G}\varepsilon(\sigma)\sigma$. Let $q \in C_t$. In $qt$, the numbers of $A$ still lie in column $j$, and those of $B$ in column $j + 1$, each in a different row. These two columns have at most $\lambda'_j$ rows. Since $|A| + |B| > \lambda'_j$, some row of $qt$ holds an $a \in A$ and a $b \in B$. The transposition $(a\ b)$ lies in $G$ and fixes $\{qt\}$. As in part 1 of @lem:ytab-submodule, split $G$ into cosets of $\{1, (a\ b)\}$ to get $G^-\{qt\} = 0$. So $G^-e_t = \sum_q \varepsilon(q)G^-\{qt\} = 0$. Now let $H = S_A \times S_B$ and $H^- = \sum_{h \in H}\varepsilon(h)h$. Then $G^- = \sum_\pi \varepsilon(\pi)\pi H^-$. Since $H \subseteq C_t$, @lem:ytab-polytabloid-action gives $H^-e_t = \sum_h \varepsilon(h)^2 e_t = |H|e_t$. So $0 = G^-e_t = |H|\sum_\pi \varepsilon(\pi)\pi e_t$, which is @eq:ytab-garnir.
:::

Each identity @eq:ytab-garnir is a **Garnir relation**. It is used when a row of $t$ has a descent. Let the columns of $t$ increase, and let $t(i, j) > t(i, j + 1)$. Take for $A$ the numbers of column $j$ from row $i$ down, and for $B$ the numbers of column $j + 1$ from row $1$ to row $i$. Then $|A| + |B| = \lambda'_j + 1$, and every number of $B$ is smaller than every number of $A$:
$$ t(1, j + 1) < \dots < t(i, j + 1) < t(i, j) < t(i + 1, j) < \cdots . $$
A coset of $S_A \times S_B$ is fixed by the set that moves into the places of $A$. So we can take for $\pi$ the permutations that swap a set $A' \subseteq A$ with a set $B' \subseteq B$ of the same size. The term $\pi = 1$ is $e_t$, and the relation writes $e_t$ through the other terms. @fig:ytab-garnir shows the case $t = 12|43$, with $A = \{4\}$ and $B = \{2, 3\}$. The terms for $(2\ 4)$ and $(3\ 4)$ give $e_{12|43} = e_{14|23} + e_{12|34}$. Sorting the second column of $14|23$ gives $e_{14|23} = -e_{13|24}$, so
$$ e_{12|43} = e_{12|34} - e_{13|24} . $$

::: figure fig:ytab-garnir {fig=a8-ytab-garnir width=0.95}
One step of straightening for shape $(2, 2)$. The tableau $12|43$ has the descent $4 > 3$ in its second row. The Garnir relation for $A = \{4\}$ and $B = \{2, 3\}$ writes its polytabloid through the standard tableaux $12|34$ and $13|24$.
:::

## The basis

::: theorem thm:ytab-standard-basis (The standard basis) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
The polytabloids $e_t$ of the standard tableaux $t$ of shape $\lambda$ form a basis of $S^\lambda$. Every polytabloid is a combination of them with integer coefficients.
:::

::: proof
Independence. A standard tableau has increasing rows, so it is fixed by its tabloid, and distinct standard tableaux $t_1, \dots, t_m$ have distinct tabloids. Suppose $\sum_k c_k e_{t_k} = 0$ with some $c_k \ne 0$. Among the $t_k$ with $c_k \ne 0$, choose one, $t_1$ say, with $\{t_1\}$ maximal. By part 2 of @lem:ytab-dominance-tabloids, each tabloid of $e_{t_k}$ is $\trianglelefteq \{t_k\}$. So $\{t_1\}$ occurs in no other $e_{t_k}$ with $c_k \ne 0$, since $\{t_1\} \triangleleft \{t_k\}$ would contradict maximality. Its coefficient in the sum is $c_1 \ne 0$, which is a contradiction.

Spanning. By @lem:ytab-polytabloid-action, $e_{qt} = \pm e_t$ for $q \in C_t$. So every polytabloid is $\pm e_t$ for a tableau $t$ whose columns increase. For such $t$ and for $k \le n$, let $c_{jk}(t)$ be the number of entries $\le k$ in the first $j$ columns. Write $[s] \triangleright [t]$ if $c_{jk}(s) \ge c_{jk}(t)$ for all $j, k$, with some inequality strict. Suppose that some $e_t$ is not an integer combination of standard polytabloids, and choose such a $t$ with $[t]$ maximal. Then $t$ is not standard, so a row has a descent. Apply the Garnir relation above: $e_t = -\sum_{\pi \ne 1}\varepsilon(\pi)e_{\pi t}$, and $e_{\pi t} = \pm e_s$, where $s$ sorts the columns of $\pi t$. The tableau $\pi t$ swaps $A' \subseteq A$ in column $j$ with $B' \subseteq B$ in column $j + 1$, where $|A'| = |B'| \ge 1$ and every number of $B'$ is less than every number of $A'$. For each $k$, column $j$ gains at least as many entries $\le k$ as it loses, and it gains more for $k = \max B'$. The columns $j$ and $j + 1$ together keep their set, and the other columns keep theirs. So $c_{jk}(s) \ge c_{jk}(t)$ for all $k$, with a strict inequality for $k = \max B'$, the other $c_{ik}$ do not change, and $[s] \triangleright [t]$. By the choice of $t$, each $e_s$ is an integer combination of standard polytabloids, and then so is $e_t$, a contradiction.
:::

::: corollary cor:ytab-dimension (The degree of $\chi^\lambda$) {lean="none: the proof needs the theory of the Specht modules, which Mathlib does not have, and is left to a later pass"}
$\dim S^\lambda = \chi^\lambda(1) = f^\lambda$, the number of standard tableaux of shape $\lambda$. In the basis of the standard polytabloids, every $\sigma \in S_n$ acts on $S^\lambda$ by a matrix of integers.
:::

::: proof
The first claim follows from @thm:ytab-standard-basis and @thm:ytab-irreducible. For the second, $\sigma e_t = e_{\sigma t}$ is a polytabloid, so its coordinates are integers by @thm:ytab-standard-basis.
:::

This is Young's natural representation. It improves @cor:ytab-rational from rational to integer matrices.

## Computing the matrices

The proof of independence also finds coordinates. Write a tabloid as the word of the rows of $1, 2, \dots, n$. If $\{s\} \triangleright \{t\}$, then at the first number $k$ in different rows, the definition of $m_{ik}$ shows that $k$ lies higher in $\{s\}$. So the word of $\{s\}$ is smaller in lexicographic order. Hence, for $v = \sum_t c_t e_t$ over standard $t$, the tabloid of $v$ with the smallest word is $\{t\}$ for some $t$ with $c_t \ne 0$, and its coefficient in $v$ is $c_t$.

::: algorithm alg:ytab-specht (Matrices of a Specht module)
Input: a partition $\lambda$ of $n$ and $\sigma \in S_n$. Output: the matrix of $\sigma$ on $S^\lambda$ in the basis of the standard polytabloids.

1. List the standard tableaux with @alg:ytab-standard.
2. For each standard $t$, let $v = e_{\sigma t}$ in the basis of tabloids. Repeat: take the tabloid $\{s\}$ of $v$ with the smallest word, record its coefficient $c$ as the coordinate at $s$, and subtract $ce_s$ from $v$, until $v = 0$.
3. The coordinates of $e_{\sigma t}$ form the column of $t$.
:::

```go file=examples/A8/young/young.go region=specht
for len(w) > 0 {
    top := ""
    for k := range w {
        if top == "" || k < top {
            top = k
        }
    }
    s, ok := index[top]
    if !ok {
        panic("young: the vector is not in the Specht module")
    }
    c := w[top]
    x[s] = c
    for k, a := range Polytabloid(std[s]) {
        w[k] -= c * a
        if w[k] == 0 {
            delete(w, k)
        }
    }
}
```

For $S^{(2, 1)}$, with the basis $e_{12|3}, e_{13|2}$, the program finds
$$ (1\ 2) \mapsto \begin{pmatrix} 1 & 0 \\ -1 & -1 \end{pmatrix}, \qquad (2\ 3) \mapsto \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix} . $$
The test of the package checks for $n \le 4$ that these matrices multiply like the permutations, and for $n \le 5$ that their traces are the values of $\chi^\lambda$.

::: check chk:ytab-basis
1. Is $\{13|24\} \trianglerighteq \{14|23\}$? Is $\{14|23\} \trianglerighteq \{23|14\}$?
2. Write $e_{21|3}$ in the basis $e_{12|3}, e_{13|2}$.
3. Compute the trace of the product of the two matrices above, and compare with $\chi^{(2, 1)}$ at a $3$-cycle.
:::
