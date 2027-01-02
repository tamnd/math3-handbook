---
title: Reversal and evacuation
---

Read a word from right to left. What happens to its insertion tableau? For a permutation the answer is short: the tableau is transposed. For words with repeated letters, we also turn the alphabet around, and the answer is a new map on tableaux, evacuation. It keeps the shape and reverses the weight, and slides compute it.

## Reading a word backward

For a word $w = w_1 \cdots w_n$, let $w^r = w_n \cdots w_1$ be its reverse. For a tableau $T$ with distinct entries, let $T^{\mathsf{T}}$ be its transpose, with the entry $T(i, j)$ in the cell $(j, i)$. The rows and the columns of $T$ strictly increase, so the same holds for $T^{\mathsf{T}}$, and $T^{\mathsf{T}}$ is a tableau.

::: theorem thm:jdtq-reversal (Reversal) {lean="none: Mathlib has no row insertion"}
Let $w$ be a word whose letters are distinct. Then $P(w^r) = P(w)^{\mathsf{T}}$.
:::

::: proof
Let $u$ be a word with distinct letters. Then a weakly increasing subsequence of $u$ strictly increases. A subsequence of $u^r$ increases if and only if the same letters, read in $u$, decrease. So $a_k(u^r) = d_k(u)$ and $d_k(u^r) = a_k(u)$ for all $k$, with $a_k$ and $d_k$ as in @thm:rskc-greene. Let $\lambda$ be the shape of $P(u)$ and $\kappa$ the shape of $P(u^r)$. By @thm:rskc-greene,

$$ \kappa_1 + \dots + \kappa_k = a_k(u^r) = d_k(u) = \lambda'_1 + \dots + \lambda'_k $$

for all $k$. So $\kappa = \lambda'$: the shape of $P(u^r)$ is the conjugate of the shape of $P(u)$.

Now let $j \ge 0$. The subword of $w^r$ of the letters at most $j$ is $(w|_{\le j})^r$. By @lem:rskc-restrict and the first paragraph, the shape of $P(w^r)|_{\le j} = P((w|_{\le j})^r)$ is the conjugate of the shape of $P(w|_{\le j}) = P(w)|_{\le j}$. This is the shape of $(P(w)^{\mathsf{T}})|_{\le j}$. So for each $j$, the tableaux $P(w^r)$ and $P(w)^{\mathsf{T}}$ have the same cells with entries at most $j$. The cell of a letter $j$ is the one cell with the entry at most $j$ and not at most $j - 1$. So the two tableaux have the same entry in each cell.
:::

For example, $w = 3\,1\,2$ has $P(w) = 1\,2 \mid 3$. The reverse $2\,1\,3$ has $P(2\,1\,3) = 1\,3 \mid 2$, the transpose of $1\,2 \mid 3$. The theorem fails for repeated letters. The word $w = 1\,1$ is its own reverse, and $P(1\,1) = 1\,1$, but the transpose $1 \mid 1$ is not a tableau.

## Turning the alphabet around

Fix $m \ge 1$, and let $u$ be a word with letters at most $m$. Let $u^*$ be the word $u^r$ with each letter $a$ replaced by $m + 1 - a$. For example, $(2\,3\,1\,1\,2\,4)^* = 1\,3\,4\,4\,2\,3$ for $m = 4$. This is the map of step 2 of the proof of @thm:rskc-greene, with $N = m$. We collect its properties.

- $(u^*)^* = u$ and $(u v)^* = v^* u^*$.
- $a_k(u^*) = a_k(u)$ and $d_k(u^*) = d_k(u)$ for all $k$. The map reverses the order of the places and the order of the values. So it maps weakly increasing subsequences to weakly increasing ones, and strictly decreasing ones to strictly decreasing ones.
- $u \equiv v$ if and only if $u^* \equiv v^*$. A move (K1) $x z y \leftrightarrow z x y$ with $x \le y < z$ becomes $Y Z X \leftrightarrow Y X Z$, where $X = m + 1 - z$, $Y = m + 1 - y$ and $Z = m + 1 - x$. Here $X < Y \le Z$, so this is a move (K2). In the same way, a move (K2) becomes a move (K1). The rest of the word goes along unchanged, since $(s t v)^* = v^* t^* s^*$.

