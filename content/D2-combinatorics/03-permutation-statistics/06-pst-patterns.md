---
title: Patterns
---

The permutation $41532$ has the entries $1, 5, 3$ in places 2, 3 and 4, in the relative order low, high, middle. We say that $41532$ contains the pattern $132$. This section counts the permutations that avoid a pattern of length 3, and shows that the permutations that one stack can sort are those that avoid $231$. Knuth's question about stacks started the subject in 1968.

## Containment and avoidance

::: definition def:pst-pattern (Pattern)
Let $p \in S_k$ and $w \in S_n$. Then $w$ contains the pattern $p$ if there are places $i_1 < i_2 < \dots < i_k$ such that $w_{i_a} < w_{i_b}$ exactly when $p_a < p_b$, for all $a, b \in [k]$. Otherwise $w$ **avoids** $p$. We write $\operatorname{Av}_n(p)$ for the set of the $w \in S_n$ that avoid $p$.
:::

::: lean def:pst-pattern
:::

So $w$ contains $p$ when some $k$ entries of $w$ standardize to $p$, in the sense of @ex:pst-records. Every $w$ contains $1$, and $w$ avoids $21$ only if it is the identity. The function `Contains(w, p)` of `examples/D2/permstat` tests containment by search.

Three maps of $S_n$ act on patterns. The reverse $w_n \cdots w_1$, the complement $(n + 1 - w_1) \cdots (n + 1 - w_n)$ and the inverse $w^{-1}$ each take the occurrences of $p$ in $w$ to the occurrences of the reverse, complement or inverse of $p$. So, for example, $|\operatorname{Av}_n(132)| = |\operatorname{Av}_n(231)|$, by the reverse. The six patterns of length 3 fall into two classes under these maps: $\{123, 321\}$ and $\{132, 231, 213, 312\}$.

## The patterns of length 3

::: theorem thm:pst-avoid-132 (The avoiders of 132) {lean="none: a Catalan decomposition of avoiders, long"}
For each $n \ge 0$, $|\operatorname{Av}_n(132)| = C_n$, the Catalan number. The same holds for the patterns $231$, $213$ and $312$.
:::

::: proof
Let $w \in \operatorname{Av}_n(132)$ with $n \ge 1$, and let $n$ stand in place $k$. Write $w = L \, n \, R$, with $L$ of length $k - 1$ and $R$ of length $n - k$. If an entry $a$ of $L$ were smaller than an entry $b$ of $R$, then $a, n, b$ would be an occurrence of $132$. So every entry of $L$ is larger than every entry of $R$: $L$ uses the values $n - k + 1, \dots, n - 1$ and $R$ the values $1, \dots, n - k$. Both avoid $132$.

Conversely, let $L$ and $R$ avoid $132$, with $L$ on the values $n - k + 1, \dots, n - 1$ and $R$ on $1, \dots, n - k$. Suppose $L \, n \, R$ had an occurrence $a, c, b$ with $a < b < c$, in this order of places. The letter $a$ is not $n$, since $a < c$. If $a$ lies in $L$, then $b > a$ cannot lie in $R$, and $b \ne n$ since $b < c$. So $b$ lies in $L$, and $c$, which stands between $a$ and $b$, lies in $L$ too. If $a$ lies in $R$, all three lie in $R$. Both cases contradict the choice of $L$ and $R$. So $w = L \, n \, R$ avoids $132$.

So the avoiders of $132$ with $n$ in place $k$ correspond to the pairs of avoiders of lengths $k - 1$ and $n - k$, and
$$ |\operatorname{Av}_n(132)| = \sum_{k=1}^{n} |\operatorname{Av}_{k-1}(132)| \; |\operatorname{Av}_{n-k}(132)| , $$
with $|\operatorname{Av}_0(132)| = 1$. This is the recurrence @eq:gf-catalan-rule of the Catalan numbers, with the same start, so $|\operatorname{Av}_n(132)| = C_n$. The reverse, the complement and the inverse take $132$ to $231$, $312$ and $132$, and the reverse of $312$ is $213$.
:::

The proof gives a bijection with the Dyck paths of Chapter 1 (@def:invol-dyck-path). Send the empty permutation to the empty path, and $w = L \, n \, R$ to the path $U \, D(L) \, D \, D(R)$, where $D(L)$ is the path of $L$ after standardization. Each Dyck path of positive length splits in exactly one way as $U P D Q$ at its first return to the axis, so this map is a bijection from $\operatorname{Av}_n(132)$ to the Dyck paths of length $2n$.

