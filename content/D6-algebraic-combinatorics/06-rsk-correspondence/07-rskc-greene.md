---
title: "Greene's theorem"
---

Schensted's theorem (@thm:rskc-schensted) reads one number off the shape of $P(w)$: the length of its first row. The other rows also have a meaning. Their lengths count the letters in the best unions of several increasing subsequences, and the column lengths do the same for decreasing subsequences. This section proves this theorem of Greene. On the way it shows which words have the same insertion tableau.

## Unions of subsequences

A subsequence of a word $w = w_1 \cdots w_n$ is determined by its set of places. So we can speak of the union of several subsequences: it is the union of their sets of places. A *strictly decreasing subsequence* is a sequence $w_{i_1} > w_{i_2} > \dots > w_{i_m}$ with $i_1 < i_2 < \dots < i_m$.

For $k \ge 1$, let $a_k(w)$ be the greatest number of places in a union of $k$ weakly increasing subsequences of $w$. Let $d_k(w)$ be the greatest number of places in a union of $k$ strictly decreasing subsequences of $w$. Put $a_0(w) = d_0(w) = 0$. The empty subsequence is allowed, so $a_k(w)$ and $d_k(w)$ increase weakly with $k$. If a place lies in two of the subsequences, we can remove it from one of them. The smaller sequence is still weakly increasing or strictly decreasing. So the maximum does not change if we ask for pairwise disjoint subsequences. By @thm:rskc-schensted, $a_1(w)$ is the length of the first row of $P(w)$.

Take $w = 2\,4\,7\,9\,5\,1\,3\,6\,8$. Its insertion gives

$$ P(w) = 1\,3\,5\,6\,8 \mid 2\,4\,9 \mid 7 , \qquad Q(w) = 1\,2\,3\,4\,9 \mid 5\,7\,8 \mid 6 , $$

of shape $\lambda = (5, 3, 1)$ with $\lambda' = (3, 2, 2, 1, 1)$. The subsequence $2\,4\,5\,6\,8$ is a longest weakly increasing one, so $a_1(w) = 5$. The subsequences $2\,4\,7\,9$ and $1\,3\,6\,8$ are disjoint, and they miss only the letter $5$. @fig:rskc-subsequences shows them. So $a_2(w) \ge 8$. The two decreasing subsequences $7\,5\,1$ and $9\,6$ give $d_2(w) \ge 5$. Greene's theorem says that $a_2(w) = 5 + 3$ and $d_2(w) = 3 + 2$.

::: figure fig:rskc-subsequences {fig=d6-rskc-subsequences width=0.97}
The word $w = 2\,4\,7\,9\,5\,1\,3\,6\,8$ as the points $(i, w_i)$. Left: the disjoint increasing subsequences $2\,4\,7\,9$ and $1\,3\,6\,8$ cover $8$ places, and only the hollow point $5$ is left. Right: the disjoint decreasing subsequences $7\,5\,1$ and $9\,6$ cover $5$ places. The tableau $P(w)$ has the rows of lengths $5, 3, 1$, and $8 = 5 + 3$. Its columns have the lengths $3, 2, 2, 1, 1$, and $5 = 3 + 2$.
:::

This example also shows that a best union cannot always be built greedily. Our test program checked that no pair of disjoint increasing subsequences with $8$ places in all has a member with $5$ places. @exr:rskc-greedy gives a shorter word with the same property.

## Reading words and Knuth moves

The **reading word** $w(T)$ of a semistandard tableau $T$ lists the rows of $T$ from the bottom row to the top row. It reads each row from left to right. For $T = 1\,3\,5\,6\,8 \mid 2\,4\,9 \mid 7$ it is $w(T) = 7\,2\,4\,9\,1\,3\,5\,6\,8$.

::: definition def:rskc-knuth (Knuth equivalence) {lean="none: Mathlib has no row insertion"}
Let $u$ and $v$ be words, and let $x$, $y$, $z$ be letters. The *elementary Knuth moves* are the changes

$$ \begin{aligned} (\mathrm{K1}) \quad & u\, x z y\, v \;\leftrightarrow\; u\, z x y\, v && \text{if } x \le y < z , \\ (\mathrm{K2}) \quad & u\, y x z\, v \;\leftrightarrow\; u\, y z x\, v && \text{if } x < y \le z . \end{aligned} $$