::: definition def:jdtq-evacuation (Evacuation) {lean="none: Mathlib has no row insertion"}
Let $m \ge 1$ and $T \in \operatorname{Tab}_m$. The **evacuation** of $T$ is the tableau $\operatorname{ev}_m(T) = P\bigl( w(T)^* \bigr)$.
:::

The map depends on $m$. For $T = 1$ we get $\operatorname{ev}_1(1) = 1$ but $\operatorname{ev}_2(1) = 2$. For a standard tableau $T$ with $n$ cells we take $m = n$.

::: theorem thm:jdtq-evacuation (Evacuation) {lean="none: Mathlib has no row insertion"}
Let $m \ge 1$ and $T \in \operatorname{Tab}_m$.

1. For each word $u$ with letters at most $m$, $P(u^*) = \operatorname{ev}_m(P(u))$.
2. $\operatorname{ev}_m(T)$ has the shape of $T$. For each $i \le m$, it has as many entries $i$ as $T$ has entries $m + 1 - i$.
3. $\operatorname{ev}_m(\operatorname{ev}_m(T)) = T$.
4. For $0 \le k \le m$, the tableau $\operatorname{ev}_m(T)|_{\le k}$ has the shape of $\operatorname{Rect}(T|_{> m - k})$.
5. For each $w \in S_n$, $Q(w^*) = \operatorname{ev}_n(Q(w))$.
:::

The plan of the proof has four steps:

1. The map $u \mapsto u^*$ keeps Knuth equivalence and the numbers $a_k$. With @thm:jdtq-plactic-classes and Greene's theorem this gives parts 1 and 2.
2. Part 1, applied to the word $w(T)^*$, gives part 3.
3. The letters at most $k$ of $u^*$ come from the letters above $m - k$ of $u$. With @lem:rskc-restrict and @thm:jdtq-rectification this gives part 4.
4. For a permutation, the map $w \mapsto w^*$ commutes with the inverse. Then the symmetry of the RSK correspondence turns part 1 into part 5.

::: proof
Step 1. By part 2 of @prop:rskc-knuth-word, $u \equiv w(P(u))$. So $u^* \equiv w(P(u))^*$. By @thm:jdtq-plactic-classes, equivalent words have the same insertion tableau. So $P(u^*) = P(w(P(u))^*) = \operatorname{ev}_m(P(u))$, which is part 1. For part 2, let $\lambda$ be the shape of $T$. By @thm:rskc-greene and $a_k(w(T)^*) = a_k(w(T))$, the shape $\kappa$ of $\operatorname{ev}_m(T)$ has $\kappa_1 + \dots + \kappa_k = \lambda_1 + \dots + \lambda_k$ for all $k$. So $\kappa = \lambda$. Row insertion keeps the letters. So $\operatorname{ev}_m(T)$ has the letters of $w(T)^*$, and each entry $a$ of $T$ gives one entry $m + 1 - a$.

Step 2. Let $u = w(T)^*$, so $P(u) = \operatorname{ev}_m(T)$. By part 1, $\operatorname{ev}_m(\operatorname{ev}_m(T)) = \operatorname{ev}_m(P(u)) = P(u^*)$. Here $u^* = w(T)$, and $P(w(T)) = T$ by part 3 of @prop:rskc-knuth-word.

Step 3. Let $j = m - k$ and $u = w(T)$. A letter $a$ of $u$ becomes the letter $m + 1 - a$ of $u^*$, and $m + 1 - a \le k$ if and only if $a > j$. So $(u^*)|_{\le k} = (u|_{> j})^*$. By @lem:rskc-restrict,

