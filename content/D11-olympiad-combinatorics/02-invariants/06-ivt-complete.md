---
title: When the invariant tells all
---

An invariant proves that some states cannot be reached. It does not prove that the other states can. Two states with the same value of the invariant may still lie in different components of the state graph, and then a finer invariant is waiting to be found. We call an invariant complete when it tells all: two states with the same value always lie in the same component. To prove that an invariant is complete, we must give moves.

In this section the moves can always be undone. Then the state graph splits into components, and "lies in the same component" is an [[equivalence-relation|equivalence relation]]. An invariant is constant on each component, so each of its values is a union of whole components. The invariant is complete when each value is exactly one component.

## The lamps again

Go back to the row of $n \ge 3$ lamps of Section 2, with all lamps off at the start. By @prop:ivt-lamps, a state with $c_0 + c_1$ or $c_1 + c_2$ odd cannot be reached. The converse holds.

::: proposition prop:ivt-lamps-complete (The lamp invariant is complete)
In a row of $n \ge 3$ lamps, all off at the start, with the moves of @prop:ivt-lamps, a state can be reached if and only if $c_0 + c_1$ and $c_1 + c_2$ are both even. There are $2^{n-2}$ such states.
:::

::: proof
A move done twice changes nothing, so every move can be undone. It is enough to take a state $s$ with both sums even and to move from $s$ to the state with all lamps off.

Sweep from left to right. For $k = 1, 2, \dots, n - 2$ in turn, if lamp $k$ is on, make the move that switches the lamps $k$, $k + 1$, $k + 2$. This turns lamp $k$ off and never touches the lamps to its left again. After the sweep the lamps 1 to $n - 2$ are off, and only the lamps $n - 1$ and $n$ may be on.

The two sums are still even. The lamps $n - 1$ and $n$ have consecutive numbers, so they lie in different classes modulo 3. If one of them is on, one count is 1 and the other two are 0. If both are on, two counts are 1 and the third is 0. In each case one of the two sums is odd. So both lamps are off, and the sweep has reached the state with all lamps off.

For the count, the sweep shows more. The state reached from all off depends only on which of the $n - 2$ moves are made an odd number of times, since the order of the moves does not matter. Different choices give different states, because the sweep from a state recovers the choice: lamp $k$ is on at step $k$ exactly when move $k$ was chosen. So there are $2^{n-2}$ reachable states.
:::

The invariant takes 4 values, so it cuts the $2^n$ states into 4 classes of $2^{n-2}$ states each, and each class is one component.

## The 8-puzzle

The 8-puzzle is the fifteen puzzle on a three by three board, with the tiles 1 to 8 and one blank. The proof of @thm:ivt-fifteen works on this board without change. Read the board as a list of 9 entries with the blank as 9, and let $d$ be the distance of the blank from the bottom-right corner. Then the parity of $\operatorname{inv} + d$ is an invariant. It splits the $9! = 362880$ arrangements into two halves of 181440 each.

Is the invariant complete? The state graph is small enough to search by computer. A [[breadth-first-search|breadth-first search]] from the solved position finds every position that it can reach, and the fewest moves to each.

::: algorithm alg:ivt-bfs-states (Breadth-first search of a state graph)
1. record the start state with distance 0, and put it in a queue
2. while the queue is not empty, take the state $p$ at its front
3. for each state $q$ one move from $p$ that is not yet recorded, record $q$ with the distance of $p$ plus 1, and put $q$ at the back of the queue
4. return the recorded states with their distances
:::

The program examples/D11/puzzle does this for the 8-puzzle, with a position stored as an array of 9 small integers and 0 for the blank.

```go file=examples/D11/puzzle/puzzle.go region=bfs
dist := map[Position]int{start: 0}
queue := []Position{start}
for len(queue) > 0 {
    p := queue[0]
    queue = queue[1:]
    for _, q := range Moves(p) {
        if _, seen := dist[q]; !seen {
            dist[q] = dist[p] + 1 // q is new: one move further than p
            queue = append(queue, q)
        }
    }
}
return dist
```

The search records 181440 positions, and its tests check that the parity test agrees with the search on all $9!$ arrangements. So the solvable positions are exactly the positions with $\operatorname{inv} + d$ even, and the invariant is complete. The other half is one component too: renaming the tiles 1 and 2 maps the moves of one half onto the moves of the other. @fig:ivt-eight-puzzle shows the two halves and the distances inside the solvable half.

