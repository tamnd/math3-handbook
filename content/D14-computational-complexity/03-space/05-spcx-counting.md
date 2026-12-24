---
title: Counting without a mark
---

A nondeterministic machine can confirm that a path exists, because it can guess the path. How can it confirm that there is no path? It could try to see all vertices that $s$ reaches and find that $t$ is not one of them. But it has no memory for marks. So how does it know that it has seen them all?

N. Immerman and R. Szelepcsényi found the answer in 1987, independently of each other [@immerman1988; @szelepcsenyi1988]. It is enough to know the *number* of the vertices that $s$ reaches. If the machine has confirmed that many different vertices, there are no others.

::: theorem thm:spcx-immerman-szelepcsenyi (Immerman and Szelepcsényi) {lean="none: Mathlib has no space classes"}
Let $S$ be space-constructible with $S(n) \geq \log n$. If $A \in \mathrm{NSPACE}(S)$, then the complement $\{0, 1\}^* \setminus A$ is in $\mathrm{NSPACE}(S)$ too. In particular, the complement of each set in $\mathrm{NL}$ is in $\mathrm{NL}$. This is the [[immerman-szelepcsenyi-theorem|**Immerman-Szelepcsényi theorem**]].
:::

We write $\mathrm{coNSPACE}(S)$ for the class of the complements of the sets in $\mathrm{NSPACE}(S)$, and $\mathrm{coNL}$ for $\mathrm{coNSPACE}(\log n)$. So the theorem says $\mathrm{NSPACE}(S) = \mathrm{coNSPACE}(S)$ and $\mathrm{NL} = \mathrm{coNL}$.

## The numbers of the layers

Let $G$ be a graph with $V$ vertices and let $s$ be one of them. Let $R_i$ be the set of the vertices that a path with at most $i$ edges reaches from $s$, and let $r_i = |R_i|$. Then $r_0 = 1$, and $R_{V-1}$ contains all vertices that $s$ reaches. The method finds $r_1$ from $r_0$, then $r_2$ from $r_1$, and so on. This is [[inductive-counting|**inductive counting**]].

What does it mean that a nondeterministic machine computes a number? Some paths can make wrong guesses. We ask for this: each path either ends with the right number, or it notices a wrong guess and *gives up*. At least one path does not give up.

Suppose that the machine knows $r_i$. Then it can go through all members of $R_i$, as follows.

::: algorithm alg:spcx-walk (All members of $R_i$, from their number)
Input: a graph, the vertex $s$, the numbers $i$ and $r_i$. Each path treats exactly the members of $R_i$, or it gives up.

1. set $c = 0$
2. for each vertex $u$ of the graph, in the order of the numbers:
3. $\quad$ guess if $u \in R_i$, and if the guess is no, go to the next vertex
4. $\quad$ guess a path from $s$ with at most $i$ edges, one vertex after the other, and give up if it does not end at $u$
5. $\quad$ add $1$ to $c$ and treat $u$
6. if $c \neq r_i$: give up
:::

The machine counts a vertex $u$ only after it has seen a path to it. So at the end $c$ is the number of some different members of $R_i$. If $c = r_i$, these are all members. A path of the machine that wrongly guesses "no" for a member has $c < r_i$ at the end, and it gives up in the last line.

::: algorithm alg:spcx-next (The number of the next layer)
Input: a graph, the vertex $s$, the numbers $i$ and $r_i$. Output: $r_{i+1}$.

1. set $r = 0$
2. for each vertex $v$ of the graph:
3. $\quad$ go through all members $u$ of $R_i$ with @alg:spcx-walk, and look if $u = v$ or if there is an edge from $u$ to $v$, for some $u$
4. $\quad$ if yes: add $1$ to $r$
5. return $r$
:::

A vertex $v$ is in $R_{i+1}$ exactly if it is in $R_i$ or if an edge from a member of $R_i$ leads to it. So the test in line 3 is right on each path that does not give up.

::: proof
Let $N$ decide $A$ in space $c_0 \, S(n)$. As in the proof of @thm:spcx-savitch we write the configurations of $N$ on $x$ as words of one length $m = O(S(n))$. The graph $G_x$ has $V = 2^m$ vertices, and $s$ is the start configuration. A new machine $N'$ must accept $x$ exactly if $s$ reaches no accepting configuration.

*The machine $N'$.* It marks $m$ cells and starts with $i = 0$ and $r_0 = 1$. It uses @alg:spcx-next for $i = 0, 1, \dots, V - 2$ and each time keeps only the new number. So at the end it has $r_{V-1}$. Then it goes once more through all members of $R_{V-1}$ with @alg:spcx-walk. If one of them is an accepting configuration, it rejects. If the last line of the walk does not give up, it accepts. To give up means to reject.

