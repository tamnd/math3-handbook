---
title: Strings and codes
---

A word of length $n$ over an alphabet $\Sigma$ is a list $u = u_1 u_2 \dots u_n$ of $n$ letters from $\Sigma$. The alphabet can be the 26 letters of English, the four bases A, C, G and T of DNA, or the two bits 0 and 1. A spell checker looks for the dictionary word nearest to a typing error. A receiver of a message looks for the code word nearest to a word with noise. Both need a distance between words.

## The Hamming distance

::: definition def:ms-hamming-distance (Hamming distance)
Let $\Sigma^n$ be the set of the words of length $n$ over the alphabet $\Sigma$. The **Hamming distance** of two words $u$ and $v$ of $\Sigma^n$ is the number of places where they differ:
$$ d_H(u, v) = \#\{ i : 1 \le i \le n, \ u_i \ne v_i \} . $$
:::

::: lean def:ms-hamming-distance
:::

For instance $d_H(\mathtt{karolin}, \mathtt{kathrin}) = 3$, since the two words differ at the places 3, 4 and 5, and $d_H(\mathtt{1011101}, \mathtt{1001001}) = 2$. The Hamming distance is a metric on $\Sigma^n$. It is at least 0, and it is 0 only when the words agree at each place. It is symmetric. For the triangle inequality, take three words $u$, $v$ and $w$. If $u_i \ne w_i$ at some place $i$, then $u_i \ne v_i$ or $v_i \ne w_i$, since otherwise $u_i = v_i = w_i$. So the set of the places where $u$ and $w$ differ lies in the union of two sets: the places where $u$ and $v$ differ and the places where $v$ and $w$ differ. Counting gives $d_H(u, w) \le d_H(u, v) + d_H(v, w)$.

For bits there is a picture. A word of $\{0, 1\}^n$ is a corner of the cube $[0, 1]^n$, and $d_H(u, v)$ is the least number of edges of the cube on a path from $u$ to $v$ (@fig:ms-hamming-cube). Each edge changes one bit, so a path from $u$ to $v$ needs at least $d_H(u, v)$ edges, and changing the differing bits one by one gives a path with exactly that many. For bits, $d_H(u, v) = \sum_i |u_i - v_i|$ is also the taxicab distance $d_1$ of $\mathbb{R}^n$ between the two corners.

::: figure fig:ms-hamming-cube {fig=n3-ms-hamming-cube width=0.55}
The eight words of $\{0, 1\}^3$ as the corners of a cube; the corner of a word has its letters as coordinates. Two words are joined by an edge when they differ in one place. The filled corners are the words at distance at most 1 from $\mathtt{000}$, and the thick path of three edges shows $d_H(\mathtt{000}, \mathtt{111}) = 3$.
:::

## The edit distance

The Hamming distance only compares words of the same length, and it counts one missing letter as many errors. The words $\mathtt{abcdef}$ and $\mathtt{bcdefa}$ differ at each of the six places, although two edits turn the first into the second: delete the first letter and add it at the end. A distance between strings of any lengths counts the edits.

An edit of a string is one of three operations: insert one letter at some place, delete one letter, or substitute one letter by another. Let $\Sigma^*$ be the set of all finite strings over $\Sigma$, the empty string included.

::: definition def:ms-edit-distance (Edit distance)
The **edit distance** $d_E(s, t)$ of two strings $s$ and $t$ of $\Sigma^*$ is the least number of edits that turn $s$ into $t$.
:::

Some number of edits always suffices: delete all letters of $s$, then insert the letters of $t$. So $d_E(s, t)$ is a finite number, at most the sum of the lengths. The edit distance is also called the Levenshtein distance, after its first study [@levenshtein1966].

::: theorem thm:ms-edit-distance (The edit distance is a metric)
The edit distance is a metric on $\Sigma^*$. For two strings $s$ and $t$ of lengths $m$ and $n$,
$$ |m - n| \le d_E(s, t) \le \max(m, n) , $$
and for $m = n$ also $d_E(s, t) \le d_H(s, t)$.
:::

::: proof
No edits turn $s$ into $s$, so $d_E(s, s) = 0$. If $s \ne t$, at least one edit is needed, so $d_E(s, t) \ge 1$. For symmetry, each edit can be undone by an edit: an insertion by a deletion, a deletion by an insertion, and a substitution by a substitution. So a list of $k$ edits from $s$ to $t$, undone in the reverse order, is a list of $k$ edits from $t$ to $s$. For the triangle inequality, follow a shortest list of edits from $r$ to $s$ by a shortest list from $s$ to $t$. This is a list of $d_E(r, s) + d_E(s, t)$ edits from $r$ to $t$, and the shortest list is no longer.