::: figure fig:ivt-eight-puzzle {fig=d11-ivt-eight-puzzle}
The 8-puzzle. Left: the $9!$ arrangements split into two classes of 181440, and only one class reaches the solved board. Right: the number of solvable positions at each distance from the solved board. The largest distance is 31 moves, and two positions need that many.
:::

A computer search proves completeness for one board. For the four by four board the state graph has $16!/2$, about $10^{13}$, positions in each class, and a proof needs moves that work in general. Johnson and Story gave such moves in 1879, and @exr:ivt-fifteen-solvable asks for them.

## Stones on a grid

The last example was Problem 4 of the USA Mathematical Olympiad of 2015 [@usamo2015]. It asks for the number of components of a state graph, so it needs both an invariant and the proof that the invariant is complete.

::: example ex:ivt-stones (USAMO 2015, Problem 4)
Steve piles $m \ge 1$ stones, all alike, on the squares of an $n \times n$ grid, and a square may hold any number of stones. A stone move picks four squares at the corners of a rectangle, in the places $(i, k)$, $(i, l)$, $(j, k)$, $(j, l)$ with $i < j$ and $k < l$. It takes one stone from each of two opposite corners and puts one stone on each of the other two corners. Two pilings are equivalent if a sequence of stone moves leads from one to the other. How many pilings are there that are not equivalent to each other?
:::

A stone move takes a stone from row $i$ and puts one in row $i$, and the same holds for row $j$ and for the columns $k$ and $l$. So the number of stones in each row and in each column is an invariant. Write $r_1, \dots, r_n$ for the row sums and $s_1, \dots, s_n$ for the column sums.

The row sums are $n$ numbers, each at least 0, with sum $m$. By stars and bars, @thm:stars-and-bars, there are $\binom{m + n - 1}{n - 1}$ such lists, and the same holds for the column sums. Every pair of lists occurs. Write the row of each stone in a list: the row 1 repeated $r_1$ times, then the row 2 repeated $r_2$ times, and so on. Write the columns in the same way. Put the $t$-th stone on the square given by the $t$-th entry of each list. So the invariant takes $\binom{m + n - 1}{n - 1}^2$ values.

It remains to show that the invariant is complete. Let $P$ and $Q$ be pilings with the same row sums and column sums. Write $P(i, k)$ for the number of stones on the square $(i, k)$, and let $D = P - Q$, square by square. Every row and every column of $D$ adds up to 0.

If $D$ is not all 0, some square $(i, k)$ has $D(i, k) > 0$. Row $i$ of $D$ adds up to 0, so it has a square $(i, l)$ with $D(i, l) < 0$. Column $l$ adds up to 0, so it has a square $(j, l)$ with $D(j, l) > 0$. Then $j \ne i$ and $l \ne k$, and the four squares $(i, k)$, $(i, l)$, $(j, k)$, $(j, l)$ are the corners of a rectangle. Since $P \ge D$ on each square, $P$ has a stone on $(i, k)$ and on $(j, l)$. Move one stone from each of them to $(i, l)$ and $(j, k)$.

This move lowers $D(i, k)$ and $D(j, l)$ by 1, and both were positive. It raises $D(i, l)$ by 1, and it was negative. So the sum of $\lvert D \rvert$ over all squares falls by 3 on these squares and rises by at most 1 on $(j, k)$: it falls by at least 2. Repeat. The sum cannot fall for ever, so after finitely many moves $D$ is all 0 and $P$ has become $Q$.

So the answer is $\binom{m + n - 1}{n - 1}^2$. The proof of completeness used a quantity that falls at each step, the sum of $\lvert D \rvert$. Such a quantity is a monovariant, and Chapter 3 is about them.

::: check chk:ivt-complete
1. In a row of 6 lamps, all off at the start, can you reach the state with the lamps 2 and 3 on? The state with the lamps 1, 2, 4 and 5 on? Give moves where you can.
2. Take $m = n = 2$ in the stone problem. List the 9 classes by their row sums and column sums.
3. An 8-puzzle shows the solved board with the tiles 7 and 8 swapped. Can it be solved?
:::