*The invariant.* Before each round $i$, on each path of $N'$ that has not given up, the number in the memory is $r_i$. This is true for $i = 0$. If it is true for $i$, then each walk in the round treats exactly the members of $R_i$ or gives up. So the round computes $r_{i+1}$ or gives up. Moreover some path never gives up: the one that guesses "yes" exactly for the members of $R_i$ and guesses a right path for each of them.

*The answer.* On a path that does not give up in the last walk, $N'$ has seen exactly the vertices that $s$ reaches. If none of them is accepting, this path accepts. If $x \in A$, then some reachable vertex is accepting. So each path of $N'$ either treats it and rejects, or it gives up. So $N'$ accepts $x$ exactly if $x \notin A$.

*The space.* At any moment the memory holds the numbers $i$, $r_i$, $r$ and $c$, the vertices $v$ and $u$, the vertex at which the guessed path is now, and the number of its edges. These are eight words of at most $m + 1$ digits. The next vertex of the path is one of the at most two followers of the present configuration. So the space is $O(m) = O(S(n))$. All loops are finite, so every path halts.
:::

As for Savitch's theorem, one can do without the hypothesis that $S$ is space-constructible [@immerman1988]. The machine tries $s = 1, 2, 3, \dots$ and shows with the same counting for each $s$ that $N$ does, or does not, reach a configuration with more than $s$ cells.

::: figure fig:spcx-layers {fig=d14-spcx-layers width=0.8}
A graph with six vertices. A dashed line encloses the vertices at distance $0$, at most $1$, at most $2$ and at most $3$ from the vertex $1$. The numbers are $r_0 = 1$, $r_1 = 3$, $r_2 = 4$ and $r_3 = 5$. No path leads to the vertex $6$.
:::

::: example ex:spcx-layers (Six vertices)
In the graph of @fig:spcx-layers the numbers are $1, 3, 4, 5, 5, 5$. Look at the round that finds $r_2$ from $r_1 = 3$. For $v = 4$ the machine goes through the members $1$, $2$, $3$ of $R_1$. It guesses "yes" for these three, with the paths $1$, then $1 \to 2$, then $1 \to 3$. There is an edge from $2$ to $4$, so $4$ counts. For $v = 5$ it goes through the same three members again. None of them has an edge to $5$, and $c = 3 = r_1$, so the machine is sure that $5 \notin R_2$. The result is $r_2 = 4$.

A path that guesses "no" for the vertex $2$ and "no" for the vertex $3$ would find $c = 1$ for $v = 4$. Without the comparison with $r_1$ it would say that $4 \notin R_2$, which is wrong. With the comparison it gives up.

At the end $r_5 = 5$. The machine confirms the five vertices $1, 2, 3, 4, 5$. The vertex $6$ is not among them, so there is no path from $1$ to $6$.
:::

The package of this chapter has @alg:spcx-next as a function. The call `guess(u, i)` gives a guessed path from $s$ to $u$, or `nil` for the guess that $u \notin R_i$. The method `goodPath` checks the path. A test gives many wrong guesses to the function, and each time it returns the right number or gives up.

```go file=examples/D14/space/space.go region=count
// Next computes the number of vertices at distance at most i+1 from s, if r is
// this number for i. It returns false if it gives up.
func (g Graph) Next(s, i, r int, guess Guess) (int, bool) {
    next := 0
    for v := range g {
        seen, found := 0, false
        for u := range g {
            p := guess(u, i)
            if p == nil {
                continue
            }
            if !g.goodPath(p, s, u, i) {
                return 0, false
            }
            seen++
            found = found || u == v || g[u][v]
        }
        if seen != r {
            return 0, false
        }
        if found {
            next++
        }
    }
    return next, true
}
```

## What does not carry over

The machine $N'$ uses no property of $N$ except its graph, so the theorem relativizes. But for time the argument breaks down. A machine with polynomial time can guess the path to one configuration, but it cannot go through all $2^m$ of them. So we learn nothing about $\mathrm{NP}$ and $\mathrm{coNP}$.

The theorem makes $\mathrm{NL}$ easier to use. To show that a set is in $\mathrm{NL}$, we may also give certificates for the words outside the set. @exr:spcx-two-sat does this for the satisfiable formulas with two literals in each clause.

::: check chk:spcx-counting
1. In @alg:spcx-walk a path guesses "yes" for a vertex that is not in $R_i$. What happens?
2. Why does the machine start again from $u = 1$ for each new vertex $v$? Could it keep the list of $R_i$?
3. In the graph of @fig:spcx-layers, compute the numbers $r_0, r_1, \dots$ for the start $s = 4$.
:::
