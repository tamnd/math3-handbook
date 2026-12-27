---
title: Essential subgroups
---

In @ex:fusn-s4-alperin we checked all subgroups of $P$ and only $V$ and $P$ were needed. Which property of $V$ makes it necessary? The quotient $N_G(V)/C_G(V) \cong S_3$ has several Sylow 2-subgroups, and any two of them meet only in 1. We show that such a property is needed.

## Strongly embedded subgroups

::: definition def:fusn-strongly-embedded (Strongly p-embedded subgroup) {lean="none: not in Mathlib"}
Let $H$ be a finite group. A **strongly p-embedded subgroup** of $H$ is a subgroup $M < H$ such that $p$ divides $|M|$, and $p$ does not divide $|M \cap hMh^{-1}|$ for each $h \in H \setminus M$.
:::

::: example ex:fusn-embedded-small (Small cases)
In $S_3$ the subgroup $M = \{1, (1\ 2)\}$ is strongly 2-embedded, since its conjugates meet only in 1. In $A_5$ the subgroup $A_4$ is strongly 2-embedded: two different point stabilizers in $A_5$ meet in a group of order 3. The group $S_4$ has no strongly 2-embedded subgroup. We will see that the normal subgroup $V$ is the reason.
:::

The definition asks for a subgroup $M$. The next lemma says where to look for it. We draw a graph: its points are the Sylow $p$-subgroups of $H$, and two of them are joined if they meet in more than 1. A *part* of the graph consists of all points that can be reached from one of them.

