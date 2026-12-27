---
title: Planar strands
---

What is left if we keep the bent strands and forget the boxes? Take one object that is its own dual, and all pictures of its strands that have no crossing and no box. A closed loop is a scalar $\delta$. These pictures form an algebra with a short presentation, and for a suitable $\delta$ they contain braids.

## Matchings that compose

::: definition def:rgpv-temperley-lieb (Temperley-Lieb category)
Let $K$ be a field and let $\delta \in K$. A *planar matching* from $m$ to $n$ has $m$ points on the upper edge of a rectangle and $n$ points on the lower edge. Disjoint curves inside the rectangle join the points in pairs. Two such pictures are the same matching if they join the same pairs.

In the **Temperley-Lieb category** $\mathsf{TL}(\delta)$ the objects are the numbers $0, 1, 2, \dots$, and $\operatorname{Hom}(m, n)$ is the vector space with the planar matchings from $m$ to $n$ as a basis. For $b \circ a$ we put $a$ above $b$ and join the strands. If $c$ closed circles appear, we remove them and multiply by $\delta^c$. The tensor product is $m \otimes n = m + n$, with pictures side by side. The *Temperley-Lieb algebra* is $\mathrm{TL}_n(\delta) = \operatorname{End}(n)$.
:::

Composition is associative, because both bracketings are the same stack of three pictures, with the same circles. So $\mathsf{TL}(\delta)$ is a strict linear monoidal category with $\operatorname{End}(0) = K$. The number $1$ is its own left dual, where $\operatorname{ev}$ and $\operatorname{coev}$ are the two turns. By part 3 of @prop:rgpv-mates each number is its own dual, with nested turns. The mate of a matching is the matching rotated by a half-turn. After two half-turns $f^{**} = f$, so the identities are a pivotal structure. For both traces of a matching we join each upper point to the lower point with the same number. So both have the same circles, and $\mathsf{TL}(\delta)$ is a spherical category with $\dim n = \delta^n$.

For $1 \leq i \leq n - 1$ let $e_i$ be the matching that joins the upper points $i$ and $i + 1$, joins the lower points $i$ and $i + 1$, and sends each other point straight down. In the product $a b = a \circ b$ the picture of $b$ is above.

::: example ex:rgpv-tl-products (Two products)
In $\mathrm{TL}_4(\delta)$ the strand in $e_1 e_2 e_1$ from the upper to the lower arc of $e_1$ is a zigzag. We pull it straight and get $e_1 e_2 e_1 = e_1$. In $e_1 e_3$ the arcs are at different places, so $e_1 e_3 = e_3 e_1$, with two arcs above and two below. In $e_1 e_1$ the lower arc of one factor and the upper arc of the other one form a circle, so $e_1^2 = \delta e_1$. @fig:rgpv-matchings shows all matchings from $4$ to $4$.
:::

::: figure fig:rgpv-matchings {fig=f14-rgpv-matchings width=0.95}
The $14$ planar matchings from $4$ to $4$, each with its normal word from the proof of @thm:rgpv-temperley-lieb. The parentheses show the blocks of a word that has more than one block. The last letter is the highest one in the picture.
:::

## Generators and relations

Do the three rules of the example give all relations?

