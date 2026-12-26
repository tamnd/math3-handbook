---
title: The second and third isomorphism theorems
---

The first isomorphism theorem has three companions. They answer three questions. What happens to a subgroup when we divide by a normal subgroup? What is a quotient of a quotient? What are the subgroups of a quotient?

## The second isomorphism theorem

::: theorem thm:hom-second-isomorphism (Second isomorphism theorem)
Let $H$ be a subgroup and $N$ a normal subgroup of $G$. Then $HN = \{hn : h \in H, n \in N\}$ is a subgroup of $G$, $N$ is normal in $HN$, $H \cap N$ is normal in $H$, and
$$ HN/N \cong H/(H \cap N) . $$
:::

::: lean thm:hom-second-isomorphism
:::

The proof is @exr:hom-second-proof. The plan is to apply the first isomorphism theorem to the map $H \to HN/N$, $h \mapsto hN$, which is onto with kernel $H \cap N$. @fig:hom-diamond draws the four subgroups as a diamond. The theorem says that the two thick sides give isomorphic quotients. For finite groups it gives $|HN| = |H|\,|N|/|H \cap N|$, which is @prop:cos-product-formula in the case where $N$ is normal.

::: figure fig:hom-diamond {fig=a3-hom-diamond width=0.95}
The diamond of the second isomorphism theorem. Left: the subgroups $HN$, $H$, $N$ and $H \cap N$, with the two isomorphic quotients on the thick sides. Right: the case of $S_4$, with $H = S_3$ the permutations that fix 4 and $N = V$, where both quotients have order 6.
:::

::: example ex:hom-s4-mod-v (The quotient of $S_4$ by $V$)
In $S_4$ let $N = V$, which is normal by @ex:hom-normal-examples, and let $H = S_3$ be the six permutations that fix 4. An element of $V$ other than $e$ moves every point, so $H \cap V = \{e\}$. Then $|HV| = 6 \cdot 4 / 1 = 24$, so $HV = S_4$. The theorem gives
$$ S_4/V = HV/V \cong H/\{e\} \cong S_3 . $$
So each coset of $V$ contains exactly one permutation that fixes 4. The tests of the package `quotient` check this on the table of $S_4$.
:::

## The third isomorphism theorem

::: theorem thm:hom-third-isomorphism (Third isomorphism theorem)
Let $K$ and $N$ be normal subgroups of $G$ with $K \subseteq N$. Then $N/K$ is a normal subgroup of $G/K$, and
$$ (G/K)/(N/K) \cong G/N . $$
:::

::: proof
The quotient map $\pi_N : G \to G/N$ has kernel $N$, which contains $K$. By @prop:hom-universal there is a homomorphism $\psi : G/K \to G/N$ with $\psi(aK) = aN$. It is onto, since every $aN$ is a value. Its kernel is the set of $aK$ with $a \in N$, which is $N/K$. So $N/K$ is normal in $G/K$ by @prop:hom-kernel-normal, and the first isomorphism theorem gives $(G/K)/(N/K) \cong G/N$.
:::

::: lean thm:hom-third-isomorphism
:::

For example, take $G = \mathbb{Z}$, $N = 4\mathbb{Z}$ and $K = 12\mathbb{Z}$. The theorem says that $\mathbb{Z}/12$ modulo the multiples of 4 is $\mathbb{Z}/4$, which we found by hand in @ex:hom-quotients. Dividing by $K$ first and then by the image of $N$ is the same as dividing by $N$ at once.

## Subgroups of a quotient

::: theorem thm:hom-correspondence (Correspondence theorem)
Let $N$ be a normal subgroup of $G$, with quotient map $\pi : G \to G/N$. The map $H \mapsto H/N = \pi(H)$ is a bijection from the subgroups $H$ of $G$ that contain $N$ to the subgroups of $G/N$. Its inverse sends a subgroup $\bar H$ of $G/N$ to $\pi^{-1}(\bar H)$. The bijection keeps inclusion, it keeps the index, $[G : H] = [G/N : H/N]$, and $H$ is normal in $G$ exactly when $H/N$ is normal in $G/N$.
:::

::: lean thm:hom-correspondence
:::

The proof is @exr:hom-correspondence-proof. The picture is @fig:hom-correspondence. Above $N = \langle 4 \rangle$ in $\mathbb{Z}/24$ there are three subgroups, $\langle 4 \rangle$, $\langle 2 \rangle$ and $\langle 1 \rangle$, and the quotient $\mathbb{Z}/4$ has exactly three subgroups, in a chain. The rest of the lattice of $\mathbb{Z}/24$ is not seen by the quotient.

::: figure fig:hom-correspondence {fig=a3-hom-correspondence width=0.95}
The correspondence theorem for $G = \mathbb{Z}/24$ and $N = \langle 4 \rangle$. Left: the eight subgroups of $\mathbb{Z}/24$, with the three that contain $N$ filled. Right: the three subgroups of $(\mathbb{Z}/24)/N \cong \mathbb{Z}/4$, with their orders. The filled chain on the left matches the chain on the right.
:::

The correspondence theorem turns questions about a quotient into questions about $G$. For instance, the subgroups of $S_4$ that contain $V$ match the subgroups of $S_4/V \cong S_3$. There are six of them. The three normal subgroups $\{e\}$, $A_3$ and $S_3$ of $S_3$ match the normal subgroups $V$, $A_4$ and $S_4$ of $S_4$.

::: check chk:hom-correspondence
1. Which subgroups of $\mathbb{Z}$ contain $12\mathbb{Z}$? Match them with the subgroups of $\mathbb{Z}/12$.
2. Apply the second isomorphism theorem to $H = \langle 6 \rangle$ and $N = \langle 4 \rangle$ in $\mathbb{Z}$, written additively.
3. Let $N \trianglelefteq G$ with $[G : N] = 5$. How many subgroups of $G$ contain $N$?
:::
