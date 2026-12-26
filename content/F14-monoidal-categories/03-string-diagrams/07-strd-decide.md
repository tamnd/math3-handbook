---
title: Deciding equality
---

Given two layered diagrams, can a computer say whether they are the same picture?

::: proposition prop:strd-decidable (The class of a diagram is finite)
Let $d \colon p \to q$ be a diagram with $n$ layers over a signature $\Sigma$.

1. The class of $d$ under $\sim$ is finite. So an algorithm decides whether two diagrams are equivalent.
2. Let $d = d_1 \otimes \dots \otimes d_k$, where $d_i = f_{i, n_i} \circ \dots \circ f_{i, 1}$ is a column of $n_i \ge 1$ boxes with $t(f_{i, j}) = s(f_{i, j + 1})$. Suppose that no source and no target of these boxes is the empty word. Then the class of $d$ has $\dfrac{(n_1 + \dots + n_k)!}{n_1! \cdots n_k!}$ diagrams.
:::

::: proof
*Part 1.* A move keeps the source word, the number of layers, and the number of times that each box occurs. So a diagram $e \sim d$ is a list of the same boxes in some order, with a word $u$ on the left of each. Let $L$ be the length of $p$ plus the lengths of all $t(f)$ for the $n$ layers of $d$. Each word between two layers of $e$ has at most $L$ letters. If we know the word above a layer, its box $f$ and the length of $u$, then we know the layer and the word below it. So $p$, the order of the boxes and the $n$ lengths determine $e$. There are at most $n! \, (L + 1)^n$ such diagrams. Starting from $d$ we list all diagrams that moves can reach, until no new one appears. Then $e \sim d$ if and only if $e$ is on the list.

*Part 2.* A *shuffle* is an order of all boxes $f_{i, j}$ in which the boxes of each column keep their order. A shuffle gives a diagram with the source of $d$. When the next box of the column $i$ comes, the word $u$ on its left consists of the present words of the columns $1, \dots, i - 1$. The number of shuffles is the number in the claim, since a shuffle is a choice of the places of each column among all places.

Different shuffles give different diagrams. The present words of all columns are not empty, by the assumption. So the lengths of the words $u$ for the columns $1, \dots, k$ grow strictly with $i$, and the length of $u$ tells the column of the next box.

The set of shuffles is closed under moves. Let $(u, f, y)$ and $(x, g, w)$ be neighbouring layers of a shuffle. If $f$ and $g$ belong to the same column, then $u = x$. A move needs that $u \, t(f)$ is a beginning of $x$ or that $x \, s(g)$ is a beginning of $u$. This is impossible, because $t(f)$ and $s(g)$ are not empty. If $f$ belongs to a column on the left of that of $g$, then $x$ is longer than $u$, so only the first form of @eq:strd-move applies. The move exchanges the two boxes, and the new order is a shuffle. The case with $f$ on the right is the same with the second form.

Last, all shuffles can be reached. If a shuffle is not the list that has all boxes of column 1 first, then those of column 2, and so on, then some two neighbours stand in the wrong order. They belong to different columns, so a move exchanges them. After finitely many moves we reach the list of $d$.
:::

For four columns with one box each this gives the 24 formulas of @sec:strd-opening. For columns with 2 and 3 boxes it gives $5!/(2! \, 3!) = 10$.

The assumption in part 2 is needed. By @ex:strd-cup the diagram $g \circ f$ with $f \colon a \to ()$ and $g \colon () \to b$ is one column with two boxes. The formula gives 1, but the class has 3 diagrams, since a move applies to two boxes of one column.

::: algorithm alg:strd-class (The class of a diagram)
Input: a diagram $d$. Output: all diagrams equivalent to $d$.

1. Put $d$ on a list.
2. Take the next diagram on the list, and make all diagrams that one interchange move gives. Add those that are new to the list.
3. Repeat step 2 until the last diagram of the list has been used.
:::

In the Go package `strings` a layer $(u, f, v)$ is stored as the length of $u$ and the box $f$. This is the move, with one case for each form.

```go file=examples/F14/strings/strings.go region=moves
var out []Diagram
for i := 1; i < len(d.Layers); i++ {
    f, g := d.Layers[i-1], d.Layers[i]
    swap := func(first, second int) {
        ls := slices.Clone(d.Layers)
        ls[i-1], ls[i] = Layer{first, g.Box}, Layer{second, f.Box}
        out = append(out, Diagram{d.Source, ls})
    }
    if f.At+len(f.Box.Target) <= g.At { // f is on the left
        swap(g.At-len(f.Box.Target)+len(f.Box.Source), f.At)
    }
    if g.At+len(g.Box.Source) <= f.At { // f is on the right
        swap(g.At, f.At-len(g.Box.Source)+len(g.Box.Target))
    }
}
return out
```

The tests of the package confirm the counts 24, 10 and 3 from above.

The list can be long. Delpeuch and Vicary found a fast algorithm [@delpeuchvicary2022]. We state their result without proof. Call a diagram *connected* if we can go from each box to each other box along strands. For a connected diagram, use the move only in the direction from the first pair of @eq:strd-move to the second one. Then no infinite sequence of moves exists, and the last diagram does not depend on the choices. So two connected diagrams are equivalent if and only if they have the same last diagram. They also give an algorithm in linear time for connected diagrams and one in quadratic time for all diagrams. Two scalars are not connected, and there the moves in one direction go on forever.

::: check chk:strd-decide
1. Three boxes $a \to a$ stand side by side, and below the first one stands a fourth box $a \to a$. How many layered diagrams belong to this picture?
2. Three scalars $s_1$, $s_2$, $s_3$ are given. How many diagrams are in the class of $s_1 \otimes s_2 \otimes s_3$? Does part 2 of @prop:strd-decidable apply?
:::
