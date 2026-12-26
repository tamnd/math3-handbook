---
title: The Sprague-Grundy theorem
---

Nim with several heaps is made of games with one heap, played side by side. Many games split in this way. In Kayles, Section 6, a move can cut a row of pins into two rows, and from then on the two rows are separate games. To solve such games we need to know how the parts combine. This section shows that each part behaves like one heap of Nim, and that the parts combine by the nim-sum.

## Sums of games

::: definition def:cgt-sum (Sum of games)
Let $G$ and $H$ be impartial games. A position of the **sum of games** $G + H$ is a pair $(x, y)$ of a position $x$ of $G$ and a position $y$ of $H$. A move chooses one of the two games and makes a move there. So the options of $(x, y)$ are the pairs $(x', y)$ with $x'$ an option of $x$, and the pairs $(x, y')$ with $y'$ an option of $y$.
:::

A position $(x, y)$ is terminal when both $x$ and $y$ are terminal. The sum of more games is defined in the same way, and Nim with $k$ heaps is the sum of $k$ games of one heap. The sum is again finite, since each move shortens the longest play in one of the parts.

The outcomes of $x$ and $y$ do not decide the outcome of $(x, y)$. Two heaps of Nim with 1 and 2 stones are both N-positions. Their sum is an N-position, since the move from 2 to 1 leaves two equal heaps. Two heaps of 2 and 2 are also N-positions, but their sum is a P-position. So we need finer information about each part than its label P or N.

## The Grundy value

::: definition def:cgt-mex (Mex)
The **mex** of a finite set $S$ of natural numbers is the least natural number that is not in $S$. We write it $\operatorname{mex} S$.
:::

::: lean def:cgt-mex
:::

The name is short for "minimum excluded". For example, $\operatorname{mex} \{0, 1, 3\} = 2$, $\operatorname{mex} \{1, 2\} = 0$, and $\operatorname{mex} \emptyset = 0$. The mex exists by the [[well-ordering-principle|well-ordering principle]], since the natural numbers not in $S$ form a nonempty set.

::: definition def:cgt-grundy (Grundy value)
Let $x$ be a position of a finite impartial game. The **Grundy value** of $x$ is
$$ \mathcal{G}(x) = \operatorname{mex} \{ \mathcal{G}(y) : y \text{ an option of } x \} . $$ {#eq:cgt-grundy}
:::

::: lean def:cgt-grundy
:::

The definition is recursive, and it is sound for the same reason as the labels of @thm:cgt-zermelo: each option $y$ of $x$ has a shorter longest play, so its value is defined first. A terminal position has the value $\operatorname{mex} \emptyset = 0$. @fig:cgt-mex shows a game given by its graph, with the value at each vertex.

::: figure fig:cgt-mex {fig=d11-cgt-mex}
A token sits on a vertex, and a move slides it down along an arrow. The number at each vertex is its Grundy value, the mex of the values at the ends of its arrows. The top vertex has arrows to the values 3, 1 and 0, so its value is 2. The shaded vertices have the value 0, and they are the P-positions.
:::

A heap of $n$ stones in Nim has the options $0, 1, \dots, n - 1$. By induction their values are $0, 1, \dots, n - 1$, so the heap has the value $n$. In the subtraction game with $S = \{1, 2\}$ the values are $0, 1, 2, 0, 1, 2, \dots$, the remainder of $n$ on division by 3.

Two facts follow from the mex at once. Let $\mathcal{G}(x) = g$.

1. For each $h < g$, some option of $x$ has the value $h$.
2. No option of $x$ has the value $g$.

Some options may have values larger than $g$. In this sense a position of value $g$ looks like a heap of $g$ in Nim, which can move to each smaller heap, and the extra options do not change this. The first use of the value is the label.

::: lemma lem:cgt-grundy-zero (Value 0 means P)
A position $x$ is a P-position exactly when $\mathcal{G}(x) = 0$.
:::

::: proof
Let $P$ be the set of positions of value 0. If $\mathcal{G}(x) = 0$, then by fact 2 no option has value 0, so no move leads from $P$ to $P$. If $\mathcal{G}(x) > 0$, then by fact 1 some option has value 0, and a move leads into $P$. By the argument of Section 1, $P$ is the set of P-positions.
:::

::: lean lem:cgt-grundy-zero
:::

## The theorem

::: theorem thm:cgt-sprague-grundy (The Sprague-Grundy theorem)
For positions $x$ of $G$ and $y$ of $H$,
$$ \mathcal{G}(x, y) = \mathcal{G}(x) \oplus \mathcal{G}(y) . $$ {#eq:cgt-sprague-grundy}
:::

::: proof
We use strong induction on the sum of the lengths of the longest plays from $x$ and from $y$. Each option of $(x, y)$ has a smaller sum, so the formula holds for it. Let $a = \mathcal{G}(x)$, $b = \mathcal{G}(y)$ and $s = a \oplus b$. We show that no option of $(x, y)$ has the value $s$, and that each $t < s$ is the value of some option. Then the mex is $s$.

*No option has the value $s$.* Take an option $(x', y)$. By induction its value is $\mathcal{G}(x') \oplus b$. By fact 2, $\mathcal{G}(x') \ne a$, so $\mathcal{G}(x') \oplus b \ne a \oplus b$, since we can cancel $b$. The options $(x, y')$ are the same with the roles of the games exchanged.

*Each $t < s$ is reached.* Let $t < s$, and let $u = t \oplus s$. Consider the leading place where $t$ and $s$ differ. As $t < s$, there $s$ has the digit 1 and $t$ has the digit 0, so this place is the leading digit of $u$. Since $s = a \oplus b$ has the digit 1 in this place, exactly one of $a$ and $b$ has it; say $a$. Then $a \oplus u < a$, as in the proof of @thm:cgt-bouton. By fact 1, $x$ has an option $x'$ with $\mathcal{G}(x') = a \oplus u$. By induction,
$$ \mathcal{G}(x', y) = a \oplus u \oplus b = s \oplus u = t . $$
If $b$ has the digit instead, the same argument gives an option $(x, y')$ of value $t$.
:::

R. P. Sprague proved this theorem in 1935 [@sprague1935], and P. M. Grundy found it again in 1939 [@grundy1939]. With @lem:cgt-grundy-zero it solves every sum: the sum of games with the values $g_1, \dots, g_k$ is a P-position exactly when $g_1 \oplus \dots \oplus g_k = 0$. Bouton's theorem is the case where every part is a heap of Nim, with $\mathcal{G}(n) = n$.

Here is the form of the theorem that explains its fame. Call two positions $x$ and $x'$, perhaps of different games, equivalent if for every position $z$ of every impartial game, the sums $x + z$ and $x' + z$ have the same label. By the theorem and @lem:cgt-grundy-zero, $x + z$ is a P-position exactly when $\mathcal{G}(x) = \mathcal{G}(z)$. So a position $x$ is equivalent to a heap of Nim with $\mathcal{G}(x)$ stones. Every position of every finite impartial game behaves, in every sum, like one heap of Nim.

The theorem also gives the winning move. In a sum with nonzero total $s$, choose a part whose value $g$ satisfies $g \oplus s < g$, and move in it to an option of value $g \oplus s$. Such an option exists by fact 1.

::: example ex:cgt-sum (A sum of two subtraction games)
Let $G$ be the subtraction game with $S = \{1, 2\}$, with values $n \bmod 3$, and $H$ the subtraction game with $S = \{1, 2, 3\}$, with values $n \bmod 4$. The position $(x, y)$ of $G + H$ has the value $(x \bmod 3) \oplus (y \bmod 4)$. It is a P-position exactly when $x \bmod 3 = y \bmod 4$. For example, $(5, 7)$ has the value $2 \oplus 3 = 1$. The part $H$ has the value 3, and $3 \oplus 1 = 2 < 3$, so the winning move goes in $H$ from 7 to 6, of value 2. @fig:cgt-sum shows the values of all positions with $x \le 5$ and $y \le 7$.
:::

::: figure fig:cgt-sum {fig=d11-cgt-sum}
Left: the heaps 0 to 5 of the subtraction game $G$, where a move takes 1 or 2 stones. Below them, the heaps 0 to 7 of the subtraction game $H$, where a move takes 1, 2 or 3 stones. Under each heap is its Grundy value, and the heaps of value 0 are shaded. Right: the positions $(x, y)$ of $G + H$, with $x$ down the rows and $y$ along the columns. Each cell holds the nim-sum of the two values. The cells with 0 are shaded; they are the P-positions of the sum.
:::

## Computing the values

The program examples/D11/grundy computes the values of the positions $0, 1, \dots, n - 1$ of a game where every option of $x$ is a smaller number. A move may split a position into a sum, as in Kayles, so each option is a list of positions, and its value is the nim-sum of their values by @thm:cgt-sprague-grundy.

::: algorithm alg:cgt-grundy (Grundy values in order)
1. for $x = 0, 1, \dots, n - 1$:
2. $\quad$ for each option of $x$, a list of positions $y_1, \dots, y_j$, compute $\mathcal{G}(y_1) \oplus \dots \oplus \mathcal{G}(y_j)$
3. $\quad$ let $\mathcal{G}(x)$ be the mex of these numbers
:::

```go file=examples/D11/grundy/grundy.go region=grundy
g := make([]int, n)
for x := 0; x < n; x++ {
    var reach []int
    for _, parts := range options(x) {
        v := 0
        for _, y := range parts {
            v ^= g[y] // the value of a sum is the nim-sum
        }
        reach = append(reach, v)
    }
    g[x] = Mex(reach)
}
return g
```

The tests check the theorem itself on 200 random games. For each pair of positions they solve the sum by a search of the game, and they compare the label with the nim-sum of the two values.

::: check chk:cgt-sprague-grundy
1. Compute $\operatorname{mex} \{0, 2, 3\}$, $\operatorname{mex} \{0, 1, 2\}$ and $\operatorname{mex} \{4\}$.
2. Compute the Grundy values of the heaps 0 to 9 in the subtraction game with $S = \{1, 3, 4\}$, and compare them with @ex:cgt-one-three-four.
3. In @fig:cgt-mex, which moves win from the top vertex?
4. In @ex:cgt-sum, find a winning move from $(4, 6)$.
:::
