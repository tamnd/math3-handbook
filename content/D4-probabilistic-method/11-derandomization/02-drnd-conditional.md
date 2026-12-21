---
title: The method
---

The cut of @sec:drnd-opening used three facts: the random choices were independent, the mean given the first choices was an average of the means after the next choice, and these means could be computed. This section states the method in that generality and applies it to formulas and to colorings of $K_n$.

## The general step

Let $\Omega = \Omega_1 \times \dots \times \Omega_n$ be a product of finite probability spaces, with $n \ge 1$, and give $\Omega$ the product probability. Then the coordinates $\omega_1, \dots, \omega_n$ of a random point are independent. For values $a_1, \dots, a_j$ let $A(a_1, \dots, a_j)$ be the event $\{\omega_1 = a_1, \dots, \omega_j = a_j\}$, with $A() = \Omega$.

::: definition def:drnd-conditional-method (Method of conditional expectations)
Let $X \colon \Omega \to \mathbb{R}$ be a random variable on a product $\Omega = \Omega_1 \times \dots \times \Omega_n$ of finite probability spaces. The **method of conditional expectations** chooses $a_1 \in \Omega_1, \dots, a_n \in \Omega_n$ in turn. At step $j$ it takes, among the values $a$ with $\mathbb{P}(\omega_j = a) > 0$, one that maximizes
$$ \mathbb{E}[X \mid A(a_1, \dots, a_{j-1}, a)] , $$
and it returns the point $(a_1, \dots, a_n)$. To make $X$ small, it takes a value that minimizes this mean.
:::

