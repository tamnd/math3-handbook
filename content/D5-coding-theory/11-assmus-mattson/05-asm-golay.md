---
title: Designs from the Golay codes
---

The Golay codes have few weights and a large minimum distance, as the theorem needs.

::: theorem thm:asm-s5824 (The Steiner system S(5, 8, 24))
The supports of the 759 words of weight 8 of $\mathcal{G}_{24}$ form a Steiner system $S(5, 8, 24)$. The supports of the 759 words of weight 16 form a $5$-$(24, 16, 78)$ design.
:::

::: proof
By @thm:hgol-golay24 the code is self-dual with $d = 8$, and its nonzero weights are $8, 12, 16$ and 24. Let $t = 5$. The weights that are at most $24 - 5 = 19$ are $8, 12, 16$. So $s = 3 = d - t$ (@fig:asm-golay), and @thm:asm-assmus-mattson gives 5-designs. There are 759 words of each of the weights 8 and 16 (@prop:macw-golay-weights). By @eq:asm-lambda-s with $s = 0$, $\lambda = b \binom{w}{5} / \binom{24}{5}$. This is $759 \cdot 56/42504 = 1$ for $w = 8$, and $759 \cdot 4368/42504 = 78$ for $w = 16$.
:::

::: lean thm:asm-s5824
:::

::: figure fig:asm-golay {fig=d5-asm-golay width=0.95}
The weights of the self-dual code $\mathcal{G}_{24}$ with the number of words of each weight, and the test for $t = 5$. Three nonzero weights are at most $n - t = 19$, and $d - t = 3$.
:::

The supports of the words of weight 8 are called octads, and those of weight 12 dodecads. For the octads the count @eq:hgol-octads in Section 3.7 is a shorter proof, because two octads cannot share five positions. For the dodecads there is no such argument: two of them can share up to 8 positions.

::: proposition prop:asm-dodecads (The dodecads) {lean="none: rests on thm:asm-assmus-mattson"}
The supports of the 2576 words of weight 12 of $\mathcal{G}_{24}$ form a $5$-$(24, 12, 48)$ design. It has $(\lambda_0, \dots, \lambda_5) = (2576, 1288, 616, 280, 120, 48)$.
:::

::: proof
The theorem applies with $t = 5$ as before. We get $\lambda = 2576 \cdot 792/42504 = 48$. The other numbers follow from @eq:asm-lambda-s.
:::

