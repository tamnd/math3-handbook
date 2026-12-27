---
title: Averaging over an abelian normal subgroup
---

Let $N$ be a normal subgroup of $G$, and choose one element in each coset of $N$. The product of two chosen elements lies in the right coset, but in general it is not the chosen one there. Can the choice be made so that the chosen elements form a subgroup? This is the question whether $N$ has a complement. If $N$ is abelian, the errors of a bad choice can be collected in one element of $N$. If we can divide by the number of cosets, we can correct them.

## The difference of two transversals

Let $N$ be an abelian normal subgroup of $G$, and let $m = |G : N|$. A *transversal* of $N$ is a subset of $G$ with exactly one element in each coset of $N$. Since $N$ is normal, left and right cosets are the same. For two transversals $S$ and $T$ define
$$
d(S, T) = \prod st^{-1} ,
$$ {#eq:schz-difference}
where the product runs over the $m$ pairs $s \in S$, $t \in T$ with $sN = tN$. Each factor lies in $N$. As $N$ is abelian, the order of the factors does not matter.

If $T$ is a transversal and $g \in G$, then $gT$ and $Tg$ are transversals too. The function $d$ obeys three rules for transversals $S$, $T$, $U$, for $g \in G$ and for $n \in N$:
$$
d(S, T)\,d(T, U) = d(S, U), \qquad d(gS, gT) = g\,d(S, T)\,g^{-1}, \qquad d(nS, T) = n^m\,d(S, T) .
$$ {#eq:schz-difference-rules}
The first one holds since $(st^{-1})(tu^{-1}) = su^{-1}$. For the second one, the pairs of $gS$ and $gT$ are the pairs $(gs, gt)$, and $gs(gt)^{-1} = g(st^{-1})g^{-1}$. For the third one, each of the $m$ factors $st^{-1}$ becomes $nst^{-1}$.

::: theorem thm:schz-abelian (An abelian normal subgroup of coprime order) {lean="none: Mathlib has the first statement as Subgroup.exists_right_complement'_of_coprime, for every normal subgroup, and not the second one"}
Let $N$ be an abelian normal subgroup of a finite group $G$, and let $|N|$ be prime to $|G : N|$. Then $N$ has a complement in $G$. If $H$ and $K$ are complements of $N$, then $K = nHn^{-1}$ for some $n \in N$.
:::

::: proof
The plan is to fix a transversal $T$ and to take the elements $g$ that move it by the difference 1.

Since $m = |G : N|$ is prime to $|N|$, the map $n \mapsto n^m$ is a bijection of the abelian group $N$. If $n^m = 1$, then the order of $n$ divides $m$ and $|N|$, so $n = 1$, and the map is a homomorphism.

*Existence.* Let $T$ be a transversal and
$$
H = \{g \in G : d(gT, T) = 1\} .
$$ {#eq:schz-stabilizer}
For $g, h \in H$ the rules give $d(ghT, T) = d(ghT, gT)\,d(gT, T) = g\,d(hT, T)\,g^{-1} \cdot 1 = 1$. So $H$ is closed under products, and it is a subgroup because $G$ is finite. For $n \in N \cap H$ we have $1 = d(nT, T) = n^m$, and so $n = 1$. Now let $g \in G$. Choose $n \in N$ with $n^m = d(gT, T)^{-1}$. Then $d(ngT, T) = n^m\,d(gT, T) = 1$. So $ng \in H$ and $g \in NH$. Hence $H$ is a complement.

*Conjugacy.* Two complements $H$ and $K$ are transversals of $N$. Choose $n \in N$ with $n^m = d(H, K)^{-1}$, so that $d(nH, K) = 1$. Let $k \in K$. Since $kK = K$, the second rule gives
$$
d(knH, K) = d(knH, kK) = k\,d(nH, K)\,k^{-1} = 1 .
$$
Write $n^{-1}kn = xh$ with $x \in N$ and $h \in H$. Then $knH = nxhH = xnH$, because $N$ is abelian. So $1 = d(xnH, K) = x^m\,d(nH, K) = x^m$, and $x = 1$. Hence $n^{-1}kn \in H$ for all $k \in K$. This says $n^{-1}Kn \le H$, and both groups have the order $m$. So $K = nHn^{-1}$.
:::

The proof divides by $m$ in the group $N$, as the proof of Maschke's theorem divides by the order of a group in a field. A10 has another proof, in which $d$ becomes a sum over a cocycle (@thm:grco-schur-zassenhaus).

::: example ex:schz-averaging (A bad choice in a group of order 21)
Let $G$ be the group of the maps $x \mapsto ax + b$ of $\mathbb{Z}/7$ with $a \in \{1, 2, 4\}$ and $b \in \mathbb{Z}/7$. The translations form the normal subgroup $N \cong \mathbb{Z}/7$ of index $m = 3$. A coset consists of the seven maps with one value of $a$. We choose badly:
$$
t_1(x) = x, \qquad t_2(x) = 2x + 1, \qquad t_4(x) = 4x + 5 .
$$
This is not a subgroup, since $t_2t_2(x) = 4x + 3$.

Write $N$ additively, and let $g(x) = ax + b$. The map $gt_c$ sends 0 to $a\,t_c(0) + b$. It lies in the coset of $t_{ac}$. So
$$
d(gT, T) = \sum_c \bigl(a\,t_c(0) + b - t_{ac}(0)\bigr) = 3b + (a - 1)(0 + 1 + 5) = 3\bigl(g(2) - 2\bigr) .
$$
Here $2 = (0 + 1 + 5)/3$ is the average of the three images of 0. So the group @eq:schz-stabilizer is the stabilizer of the average. It consists of $x$, $2x + 5$ and $4x + 1$, see @fig:schz-averaging.
:::

::: figure fig:schz-averaging {fig=a15-schz-averaging width=0.9}
The group of order 21 as a table. The column is the factor $a$, and the row is the image of 0. Circles: the three chosen maps, which form no subgroup. The dashed line is the average 2 of their rows. Filled dots: the maps that fix the point 2. They form a complement of $N$.
:::

## Gaschütz's theorem

Averaging can do more. Let $P$ lie between $N$ and $G$, and suppose that we know a complement of $N$ in $P$. Then only the index $|G : P|$ must be prime to $|N|$. For a $p$-group $N$ this moves the question from $G$ to a Sylow subgroup of $G$.

::: theorem thm:schz-gaschutz (Gaschütz) {lean="none: not in Mathlib"}
Let $N$ be an abelian normal $p$-subgroup of a finite group $G$, and let $P$ be a Sylow $p$-subgroup of $G$. Then $N$ has a complement in $G$ if and only if $N$ has a complement in $P$.
:::

::: proof
The group $N$ lies in $P$, since it is normal and lies in some Sylow $p$-subgroup by @thm:syl-second.

Let $H$ be a complement of $N$ in $G$. By @lem:schz-dedekind $P = NH \cap P = N(H \cap P)$. So $H \cap P$ is a complement of $N$ in $P$.

Conversely let $B$ be a complement of $N$ in $P$, so $P = NB$ and $N \cap B = 1$. The plan is to repeat the last proof with transversals that respect $B$, so that $|G : N|$ factors become $m = |G : P|$ factors. Call a transversal $S$ of $N$ in $G$ *good* if $SB = S$.

*There is a good transversal.* Let $r_1, \dots, r_m$ represent the left cosets of $P$, and let $S = r_1B \cup \dots \cup r_mB$. Then $SB = S$. The cosets of $N$ in $r_iP$ are the sets $r_ibN$ with $b \in B$, and they are different for different $b$. So $S$ has exactly one element in each of them. If $S$ is good, then so is $gS$ for each $g \in G$.

*The difference.* Let $S$ and $T$ be good, and let $s \in S$, $t \in T$ with $sN = tN$. For $b \in B$ also $sb \in S$ and $tb \in T$, and $sbN = tbN$. We have $sb(tb)^{-1} = st^{-1}$. As $b$ runs through $B$, the cosets $sbN$ run through all cosets of $N$ in $sP$. So the element $st^{-1}$ of $N$ depends only on the coset $sP$. Let $d(S, T)$ be the product of these $m$ elements, one for each left coset of $P$. The rules @eq:schz-difference-rules hold for good transversals with the same proof, and now with $m = |G : P|$.

*The complement.* Let $T$ be good, and let $H = \{g \in G : d(gT, T) = 1\}$. The number $m$ is prime to $p$, and so to $|N|$. The existence part of the last proof used only the three rules and this fact. So $H$ is a complement of $N$ in $G$.
:::

If $|N|$ is prime to $|G : N|$, then $N = P$ and $B = 1$, and we have the first part of @thm:schz-abelian again for a $p$-group $N$.

::: example ex:schz-gaschutz (One that splits and one that does not)
In $S_4$ let $N = V_4$ be the normal Klein four-group. The Sylow 2-subgroup $D_4$ is $V_4 \rtimes \langle (1\ 2) \rangle$. So $V_4$ has a complement in $S_4$, although 2 divides both 4 and the index 6. The stabilizer $S_3$ of a point is one.

The group $\mathrm{SL}_2(3)$ has order 24. Its center is $Z = \{1, -1\}$. Is it a product $Z \times H$ with a subgroup $H$ of order 12? The Sylow 2-subgroup is $Q_8$, and there $-1$ is the only element of order 2. So every subgroup of $Q_8$ other than 1 contains $Z$, and $Z$ has no complement in $Q_8$. By @thm:schz-gaschutz it has none in $\mathrm{SL}_2(3)$, and the answer is no.
:::

::: example ex:schz-complements (The complements of $V_4$ in $A_4$)
The index of $V_4$ in $A_4$ is 3, so the complements are the subgroups of order 3. There are four of them. The group $H_i$ consists of the even permutations that fix the point $i$. By @thm:schz-abelian the group $V_4$ permutes them transitively by conjugation. @fig:schz-complements shows them. The element $(1\ 2)(3\ 4)$ exchanges $H_1$ with $H_2$ and $H_3$ with $H_4$.
:::

::: figure fig:schz-complements {fig=a15-schz-complements width=0.9}
The twelve elements of $A_4$ in a table. Each column is a coset of $V_4$. Each of the four symbols marks the elements of one complement $H_i$ outside the first column. All four complements share the identity. The arrows show how conjugation by $(1\ 2)(3\ 4)$ moves the middle column.
:::

::: check chk:schz-abelian
1. In @ex:schz-averaging find the complement that belongs to the choice $x$, $2x$, $4x + 3$.
2. Let $N = \{0, 2\}$ in $G = \mathbb{Z}/4$. Where does the existence proof of @thm:schz-abelian stop?
3. Let $G = \mathbb{Z}/2 \times \mathbb{Z}/2$ and $N = \mathbb{Z}/2 \times 0$. How many complements has $N$, and into how many conjugacy classes do they fall?
:::