::: lemma lem:fusn-embedded (The graph of Sylow subgroups) {lean="none: not in Mathlib"}
Let $p$ divide $|H|$, let $S$ be a Sylow $p$-subgroup of $H$, and let
$$
K = \langle h \in H : S \cap hSh^{-1} \ne 1 \rangle .
$$ {#eq:fusn-generated}
Then the part of $S$ in the graph is $\{kSk^{-1} : k \in K\}$. The following are equivalent.

1. $H$ has a strongly $p$-embedded subgroup.
2. $K \ne H$.
3. The graph has more than one part.

If they hold, then $K$ is strongly $p$-embedded.
:::

::: proof
Let $D$ be the set of the $h \in H$ with $S \cap hSh^{-1} \ne 1$. It contains $N_H(S)$, and it is closed under inverses. Two Sylow subgroups $aSa^{-1}$ and $bSb^{-1}$ are joined or equal if and only if $a^{-1}b \in D$. So a path from $S$ reaches exactly the subgroups $kSk^{-1}$ with $k$ a product of elements of $D$. This is the claim on the part of $S$. All Sylow subgroups are conjugate, and $N_H(S) \le K$. Thus $S$ is joined by paths to all others if and only if $K = H$. So 2 and 3 are equivalent.

*2 implies 1.* We show that $K$ is strongly $p$-embedded. It contains $S$, so $p$ divides $|K|$. Let $h \in H$, and let $x \ne 1$ be an element of order $p$ in $K \cap hKh^{-1}$. Since $S$ is a Sylow subgroup of $K$, there are $a, b \in K$ with $x \in aSa^{-1}$ and $x \in hbSb^{-1}h^{-1}$. These two Sylow subgroups of $H$ meet in more than 1, so $a^{-1}hb \in D \subseteq K$. Hence $h \in K$.

*1 implies 2.* Let $M$ be strongly $p$-embedded, and let $T$ be a Sylow $p$-subgroup of $M$. For $n \in N_H(T)$ the group $T \ne 1$ lies in $M \cap nMn^{-1}$, so $n \in M$. Thus $N_H(T) \le M$. If $T$ were not a Sylow subgroup of $H$, then it would be smaller than a $p$-subgroup $T_1$ of $H$. Normalizers grow, so $N_{T_1}(T)$ would be a larger $p$-subgroup of $M$. This is impossible. So $T$ is a Sylow subgroup of $H$, and we may replace $M$ by a conjugate with $S \le M$. If $h \in D$, then $S \cap hSh^{-1} \ne 1$ lies in $M \cap hMh^{-1}$, so $h \in M$. Hence $K \le M \ne H$.
:::

@fig:fusn-embedded shows three examples.

::: figure fig:fusn-embedded {fig=a15-fusn-embedded width=0.95}
The graph of the Sylow 2-subgroups of three groups. In $S_3$ no two of the three subgroups meet. The group of order 60 in @ex:fusn-embedded-graph has 15 Sylow subgroups in five parts. In $S_4$ all three contain $V$.
:::

::: example ex:fusn-embedded-graph (Parts with several points)
Let $\mathbb{Z}/4 = \langle a \rangle$ act on $\mathbb{Z}/5 \times \mathbb{Z}/3$ by $a \cdot (u, v) = (2u, -v)$, and let $H$ be the semidirect product, of order 60. A Sylow 2-subgroup is cyclic of order 4. The square $a^2$ sends $(u, v)$ to $(-u, v)$, so it commutes with $\mathbb{Z}/3$. There are 15 Sylow 2-subgroups, and only five elements of order 2, one for each $u$. Each of them lies in three Sylow subgroups. So the graph has five parts with three points, see @fig:fusn-embedded. The subgroup $K = C_H(a^2)$ of order 12 is strongly 2-embedded.
:::

Three consequences follow.

- If $H$ has a normal $p$-subgroup $N \ne 1$, then $H$ has no strongly $p$-embedded subgroup, because $N$ lies in all Sylow $p$-subgroups. This applies to $S_4$ and to each $p$-group.
- If $p$ divides $|H|$ exactly once, then different Sylow subgroups meet in 1, so $K = N_H(S)$. Hence $H$ has a strongly $p$-embedded subgroup if and only if $S$ is not normal.
- If $p$ does not divide $|H|$, there is none by definition.

## Essential subgroups

For $Q \le P$ the group $N_G(Q)$ acts on $Q$ by conjugation. The elements of $QC_G(Q)$ act like elements of $Q$, and these belong to $P$. So the new information is in the quotient $N_G(Q)/QC_G(Q)$.

::: definition def:fusn-essential (Essential subgroup) {lean="none: not in Mathlib"}
An **essential subgroup** of $P$ (with respect to $G$) is a subgroup $Q \le P$ with three properties:

1. $Q$ is fully normalized,
2. $C_P(Q) \le Q$, and
3. the group $N_G(Q)/QC_G(Q)$ has a strongly $p$-embedded subgroup.
:::

By 3 the prime $p$ divides $|N_G(Q)/QC_G(Q)|$. For $Q = P$ this number is prime to $p$, so $P$ is never essential. If $P \ne 1$, then $Q = 1$ does not satisfy 2. So an essential subgroup is different from 1 and $P$. If $P$ is abelian, then 2 gives $Q = P$, and there are no essential subgroups.

::: theorem thm:fusn-essential (Essential subgroups are enough) {lean="none: not in Mathlib"}
In @thm:fusn-alperin the subgroups $Q_1, \dots, Q_m$ can be chosen such that each of them is equal to $P$ or essential in $P$.
:::

The plan: we take one step $c_g : Q \to Q$ of a chain, where $Q$ is neither $P$ nor essential. We write it as a product of maps that extend to larger subgroups of $P$. Then an induction removes $Q$ from the chain. If 2 fails, the map itself extends. If 3 fails, the group $N_G(Q)$ is generated by elements whose maps extend.

::: proof
Call a map $c_g : A \to P$ *tame* if it has a chain in which all $Q_i$ are equal to $P$ or essential. The facts 1, 2 and 3 in the proof of @thm:fusn-alperin hold for tame maps too. We show by induction on $|P : A|$ that all maps $c_g : A \to P$ are tame. For $A = P$ we take $Q_1 = P$.

Let $A < P$. By @thm:fusn-alperin and fact 2 it is enough to consider one step, a map $c_g : Q \to Q$ with $Q$ fully normalized, $|Q| \ge |A|$ and $g \in N_G(Q)$. If $|Q| > |A|$, or if $Q$ is essential, we are done. So let $|Q| = |A|$, and let $Q$ not be essential. Then $Q \ne P$, and 2 or 3 fails. Put
$$
N = N_G(Q), \qquad C = QC_G(Q) \trianglelefteq N, \qquad S = N_P(Q) .
$$
Here $S$ is a Sylow $p$-subgroup of $N$, and $S > Q$ because normalizers grow.

*Case 1: $C_P(Q) \not\le Q$.* The group $R = S \cap C$ is a Sylow $p$-subgroup of $C$, and it contains $Q$ and $C_P(Q)$. So $R > Q$. The Frattini argument (@prop:syl-frattini) gives $N = C\,N_N(R)$. Since $Q \le R \le N_N(R)$, we can write $g = ch$ with $c \in C_G(Q)$ and $h \in N_N(R)$. On $Q$ the maps $c_g$ and $c_h$ are equal, because $c$ centralizes $hQh^{-1} = Q$. The map $c_h : R \to R \le P$ has a larger domain than $A$, so it is tame by induction. By fact 1 its restriction to $Q$ is tame.

*Case 2: $C_P(Q) \le Q$, and $N/C$ has no strongly $p$-embedded subgroup.* Now $S \cap C = Q$. To see this, let $s = qc \in S$ with $q \in Q$ and $c \in C_G(Q)$. Then $c = q^{-1}s$ lies in $P$, so $c \in C_P(Q) \le Q$. So $\bar S = SC/C \cong S/Q$ is not 1, and it is a Sylow $p$-subgroup of $\bar N = N/C$. By @lem:fusn-embedded the group $\bar N$ is generated by the elements $\bar h$ with $\bar S \cap \bar h\bar S\bar h^{-1} \ne 1$.

Let $\bar h$ be such an element, and let $h \in N$ be a preimage. We claim that there is a $c \in C$ such that the map of $ch$ on $Q$ is tame. Let $Y$ be the preimage in $N$ of $\bar S \cap \bar h\bar S\bar h^{-1}$. Then $C < Y$, and $Y \le SC$ and $Y \le hSh^{-1}C$. Let $y = sc$ be an element of $Y$ with $s \in S$ and $c \in C$. Then $s = yc^{-1}$ lies in $Y$, since $C < Y$. The same holds for $hSh^{-1}$, so
$$
Y = (Y \cap S)C = (Y \cap hSh^{-1})C .
$$ {#eq:fusn-two-sylows}
Both $Y \cap S$ and $Y \cap hSh^{-1}$ are Sylow $p$-subgroups of $Y$: each has the index $|C : Q|$ in $Y$, and this number is prime to $p$ since $Q = S \cap C$ is a Sylow subgroup of $C$. So they are conjugate in $Y$. By @eq:fusn-two-sylows an element of $Y$ is a product of an element of $Y \cap S$ and an element of $C$. The first factor normalizes $Y \cap S$, so we find a $c \in C$ with $Y \cap S = c(Y \cap hSh^{-1})c^{-1}$. Put $k = ch$ and $R = k^{-1}(Y \cap S)k$. Then $R \le S \le P$ and $kRk^{-1} = Y \cap S \le P$. The order of $R$ is $|Y \cap S|$, and this is larger than $|Q|$ because $Y > C$. Also $Q \le R$, because $k$ normalizes $Q$. So the map $c_k : R \to P$ is tame by induction, and its restriction to $Q$ is tame.

It follows that $g = d\,k_1^{\pm 1} \cdots k_n^{\pm 1}$ with $d \in C$ and such elements $k_i$, since the elements $\bar k_i = \bar h_i$ generate $\bar N$. Write $d = qe$ with $q \in Q \le P$ and $e \in C_G(Q)$. The map of $e$ on $Q$ is the identity, and the map of $q$ is a step with $Q_1 = P$. By facts 2 and 3 the map $c_g : Q \to Q$ is tame.
:::

The theorem has a practical side. To know all fusion in $P$, it is enough to know $N_G(P)$ and the normalizers of the essential subgroups. Condition 3 is strong. If $N_G(Q)/QC_G(Q)$ is a $p$-group or has a normal $p$-subgroup other than 1, then $Q$ is not essential.

## The two parabolic subgroups of $\mathrm{GL}_3(2)$

::: example ex:fusn-gl3 (The essential subgroups of $\mathrm{GL}_3(2)$)
Let $V_1$ and $V_2$ be the subgroups of $P$ in @eq:fusn-v1-v2. An element $g$ of $G = \mathrm{GL}_3(2)$ normalizes $V_1$ if and only if it fixes the vector $e_1$. The reason is that the image of $v - I$ is $\{0, e_1\}$ for each $v \ne I$ in $V_1$. In the same way $N_G(V_2)$ is the stabilizer of the plane $\langle e_1, e_2 \rangle$, the space of the vectors that $V_2$ fixes. So
$$
N_G(V_1) = \left\{ \begin{pmatrix} 1 & * \\ 0 & B \end{pmatrix} \right\}, \qquad N_G(V_2) = \left\{ \begin{pmatrix} B & * \\ 0 & 1 \end{pmatrix} \right\}, \qquad B \in \mathrm{GL}_2(2) .
$$ {#eq:fusn-parabolics}
Both have order $4 \cdot 6 = 24$. Each $V_i$ is its own centralizer. The quotient $N_G(V_i)/V_i \cong \mathrm{GL}_2(2) \cong S_3$ has a strongly 2-embedded subgroup. Thus $V_1$ and $V_2$ are essential. The action on the three elements of order 2 of $V_i$ is faithful, and by @thm:schz-abelian the group $V_i$ has a complement. So $N_G(V_i) \cong S_4$.

There are no others. A subgroup $Q$ of order 2 has $C_P(Q) \not\le Q$, and the cyclic subgroup of order 4 has an automorphism group of order 2. So the essential subgroups are $V_1$ and $V_2$. In the Fano plane, $N_G(V_1)$ is the stabilizer of a point and $N_G(V_2)$ the stabilizer of a line through it, see @fig:fusn-gl3. These are the two classes of subgroups of order 24 in @ex:schz-two-classes.

A subgroup $H$ that controls fusion in $P$ contains $P$ and both normalizers, because $C_G(V_i) = V_i$. So $24$ divides $|H|$, and $H$ is larger than $N_G(V_1)$. The index of $H$ divides 7, so $H = G$.
:::

::: figure fig:fusn-gl3 {fig=a15-fusn-gl3 width=0.95}
Left: the Fano plane, with the point $e_1$ and the line $\{e_1, e_2, e_1 + e_2\}$ marked. Right: the stabilizer $N_G(V_1)$ of the point and the stabilizer $N_G(V_2)$ of the line have order 24. They meet in the stabilizer of both, the Sylow 2-subgroup $P$ of order 8.
:::

By the theorem every map in the fusion of $\mathrm{GL}_3(2)$ is a product of maps from these two stabilizers. In the opening we asked which subgroups cause the fusion in $D_4$. For any group $G$ with $P = D_4$ the same argument applies: only $V$ and $U$ can be essential, and each of them is essential exactly when $N_G(Q)/C_G(Q)$ has order 6. This proves that the table in Section 5.1 shows all patterns.

::: corollary cor:fusn-dihedral (Three patterns) {lean="none: checked by the Go tests"}
Let $P = D_4$ be a Sylow 2-subgroup of $G$, with the subgroups $V$ and $U$ of @eq:fusn-two-four-groups. The fusion of $G$ in $P$ is determined by the two numbers $|N_G(V)/C_G(V)|$ and $|N_G(U)/C_G(U)|$, and each of them is 2 or 6. The five elements of order 2 form three, two or one fused classes if none, one or both of the numbers are 6.
:::

::: proof
The subgroups $V$ and $U$ are normal in $P$, so they are fully normalized. The group $N_G(P)$ acts on $P$ like $P$ does. Indeed, an automorphism of $P$ sends $r$ to $r^{\pm 1}$ and $s$ to one of the four elements $r^is$. So $|\operatorname{Aut}(P)| \le 8$, and the quotient $N_G(P)/PC_G(P)$ of odd order is 1. The other subgroups of $P$ are not essential, as in @ex:fusn-gl3. If $|N_G(V)/C_G(V)| = 2$, then the group is a 2-group, and $V$ is not essential. If the order is 6, then $V$ is essential and all six permutations of $r^2, rs, r^3s$ occur. The same holds for $U$. By @thm:fusn-essential these maps and those of $P$ generate the fusion. The classes follow: the maps of $P$ give $\{r^2\}, \{s, r^2s\}, \{rs, r^3s\}$. Six permutations of $V$ join the first and the third class, and those of $U$ join the first and the second.
:::

::: check chk:fusn-essential
1. Which of the groups $S_3$, $A_4$, $A_5$ and $S_4$ have a strongly 3-embedded subgroup?
2. Let $P$ be a Sylow $p$-subgroup with $|P| = p^2$. How many essential subgroups does it have?
3. Let $Q < P$ be a cyclic subgroup and $p = 2$. Why is $Q$ not essential?
:::