Two words are *Knuth equivalent*, written $w \equiv w'$, if a finite sequence of elementary Knuth moves turns $w$ into $w'$. This relation on words is **Knuth equivalence**, and its classes are the *Knuth classes*.
:::

Each move exchanges two neighboring letters, and the third letter of the triple lies between them in value. In (K1) the third letter stands to the right of the pair, and in (K2) to the left. Knuth equivalence is an equivalence relation. It is compatible with concatenation: if $w \equiv w'$, then $u w v \equiv u w' v$ for all words $u$ and $v$. For example $3\,1\,2 \equiv 1\,3\,2$ by (K1) with $x = 1$, $y = 2$, $z = 3$.

::: proposition prop:rskc-knuth-word (Words and reading words) {lean="none: Mathlib has no row insertion"}
Let $T$ be a semistandard tableau and let $x$ be a positive integer.

1. $w(T)\, x \equiv w(T \leftarrow x)$.
2. Every word $u$ satisfies $u \equiv w(P(u))$.
3. $P(w(T)) = T$.
:::

::: proof
Part 1. First look at one row $R = y_1 y_2 \cdots y_p$ with $y_1 \le \dots \le y_p$. If $x \ge y_p$, the insertion of $x$ into the row puts $x$ at its end, and there is nothing to prove for this row. Otherwise let $y_i$ be the leftmost entry greater than $x$. Then $y_{i-1} \le x < y_i$, and the insertion replaces $y_i$ by $x$ and bumps $y_i$. We show

$$ y_1 \cdots y_p\, x \equiv y_i\, y_1 \cdots y_{i-1}\, x\, y_{i+1} \cdots y_p . $$

For $j = p, p - 1, \dots, i + 1$ in turn, the letter $x$ stands right of $y_{j-1} y_j$, and $x < y_{j-1} \le y_j$. So (K2) changes $y_{j-1} y_j x$ into $y_{j-1} x y_j$. After these moves the word is $y_1 \cdots y_i\, x\, y_{i+1} \cdots y_p$. For $j = i - 1, i - 2, \dots, 1$ in turn, the letter $y_i$ stands right of $y_j$ and left of a letter $y'$, which is $x$ for $j = i - 1$ and $y_{j+1}$ otherwise. Here $y_j \le y' < y_i$. So (K1) changes $y_j y_i y'$ into $y_i y_j y'$. At the end $y_i$ stands first, as claimed.

Now let $T$ have the rows $R_1, \dots, R_m$ from the top, so that $w(T) = R_m \cdots R_2 R_1$. The insertion of $x$ puts the letters $x_1 = x, x_2, \dots, x_s$ into the rows $1, \dots, s$. For $r < s$ it changes $R_r$ into a row $R_r'$ and bumps $x_{r+1}$. By the row case, $R_r\, x_r \equiv x_{r+1} R_r'$. So

$$ R_m \cdots R_2 R_1\, x_1 \equiv R_m \cdots R_2\, x_2 R_1' \equiv R_m \cdots R_3\, x_3 R_2' R_1' \equiv \dots \equiv R_m \cdots R_{s+1} (R_s x_s) R_{s-1}' \cdots R_1' . $$

If $s \le m$, the row $s$ of $T \leftarrow x$ is $R_s x_s$, and the right side is $w(T \leftarrow x)$. If $s = m + 1$, the new bottom row is the single letter $x_s$, and the right side $x_s R_m' \cdots R_1'$ is again $w(T \leftarrow x)$.

Part 2. We use induction on the length of $u$. For the empty word both sides are empty. For $u = u' x$, the induction hypothesis and part 1 give $u' x \equiv w(P(u'))\, x \equiv w(P(u') \leftarrow x) = w(P(u))$.

Part 3. Let $T$ have $m$ rows. For $j = m + 1, m, \dots, 1$, let $T_j$ be the tableau whose rows are the rows $j, j + 1, \dots, m$ of $T$, moved up by $j - 1$ rows. We show that the insertion of the letters of $R_{j-1}$ into $T_j$ gives $T_{j-1}$. Then the insertion of $w(T) = R_m \cdots R_1$ into $\varnothing = T_{m+1}$ gives $T_1 = T$.

