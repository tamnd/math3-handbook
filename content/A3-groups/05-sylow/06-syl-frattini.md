---
title: The Frattini argument
---

The second theorem has a short consequence with many uses. Let $H$ be a normal subgroup of $G$ and $P$ a Sylow subgroup of $H$. Conjugation by an element of $G$ moves $P$ to another Sylow subgroup of $H$, and an element of $H$ can move it back. So each element of $G$ is an element of $H$ times an element that normalizes $P$.

::: proposition prop:syl-frattini (The Frattini argument)
Let $G$ be a finite group, $H$ a normal subgroup of $G$ and $P$ a Sylow $p$-subgroup of $H$. Then
$$ G = H \, N_G(P) = \{ hx : h \in H, \ x \in N_G(P) \} . $$ {#eq:syl-frattini}
:::

::: proof
Let $g \in G$. Since $H$ is normal, $gPg^{-1} \subseteq gHg^{-1} = H$. It has the same order as $P$, so it is a Sylow $p$-subgroup of $H$. By @thm:syl-second, applied in the group $H$, there is $h \in H$ with $gPg^{-1} = hPh^{-1}$. Then $(h^{-1}g) P (h^{-1}g)^{-1} = P$, so $x = h^{-1}g$ lies in $N_G(P)$, and $g = hx$.
:::

::: lean prop:syl-frattini
:::

::: example ex:syl-frattini-s4 (The Frattini argument in S4)
Let $G = S_4$ and $H = A_4$, which is normal of index 2. Take $P = \langle (1\ 2\ 3) \rangle$, a Sylow 3-subgroup of $A_4$. Its normalizer in $S_4$ is the copy of $S_3$ of the permutations that fix 4, since a permutation that normalizes $P$ must keep the set $\{1, 2, 3\}$ of the points that $P$ moves. The intersection $A_4 \cap S_3$ is $P$ itself, of order 3. By the product formula (@prop:cos-product-formula),
$$ |A_4 \, S_3| = \frac{12 \cdot 6}{3} = 24 = |S_4| , $$
so $S_4 = A_4 \, N_{S_4}(P)$, as the Frattini argument says (@fig:syl-frattini).
:::

::: figure fig:syl-frattini {fig=a3-syl-frattini width=0.55}
The subgroups in the Frattini argument. The normal subgroup $H$ and the normalizer $N_G(P)$ together give all of $G$. Their intersection is $N_H(P)$, and $P$ lies in both. For $G = S_4$, $H = A_4$ and $P = \langle (1\ 2\ 3) \rangle$, the normalizer is a copy of $S_3$, and $|A_4 S_3| = 12 \cdot 6 / 3 = 24$.
:::

## Normalizers of Sylow subgroups

::: proposition prop:syl-normalizer-self (The normalizer of a normalizer)
Let $P$ be a Sylow $p$-subgroup of a finite group $G$, and let $N = N_G(P)$. Then $N_G(N) = N$.
:::

::: proof
Let $M = N_G(N)$. Then $N$ is normal in $M$, and $P$ is a Sylow $p$-subgroup of $N$, since $P \subseteq N$ and $|N|$ divides $|G|$. By @prop:syl-frattini, applied to the group $M$ and its normal subgroup $N$, we get $M = N \, N_M(P)$. But $N_M(P) \subseteq N_G(P) = N$. So $M = N N \subseteq N$, and since $N \subseteq M$ always, $M = N$.
:::

::: lean prop:syl-normalizer-self
:::

So the normalizer of a Sylow subgroup is its own normalizer. In $S_4$ the normalizer of a Sylow 2-subgroup is the subgroup itself, a copy of $D_4$, and the normalizer of $\langle (1\ 2\ 3) \rangle$ is $S_3$, whose normalizer is $S_3$ again. @exr:syl-normalizer-overgroup carries the statement further, to every subgroup that contains $N_G(P)$.

The argument is named after [Giovanni Frattini]{.idx}, who used it in a paper of 1885. It is a standard step in the study of finite groups whenever a Sylow subgroup of a normal subgroup appears.

::: check chk:syl-frattini
1. In @ex:syl-frattini-s4, write the transposition $(1\ 4)$ as $hx$ with $h \in A_4$ and $x \in S_3$.
2. Let $H$ be a normal subgroup of $G$ with a normal Sylow $p$-subgroup $P$. Show that $P$ is normal in $G$.
3. What does @prop:syl-frattini say when $H = G$?
:::
