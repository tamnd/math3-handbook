---
title: The theorem of Frobenius and Wielandt
---

In $S_4$ let $H$ be a dihedral group of order 8. It is a Sylow 2-subgroup, and it has three conjugates. Two different conjugates meet in the group $V_4$ of the identity and the products of two disjoint transpositions. So $S_4$ is not a Frobenius group with the complement $H$. But the intersections are not arbitrary. They all lie in $V_4$, a normal subgroup of $H$. Is there still something like a kernel?

## The theorem

::: theorem thm:frbg-frobenius-wielandt (Theorem of Frobenius and Wielandt) {lean="none: the theorem of Frobenius on the kernel is not in Mathlib, and this is a generalization of it"}
Let $H$ be a proper subgroup of a finite group $G$, and let $M$ be a normal subgroup of $H$. Suppose that
$$
H \cap gHg^{-1} \le M \quad \text{for all } g \in G \setminus H .
$$ {#eq:frbg-wielandt-condition}
Then $G$ has exactly one normal subgroup $N$ with $G = NH$ and $N \cap H = M$. It is the set
$$
N = G \setminus \bigcup_{g \in G} g(H \setminus M)g^{-1} .
$$ {#eq:frbg-wielandt-kernel}
:::

This is the **theorem of Frobenius and Wielandt**. For $M = 1$ and $H \ne 1$ the condition says that $G$ is a Frobenius group with the complement $H$, and we get @thm:bpq-frobenius-kernel. For $M = H$ the condition is empty, and $N = G$. The interesting cases lie between these two. The quotient $G/N$ is isomorphic to $H/M$. So a condition on one subgroup $H$ gives a quotient of the whole group.

*Plan of the proof.* We extend each irreducible character $\psi$ of $H/M$ to an irreducible character $\theta_\psi$ of $G$. To do so, we induce the difference $\psi - \psi(1)1_H$, which vanishes on $M$, and then add the constant $\psi(1)$. The condition @eq:frbg-wielandt-condition enters because it makes the induced function easy to compute. The common kernel of all $\theta_\psi$ is the set in @eq:frbg-wielandt-kernel. The case $M = 1$ is the proof in A8.

::: proof
Put $D = H \setminus M$, $n = |G : H|$ and $S = G \setminus \bigcup_g gDg^{-1}$. The case $M = H$ is included, and there $D$ is empty.

*Step 1: the size of $S$.* The subgroup $M$ is normal in $H$, so $hDh^{-1} = D$ for $h \in H$. Hence $gDg^{-1}$ depends only on the coset $gH$. Let $g \notin H$. Then $D \cap gDg^{-1}$ lies in $H \cap gHg^{-1}$, and so in $M$ by the hypothesis. But $D$ contains no element of $M$. So $D \cap gDg^{-1}$ is empty. The $n$ cosets of $H$ therefore give $n$ disjoint sets with $|H| - |M|$ elements each, and
$$
|S| = |G| - n(|H| - |M|) = n|M| .
$$ {#eq:frbg-wielandt-size}

*Step 2: $S \cap H = M$.* By definition $S$ contains no element of $D$. Let $m \in M$, and suppose $m = gdg^{-1}$ with $d \in D$. If $g \in H$, then $m \in D$, which is false. If $g \notin H$, then $d = g^{-1}mg$ lies in $H \cap g^{-1}Hg$. This group lies in $M$ by the hypothesis, and $d \notin M$, a contradiction. So $M \subseteq S$.

*Step 3: a class function on $G$.* Let $\psi$ be an irreducible character of $H$ whose kernel contains $M$. These are the irreducible characters of $H/M$. The class function $\beta = \psi - \psi(1)1_H$ on $H$ is 0 on $M$. We claim that
$$
\operatorname{Ind}_H^G\beta = 0 \text{ on } S, \qquad \operatorname{Ind}_H^G\beta = \beta \text{ on } D .
$$
Use the formula of @def:indr-induced-character. The value at $g$ is the sum of all $\beta(x^{-1}gx)$ with $x \in G$ and $x^{-1}gx \in H$, divided by $|H|$. Only the terms with $x^{-1}gx \in D$ are different from 0. If $g \in S$, there is no such $x$. If $g \in D$ and $x^{-1}gx \in D$, then $g \in D \cap xDx^{-1}$, and by Step 1 we have $x \in H$. The terms with $x \in H$ all have the value $\beta(g)$, and there are $|H|$ of them. This proves the claim.

Now put $\theta = \operatorname{Ind}_H^G\beta + \psi(1)1_G$. By @thm:indr-induced-character it is a difference of two characters of $G$. It takes the value $\psi(1)$ on $S$, and it is equal to $\psi$ on $D$.

*Step 4: $\theta$ is an irreducible character.* On $M$ the character $\psi$ is constant with the value $\psi(1)$. By the orthogonality relations in $H$ (@thm:chor-orthogonality), the sum of $|\psi|^2$ over $D$ is $|H| - |M|\psi(1)^2$. The sum of $|\theta|^2$ over each conjugate of $D$ is the same number. By @eq:frbg-wielandt-size
$$
\sum_{g \in G} |\theta(g)|^2 = n|M|\psi(1)^2 + n(|H| - |M|\psi(1)^2) = n|H| = |G| .
$$
So $\langle \theta, \theta \rangle_G = 1$. Also $\theta(1) = \psi(1) > 0$, because $1 \in M \subseteq S$. By @prop:chor-virtual-irreducible, $\theta$ is an irreducible character. Call it $\theta_\psi$.

*Step 5: the common kernel.* Let $N$ be the intersection of the kernels of all $\theta_\psi$. It is a normal subgroup of $G$ (@prop:ctab-kernel). Each $\theta_\psi$ has the value $\theta_\psi(1)$ on $S$, so $S \subseteq N$. Conversely let $g \notin S$. Then $g$ is conjugate to some $d \in D$. The image of $d$ in $H/M$ is not 1. If $\psi(d) = \psi(1)$ for all $\psi$, then the sum of $\psi(1)\psi(d)$ over the irreducible characters of $H/M$ would be $|H/M|$. By @thm:ctab-column-orthogonality this sum is 0. So $\theta_\psi(g) = \psi(d) \ne \psi(1)$ for some $\psi$, and $g \notin N$. Hence $N = S$.

*Step 6: the properties of $N$.* We have $N \cap H = M$ by Step 2. So $|NH| = |N||H|/|M| = n|H| = |G|$, and $G = NH$.

*Step 7: uniqueness.* Let $K$ be a normal subgroup with $G = KH$ and $K \cap H = M$. Then $K \cap gDg^{-1} = g(K \cap D)g^{-1}$ is empty for each $g$, so $K \subseteq S$. Since $|K| = |G||M|/|H| = n|M| = |S|$, we get $K = S = N$.
:::

@fig:frbg-wielandt shows the sets of the proof for $S_4$.

::: figure fig:frbg-wielandt {fig=a15-frbg-wielandt width=0.8}
The 24 elements of $S_4$. The frame contains the dihedral group $H$ of order 8. Its lower part is $M = V_4$, and its upper part is $H \setminus M$. The first three rows are the three conjugates of $H \setminus M$. The shaded cells are in none of them, and they form the normal subgroup $N = A_4$.
:::

::: example ex:frbg-wielandt-s4 (The symmetric group on four letters)
Let $G = S_4$, let $H$ be a dihedral subgroup of order 8, and let $M = V_4$. The set $H \setminus M$ contains two transpositions and two 4-cycles. Its three conjugates contain the 6 transpositions and the 6 cycles of length 4. What remains is $N = A_4$, with $|N| = 3 \cdot 4 = 12$. The group $H/M$ has order 2. Let $\psi$ be its character other than 1. Then $\theta_\psi$ is 1 on $A_4$ and $-1$ elsewhere. It is the sign.
:::

In this example $M$ is normal in $G$, and the theorem says nothing more than the theorem of Frobenius for $G/M \cong S_3$. The next example is different.

::: example ex:frbg-wielandt-eight (A simple group with an outer part)
Let $G$ be the group of the permutations
$$
x \mapsto \frac{a\sigma(x) + b}{c\sigma(x) + d}, \qquad a, b, c, d \in \mathbb{F}_8, \ ad - bc \ne 0, \ \sigma \in \operatorname{Aut}(\mathbb{F}_8)
$$
of the projective line $\mathbb{F}_8 \cup \{\infty\}$. The automorphism $\sigma$ is one of the three maps $x \mapsto x$, $x \mapsto x^2$ and $x \mapsto x^4$, so the order is $3 \cdot 504 = 1512$. Let $H$ be the normalizer of a Sylow 3-subgroup. We take the numbers from a program. The order of $H$ is 54, and $H$ has 28 conjugates. Each of the other conjugates meets $H$ in a group of order 2. Let $M$ be the subgroup of the elements of $H$ with $\sigma = 1$, of order 18. It has index 3 in $H$, so it contains all elements of $H$ of order 2. The condition of the theorem holds. Hence $|N| = 28 \cdot 18 = 504$, and $N$ is the group of the maps with $\sigma = 1$. Here $M$ is not normal in $G$. The $1008$ elements outside $N$ are divided into 28 sets of 36 elements, one for each conjugate of $H$.
:::

## Proofs without characters

The set $N$ in the theorem is defined without characters. Still, the proof does not show directly that a product of two elements of $N$ lies in $N$. A8 says that for $M = 1$ no proof without characters is known. We found no accepted one up to December 2026 either. The notes at the end of the chapter name two texts that claim one.

There are elementary proofs for special cases. If $|H|$ is even, a short argument of Burnside is enough [@burnside1897, Section 105]. For each point $x$ choose an element $t_x$ of order 2 that fixes $x$. Let $y \ne x$. If $t_xt_y$ fixes $z$, then it also fixes $t_y(z)$. The points $z$ and $t_y(z)$ are different, because no point is fixed by both $t_x$ and $t_y$. So $t_xt_y = 1$, but $t_x \ne t_y$. Hence $t_xt_y$ has no fixed point. For a fixed $x$ the products $t_xt_y$ are therefore all $|N|$ elements of $N$. Since $(t_xt_y)^{-1}(t_xt_z) = t_yt_z$, the set $N$ is a subgroup.

::: check chk:frbg-theorem
1. In $S_4$ let $H$ be a dihedral group of order 8. For which normal subgroups $M$ of $H$ is the condition @eq:frbg-wielandt-condition satisfied?
2. Let $r$ be a rotation of order 6 in $D_6$ and $s$ a reflection. Apply the theorem to $H = \{1, r^3, s, r^3s\}$ and $M = \{1, r^3\}$. What is $N$?
3. Where does the proof use that $M$ is normal in $H$?
:::
