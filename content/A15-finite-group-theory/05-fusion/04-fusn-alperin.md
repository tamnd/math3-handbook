---
title: Alperin's theorem
---

In Sections 5.2 and 5.3 a subgroup that controls fusion was given. For a nonabelian $P$ there may be no useful one. **Alperin's fusion theorem** of 1967 needs no assumption on $P$: it takes several [[normalizer|normalizers]] in place of one.

## Two steps in $\mathrm{GL}_3(2)$

Take the matrices $x, y, z$ of @eq:fusn-matrices and the Sylow subgroup $P$ that they generate. It has two subgroups isomorphic to $V_4$:
$$
V_1 = \langle x, z \rangle = \left\{ \begin{pmatrix} 1 & a & b \\ 0 & 1 & 0 \\ 0 & 0 & 1 \end{pmatrix} \right\}, \qquad V_2 = \langle y, z \rangle = \left\{ \begin{pmatrix} 1 & 0 & b \\ 0 & 1 & a \\ 0 & 0 & 1 \end{pmatrix} \right\} .
$$ {#eq:fusn-v1-v2}

::: example ex:fusn-two-steps (A product of two maps)
Let $g_1$ be the permutation matrix that exchanges the basis vectors $e_2$ and $e_3$, and let $g_2$ exchange $e_1$ and $e_2$. Conjugation with $g_1$ exchanges the indices 2 and 3 of the matrices $E_{ij}$. So it exchanges $x = I + E_{12}$ and $z = I + E_{13}$, and $g_1 \in N_G(V_1)$. In the same way $g_2$ exchanges $z = I + E_{13}$ and $y = I + E_{23}$, and $g_2 \in N_G(V_2)$. Together
$$
x \xmapsto{\ c_{g_1}\ } z \xmapsto{\ c_{g_2}\ } y .
$$
The first map fuses the central element $z$ of $P$ and an element that is not central. The product $g = g_2g_1$ sends $x$ to $y$.

Can one step be enough? A subgroup $Q \le P$ whose normalizer contains such a $g$ with $x \in Q$ also contains $y$. But $x$ and $y$ generate $P$, so $Q = P$. The normalizer of $P$ is $P$ itself, and $x$ and $y$ are not conjugate in $P$. So we need at least two steps.
:::

The element $g_2g_1$ normalizes neither $V_1$ nor $V_2$. Still its effect on $\langle x \rangle$ is a product of two maps, and each of them is visible in the normalizer of a subgroup of $P$.

## Local subgroups

::: definition def:fusn-local (Local subgroup) {lean="none: not in Mathlib"}
A **p-local subgroup** of $G$ is the normalizer $N_G(Q)$ of a $p$-subgroup $Q \ne 1$ of $G$.
:::

For $Q \le P$ we compare $N_G(Q)$ with $N_P(Q) = P \cap N_G(Q)$. This is a $p$-subgroup of $N_G(Q)$, but it can be too small. In $S_4$ let $Q = \langle rs \rangle$ with $rs = (1\ 4)(2\ 3)$. Then $N_G(Q) = C_G(rs)$ has order 8 and is another Sylow 2-subgroup, and $N_P(Q) = V$ has order 4. The conjugate $\langle r^2 \rangle$ of $Q$ is better, because its normalizer in $S_4$ is $P$.

::: definition def:fusn-fully-normalized (Fully normalized subgroup) {lean="none: not in Mathlib"}
A subgroup $Q \le P$ is *fully normalized* in $P$ (with respect to $G$) if $N_P(Q)$ is a Sylow $p$-subgroup of $N_G(Q)$.
:::

The group $P$ is fully normalized, and so is each normal subgroup $Q$ of $P$, because then $N_P(Q) = P$.

::: lemma lem:fusn-fully-normalized (Fully normalized conjugates) {lean="none: not in Mathlib"}
Let $A \le P$.

1. There is a fully normalized subgroup $C \le P$ that is conjugate to $A$ in $G$.
2. If $C$ is as in 1 and $A_1 \le P$ is any conjugate of $A$, then there is a $u \in G$ with $uA_1u^{-1} = C$ and $uN_P(A_1)u^{-1} \le N_P(C)$.
:::

::: proof
1. Let $S$ be a Sylow $p$-subgroup of $N_G(A)$. Since $A$ is a normal $p$-subgroup of $N_G(A)$, the product $AS$ is a $p$-group, and so $A \le S$. Choose $k \in G$ with $S \le kPk^{-1}$, and put $C = k^{-1}Ak$. Then $C \le k^{-1}Sk \le P$. The group $k^{-1}Sk$ is a Sylow $p$-subgroup of $N_G(C)$, and it lies in $N_P(C)$. So it is equal to $N_P(C)$.

2. Choose $t \in G$ with $tA_1t^{-1} = C$. The $p$-group $tN_P(A_1)t^{-1}$ normalizes $C$. Since $N_P(C)$ is a Sylow subgroup of $N_G(C)$, there is an $n \in N_G(C)$ with $n\,tN_P(A_1)t^{-1}n^{-1} \le N_P(C)$. Put $u = nt$.
:::

## The theorem

::: theorem thm:fusn-alperin (Alperin's fusion theorem) {lean="none: not in Mathlib"}
Let $P$ be a Sylow $p$-subgroup of a finite group $G$. Let $A \le P$ and $g \in G$ with $gAg^{-1} \le P$. Then there are fully normalized subgroups $Q_1, \dots, Q_m$ of $P$ and elements $g_i \in N_G(Q_i)$ with the following properties. Put $A_0 = A$ and $A_i = g_iA_{i-1}g_i^{-1}$. Then:

1. $A_{i-1} \le Q_i$ for $i = 1, \dots, m$;
2. $gag^{-1} = (g_m \cdots g_1)\,a\,(g_m \cdots g_1)^{-1}$ for all $a \in A$.
:::

By 1 and $g_iQ_ig_i^{-1} = Q_i$ all groups $A_i$ lie in $P$, and 2 gives $A_m = gAg^{-1}$. The theorem speaks about the maps on $A$, not about $g$. In terms of elements, 2 says $g = g_m \cdots g_1c$ with some $c \in C_G(A)$. @fig:fusn-chain shows a chain.

::: figure fig:fusn-chain {fig=a15-fusn-chain width=0.95}
A chain with three steps. The groups $A_0, A_1, A_2, A_3$ lie in $P$. The step from $A_{i-1}$ to $A_i$ takes place inside $Q_i$, and it is a conjugation by an element $g_i$ that normalizes $Q_i$.
:::

The plan of the proof is an induction on the index $|P : A|$. For $A = P$ one step is enough. If $A$ is smaller, we move $A$ and its image $B = gAg^{-1}$ to the same fully normalized conjugate $C$. These two moves extend to $N_P(A)$ and $N_P(B)$. The normalizers are larger than $A$ and $B$, so the induction applies to the moves. What remains is a map from $C$ to itself, and it is a single step.

::: proof
Call a map $c_g : A \to P$ *good* if the theorem holds for $A$ and $g$. We use three facts.

1. If $c_g : A \to P$ is good, then its restriction to each subgroup of $A$ is good. The same $Q_i$ and $g_i$ work.
2. If $c_g : A \to P$ and $c_h : gAg^{-1} \to P$ are good, then $c_{hg} : A \to P$ is good. We put the second chain after the first.
3. If $c_g : A \to P$ is good, then the inverse map $c_{g^{-1}} : gAg^{-1} \to P$ is good. We go through the chain backwards with the elements $g_i^{-1}$. This is possible because $A_i = g_iA_{i-1}g_i^{-1} \le Q_i$.

We show by induction on $|P : A|$ that all maps $c_g : A \to P$ are good. If $A = P$, then $g \in N_G(P)$, and $m = 1$, $Q_1 = P$, $g_1 = g$ is a chain.

Let $A < P$, and assume that the claim holds for all subgroups of $P$ of larger order. Put $B = gAg^{-1}$. By @lem:fusn-fully-normalized there are a fully normalized subgroup $C \le P$ and elements $u, v \in G$ with
$$
uAu^{-1} = C, \quad uN_P(A)u^{-1} \le P, \qquad vBv^{-1} = C, \quad vN_P(B)v^{-1} \le P .
$$ {#eq:fusn-two-moves}
Since $A < P$, normalizers grow (@prop:solv-normalizers-grow), so $N_P(A)$ is larger than $A$. By induction the map $c_u : N_P(A) \to P$ is good, and by fact 1 its restriction to $A$ is good. The group $B$ has the same order as $A$. So $c_v$ is good on $N_P(B)$ and on $B$.

Put $w = vgu^{-1}$. Then
$$
wCw^{-1} = vgAg^{-1}v^{-1} = vBv^{-1} = C ,
$$
so $w \in N_G(C)$. Since $C$ is fully normalized, $c_w : C \to P$ is good with one step, $Q_1 = C$ and $g_1 = w$. Now $g = v^{-1}wu$, and $c_g : A \to P$ is the composite of $c_u : A \to C$, $c_w : C \to C$ and the inverse of $c_v : B \to C$. By facts 2 and 3 it is good.
:::

## What the theorem says

If $A \ne 1$, then all $Q_i$ contain a conjugate of $A$, so they are not 1. The groups $N_G(Q_i)$ are $p$-local subgroups. So the $p$-local subgroups determine the fusion of all subgroups other than 1. This is the reason for the word *local*: to know which elements of $P$ are conjugate in a large group, one needs only the normalizers of the $p$-subgroups.

::: example ex:fusn-s4-alperin (The fusion of $S_4$)
Let $G = S_4$ and $P = D_4$. Which fully normalized subgroups $Q$ give maps that $P$ does not give? For $Q = P$ and $Q = U$ the normalizer in $S_4$ is $P$. The subgroup $\langle r \rangle$ has the normalizer $P$, and so has $\langle r^2 \rangle$. For $Q = \langle s \rangle$ with $s = (1\ 3)$ the normalizer is $U$. The same holds for $\langle r^2s \rangle$, a conjugate of $\langle s \rangle$ in $P$. The conjugates $\langle rs \rangle$ and $\langle r^3s \rangle$ of $\langle r^2 \rangle$ are not fully normalized. For $Q = 1$ the only map is the identity. Only $Q = V$ with $N_G(V) = S_4$ remains. So each map $c_g : A \to P$ of $S_4$ is a product of maps from $P$ and maps on $V$.

This explains the parts 3 and 2 in Section 5.1. The part 3 comes from the six permutations of $r^2, rs, r^3s$ in $N_G(V)/C_G(V)$, and the part 2 from the conjugation in $P$.
:::

The theorem does not bound the length $m$, and it does not say which $Q_i$ are needed. The proof shows more than the statement: we may restrict the list to one subgroup $C$ from each conjugacy class, together with $P$. The next section makes the list shorter.

::: check chk:fusn-alperin
1. Which subgroups $Q_i$ are needed if $P$ has order $p$?
2. In @ex:fusn-two-steps find a chain that sends $xz$ to $yz$.
3. Where does the proof of @thm:fusn-alperin use that $C$ is fully normalized?
:::
