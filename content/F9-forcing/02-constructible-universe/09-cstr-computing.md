---
title: Computing
---

Let $A$ be the ordinal $3 = \{0, 1, 2\}$. We want to find all subsets of $A$ that are definable without parameters, and we do not want to try all formulas, since there are infinitely many. Instead we ask which elements no formula can tell apart. A formula with the two variables $x$ and $y$ speaks about pairs. So we begin with the nine pairs of elements of $A$, and we write $01$ for the pair $(0, 1)$.

The atomic formulas are $x = y$, $x \in y$ and $y \in x$. They cut the nine pairs into three cells:
$$ \{00, 11, 22\}, \qquad \{01, 02, 12\}, \qquad \{10, 20, 21\} . $$
Now a quantifier. The formula $\exists x\, (x \in y)$ asks if we can change the first entry of a pair so that we reach the second cell. From $00$ this is not possible. From $11$ we reach $01$, and from $22$ we reach $02$. So this formula cuts $00$ off from the first cell. In the same way $\exists x\, (y \in x)$ is true at $00$ and at $11$, and false at $22$. So $00$, $11$ and $22$ are in three different cells. The pair $00$ stands for the element 0, and so on. So each element of $A$ is definable, and so are all 8 subsets.

## The algorithm

We do the same for a finite set $A$ and for tuples of length $k$.

::: algorithm alg:cstr-def (The definable subsets of a finite set)
Input: a finite set $A \ne \emptyset$ and a number $k \ge 1$. Output: the subsets of $A$ that are definable over $(A, \in)$ without parameters by a formula $\varphi(x_0)$ in which only the variables $x_0, \dots, x_{k-1}$ occur.

1. Put two $k$-tuples of elements of $A$ in the same cell if the same atomic formulas are true at both.
2. For each $k$-tuple $t$ and each $i < k$ find the set $R_i(t)$ of the cells that we can reach from $t$ when we change the entry $i$.
3. Cut the cells: $t$ and $t'$ stay together if they were in the same cell and $R_i(t) = R_i(t')$ for each $i < k$.
4. If the number of cells has grown, go to step 2.
5. Put two elements $a, b \in A$ in the same block if the tuples $(a, \dots, a)$ and $(b, \dots, b)$ are in the same cell. Stop with all unions of blocks.
:::

::: proposition prop:cstr-alg (The algorithm is correct)
At the end of step 4, two $k$-tuples are in the same cell if and only if the same formulas with the variables $x_0, \dots, x_{k-1}$ are true at both. If $A$ is transitive, then $k = 2$ gives all subsets of $A$. For each $A$, the number $k = |A|$ gives all subsets that are definable without parameters.
:::

::: proof
*Each cell has a formula.* We show this by induction on the rounds. A cell after step 1 is given by a conjunction of atomic formulas and negations of them. If $\gamma_c$ is a formula for the cell $c$, then $\exists x_i\, \gamma_c$ is true at $t$ exactly if $c \in R_i(t)$. So a conjunction of these formulas and of negations of them, together with the formula of the old cell, gives the new cell. So two tuples at which the same formulas are true are in one cell.

*No formula cuts a cell of the last round.* We show this by induction on the formula. It is true for atomic formulas, and it goes through $\neg$ and $\wedge$. Suppose that the truth set of $\psi$ is a union of cells. Then the truth value of $\exists x_i\, \psi$ at $t$ depends only on $R_i(t)$. In the last round the tuples of one cell have the same $R_i$. This proves the first claim.

*Step 5.* If a formula $\varphi(x_0)$ is true for $a$ and false for $b$, then the tuples $(a, \dots, a)$ and $(b, \dots, b)$ are in different cells. In the other direction, let $\psi(x_0, \dots, x_{k-1})$ be true at $(a, \dots, a)$ and false at $(b, \dots, b)$. Then $\exists x_1 \cdots \exists x_{k-1}\ (x_1 = x_0 \wedge \dots \wedge x_{k-1} = x_0 \wedge \psi)$ has only $x_0$ free, and it is true for $a$ and false for $b$.

*Transitive sets.* The formulas $\delta_a$ of @prop:cstr-def-finite need only two variables. Indeed $\delta_a(v)$ speaks of $\delta_b(u)$, and inside $\delta_b(u)$ we can use the letter $v$ again.

*The number $k = |A|$.* Let $(a, \dots, a)$ and $(b, \dots, b)$ be in the same cell. We keep the first entry $a$ and change the other entries of the first tuple one after the other until it lists all of $A$. Since $R_i$ is the same on a cell, we can follow each change in the second tuple, which keeps its first entry $b$, and stay in the same cell. At the end the two lists satisfy the same atomic formulas. So the map from one list to the other is an automorphism of $(A, \in)$, and it sends $a$ to $b$. An automorphism keeps each definable subset (@thm:dfn-automorphism). So no formula at all can tell $a$ and $b$ apart.
:::

The main loop of the program is steps 1 to 4. The structure has the elements $0, \dots, n - 1$, and `ts` is the list of the $k$-tuples. The function `number` gives equal labels the same number.