::: theorem thm:rgpv-temperley-lieb (Presentation of the Temperley-Lieb algebra)
Let $n \geq 1$ and let $A_n$ be the $K$-algebra with the generators $e_1, \dots, e_{n-1}$ and the relations
$$ e_i^2 = \delta e_i , \qquad e_i e_j e_i = e_i \ \text{ for } \lvert i - j \rvert = 1 , \qquad e_i e_j = e_j e_i \ \text{ for } \lvert i - j \rvert \geq 2 . $$ {#eq:rgpv-tl-relations}
Then $A_n \to \mathrm{TL}_n(\delta)$ with $e_i \mapsto e_i$ is an isomorphism. The dimension of both algebras is the Catalan number $C_n$.
:::

::: proof
The plan: we count the matchings, we show that the map is surjective, and we show that $C_n$ words span $A_n$. The relations hold in $\mathrm{TL}_n(\delta)$ as in @ex:rgpv-tl-products, so there is such a map.

*The number of matchings.* Go round the rectangle. A planar matching from $n$ to $n$ is a way to join $2n$ points on a circle by disjoint curves. Let $m_n$ be their number, with $m_0 = 1$. The first point is joined to the point $2k + 2$ for some $k$, since the points between them are joined in pairs. There are $k$ pairs on one side of this curve and $n - 1 - k$ on the other one. So $m_n = \sum_{k=0}^{n-1} m_k m_{n-1-k}$, and $m_n = C_n$ by @eq:gf-catalan-rule.

*The map is surjective.* We show by induction on $n$ that each matching $d$ from $n$ to $n$ is a product of the $e_i$. If no two upper points are joined, then all strands go down. They do not cross, so $d = 1$. If not, take two joined upper points with the smallest distance. The points between them are joined among themselves, so there are none, and the two points are $j$ and $j + 1$. Put
$$ b_j = e_{n-1} e_{n-2} \cdots e_j . $$
This matching joins the upper points $j$, $j + 1$ and the lower points $n - 1$, $n$. The other upper points go to the lower points $1, \dots, n - 2$ and keep their order.

Remove the arc of $j$ and $j + 1$ from $d$, and bend the strand at the lower point $n$ up on the right side. This gives a matching $d_0$ from $n - 1$ to $n - 1$, whose last upper point is the old lower point $n$. Then $d = (d_0 \otimes 1) \circ b_j$, because the lower arc of $b_j$ bends this strand down again. No circle appears. By induction $d_0$ is a product of $e_1, \dots, e_{n-2}$.

*Words in $A_n$.* Let $A'$ be the subalgebra of $A_n$ that $1, e_1, \dots, e_{n-2}$ generate, and let $b_j \in A_n$ be the word above. We claim that $S = A' + \sum_{j=1}^{n-1} A' b_j$ is all of $A_n$. Since $1 \in S$, it is enough that $S e_i \subseteq S$ for each $i$. For $A' e_i$ this is true, since $e_{n-1} = b_{n-1}$. For $b_j e_i$ the relations give
$$ b_j e_i = \begin{cases} e_i \, b_j & i \leq j - 2 , \\ b_{j-1} & i = j - 1 , \\ \delta \, b_j & i = j , \\ b_{j+1} & i = j + 1 , \\ (e_{i-2} \cdots e_j) \, b_i & i \geq j + 2 . \end{cases} $$
In the last line $e_i$ moves left up to $e_{i-1}$, and $e_i e_{i-1} e_i = e_i$. Then the letters $e_{i-2}, \dots, e_j$ commute with all letters of $b_i$. In each line the letters before the $b$ are in $A'$.

*Normal words.* A *block* is a word $e_i e_{i-1} \cdots e_j$ with $j \leq i$, in which each index is one less than the index before it. A *normal word* is a product of blocks
$$ (e_{i_1} e_{i_1 - 1} \cdots e_{j_1}) (e_{i_2} e_{i_2 - 1} \cdots e_{j_2}) \cdots (e_{i_r} e_{i_r - 1} \cdots e_{j_r}) $$ {#eq:rgpv-normal}
with $i_1 < i_2 < \dots < i_r$ and $j_1 < j_2 < \dots < j_r$. The empty word is normal. We show by induction on $n$ that the normal words span $A_n$. By induction those in $e_1, \dots, e_{n-2}$ span $A'$. We show by downward induction on $j$ that $A' b_j$ is in the span of the normal words. Let $v$ be a normal word in $A'$ with the last letter $e_q$. If $v$ is empty or $q < j$, then $v b_j$ is normal. This includes the case $j = n - 1$. If $q \geq j$, then
$$ e_q b_j = (e_{n-1} \cdots e_{q+2}) (e_q e_{q+1} e_q) (e_{q-1} \cdots e_j) = (e_q \cdots e_j) (e_{n-1} \cdots e_{q+2}) . $$
So $v b_j$ is in $A' b_{q+2}$, or in $A'$ if $q = n - 2$. Since $q + 2 > j$, both are in the span.

*The count.* Send the word @eq:rgpv-normal to the path
$$ U^{i_1} D^{j_1} \, U^{i_2 - i_1} D^{j_2 - j_1} \cdots U^{n - i_r} D^{n - j_r} $$
with steps $U$ up and $D$ down. After the block $k$ its height is $i_k - j_k \geq 0$, so it is a Dyck path with $2n$ steps. The places of its peaks give the numbers $i_k$ and $j_k$ back, and each Dyck path has this form. By @prop:gf-dyck-count there are $C_n$ of them. So $\dim A_n \leq C_n$. The surjective map to $\mathrm{TL}_n(\delta)$, of dimension $C_n$, is an isomorphism, and the normal words are a basis.
:::

For $n = 1, \dots, 5$ the dimensions are $1, 2, 5, 14, 42$. For $n = 3$ the normal words are $1$, $e_1$, $e_2$, $e_1 e_2$ and $e_2 e_1$. They are the paths $UUUDDD$, $UDUUDD$, $UUDDUD$, $UDUDUD$ and $UUDUDD$.

## Crossings from matchings

A crossing of two strands is not planar. Can a sum of planar matchings play its role? For two strands there are only $1$ and $e_1$, so we try $A + A^{-1} e_i$ (@fig:rgpv-bracket).

::: figure fig:rgpv-bracket {fig=f14-rgpv-bracket width=0.8}
A crossing as a sum of the two planar matchings from $2$ to $2$. The first one has the factor $A$ and the second one the factor $A^{-1}$.
:::

::: proposition prop:rgpv-bracket (Braids from matchings)
Let $A \in K^\times$ and $n \geq 2$, and let $s_i = A + A^{-1} e_i$ in $\mathrm{TL}_n(\delta)$.

1. If $\delta = -A^2 - A^{-2}$, then $s_i$ is invertible with $s_i^{-1} = A^{-1} + A e_i$, and the $s_i$ satisfy the braid relations @eq:brcr-braid-relations. So they give a homomorphism from $B_n$ to the group of invertible elements of $\mathrm{TL}_n(\delta)$.
2. If $n \geq 3$ and $s_1 s_2 s_1 = s_2 s_1 s_2$, then $\delta = -A^2 - A^{-2}$.
:::

::: proof
We have $(A + A^{-1} e_i)(A^{-1} + A e_i) = 1 + (A^2 + A^{-2} + \delta) \, e_i$, and the two factors commute. This is $1$ for the $\delta$ of part 1. If $\lvert i - j \rvert \geq 2$, then $e_i$ and $e_j$ commute, and so do $s_i$ and $s_j$. By @eq:rgpv-tl-relations
$$ s_1 s_2 s_1 = A^3 + A (2 e_1 + e_2) + A^{-1} (e_1 e_2 + e_2 e_1 + \delta e_1) + A^{-3} e_1 . $$
We exchange $1$ and $2$ for the other product. The difference is
$$ s_1 s_2 s_1 - s_2 s_1 s_2 = A^{-1} (A^2 + A^{-2} + \delta) (e_1 - e_2) . $$ {#eq:rgpv-braid-defect}
The same calculation holds for $i$ and $i + 1$. So part 1 follows. For part 2, $e_1$ and $e_2$ are different basis elements, so the factor $A^2 + A^{-2} + \delta$ is $0$.
:::

::: example ex:rgpv-tl-two (Two strands)
Let $\delta = -A^2 - A^{-2}$ in $\mathrm{TL}_2(\delta)$. Then
$$ s_1^2 = A^2 + (2 + A^{-2} \delta) \, e_1 = A^2 + (1 - A^{-4}) \, e_1 . $$
This is a multiple of $1$ only for $A^4 = 1$. So for other $A$ the full twist on two strands is not a scalar. For $A = 1.3$ and $\delta = 2$ the factor in @eq:rgpv-braid-defect is not $0$, and the braid relation fails.
:::

A program stores a matching as the list of partners of its points. For the product of $a$ and $b$, with $b$ above, it glues the lower points of $b$ to the upper points of $a$. This inner function follows a strand from an outer point to its other end. It marks the middle points that it meets.

```go file=examples/F14/matchings/matchings.go region=mul
// follow starts at an outer point and returns the other end of its strand.
follow := func(p int, above bool) int {
    for {
        if above {
            if p = b.Pair[p]; p < b.Up {
                return p
            }
            p -= b.Up // now a middle point
        } else {
            if p = a.Pair[p]; p >= mid {
                return b.Up + p - mid
            }
        }
        seen[p] = true
        if above = !above; above {
            p += b.Up
        }
    }
}
```

Each circle uses only middle points without a mark, so the program finds the circles from those points.

::: check chk:rgpv-temperley-lieb
1. Compute $e_2 e_1 e_3 e_2 e_2$ in $\mathrm{TL}_4(\delta)$. Is $e_2 e_1 e_3 e_2$ a normal word, and what are its blocks?
2. How many planar matchings are there from $1$ to $5$?
3. What is the trace of $e_1$ in $\mathrm{TL}_2(\delta)$?
:::