::: example ex:asm-octads (How octads meet)
Fix an octad $O$. For $j < 8$ let $n_j$ be the number of octads that share exactly $j$ positions with $O$. The code is self-dual, so $j$ is even. Five positions lie in one octad only, so $j \le 4$. We count the other octads through each position and through each pair of positions of $O$, with $\lambda_1 = 253$ and $\lambda_2 = 77$:
$$ 2n_2 + 4n_4 = 8 \cdot 252 , \qquad n_2 + 6n_4 = 28 \cdot 76 . $$ {#eq:asm-octad-meet}
So $n_4 = 280$, $n_2 = 448$ and $n_0 = 758 - 280 - 448 = 30$.

Now take four positions $F$. They lie in $\lambda_4 = 5$ octads, and two of these have no common position outside $F$. So the 24 positions split into six sets of four: $F$ and the five sets $O \setminus F$. The sum of the words of $F \cup A$ and $F \cup B$ has the support $A \cup B$. So any two of the six sets form an octad (@fig:asm-octads).
:::

::: figure fig:asm-octads {fig=d5-asm-octads width=1}
Left: the numbers of the 24 positions on a grid of $4 \times 6$ cells. Right: ten octads of $\mathcal{G}_{24}$. The columns are six sets as in @ex:asm-octads, for $F = \{1, 2, 3, 4\}$. An octad meets the columns in $4, 4$ cells, in $2, 2, 2, 2$ cells or in $3, 1, 1, 1, 1, 1$ cells.
:::

R. T. Curtis used such a grid in 1976 with a fixed order of the cells in each column. In his picture, the Miracle Octad Generator, one can find the octad through five given cells by hand [@curtis1976].

::: proposition prop:asm-s4723 (Designs in the Golay code of length 23)
The supports of the words of weight 7 of $\mathcal{G}_{23}$ form a Steiner system $S(4, 7, 23)$ with 253 blocks. Those of weight 8 form a $4$-$(23, 8, 4)$ design with 506 blocks.
:::

::: proof
The code has $d = 7$. Let $x \in \mathcal{G}_{23}^{\perp}$. Then $(x, 0)$ is orthogonal to $\mathcal{G}_{24}$, so $(x, 0) \in \mathcal{G}_{24}$, and the nonzero weights of $\mathcal{G}_{23}^{\perp}$ are among $8, 12, 16$. For $t = 4$ we get $s \le 3 = d - t$, so the theorem applies. The words of weight 7 come from the octads that contain position 24, and there are $\lambda_1 = 253$. The other $759 - 253 = 506$ octads give the words of weight 8. So $\lambda = 253 \cdot 35/8855 = 1$ and $\lambda = 506 \cdot 70/8855 = 4$.
:::

::: lean prop:asm-s4723
:::

More generally, take the blocks of an $S(t, k, v)$ with $t \ge 1$ that contain a point $p$, and remove $p$ from them. The result is an $S(t - 1, k - 1, v - 1)$. So we also get an $S(3, 6, 22)$, with $\lambda_2 = 77$ blocks.

::: proposition prop:asm-s5612 (The Steiner system S(5, 6, 12))
The supports of the words of weight 6 of the ternary code $\mathcal{G}_{12}$ form a Steiner system $S(5, 6, 12)$ with 132 blocks.
:::

::: proof
The code is self-dual with $d = 6$ and the nonzero weights $6, 9, 12$ (@prop:macw-golay-weights). For $t = 5$ only the weight 6 is at most $12 - 5 = 7$. So $s = 1 = d - t$. In @eq:asm-v0 with $q = 3$ the left side is $w - \lfloor (w + 1)/2 \rfloor = \lfloor w/2 \rfloor$, which is less than 6 for $w \le 11$. So $v_0 = 11$, and @prop:asm-qary gives a 5-design from the weight 6. Each support belongs to two words, so $b = 264/2 = 132$ and $\lambda = 132 \cdot 6 / \binom{12}{5} = 1$.
:::

::: lean prop:asm-s5612
:::

The weight 9 gives $440/2 = 220 = \binom{12}{9}$ blocks, which are all sets of nine positions. The weight 12 is above $v_0$, and its 24 words have one support. If we remove the last point from $S(5, 6, 12)$, we get an $S(4, 5, 11)$ with 66 blocks. They are the supports of the words of weight 5 of $\mathcal{G}_{11}$, since $\mathcal{G}_{12}$ has no word of weight 5, so that the added letter of such a word is not 0.

::: example ex:asm-hamming-family (Two infinite families)
Let $r \ge 2$ and $n = 2^r - 1$. The nonzero words of the dual of $\operatorname{Ham}(r, 2)$ all have the weight $2^{r-1}$ (@thm:hgol-simplex-weights). So $s \le 1 = d - t$ for $t = 2$, and the words of each nonzero weight form a 2-design. Two words of weight 3 share at most one position, so the weight 3 gives an $S(2, 3, 2^r - 1)$.

The extended code is $\operatorname{RM}(r - 2, r)$ with $d = 4$, and its dual $\operatorname{RM}(1, r)$ has the nonzero weights $2^{r-1}$ and $2^r$ (@prop:rmc-extended-hamming, @thm:rmc-dual). With $t = 3$ we get 3-designs in the same way, and an $S(3, 4, 2^r)$ from the weight 4.
:::

::: check chk:asm-golay
1. How many octads contain the positions 1 and 2 and miss 3?
2. Why does @thm:asm-assmus-mattson not give a 6-design from $\mathcal{G}_{24}$?
3. The word $11 \dots 1$ lies in $\mathcal{G}_{23}$. Which 4-design do its words of weight 16 form? Use complements.
:::
