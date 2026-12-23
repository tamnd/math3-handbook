---
title: Designs from symmetry
---

If a code has enough symmetry, then all sets of $t$ positions look the same, and we get designs without any count.

::: theorem thm:asm-transitive (Designs from a group)
Let $C$ be a linear code of length $n$ over $\mathbb{F}_q$, and let $G$ be a group of permutations of the $n$ positions that map $C$ onto itself. Let $1 \le t \le n$, and suppose that for all $t$-subsets $T$ and $T'$ of the positions some $g \in G$ maps $T$ onto $T'$. Then for each $w \ge t$ for which $C$ has a word of weight $w$, the supports of the words of weight $w$ form a $t$-design.
:::

::: proof
A permutation $g \in G$ moves the letters of a word to other positions and does not change them. So it maps a codeword $c$ of weight $w$ to a codeword of weight $w$ with the support $g(\operatorname{supp}(c))$. So $g$ permutes the set $\mathcal{S}$ of the supports of the words of weight $w$, since the inverse $g^{-1}$ does the same.

Let $g(T) = T'$. A set $B \in \mathcal{S}$ contains $T$ exactly when $g(B)$ contains $T'$. So $T$ and $T'$ lie in the same number $\lambda$ of members of $\mathcal{S}$. Since $\mathcal{S}$ is not empty and $w \ge t$, some $t$-subset lies in a member of $\mathcal{S}$. So $\lambda \ge 1$.
:::

::: lean thm:asm-transitive
:::

In the words of A3, the group $G$ acts on the $t$-subsets, and the hypothesis says that they form one [[orbit]]. The order of the points in $T$ plays no role, as the next example shows.

Consider the cyclic form of the $[7, 4]$ code from @ex:cycc-seven, with the positions $0, 1, \dots, 6$ modulo 7. By @prop:cycc-multiplier the shift $i \mapsto i + 1$ and the doubling $i \mapsto 2i$ map it onto itself, and together they generate a group of $7 \cdot 3 = 21$ permutations.

::: proposition prop:asm-hamming-designs (Designs in the Hamming code)
1. The group of the 21 maps $i \mapsto ai + c$ with $a \in \{1, 2, 4\}$ and $c \in \mathbb{Z}/7$ can map each pair of positions modulo 7 onto each other pair.
2. The supports of the words of weight 3, 4 and 7 of the cyclic $[7, 4]$ code form 2-designs with $\lambda = 1$, $2$ and $1$.
:::

::: proof
1. The difference of two positions $x \ne y$ is one of $\pm 1, \pm 2, \pm 3$, where the sign depends on the order of $x$ and $y$. Doubling maps pairs with the difference $\pm 1$ to pairs with $\pm 2$, and these to pairs with $\pm 4 = \mp 3$. So some map $i \mapsto ai$ sends $\{x, y\}$ to a pair $\{z, z + 1\}$, and a shift sends this pair to $\{0, 1\}$. If $g$ maps one pair to $\{0, 1\}$ and $h$ does this for another pair, then $h^{-1} g$ maps the first pair to the second.

2. By @thm:asm-transitive the supports form 2-designs. The code is equivalent to the Hamming code, so there are $7, 7, 1$ words of weight $3, 4, 7$. By @eq:asm-lambda-s with $s = 0$ and $t = 2$ we have $\lambda = b \binom{w}{2} / \binom{7}{2}$. This is $7 \cdot 3/21$, $7 \cdot 6/21$ and $21/21$.
:::

::: lean prop:asm-hamming-designs
:::

The shifts are not enough here: they have three orbits on the pairs, one for each of the differences $\pm 1, \pm 2, \pm 3$. And the 21 maps cannot move each of the 42 ordered pairs to each other one.

The full automorphism group has 168 elements, as a program found in @ex:lcod-aut-hamming. But it cannot map a line to a set of three points that is not a line. So it is not transitive on the 3-subsets, and the lines are not a 3-design.

For $\mathcal{G}_{24}$ this method is harder. Section 6.7 gives a group of 6072 permutations that map the code onto itself. There are 42504 sets of five positions, and an orbit has at most as many elements as the group (@thm:act-orbit-stabilizer). So this group is too small for $t = 5$. The full group is large enough, but one must first find more of its elements. The next section needs no group.

::: check chk:asm-transitive
1. A cyclic code of length 15 has a word of weight 5. Which $t$-design do the supports of the words of weight 5 form, by @thm:asm-transitive with the group of the shifts?
2. In the theorem, where does the proof use that $w \ge t$?
3. Take the group that contains only the identity. For which $t$ with $1 \le t \le n$ does it satisfy the hypothesis?
:::
