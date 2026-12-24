---
title: The alternating groups
---

The group $A_n$ has index $2$ in $S_n$, and the sign $\varepsilon$ is the linear character with the kernel $A_n$. So @cor:mck-index-two describes the restriction of each $\chi^\lambda$ to $A_n$. By @prop:symr-conjugate, the condition $\chi^\lambda\varepsilon = \chi^\lambda$ there means $\chi^{\lambda'} = \chi^\lambda$, that is, $\lambda' = \lambda$. A partition with $\lambda' = \lambda$ is called self-conjugate.

::: proposition prop:symr-alternating-split (Characters of $A_n$) {lean="none: Mathlib has no Clifford theory, and the proof is left to a later pass"}
Let $n \ge 2$, and let $\lambda$ be a partition of $n$.

1. If $\lambda' \ne \lambda$, then $\operatorname{Res}_{A_n}\chi^\lambda = \operatorname{Res}_{A_n}\chi^{\lambda'}$ is irreducible.
2. If $\lambda' = \lambda$, then $\operatorname{Res}_{A_n}\chi^\lambda$ is the sum of two distinct irreducible characters of degree $\chi^\lambda(1)/2$, conjugate under $S_n$.
3. The characters in parts 1 and 2 are all the irreducible characters of $A_n$, and they are distinct: one for each pair $\{\lambda, \lambda'\}$ with $\lambda \ne \lambda'$, and two for each $\lambda$ with $\lambda = \lambda'$.
:::

::: proof
Parts 1 and 2 are @cor:mck-index-two with the condition above. In part 1, $\operatorname{Res}\chi^{\lambda'} = \operatorname{Res}(\varepsilon\chi^\lambda) = \operatorname{Res}\chi^\lambda$, since $\varepsilon = 1$ on $A_n$. For part 3, let $\chi$ and $\psi$ be irreducible characters of $S_n$. By @thm:indr-frobenius-reciprocity and @prop:indr-push-pull,
$$ \langle \operatorname{Res}\chi, \operatorname{Res}\psi \rangle_{A_n} = \langle \chi, \psi \cdot \operatorname{Ind}_{A_n}^{S_n} 1 \rangle = \langle \chi, \psi + \varepsilon\psi \rangle . $$
This is $0$ unless $\chi = \psi$ or $\chi = \varepsilon\psi$. So the restrictions from different pairs $\{\lambda, \lambda'\}$ have no common constituent. Every irreducible character $\theta$ of $A_n$ is a constituent of a restriction: take a constituent $\chi$ of $\operatorname{Ind}\theta$. Then $\langle \operatorname{Res}\chi, \theta \rangle = \langle \chi, \operatorname{Ind}\theta \rangle \ne 0$.
:::

The number of irreducible characters of $A_n$ is the number of classes of $A_n$. A class of $S_n$ in $A_n$ splits into two classes of $A_n$ exactly when its cycle lengths are odd and distinct (A3, @prop:alt-class-split). The characters that split match the self-conjugate partitions, and the classes that split match the partitions of $n$ into distinct odd parts, so the two numbers should be equal. Here is a bijection. Let $\lambda = \lambda'$, and let $d$ be the number of boxes $(i, i)$ on the diagonal. The hook at $(i, i)$ is the box $(i, i)$ with the boxes to its right in row $i$ and below it in column $i$. For $i \le d$ it has $2(\lambda_i - i) + 1$ boxes, since $\lambda'_i = \lambda_i$. These $d$ hooks cut the diagram, and their lengths are odd and strictly decreasing. Conversely, odd lengths $h_1 > \dots > h_d$ give back the nested hooks of a self-conjugate diagram. @fig:symr-alternating shows the self-conjugate partitions for $2 \le n \le 6$.

::: figure fig:symr-alternating {fig=a8-symr-alternating width=0.95}
The self-conjugate partitions for $2 \le n \le 6$: $(2, 1)$, $(2, 2)$, $(3, 1, 1)$ and $(3, 2, 1)$, with their diagonal hooks in different tints. Below each is the class of $A_n$ that splits, with the cycle lengths equal to the hook lengths, and the degrees of the two characters of $A_n$ that come from $\chi^\lambda$.
:::

For $A_4$, the pairs $\{(4), (1^4)\}$ and $\{(3, 1), (2, 1, 1)\}$ give the characters of degrees $1$ and $3$. The self-conjugate $(2, 2)$ gives two characters of degree $1$, the two linear characters of order $3$ of $A_4$ in @sec:mck-clifford, and the class of $(1\ 2\ 3)$ splits. For $A_5$, the three pairs give the degrees $1, 4, 5$, and $(3, 1, 1)$ gives two characters of degree $3$, as in @thm:ctab-a5. The class of the $5$-cycles splits, with hook lengths $5$. For $A_6$, the pairs give the degrees $1, 5, 9, 10, 5$, and the only self-conjugate partition $(3, 2, 1)$ gives two characters of degree $8$. The class with the cycle lengths $5, 1$ splits. The squares add up to $1 + 25 + 81 + 100 + 25 + 64 + 64 = 360$.

::: check chk:symr-alternating
1. Find the self-conjugate partitions of $8$ and the matching partitions into distinct odd parts.
2. How many irreducible characters does $A_7$ have?
3. Why does $\chi^{(3, 2, 1)}$ vanish at $(1\ 2)$?
:::
