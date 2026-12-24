---
title: Sparse sets
---

A sparse set has at most $p(n)$ words of length at most $n$ (@def:npcr-tally). Suppose that $\mathrm{SAT} \le_p S$ for a sparse set $S$. Then the reduction maps the exponentially many satisfiable formulas of length $n$ to a polynomial number of words. So it must often give the same word for different formulas. This tells us something: two formulas with the same value are both satisfiable or both not. S. R. Mahaney used it in 1982.

::: theorem thm:npcr-mahaney (Mahaney) {lean="none: Mathlib has no classes P and NP"}
If $\mathrm{P} \neq \mathrm{NP}$, then no sparse set is NP-hard. That is, if $\mathrm{SAT} \le_p S$ for a sparse set $S$, then $\mathrm{P} = \mathrm{NP}$.
:::

This is [[mahaney-theorem|**Mahaney's theorem**]] [@mahaney1982]. We follow the shorter proof of M. Ogiwara and O. Watanabe from 1991 [@ogiwarawatanabe1991]. The set $S$ need not be in $\mathrm{NP}$, and we do not need to know its words or its polynomial. That the polynomial exists is enough.

## Questions about the left side

Take a formula $\varphi$ with $m$ variables. The assignments are the words in $\{0, 1\}^m$, and we order them from left to right as numbers. If we ask only if $\varphi$ is satisfiable, one reduction gives one label, and we have nothing to compare. So we ask a question for each assignment.

::: definition def:npcr-left-set (Left set) {lean="none: Mathlib has no such classes of languages"}
The [[left-set|**left set**]] of $\mathrm{SAT}$ is
$$ \mathrm{Left} = \{ \langle \varphi, a \rangle : \text{some satisfying assignment } b \text{ of } \varphi \text{ satisfies } b \leq a \} , $$
where $\varphi$ is a formula with $m$ variables and $a, b \in \{0, 1\}^m$ are compared as binary numerals. In the same way, each problem in $\mathrm{NP}$ with certificates of a fixed length has a left set.
:::

The set $\mathrm{Left}$ is in $\mathrm{NP}$, since $b$ is a certificate. Let $\varphi$ be satisfiable, and let $a^*$ be its leftmost satisfying assignment. Then
$$ \langle \varphi, a \rangle \in \mathrm{Left} \quad \text{exactly if} \quad a \geq a^* . $$ {#eq:npcr-left-threshold}
So all answers are no to the left of $a^*$, and all are yes from $a^*$ on, as in @fig:npcr-left-set. We want to find this border.

::: figure fig:npcr-left-set {fig=d14-npcr-left-set width=0.95}
The $32$ assignments of the formula of @ex:npcr-pruning. Satisfying assignments have a ring. The left set contains the filled dots: all assignments from the leftmost satisfying assignment $a^* = 01101$ on, also those that do not satisfy the formula.
:::

Now let $S$ be sparse with the polynomial $p$, and let $\mathrm{SAT} \le_p S$. Then $\mathrm{Left} \le_p S$ by a function $f$ with $|f(w)| \leq q(|w|)$, for a polynomial $q$ that we take nondecreasing. For a fixed $\varphi$ call $f(\langle \varphi, a \rangle)$ the *label* of $a$. All labels for $\varphi$ have length at most $q(N)$, where $N$ is the length of $\langle \varphi, a \rangle$. So the labels of the $a \geq a^*$ are words in $S$ of length at most $q(N)$, and there are at most
$$ B = p(q(N)) $$ {#eq:npcr-label-bound}
of these. The labels of the $a < a^*$ are not in $S$. We do not know which labels are in $S$. But we can compute each label and compare labels.

## The search with pruning

We build a list of candidates for the first $l$ letters of $a^*$, for $l = 0, 1, \dots, m$. To a word $u$ with $l$ letters belongs the interval of all assignments that begin with $u$. Its right end is $u1^{m-l}$, and we give $u$ the label of its right end.

::: algorithm alg:npcr-pruning (Search for the leftmost satisfying assignment)
Start with the list that contains only the empty word. For $l = 1, \dots, m$ do the following.

1. *Split.* Replace each $u$ in the list by $u0$ and $u1$.
2. *Equal labels.* If several words in the list have the same label, keep only the leftmost of them.
3. *Too many.* If more than $B$ words are left, keep only the $B$ rightmost.

At the end test each assignment in the list. If one satisfies $\varphi$, answer yes. Otherwise answer no.
:::

::: lemma lem:npcr-pruning (The pruning never loses the leftmost assignment) {lean="none: tested in the program of this section"}
Let $\varphi$ be satisfiable. After each round $l$ the list contains the word $u^*$ of the first $l$ letters of $a^*$.
:::

::: proof
For $l = 0$ this is true. Let it be true for $l - 1$. After the split, $u^*$ is in the list. The right end of $u^*$ is at least $a^*$, so its label is in $S$.

*Equal labels.* Suppose that Step 2 removes $u^*$. Then a word $u' < u^*$ in the list has the same label, so the label of $u'$ is in $S$. By the reduction the right end of $u'$ is at least $a^*$. But $u' < u^*$ means that the whole interval of $u'$ is to the left of the interval of $u^*$, which contains $a^*$. So the right end of $u'$ is less than $a^*$, a contradiction.

*Too many.* After Step 2 all labels in the list are different. The words $u \geq u^*$ in the list have right ends that are at least $a^*$, so their labels are in $S$. There are at most $B$ such labels, so there are at most $B$ such words. They are the rightmost in the list, and $u^*$ is one of them. So Step 3 keeps it.
:::

::: proof (of @thm:npcr-mahaney)
Let $\mathrm{SAT} \le_p S$. We run @alg:npcr-pruning. In each round the list has at most $2B$ words after the split. So we compute at most $2B \cdot m$ labels and at the end test at most $B$ assignments. The number $B$ is polynomial in the length of $\varphi$, and so is the time for one label. If $\varphi$ is satisfiable, the last list contains $a^*$ by the lemma, and the answer is yes. If $\varphi$ is not satisfiable, no test succeeds, and the answer is no. (If $\varphi$ has no variables, test it directly.) So $\mathrm{SAT} \in \mathrm{P}$, and $\mathrm{P} = \mathrm{NP}$.
:::

Why does the algorithm keep the *left* word among equal labels, but the *right* words if there are too many? If two words have the same label, their right ends lie on the same side of the border. If both lie on the yes side, the left word is the better candidate, and if both lie on the no side, neither contains $a^*$. If there are more than $B$ different labels, then some label is not in $S$, and such labels belong to the words at the left.

::: example ex:npcr-pruning (Five variables and three labels)
Let
$$ \varphi = (x_1 \vee x_2) \wedge (x_1 \vee x_3) \wedge (x_1 \vee x_4 \vee x_5) \wedge (\neg x_1 \vee \neg x_3) \wedge (\neg x_4 \vee \neg x_5) . $$
It has eight satisfying assignments, and the leftmost is $a^* = 01101$. The labels are invented for the example. We read $a$ as a number. If $a \geq a^*$, its label is $s_j$ with $j = a \bmod 3$, and these three words are in $S$. If $a < a^*$, its label is $t_j$ with $j = a \bmod 5$, and these words are not in $S$. So $B = 3$. The algorithm sees the labels, but not which of them are in $S$.

| Round | List after the split, with labels | Removed as equal | Removed as too many |
| --- | --- | --- | --- |
| $1$ | $0 : s_0$, $1 : s_1$ | | |
| $2$ | $00 : t_2$, $01 : s_0$, $10 : s_2$, $11 : s_1$ | | $00$ |
| $3$ | $010 : t_1$, $011 : s_0$, $100 : s_1$, $101 : s_2$, $110 : s_0$, $111 : s_1$ | $110$, $111$ | $010$ |
| $4$ | $0110 : s_1$, $0111 : s_0$, $1000 : s_2$, $1001 : s_1$, $1010 : s_0$, $1011 : s_2$ | $1001$, $1010$, $1011$ | |
| $5$ | $01100 : t_2$, $01101 : s_1$, $01110 : s_2$, $01111 : s_0$, $10000 : s_1$, $10001 : s_2$ | $10000$, $10001$ | $01100$ |

The last list is $01101$, $01110$, $01111$. The first word satisfies $\varphi$. The search has computed $24$ labels, and the tree has $62$ nodes below the root. @fig:npcr-pruning shows the lists.
:::

::: figure fig:npcr-pruning {fig=d14-npcr-pruning width=1.0}
The search of @ex:npcr-pruning. Each row is one round, and each box is the interval of a word in the list after the split. Filled boxes are kept. A box with stripes was removed because a box to its left has the same label, and an empty box because more than three labels were left. The dashed line is at the leftmost satisfying assignment, and in each row a filled box contains it.
:::

In the program, words are numbers with $m$ binary digits, and `label` is the function $f$.

```go file=examples/D14/npsets/prune.go region=prune
// Pruned looks for the least word a of m letters with ok(a). The words are numbers with m binary
// digits. The label of a word is label(a), and the search knows only this: if a0 is the least word
// with ok(a0), then the words from a0 on have at most bound different labels, and no word below a0
// has one of these.
func Pruned(m, bound int, label func(uint) string, ok func(uint) bool) (a uint, found bool, levels []Level) {
    list := []uint{0} // the prefixes of the present level, in increasing order
    for l := 1; l <= m; l++ {
        var next, kept []uint
        for _, u := range list {
            next = append(next, 2*u, 2*u+1)
        }
        seen := map[string]bool{}
        for _, u := range next {
            end := (u+1)<<(m-l) - 1 // the last word with the prefix u
            if s := label(end); !seen[s] {
                seen[s] = true
                kept = append(kept, u)
            }
        }
        list = kept[max(0, len(kept)-bound):]
        levels = append(levels, Level{next, list})
    }
    for _, a := range list {
        if ok(a) {
            return a, true, levels
        }
    }
    return 0, false, levels
}
```

@exr:npcr-compute-pruning measures the length of the lists for random formulas. The proof of the theorem relativizes, if we take an NP-complete set for machines with the oracle in the place of $\mathrm{SAT}$: the algorithm uses only the reduction and the last test.

::: check chk:npcr-sparse
1. In @ex:npcr-pruning, let $a^*$ be the same and $B = 3$, but let all $a < a^*$ have the same label $t_0$. Does the algorithm still find $a^*$?
2. What goes wrong in the proof if we give $u$ the label of the *left* end $u0^{m-l}$ of its interval?
3. $S$ has at most $2^{\sqrt n}$ words of length at most $n$, and $\mathrm{SAT} \le_p S$. What does the proof give?
:::