Each edit changes the length by at most 1, which gives the lower bound. For the upper bound, let $m \le n$: substitute the letters of $s$ that differ from the first $m$ letters of $t$, then insert the last $n - m$ letters of $t$. This takes at most $m + (n - m) = n$ edits. For $m = n$, substituting the differing letters takes $d_H(s, t)$ edits.
:::

## Computing the edit distance

Trying all lists of edits would take a long time. A table of the distances between beginnings of the two strings does better. Let $s = a_1 \dots a_m$ and $t = b_1 \dots b_n$, and let $D(i, j)$ be the edit distance from the first $i$ letters of $s$ to the first $j$ letters of $t$. Then $D(i, 0) = i$ and $D(0, j) = j$, since only deletions or only insertions can help. For $i, j \ge 1$,
$$ D(i, j) = \min \big( D(i - 1, j - 1) + [a_i \ne b_j], \ D(i - 1, j) + 1, \ D(i, j - 1) + 1 \big) , $$ {#eq:ms-edit-recursion}
where $[a_i \ne b_j]$ is 1 when the letters differ and 0 when they agree.

::: proposition prop:ms-edit-recursion (The recursion of the edit distance)
The numbers $D(i, j)$ satisfy @eq:ms-edit-recursion.
:::

::: proof
Write $s_i$ and $t_j$ for the first $i$ letters of $s$ and the first $j$ letters of $t$. The right side is at least $D(i, j)$. To get the first term, turn $s_{i-1}$ into $t_{j-1}$ in front of the letter $a_i$, then substitute $a_i$ by $b_j$ if they differ. To get the second, delete $a_i$ and turn $s_{i-1}$ into $t_j$. To get the third, turn $s_i$ into $t_{j-1}$ and insert $b_j$ at the end.

For the other inequality, take a shortest list of edits from $s_i$ to $t_j$ and follow the last letter $a_i$ through it. Three cases can occur. If $a_i$ is deleted at some step, leave out that deletion and all substitutions of that letter. What remains turns $s_{i-1}$ into $t_j$ with at least one edit fewer, so $D(i, j) \ge D(i - 1, j) + 1$. If $a_i$ survives as the last letter of $t_j$, the edits of the other letters turn $s_{i-1}$ into $t_{j-1}$, and if $a_i \ne b_j$ the list also substitutes $a_i$ at least once; so $D(i, j) \ge D(i - 1, j - 1) + [a_i \ne b_j]$. If $a_i$ survives but not as the last letter, then $b_j$ comes from an inserted letter after it. Leaving out that insertion and the substitutions of that letter turns $s_i$ into $t_{j-1}$, so $D(i, j) \ge D(i, j - 1) + 1$. In each case $D(i, j)$ is at least the right side.
:::

The recursion fills the table row by row, each entry from three earlier ones. This is the method of Wagner and Fischer [@wagner1974], an instance of dynamic programming.

::: algorithm alg:ms-edit-distance (Edit distance by a table)
1. given strings $s = a_1 \dots a_m$ and $t = b_1 \dots b_n$
2. for $i = 0, \dots, m$, set $D(i, 0) = i$; for $j = 0, \dots, n$, set $D(0, j) = j$
3. for $i = 1, \dots, m$
4. | for $j = 1, \dots, n$
5. | | set $D(i, j)$ by @eq:ms-edit-recursion
6. return $D(m, n)$
:::

The table has $(m + 1)(n + 1)$ entries and each costs a fixed number of steps, so the work is proportional to $mn$. The Go function follows the algorithm. It reads the strings $s$ and $t$ as lists `a` and `b` of runes, the letters of Go, so that `a[i-1]` is $a_i$:

```go file=examples/N3/editdist/editdist.go region=table
// D[i][j] is the distance from the first i letters of a
// to the first j letters of b.
D := make([][]int, m+1)
for i := range D {
    D[i] = make([]int, n+1)
    D[i][0] = i // delete i letters
}
for j := 0; j <= n; j++ {
    D[0][j] = j // insert j letters
}
for i := 1; i <= m; i++ {
    for j := 1; j <= n; j++ {
        sub := D[i-1][j-1]
        if a[i-1] != b[j-1] {
            sub++ // substitute the last letter
        }
        del := D[i-1][j] + 1 // delete the last letter of a
        ins := D[i][j-1] + 1 // insert the last letter of b
        D[i][j] = min(sub, del, ins)
    }
}
return D[m][n]
```

The tests of the package check known values, such as $d_E(\mathtt{kitten}, \mathtt{sitting}) = 3$. They also check the three rules of a metric and the bounds of @thm:ms-edit-distance on thousands of random strings over the alphabet $\{\mathtt{a}, \mathtt{b}, \mathtt{c}\}$.

::: example ex:ms-edit-table (From flaw to lawn)
The table for $s = \mathtt{flaw}$ and $t = \mathtt{lawn}$ has a row for each beginning of $s$ and a column for each beginning of $t$:

| | $\varnothing$ | l | a | w | n |
| --- | --- | --- | --- | --- | --- |
| $\varnothing$ | 0 | 1 | 2 | 3 | 4 |
| f | 1 | 1 | 2 | 3 | 4 |
| l | 2 | 1 | 2 | 3 | 4 |
| a | 3 | 2 | 1 | 2 | 3 |
| w | 4 | 3 | 2 | 1 | 2 |

For instance the entry in row a and column a is $D(2, 1) + 0 = 1$, since the letters agree: turn $\mathtt{fl}$ into $\mathtt{l}$ with one deletion and keep the $\mathtt{a}$. The last entry is $d_E(\mathtt{flaw}, \mathtt{lawn}) = 2$: delete the $\mathtt{f}$ and insert an $\mathtt{n}$. The Hamming distance of the two words is 4, since they differ at each place.
:::

## Codes that correct errors

A noisy line sends words of $\{0, 1\}^n$ and sometimes flips a bit. To detect and correct the flips, the sender uses only some of the words, the code words, and the receiver replaces each received word by the nearest code word. A [binary code]{.idx} of length $n$ is a set $C \subseteq \{0, 1\}^n$ with at least two words, and its [minimum distance]{.idx} is the least Hamming distance between two different code words.

::: proposition prop:ms-code-corrects (Codes that correct errors)
Let $C$ be a binary code with minimum distance at least $2e + 1$. If a code word $c$ is sent and at most $e$ bits are flipped, then $c$ is the only code word nearest to the received word.
:::

::: proof
Let $r$ be the received word, so that $d_H(c, r) \le e$. For each other code word $c'$, the triangle inequality gives
$$ d_H(c', r) \ge d_H(c', c) - d_H(c, r) \ge (2e + 1) - e = e + 1 > d_H(c, r) . $$
:::

::: lean prop:ms-code-corrects
:::

The proof uses the triangle inequality only, so it holds in each metric space. A good code needs a large minimum distance and many code words, and the next theorem shows that the two goals compete.

::: theorem thm:ms-packing-bound (Packing bound)
Let $C$ be a binary code of length $n$ with minimum distance at least $2e + 1$. Then
$$ |C| \cdot \sum_{i=0}^{e} \binom{n}{i} \le 2^n . $$
:::

::: proof
For each code word $c$, let $S_c$ be the set of the words $u$ with $d_H(c, u) \le e$. A word at distance $i$ from $c$ differs from it at a set of $i$ places, and each set of $i$ places gives one such word. So $S_c$ has $\sum_{i=0}^{e} \binom{n}{i}$ words. The sets $S_c$ for different code words are disjoint: a word $u$ in $S_c \cap S_{c'}$ would give $d_H(c, c') \le d_H(c, u) + d_H(u, c') \le 2e$. So together the sets hold $|C| \sum_{i \le e} \binom{n}{i}$ different words of $\{0, 1\}^n$, which has $2^n$ words.
:::

For one error, $e = 1$, the bound reads $|C|(n + 1) \le 2^n$, so $|C| \le 16$ for $n = 7$. A code that reaches the bound is called perfect: the sets $S_c$ then cover all words, and each received word is within distance $e$ of exactly one code word. Hamming found a perfect code with 16 words of length 7 [@hamming1950], and @exr:ms-hamming-perfect checks it.

::: check chk:ms-hamming
1. Compute $d_H(\mathtt{10110}, \mathtt{01100})$ and $d_E(\mathtt{10110}, \mathtt{01100})$.
2. Compute $d_E(\mathtt{abc}, \mathtt{ca})$ with the table of @alg:ms-edit-distance.
3. What does the packing bound give for codes of length 5 that correct one error? Find such a code with 2 words.
:::

## The Hamming code of A1 {#sec:ms-hamming-link link=A1}

A1 builds the code of Hamming as a [[null-space]] over the field with two elements, in @alg:hamming, and shows that its minimum distance is 3. So the packing bound holds with equality, $16 \cdot (1 + 7) = 2^7$. The syndrome of A1 names the flipped bit directly, so the receiver finds the nearest code word without comparing the received word with all 16.