Let $R_{j-1} = z_1 \cdots z_q$, so $z_c = T(j - 1, c)$. We claim that the insertion of $z_c$ moves the entries $T(j - 1, c), T(j, c), T(j + 1, c), \dots$ of column $c$ down by one row. Suppose that this holds for $z_1, \dots, z_{c-1}$. Then row $t + 1$ of the current tableau holds $T(j + t - 1, 1), \dots, T(j + t - 1, c - 1)$ in the columns left of $c$. From column $c$ on, it holds the entries of row $j + t$ of $T$. Let the letter $T(j + t - 1, c)$ enter row $t + 1$; for $t = 0$ this is $z_c$. The entries left of column $c$ are at most $T(j + t - 1, c)$, since the rows of $T$ increase weakly. If $T$ has the cell $(j + t, c)$, its entry is greater than $T(j + t - 1, c)$, since the columns increase strictly. So this entry is bumped into row $t + 2$. If $T$ has no cell $(j + t, c)$, the current row $t + 1$ ends at column $c - 1$, and the letter goes into its new cell $(t + 1, c)$. This proves the claim. After the letters $z_1, \dots, z_q$, the tableau is $T_{j-1}$.
:::

For $T = 1\,1\,2 \mid 2\,3$ the reading word is $2\,3\,1\,1\,2$. Its insertion gives the rows $2$, then $2\,3$, then $1\,3 \mid 2$, then $1\,1 \mid 2\,3$, and at the end $1\,1\,2 \mid 2\,3 = T$.

## Greene's theorem