The class $\{123, 321\}$ gives the Catalan numbers too, but the proof needs a different idea. Simion and Schmidt found a bijection from $\operatorname{Av}_n(123)$ to $\operatorname{Av}_n(132)$ that keeps the values and places of the left-to-right minima, the entries smaller than all entries before them [@simion1985]. @exr:pst-simion-schmidt asks you to build it. So all six patterns of length 3 have $C_n$ avoiders. The test `TestPatterns` checks this for $n \le 8$.

## Sorting with a stack

A [stack]{.idx} holds letters one above the other. We may push a letter on top, and pop the letter on top. To sort with a stack, read $w$ from left to right. Before each letter is pushed, pop to the output all letters on top that are smaller than it. At the end, pop all the rest.

::: algorithm alg:pst-stack-sort (Stack sort)
1. input: a permutation $w = w_1 \cdots w_n$
2. for $i = 1, 2, \dots, n$:
3. | while the stack is not empty and its top is smaller than $w_i$: pop the top to the output
4. | push $w_i$
5. pop all letters of the stack to the output
:::

```go file=examples/D2/permstat/pattern.go region=stacksort
for _, x := range w {
    for len(stack) > 0 && stack[len(stack)-1] < x { // pop the smaller tops
        out = append(out, stack[len(stack)-1])
        stack = stack[:len(stack)-1]
    }
    stack = append(stack, x)
}
for len(stack) > 0 {
    out = append(out, stack[len(stack)-1])
    stack = stack[:len(stack)-1]
}
```

The letters on the stack always increase from the top down, since a letter is pushed only after all smaller letters on top are gone. @fig:pst-stack-sort runs the algorithm on $231$ and $312$.

::: figure fig:pst-stack-sort {fig=d2-pst-stack-sort width=1.0}
One pass through a stack. Each picture shows the output on the left, the stack, and the letters not yet read on the right. Top: $231$ gives $213$, with the 1 too late, coloured. Bottom: $312$ gives $123$.
:::

::: definition def:pst-stack-sortable (Stack-sortable permutation)
A permutation $w$ is **stack-sortable** if @alg:pst-stack-sort outputs $1 2 \cdots n$.
:::

::: lean def:pst-stack-sortable
:::

::: theorem thm:pst-stack-sortable (Knuth's theorem on stacks) {lean="none: rests on the stack algorithm and on thm:pst-avoid-132"}
A permutation is stack-sortable if and only if it avoids $231$. So $C_n$ permutations of $[n]$ are stack-sortable.
:::

::: proof
Let $w$ contain $231$, with entries $b, c, a$ in this order of places and $a < b < c$. The output is sorted only if $a$ leaves before $b$. When $c$ arrives, $a$ has not arrived, so $b$ has left already or is on the stack. If $b$ is on the stack, the letters above it are smaller than $b$, so $c$ pops them and then $b$. Either way $b$ leaves before $a$ arrives, and the output is not sorted.

Let the output not be sorted. Then some $b$ leaves before some $a < b$. If $a$ were on the stack when $b$ leaves, $a$ would lie above $b$, by the order of the stack, and would leave first. If $a$ had left already, it would leave before $b$. So $a$ has not arrived when $b$ leaves. Then $b$ does not leave at the end, so it is popped by the arrival of a letter $c > b$. The entries $b, c, a$ form an occurrence of $231$.

The count follows from @thm:pst-avoid-132 for $231$.
:::

Knuth asked this question for stacks and queues in 1968 [@knuth1968, Section 2.2.1]. The test `TestPatterns` checks the theorem for $n \le 8$.

## Growth rates

For a pattern of length 3 the number of avoiders grows like $4^n$, since $C_n \le 4^n$. For longer patterns exact counts are rare. Bóna counted the avoiders of $1342$, which grow like $8^n$ [@bona1997], and the avoiders of $1234$ grow like $9^n$. For $1324$ no formula is known. Stanley and Wilf conjectured that every pattern has at most exponentially many avoiders, and Marcus and Tardos proved it in 2004.

::: theorem thm:pst-marcus-tardos (The Marcus-Tardos theorem) {lean="none: the Füredi-Hajnal argument, long"}
For each pattern $p$ there is a constant $c_p$ such that $|\operatorname{Av}_n(p)| \le c_p^{\,n}$ for all $n$.
:::

We do not prove it. The proof turns the question into one about 0-1 matrices: a matrix that avoids the permutation matrix of $p$ has at most a constant times $n$ ones [@marcus2004]. Compare with $|S_n| = n!$, which grows faster than any $c^n$. So the avoiders of any one pattern are a vanishing part of $S_n$.

::: check chk:pst-patterns
1. Does $w = 41532$ contain $231$? Does it contain $123$?
2. Run @alg:pst-stack-sort on $w = 4213$ and on $w = 2341$. Which one is stack-sortable?
:::