Each event $A(a_1, \dots, a_j)$ of the method has the probability $\prod_{i \le j} \mathbb{P}(\omega_i = a_i) > 0$, so the conditional means exist (@def:conditional-expectation-value). Let $M_j = \mathbb{E}[X \mid A(a_1, \dots, a_j)]$, so that $M_0 = \mathbb{E} X$. Write $A = A(a_1, \dots, a_{j-1})$. The event $A$ depends only on the first $j - 1$ coordinates, so $\mathbb{P}(A \cap \{\omega_j = a\}) = \mathbb{P}(A) \, \mathbb{P}(\omega_j = a)$. Split the sum that defines $\mathbb{E}[X \mid A]$ by the value of $\omega_j$:
$$ M_{j-1} = \sum_{a \colon \mathbb{P}(\omega_j = a) > 0} \mathbb{P}(\omega_j = a) \, \mathbb{E}[X \mid A \cap \{\omega_j = a\}] . $$ {#eq:drnd-average}
The weights are nonnegative and have the sum 1, so the largest term $\mathbb{E}[X \mid A \cap \{\omega_j = a\}]$ is at least $M_{j-1}$. Hence $M_0 \le M_1 \le \dots \le M_n$. The last event $A(a_1, \dots, a_n)$ is the one point $\omega^* = (a_1, \dots, a_n)$, so $M_n = X(\omega^*)$, and
$$ X(\omega^*) \ge \mathbb{E} X . $$ {#eq:drnd-end}
In the same way, the form that minimizes ends at a point with $X(\omega^*) \le \mathbb{E} X$. If $X$ counts bad events and $\mathbb{E} X < 1$, it ends at a point with $X = 0$, since $X$ takes integer values.

::: figure fig:drnd-tree {fig=d4-drnd-tree width=1}
The tree of partial assignments for the formula with the clauses $x_1 \lor x_2 \lor x_3$, $\neg x_1 \lor x_2$, $\neg x_2 \lor \neg x_3$ and $\neg x_1 \lor x_3$. Each node shows the conditional mean of the number $X$ of satisfied clauses, given the values on the path from the root; the left child sets the next variable to 1. The root has $\mathbb{E} X = 25/8$. The method follows the thick path $x_1 = 0$, $x_2 = 1$, $x_3 = 0$, through the means $7/2$, $7/2$ and 4, and it satisfies all 4 clauses. Each node is the average of its two children.
:::

The method takes at most $\sum_j \lvert \Omega_j \rvert$ conditional means. When each of them can be computed in polynomial time, the method is a polynomial time algorithm. @fig:drnd-tree shows the method as a walk down the tree of partial assignments: at each node it moves to a child whose mean is at least the mean of the node.

## Large cuts

::: theorem thm:drnd-max-cut (Large cuts in linear time)
Let $G$ be a graph with $n$ vertices and $m$ edges. @alg:drnd-max-cut finds a cut of $G$ with at least $m/2$ edges in time $O(n + m)$.
:::

::: algorithm alg:drnd-max-cut (A large cut by conditional expectations)
1. for $j = 1, \dots, n$: let $a$ and $b$ be the numbers of neighbors $v_i$ of $v_j$ with $i < j$ on side 0 and on side 1
2. put $v_j$ on side 1 if $a > b$, and on side 0 otherwise
3. return the sides
:::

::: proof
Let the sides be independent fair bits, and let $X$ be the size of the cut. By @eq:drnd-cut-mean, the choice of side 1 for $v_j$ gives a conditional mean larger by $a - b$ than the choice of side 0. So step 2 takes a side with the largest conditional mean, and the algorithm is the method of @def:drnd-conditional-method. By @eq:drnd-end and @eq:drnd-cut-mean-zero it ends at a cut with at least $\mathbb{E} X = m/2$ edges. Step 1 reads the list of the neighbors of $v_j$ once. The lists have the total length $2m$, so the time is $O(n + m)$.
:::

The function `MaxCut` in `examples/D4/derandom` is the algorithm. Its vertices are $0, \dots, n - 1$, and its main loop reads:

```go file=examples/D4/derandom/derandom.go region=max-cut
side := make([]int, n)
for v := 0; v < n; v++ {
    var count [2]int
    for _, u := range adj[v] {
        if u < v {
            count[side[u]]++
        }
    }
    if count[0] > count[1] {
        side[v] = 1
    }
}
```

The test runs it on 1000 random graphs with up to 30 vertices and checks that the cut has at least $m/2$ edges. The proof works for graphs with parallel edges too.

## Satisfying most clauses

As in Chapter 5, a formula of $k$-SAT has Boolean variables $x_1, \dots, x_n$ and a list of clauses, each an "or" of $k$ literals on $k$ different variables, where a literal is a variable $x_i$ or its negation $\neg x_i$. An assignment satisfies a clause when one of its literals is true. A uniform random assignment violates a clause only when all its $k$ literals are false, which has probability $2^{-k}$. So the mean number of satisfied clauses is $(1 - 2^{-k}) m$.

::: theorem thm:drnd-max-sat (Most clauses of a formula)
Let $k \ge 1$, and let $\varphi$ be a formula of $k$-SAT with $n$ variables and $m$ clauses. @alg:drnd-max-sat finds an assignment that satisfies at least $(1 - 2^{-k}) m$ clauses of $\varphi$, in time $O(k n m)$.
:::

::: algorithm alg:drnd-max-sat (Most clauses by conditional expectations)
1. for $j = 1, \dots, n$: let $w_+ = w_- = 0$
2. for each clause $C$ with a literal on $x_j$ and no true literal on $x_1, \dots, x_{j-1}$: let $u$ be the number of its literals on $x_{j+1}, \dots, x_n$, and add $2^{-u}$ to $w_+$ if $C$ holds $x_j$, and to $w_-$ if $C$ holds $\neg x_j$
3. set $x_j$ true if $w_+ \ge w_-$, and false otherwise
4. return the assignment
:::

::: proof
Let the values be independent fair bits, and let $X$ be the number of satisfied clauses. Fix the values of $x_1, \dots, x_j$. A clause $C$ with a true literal among them is satisfied. If all literals of $C$ are on these variables and all are false, $C$ is violated. Otherwise $C$ has $u \ge 1$ literals on the free variables, and it is violated exactly when all of them are false. Hence
$$ \mathbb{P}(C \text{ satisfied} \mid x_1, \dots, x_j) = \begin{cases} 1 & \text{if a fixed literal of } C \text{ is true,} \\ 0 & \text{if all literals of } C \text{ are fixed and false,} \\ 1 - 2^{-u} & \text{otherwise.} \end{cases} $$ {#eq:drnd-clause-mean}
The conditional mean of $X$ is the sum of these numbers. The two values of $x_j$ give the same numbers for the clauses with no literal on $x_j$, and for the clauses that a value of $x_1, \dots, x_{j-1}$ already satisfies. Take a clause $C$ of the other kind, and let $u$ be as in step 2. When the literal of $x_j$ in $C$ is true, @eq:drnd-clause-mean gives 1. When it is false, it gives $1 - 2^{-u}$, which is 0 for $u = 0$. The difference is $2^{-u}$. So the value true gives the conditional mean larger by $w_+ - w_-$, and step 3 is the method of @def:drnd-conditional-method. By @eq:drnd-end the assignment satisfies at least $(1 - 2^{-k}) m$ clauses. Step 2 reads the $m$ clauses with their $k$ literals once for each $j$, so the time is $O(knm)$.
:::

If $m < 2^k$, then $(1 - 2^{-k}) m > m - 1$, so the assignment satisfies all $m$ clauses. The union bound of Chapter 5 said that such a formula is satisfiable; the method finds the assignment. For clauses of different lengths the same proof gives at least $\sum_C (1 - 2^{-\lvert C \rvert})$ satisfied clauses. The function `MaxSat` keeps the weights of step 2 as integers, multiplied by $2^L$ for the length $L$ of the longest clause, so that the comparison is exact.

```go file=examples/D4/derandom/derandom.go region=max-sat
value := make([]bool, n+1)
for v := 1; v <= n; v++ {
    // gain is 2^maxLen times E[X | v true] - E[X | v false].
    gain := new(big.Int)
    for _, c := range clauses {
        free, sat, sign := 0, false, 0
        for _, lit := range c {
            u := abs(lit)
            switch {
            case u == v:
                sign = lit / u
            case u > v:
                free++
            case (lit > 0) == value[u]:
                sat = true
            }
        }
        if sign != 0 && !sat {
            w := new(big.Int).Lsh(big.NewInt(1), uint(maxLen-free))
            if sign > 0 {
                gain.Add(gain, w)
            } else {
                gain.Sub(gain, w)
            }
        }
    }
    value[v] = gain.Sign() >= 0
}
```

::: figure fig:drnd-maxsat {fig=d4-drnd-maxsat width=1}
The fraction of clauses that @alg:drnd-max-sat satisfies in random formulas of 3-SAT with $n = 50$ variables and $m = 50r$ clauses, for $r = 1, \dots, 10$. Each clause takes 3 different variables at random and negates each with probability $1/2$ (seed 2026). The dots give the mean of 20 formulas and the bars the range. The dashed line is $7/8$, the mean for a random assignment. All 200 fractions lie above it; the lowest is $0.924$, at $m = 500$.
:::

@fig:drnd-maxsat shows the guarantee in practice. For few clauses the method satisfies almost all of them. As the ratio $m/n$ grows, most formulas are no longer satisfiable, and the fraction moves down toward $7/8$, but it stays well above.

## Colorings with few monochromatic cliques

Chapter 1 computed the mean number of monochromatic $K_k$ in a random coloring of $K_n$ (@eq:fmm-ramsey-mean). The method finds a coloring with at most that many.

::: proposition prop:drnd-ramsey-coloring (Colorings of K_n by conditional expectations)
Let $2 \le k \le n$. An algorithm colors the edges of $K_n$ red and blue with at most $\binom{n}{k} 2^{1 - \binom{k}{2}}$ monochromatic copies of $K_k$, in time $O\big( k^3 \binom{n}{k} \big)$. For a fixed $k$ this time is $O(n^k)$.
:::

::: proof
Color the edges $e_1, \dots, e_N$, with $N = \binom{n}{2}$, by independent fair coins, and let $X$ be the number of $k$-sets of vertices whose $\binom{k}{2}$ edges have one color. Then $\mathbb{E} X = \binom{n}{k} 2^{1 - \binom{k}{2}}$ by @eq:fmm-ramsey-mean, and we apply the form of the method that minimizes. Fix the colors of $e_1, \dots, e_j$. For a $k$-set $S$ let $r$ and $b$ be its numbers of red and blue edges among them, and $f = \binom{k}{2} - r - b$. Then
$$ \mathbb{P}(S \text{ monochromatic} \mid e_1, \dots, e_j) = \begin{cases} 0 & \text{if } r > 0 \text{ and } b > 0, \\ 2^{-f} & \text{if exactly one of } r, b \text{ is positive,} \\ 2^{1-f} & \text{if } r = b = 0 . \end{cases} $$ {#eq:drnd-clique-mean}
The color of $e_{j+1}$ changes this number only for the $\binom{n-2}{k-2}$ sets that contain the edge. Keep $r$ and $b$ for every $k$-set. For each set that contains $e_{j+1}$, compute @eq:drnd-clique-mean after a red and after a blue $e_{j+1}$, and take the color with the smaller sum. This is the method, so by @eq:drnd-end the coloring has at most $\mathbb{E} X$ monochromatic $K_k$. The sets that contain an edge are visited $N \binom{n-2}{k-2} = \binom{k}{2} \binom{n}{k}$ times in all. Each visit lists the set and finds its counts in time $O(k)$, so the time is $O(k^3 \binom{n}{k})$, and $\binom{n}{k} \le n^k$.
:::

The rule has a plain form. A red edge raises the chance of the sets that are red so far and kills the sets that are blue so far. So the edge becomes red unless the sets that are red so far, weighted by $2^{-f}$, outweigh those that are blue so far.

If $\binom{n}{k} 2^{1 - \binom{k}{2}} < 1$, the coloring has no monochromatic $K_k$, and it shows $R(k, k) > n$. For a fixed $k$ this is a polynomial time construction. For $n$ near $2^{k/2}$ the time is about $n^k = 2^{k^2/2}$, and no polynomial time construction of colorings of this quality is known.

::: figure fig:drnd-ramsey {fig=d4-drnd-ramsey width=1}
The number of monochromatic $K_4$ in the coloring of $K_n$ that the method of @prop:drnd-ramsey-coloring finds, for $n = 4, \dots, 24$, with the edges in lexicographic order and a tie to red. The curve is the bound $\binom{n}{4}/32$. The method finds no monochromatic $K_4$ for $n \le 10$. At $n = 17$ it finds 23, against the bound $74.375$; at $n = 24$ it finds 180, against $332.0625$.
:::

@fig:drnd-ramsey shows that the coloring found often beats the bound by a wide margin. For $n \le 17$ a coloring with no monochromatic $K_4$ exists, since $R(4, 4) = 18$, and the method misses it for $11 \le n \le 17$.

::: check chk:drnd-conditional
1. In @fig:drnd-tree, check that the root mean $25/8$ is the average of the means $11/4$ and $7/2$ of its children.
2. A formula of 2-SAT has 3 clauses. How many does @alg:drnd-max-sat satisfy at least?
3. In @prop:drnd-ramsey-coloring with $k = 3$ and $n = 4$, what is the bound, and what does the algorithm guarantee?
:::