$$ \operatorname{ev}_m(T)|_{\le k} = P(u^*)|_{\le k} = P\bigl( (u|_{> j})^* \bigr) . $$

By the argument of step 1, this tableau has the shape of $P(u|_{> j})$. The word $u|_{> j}$ is the reading word of the skew tableau $T|_{> j}$. So $P(u|_{> j}) = \operatorname{Rect}(T|_{> j})$ by @thm:jdtq-rectification.

Step 4. Let $w \in S_n$ and take $m = n$. The letter of $w^*$ at the place $i$ is $n + 1 - w(n + 1 - i)$. Let $w^*(i) = b$. Then $w(n + 1 - i) = n + 1 - b$, so $w^{-1}(n + 1 - b) = n + 1 - i$, and

$$ (w^*)^{-1}(b) = i = n + 1 - w^{-1}(n + 1 - b) = (w^{-1})^*(b) . $$

So $(w^*)^{-1} = (w^{-1})^*$. By part 1 of @thm:rskc-symmetry and part 1 of this theorem,

$$ Q(w^*) = P\bigl( (w^*)^{-1} \bigr) = P\bigl( (w^{-1})^* \bigr) = \operatorname{ev}_n\bigl( P(w^{-1}) \bigr) = \operatorname{ev}_n\bigl( Q(w) \bigr) . $$
:::

Part 1 says that evacuation is to $\operatorname{Tab}_m$ what the map $u \mapsto u^*$ is to words. Part 3 of @thm:jdtq-plactic-classes gives a shorter form: $[u] \mapsto [u^*]$ is a well defined map on $\operatorname{Pl}_m$, and $\operatorname{ev}_m$ is this map on tableaux. It reverses products, $\operatorname{ev}_m(T \cdot U) = \operatorname{ev}_m(U) \cdot \operatorname{ev}_m(T)$. Indeed, $(w(T)\, w(U))^* = w(U)^* w(T)^*$, and Knuth equivalence is a congruence.

## Evacuation by slides

Part 4 of @thm:jdtq-evacuation gives $\operatorname{ev}_m(T)$ without a word. The cells with the entry $k$ in $\operatorname{ev}_m(T)$ are the cells of $\operatorname{ev}_m(T)|_{\le k}$ that are not in $\operatorname{ev}_m(T)|_{\le k - 1}$. For $0 \le j \le m$, let $T_j = \operatorname{Rect}(T|_{> j})$. Then part 4, with $k = m + 1 - j$, gives a rule for $1 \le j \le m$. The cells of $\operatorname{ev}_m(T)$ with the entry $m + 1 - j$ are the cells of $T_{j-1}$ that are not in $T_j$. Here $T_0 = T$, and $T_m = \varnothing$. We can compute $T_j$ from $T_{j-1}$. Apply part 2 of @thm:jdtq-rectification to the skew tableau $T|_{> j - 1}$, whose rectification is $T_{j-1}$. It gives $T_j = \operatorname{Rect}(T_{j-1}|_{> j})$. The entries of $T_{j-1}$ are at least $j$. An entry $j$ in row $2$ or lower would have a smaller entry above it. So all entries $j$ stand at the start of row $1$. So we delete the entries $j$ from the start of row $1$ and slide until the shape is straight again.

Take $m = 4$ and $T = 1\,1\,2\,4 \mid 2\,3$. @fig:jdtq-evacuation shows the computation.

- Delete the two entries $1$. The rectification of $\cdot\,\cdot\,2\,4 \mid 2\,3$ is $T_1 = 2\,2\,4 \mid 3$. The cells $(1, 4)$ and $(2, 2)$ have left, and they get $4$.
- Delete the two entries $2$. The rectification of $\cdot\,\cdot\,4 \mid 3$ is $T_2 = 3\,4$. The cells $(1, 3)$ and $(2, 1)$ get $3$.
- Delete the entry $3$. Then $T_3 = 4$, and the cell $(1, 2)$ gets $2$.
- Delete the entry $4$. Then $T_4 = \varnothing$, and the cell $(1, 1)$ gets $1$.

