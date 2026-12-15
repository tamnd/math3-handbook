---
title: Extremal arrangements
---

Many problems ask for an arrangement with no defect: a seating with no quarrel, a pairing with no crossing, an order with no bad pair. There are finitely many arrangements, so one of them makes a chosen quantity least. If a defect could always be repaired by a local change that lowers the quantity, then the least arrangement has no defect. The art is to choose the quantity so that every repair lowers it.

## The least sum of products

::: example ex:xtr-rearrange (The least sum of products)
Let $a_1 < a_2 < \dots < a_n$ and $b_1, \dots, b_n$ be real numbers. Over all orders $c_1, \dots, c_n$ of the numbers $b_1, \dots, b_n$, which order makes the sum $a_1 c_1 + a_2 c_2 + \dots + a_n c_n$ least?
:::

There are $n!$ orders, so a least one exists. Take one, and suppose that it has $c_i < c_j$ for some $i < j$. Swap $c_i$ and $c_j$. Only two terms of the sum change, and
$$ (a_i c_j + a_j c_i) - (a_i c_i + a_j c_j) = (a_i - a_j)(c_j - c_i) < 0 , $$
since $a_i < a_j$ and $c_i < c_j$. The swap lowers the sum, which is impossible. So in a least order, $i < j$ gives $c_i \ge c_j$. The $c$ are in falling order: the largest $b$ goes with the smallest $a$, and so on. For $a = (1, 2, 3)$ and $b = (1, 2, 3)$ the least sum is $1 \cdot 3 + 2 \cdot 2 + 3 \cdot 1 = 10$, and the largest sum, with the same order, is $14$.

The proof used a local repair, a swap of two numbers, and a quantity, the sum, that every repair lowers. That is the pattern of the section. The proof also shows that every least order is falling, since a least order can have no bad pair. If some of the $b$ are equal, several orders are falling, and all give the same sum.

## Red and blue points

::: example ex:xtr-putnam (Putnam 1979, Problem A4)
A set of $2n$ points in the plane, no three on a line, is given. Of them, $n$ are red and $n$ are blue. Must there be $n$ segments, with no point in common, each joining a red point to a blue point?
:::

The problem is from the Putnam competition of 1979 [@alexanderson1985]. Join each red point to one blue point, using each blue point once. Such a pairing is a [[matching|matching]] of the red points with the blue points. There are $n!$ matchings, and we want one with no two segments crossing. With no three points on a line, two segments of a matching can meet only at a point inside both, so "no point in common" means "no crossing".

The natural quantity is the total length of the segments, and the repair is the swap of @fig:xtr-uncross.

::: figure fig:xtr-uncross {fig=d11-xtr-uncross}
Left: the red points $R_1$, $R_2$ (filled) are matched with the blue points $B_1$, $B_2$ (hollow), and the segments cross at $O$. Right: the swap matches $R_1$ with $B_2$ and $R_2$ with $B_1$. The new segments do not cross, and their total length is $4.31$, against $5.19$ for the old ones.
:::

::: proposition prop:xtr-noncrossing (A matching of least length has no crossing)
Let $n$ red and $n$ blue points lie in the plane, no three on a line. A matching of least total length has no two crossing segments. In particular, the answer to @ex:xtr-putnam is yes.
:::

::: proof
A matching of least total length exists, since there are $n!$ matchings. Take one, and suppose that the segments $R_1 B_1$ and $R_2 B_2$ cross at a point $O$. Replace them by $R_1 B_2$ and $R_2 B_1$, and keep the other segments. By the triangle inequality,
$$ |R_1 B_2| \le |R_1 O| + |O B_2| , \qquad |R_2 B_1| \le |R_2 O| + |O B_1| . $$
Neither is an equality. The first would put $O$ on the segment $R_1 B_2$, so $R_1$, $O$, $B_2$ would be on one line, and with it the line $R_1 B_1$ through $O$ would hold $B_2$, against the hypothesis. The second fails in the same way. Adding the two,
$$ |R_1 B_2| + |R_2 B_1| < |R_1 O| + |O B_1| + |R_2 O| + |O B_2| = |R_1 B_1| + |R_2 B_2| , $$
since $O$ lies on both old segments. The new matching is shorter, which is impossible. So no two segments cross.
:::

The repair does not stop at the two segments it changes. The new segments may cross other segments of the matching, which had not crossed before. A proof that repairs crossings one at a time, and counts them, fails for this reason. The total length does not care: it falls at every repair, whatever happens to the count of crossings. Choosing the total length over the number of crossings was step 1 of the method, and it was the whole idea.

## The same proof as a process

The proof can be run as a process. Start from any matching. While two segments cross, swap their blue ends. By the inequality in the proof, every swap lowers the total length, so the total length is a strict [[monovariant|monovariant]]. There are finitely many matchings, so no matching can come back, and the process stops. It stops only at a matching with no crossing. This is Chapter 3 again, and the program examples/D11/uncross runs it.

```go file=examples/D11/uncross/uncross.go region=uncross
steps := [][]int{append([]int(nil), m...)}
for {
    swapped := false
    for i := 0; i < len(m) && !swapped; i++ {
        for j := i + 1; j < len(m) && !swapped; j++ {
            if Cross(red[i], blue[m[i]], red[j], blue[m[j]]) {
                m[i], m[j] = m[j], m[i] // the total length falls
                swapped = true
            }
        }
    }
    if !swapped {
        return steps // no two segments cross
    }
    steps = append(steps, append([]int(nil), m...))
}
```

Here red point $i$ is matched with blue point $m_i$. The test Cross uses the sign of the area of a triangle: two segments cross when the ends of each lie on opposite sides of the line of the other. The tests of the program run the process from random matchings of up to 10 red and 10 blue points. They check that every swap lowers the length and that the last matching has no crossing.

The two proofs give different things. The extremal proof names one good matching, the least, but gives no way to find it short of trying all $n!$. The process finds a good matching fast in practice, but it need not be the least. @fig:xtr-matching shows a run that stops at a matching with no crossing and total length $8.03$, while the least matching has length $6.51$.

::: figure fig:xtr-matching {fig=d11-xtr-matching}
Five red points (filled) and five blue points (hollow). Left: the matching at which the process stops. The start matches the red points from left to right with the blue points from right to left, and in 5 swaps the total length falls from 16.98 to 8.03. Right: the matching of least total length, 6.51. Neither has a crossing.
:::

::: check chk:xtr-arrangements
1. For $a = (1, 2, 3, 4)$ and $b = (2, 3, 5, 7)$, find the least and the largest of $a_1 c_1 + \dots + a_4 c_4$ over all orders $c$ of $b$.
2. Find four points, two red and two blue, no three on a line, with a matching that has no crossing but is not the least.
3. Why does the uncrossing process stop even though the number of crossings can rise at a swap?
:::