::: theorem thm:rskc-greene (Greene's theorem) {lean="none: Mathlib has no row insertion"}
Let $w$ be a word, and let $\lambda$ be the shape of $P(w)$, with $\lambda_i = 0$ for $i > \ell(\lambda)$. For every $k \ge 1$,

$$ a_k(w) = \lambda_1 + \lambda_2 + \dots + \lambda_k , \qquad d_k(w) = \lambda'_1 + \lambda'_2 + \dots + \lambda'_k . $$
:::

So $\lambda_k = a_k(w) - a_{k-1}(w)$ and $\lambda'_k = d_k(w) - d_{k-1}(w)$. The shape of $P(w)$ depends only on the subsequences of $w$, and not on the insertion. This is **Greene's theorem**. For a permutation, weakly increasing means increasing and strictly decreasing means decreasing.

The plan of the proof has four steps:

1. Every word $u$ is Knuth equivalent to the reading word of $P(u)$.
2. An elementary Knuth move does not change $a_k$ and $d_k$.
3. On the reading word of a tableau of shape $\lambda$, the rows and the columns give $a_k$ and $d_k$ by the formulas of the theorem.
4. Steps 1, 2 and 3 together give the theorem.

::: proof
Step 1 is part 2 of @prop:rskc-knuth-word.

Step 2. First we reduce (K2) to (K1). Fix $N$ at least as large as all letters of $w$. Let $w^*$ be the word $w$ read from right to left, with each letter $a$ replaced by $N + 1 - a$. This map reverses the order of the places and the order of the values. So it maps the weakly increasing subsequences of $w$ to weakly increasing subsequences of $w^*$, and the same holds for strictly decreasing ones. Hence $a_k(w^*) = a_k(w)$ and $d_k(w^*) = d_k(w)$. A move (K1) $u\, x z y\, v \leftrightarrow u\, z x y\, v$ with $x \le y < z$ becomes $v^*\, Y X Z\, u^* \leftrightarrow v^*\, Y Z X\, u^*$ with $X = N + 1 - z$, $Y = N + 1 - y$ and $Z = N + 1 - x$. Here $X < Y \le Z$, so this is a move (K2). Every move (K2) arises in this way, since the map is an involution. So it is enough to treat (K1).

Let $w = u\, x z y\, v$ and $w' = u\, z x y\, v$ with $x \le y < z$, and let the three letters stand at the places $p$, $p + 1$, $p + 2$. Call a family of $k$ disjoint subsequences *good* if no member contains both places $p$ and $p + 1$. Exchange the places $p$ and $p + 1$ in each member of a good family. The result is a family of the other word with the same letters in the same order. So this exchange is a bijection between the good families of $w$ and of $w'$, and it keeps their kind and their number of places. It remains to change every family of $w$ or $w'$ into a good family of the same kind with the same number of places.

Weakly increasing subsequences. In $w'$ the places $p$ and $p + 1$ hold $z > x$, so every family of $w'$ is good. In $w$, let a member $S$ contain the places $p$ and $p + 1$. Write $S = S_1\, x z\, S_2$, where $S_1$ lies before $p$ and $S_2$ after $p + 2$. The place $p + 2$ is not in $S$, since $y < z$. If no member contains $p + 2$, replace $S$ by $S_1\, x y\, S_2$. It is weakly increasing, since $x \le y < z$ and $z$ is at most the first letter of $S_2$. Otherwise some member $T = T_1\, y\, T_2$ contains $p + 2$, with $T_1$ before $p$ and $T_2$ after $p + 2$. Replace $S$ and $T$ by $S_1\, x y\, T_2$ and $T_1\, z\, S_2$. The first is weakly increasing, since $x \le y$. The second is weakly increasing, since the last letter of $T_1$ is at most $y < z$. The new family covers the same number of places and is good.

Strictly decreasing subsequences. In $w$ the places $p$ and $p + 1$ hold $x < z$, so every family of $w$ is good. In $w'$, let a member $S = S_1\, z x\, S_2$ contain the places $p$ and $p + 1$. The place $p + 2$ is not in $S$, since $x \le y$. If no member contains $p + 2$, replace $S$ by $S_1\, z y\, S_2$. It is strictly decreasing, since $z > y \ge x$ and $x$ is greater than the letters of $S_2$. Otherwise some member $T = T_1\, y\, T_2$ contains $p + 2$. Replace $S$ and $T$ by $S_1\, z y\, T_2$ and $T_1\, x\, S_2$. The first is strictly decreasing, since $z > y$. The second is strictly decreasing, since the last letter of $T_1$ is greater than $y \ge x$. Again the new family is good.

Step 3. Let $T$ have the shape $\lambda$ and the rows $R_1, \dots, R_m$. In $w(T) = R_m \cdots R_1$ each row is a block of neighboring places, and it is weakly increasing. So the rows $R_1, \dots, R_k$ show $a_k(w(T)) \ge \lambda_1 + \dots + \lambda_k$. Column $c$ appears in $w(T)$ from its bottom cell to its top cell, and its entries decrease strictly in this order. So the first $k$ columns show $d_k(w(T)) \ge \lambda'_1 + \dots + \lambda'_k$.

For the other inequality, take two cells of one column. The lower cell comes first in $w(T)$ and has the greater entry. So a weakly increasing subsequence of $w(T)$ meets each column in at most one cell. A union of $k$ such subsequences meets column $c$ in at most $\min(k, \lambda'_c)$ cells. Now $\sum_c \min(k, \lambda'_c)$ counts the cells of the first $k$ rows by columns, so it equals $\lambda_1 + \dots + \lambda_k$. In the same way, a strictly decreasing subsequence meets each row in at most one cell. Indeed, the rows are read from left to right, and they increase weakly. So $d_k(w(T)) \le \sum_r \min(k, \lambda_r) = \lambda'_1 + \dots + \lambda'_k$.

Step 4. By step 1, a finite sequence of elementary moves turns $w$ into $w(P(w))$. By step 2, $a_k(w) = a_k(w(P(w)))$ and $d_k(w) = d_k(w(P(w)))$. Step 3 with $T = P(w)$ gives the two formulas.
:::

For $k = 1$ the second formula gives the number of rows of $P(w)$. It is the greatest length of a strictly decreasing subsequence of $w$, as @sec:rskc-robinson-schensted stated. For $w = 2\,4\,7\,9\,5\,1\,3\,6\,8$ the theorem gives $a_1, a_2, a_3 = 5, 8, 9$ and $d_1, \dots, d_5 = 3, 5, 7, 8, 9$. The unions $7\,5\,1 \cup 9\,6 \cup 4\,3$ and $7\,5\,1 \cup 9\,6 \cup 4\,3 \cup 2$ reach $d_3 = 7$ and $d_4 = 8$.

Our program computes $a_k$ and $d_k$ without any tableau, by a flow in a network. Each place $p$ becomes two nodes, joined by an arc of capacity $1$ and cost $-1$. Arcs of cost $0$ go from a source to each first node, and from each second node to a sink. Let $p < q$, and let the letter at $q$ be allowed to follow the letter at $p$ in a subsequence of the required kind. Then an arc of cost $0$ goes from the second node of $p$ to the first node of $q$. A flow of at most $k$ units with the least cost then covers the greatest number of places by $k$ chains. The program builds this flow by at most $k$ searches for a shortest path.

```go file=examples/D6/rsk/greene.go region=greene-flow
for p := range n {
    add(src, 2*p, 0)    // a chain may start at p
    add(2*p, 2*p+1, -1) // p is covered once, with gain 1
    add(2*p+1, sink, 0) // a chain may end at p
    for q := p + 1; q < n; q++ {
        if ok(p, q) {
            add(2*p+1, 2*q, 0) // q may follow p in a chain
        }
    }
}
```

The test program compared the flow with a search over all ways to give each place one of the labels $0, 1, \dots, k$. It did this for all words of length at most $6$ in the letters $1, 2, 3$ and for $k = 1, 2, 3$. It checked @thm:rskc-greene with $k = 1, 2, 3$ for these words and for all permutations of $7$ letters.

## Knuth classes

Greene's theorem gives the converse of part 2 of @prop:rskc-knuth-word: Knuth equivalent words have the same insertion tableau.

::: corollary cor:rskc-knuth-classes (Knuth classes) {lean="none: Mathlib has no row insertion"}
Two words $u$ and $v$ are Knuth equivalent if and only if $P(u) = P(v)$. If $P(u)$ has the shape $\lambda$, the Knuth class of $u$ has exactly $f^\lambda$ elements.
:::

::: proof
If $P(u) = P(v)$, then $u \equiv w(P(u)) = w(P(v)) \equiv v$ by @prop:rskc-knuth-word. Conversely, it is enough to treat one elementary move from $u$ to $v$. Fix $j \ge 0$. We claim that $u|_{\le j}$ and $v|_{\le j}$ are equal or differ by one elementary move. In (K1) and in (K2) the move exchanges $x$ and $z$, and $x \le y \le z$. If $z > j$, the letter $z$ disappears from both words, and the two restrictions are equal. If $z \le j$, all three letters remain, they stand next to each other, and the same move connects the restrictions.

By step 2 of the proof of @thm:rskc-greene, the numbers $a_k$ of $u|_{\le j}$ and $v|_{\le j}$ agree. So by the theorem, $P(u|_{\le j})$ and $P(v|_{\le j})$ have the same shape. By @lem:rskc-restrict, $P(u)|_{\le j} = P(u|_{\le j})$, and the same holds for $v$. So the cells of $P(u)$ with entries at most $j$ form the same shape as those of $P(v)$, for every $j$. The cells with the entry $j$ are the cells of the shape for $j$ that are not in the shape for $j - 1$. So $P(u) = P(v)$.

By @thm:rskc-robinson-schensted, the words $v$ with $P(v) = P(u)$ correspond to the standard tableaux $Q$ of shape $\lambda$. There are $f^\lambda$ of them.
:::

For example, the Knuth class of $3\,1\,2$ is $\{3\,1\,2,\ 1\,3\,2\}$, with the insertion tableau $1\,2 \mid 3$ and $f^{(2,1)} = 2$. The test program found by elementary moves the Knuth class of each word of length at most $6$ in the letters $1, 2, 3$. It did the same for each permutation of at most $6$ letters. Each class was the set of words with one insertion tableau $T$. It held $w(T)$ and had $f^\lambda$ elements, and $a_k$ and $d_k$ for $k = 1, 2, 3$ were the same on it. The program also checked $P(w(T)) = T$ for these tableaux.

::: check chk:rskc-greene
1. Write the reading word of $T = 1\,2\,2 \mid 3\,3 \mid 4$, and insert it to check $P(w(T)) = T$.
2. Find all words that are Knuth equivalent to $2\,1\,3$. Check that they have the same insertion tableau.
3. For $w = 3\,4\,1\,2$ find $a_1(w)$, $a_2(w)$, $d_1(w)$ and $d_2(w)$, and compare them with the shape of $P(w)$.
:::