So $\operatorname{ev}_4(T) = 1\,2\,3\,4 \mid 3\,4$. By the word: $w(T) = 2\,3\,1\,1\,2\,4$ and $w(T)^* = 1\,3\,4\,4\,2\,3$. Its insertion gives $1\,3\,4\,4$, then $1\,2\,4\,4 \mid 3$, and then $1\,2\,3\,4 \mid 3\,4$. The two results agree. The weight of $T$ is $(2, 2, 1, 1)$, and the weight of $\operatorname{ev}_4(T)$ is $(1, 1, 2, 2)$.

::: figure fig:jdtq-evacuation {fig=d6-jdtq-evacuation width=0.97}
The evacuation of $T = 1\,1\,2\,4 \mid 2\,3$ with $m = 4$. Top: $T = T_0$, and then $T_1, \dots, T_4$. Each arrow deletes the entries $j$ and rectifies what is left. Bottom: the tableau $\operatorname{ev}_4(T)$ fills up. The cells that leave the shape at step $j$ get the entry $5 - j$, and they are shaded. The result is $1\,2\,3\,4 \mid 3\,4$, which is also $P(1\,3\,4\,4\,2\,3)$.
:::

The package computes evacuation by slides in this way. `Restrict` deletes the letters at most $j$, and `Rectify` does forward slides until the shape is straight.

```go file=examples/D6/slides/evac.go region=evacuation
for j := 1; j <= m; j++ {
    next := Rectify(Restrict(FromTableau(cur), j+1, m))
    for i, row := range cur {
        for c := range row {
            if i >= len(next) || c >= len(next[i]) {
                ev[i][c] = m + 1 - j // the cell has left the shape
            }
        }
    }
    cur = next
}
```

For a standard tableau $T$ with $n$ cells and $m = n$, each step deletes the entry $j$ from the cell $(1, 1)$. Then one forward slide into $(1, 1)$ makes the shape straight again, and the hole leaves at one corner. That corner gets $n + 1 - j$. A close relative of evacuation is promotion. For a standard tableau $T$ with $n$ cells, its promotion $\partial T$ comes in four moves:

1. delete the entry $1$;
2. do the forward slide into $(1, 1)$;
3. subtract $1$ from each entry;
4. put $n$ into the cell that the hole has left.

For example, $\partial(1\,2 \mid 3\,4) = 1\,3 \mid 2\,4$. Here the entry $2$ moves left, then $4$ moves up, and the hole leaves at $(2, 2)$. Then $\partial(1\,3 \mid 2\,4) = 1\,2 \mid 3\,4$. So $\partial$ has the order $2$ on the two standard tableaux of shape $(2, 2)$. @exr:jdtq-promotion finds the order of $\partial$ on the shape $(n, n)$.

Our test program checked @thm:jdtq-reversal for all permutations with at most $7$ letters, and it checked that $P(1\,1) = 1\,1$. For each $m \le 4$ and each tableau in $\operatorname{Tab}_m$ with at most $6$ cells, it checked parts 2 and 3 of @thm:jdtq-evacuation. It also checked that the slides give $\operatorname{ev}_m(T)$. It checked part 1 for all words of length at most $6$ with letters at most $m$. It checked part 5 for all permutations with at most $7$ letters.

::: check chk:jdtq-evacuation
1. Compute $P(1\,3\,2)$ and $P(2\,3\,1)$, and compare them with @thm:jdtq-reversal.
2. Compute $\operatorname{ev}_3(1\,1\,2)$ by the word and by slides.
3. Let $T$ have one row. Show that $\operatorname{ev}_m(T)$ is the row with the entries $m + 1 - a$ for the entries $a$ of $T$.
:::