```go file=examples/F9/constructible/constructible.go region=cells
label := make([]string, len(ts))
for t, tuple := range ts {
    label[t] = s.atomic(tuple) // the truth values of all atomic formulas at the tuple
}
cell, count := number(label)
for {
    for t, tuple := range ts {
        b := []byte(key(cell[t]))
        for i := 0; i < k; i++ { // which cells does the quantifier "there is x_i" reach from here?
            reach := make([]bool, count)
            for a := 0; a < n; a++ {
                reach[cell[t+(a-tuple[i])*place[i]]] = true // entry i of the tuple becomes a
            }
            for c, ok := range reach {
                if ok {
                    b = append(b, key(c)...)
                }
            }
            b = append(b, ';')
        }
        label[t] = string(b)
    }
    next, more := number(label)
    if more == count {
        return ts, cell // no quantifier cuts a cell
    }
    cell, count = next, more
}
```

Step 5 collects the blocks as bit sets.

```go file=examples/F9/constructible/constructible.go region=blocks
ts, cell := s.Cells(k)
block := map[int]uint64{} // the elements a, by the cell of the tuple (a, ..., a)
for t, tuple := range ts {
    if constant(tuple) {
        block[cell[t]] |= 1 << tuple[0]
    }
}
```

Each round but the last adds a cell, so there are at most $n^k$ rounds, and each round looks at $k n$ changes for each of the $n^k$ tuples. This is fast for $k = 2$. For $V_4$, with 16 elements, we have 256 pairs. The program finds that $V_4$ falls into 16 blocks. So $|L_5| = 2^{16} = 65536$, and we get the sizes $0, 1, 2, 4, 16, 65536$ of the stages $L_0$ to $L_5$ from the definition of $\mathbf{L}$, with no use of @prop:cstr-def-finite.

## Sets with twins

The set $\{0, \{1\}\}$ is not transitive, and its two elements are in one block for each $k$. How often does this happen? We take all subsets $A$ of $V_4$ with at most 6 elements. The last column counts the $A$ for which each subset of $A$ is definable without parameters.

| $\lvert A \rvert$ | all $A \subseteq V_4$ | transitive | each subset definable |
|---|---|---|---|
| 1 | 16 | 1 | 16 |
| 2 | 120 | 1 | 32 |
| 3 | 560 | 2 | 192 |
| 4 | 1820 | 9 | 286 |
| 5 | 4368 | 24 | 678 |
| 6 | 8008 | 74 | 981 |

Most sets are not transitive, and most have two elements that look the same from inside. The transitive sets never have such twins.

## Counting quantifiers

A finite transitive set has a formula for each subset. How short can it be? We count the signs $\forall$ and $\exists$ in a formula without parameters.

Without a quantifier, a formula $\varphi(x)$ can only say $x = x$ or $x \in x$ and combinations of them. So it defines $\emptyset$ or $A$. With one quantifier we get the sets $\{x : \exists y\ \theta(x, y)\}$ and their complements, where $\theta$ has no quantifier. Such a $\theta$ is a union of the three cells of step 1. For $A = 3$ the formula $\exists y\, (y = x)$ gives $A$, the formula $\exists y\, (x \in y)$ gives $\{0, 1\}$, and $\exists y\, (y \in x)$ gives $\{1, 2\}$. The unions and complements are $\emptyset$, $A$, $\{0, 1\}$, $\{1, 2\}$, $\{0\}$ and $\{2\}$. So $\{1\}$ and $\{0, 2\}$ need two quantifiers. Two are enough: "$x$ has an element, and $x$ is an element" defines $\{1\}$.

With two quantifiers we can join two such formulas by a connective, or put one quantifier inside the other, as in $\exists y\, \exists z\, \theta$ and $\exists y\, \forall z\, \theta$. For the second kind the program runs through all $\theta$, that is, through all sets of cells of triples. Here are the results for some transitive sets.

| transitive set $A$ | no quantifier | one | two |
|---|---|---|---|
| $1 = \{0\}$ | 2 | 0 | 0 |
| $2 = \{0, 1\}$ | 2 | 2 | 0 |
| $\{0, 1, \{1\}\}$ | 2 | 6 | 0 |
| $3 = \{0, 1, 2\}$ | 2 | 4 | 2 |
| $4 = \{0, 1, 2, 3\}$ | 2 | 4 | 10 |

There are 13 nonempty transitive sets with at most 4 elements, and in each of them two quantifiers are enough for all subsets. This is a result of the program for these 13 sets. It is not a general fact. Up to equivalence there are only finitely many formulas $\varphi(x)$ with at most two quantifiers, say $N$ of them. A transitive set with $n$ elements has $2^n$ subsets, so if $2^n > N$, some of them need more. The set $V_3$ is the subject of @exr:cstr-quantifiers.

::: check chk:cstr-computing
1. Do the algorithm by hand for $A = \{0, \{1\}\}$ and $k = 2$. How many cells are there at the end?
2. How many cells of pairs does step 1 give for a set $A$ with two or more elements in which no element is an element of another one?
3. Let $k = 1$. What does the algorithm find for a transitive set with two elements?
4. Which formula with two quantifiers defines $\{0, 2\}$ in $A = 3$?
:::
