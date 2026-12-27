---
title: Cayley's theorem
---

Let $S_3$ act on itself by left multiplication. Each element $g$ moves the six elements $e, r, r^2, s, rs, r^2 s$ by $x \mapsto gx$, so it is a permutation of six dots (@fig:act-regular-action). The turn $r$ moves the dots in two cycles of length 3, and each reflection moves them in three cycles of length 2. Different elements give different permutations, so $S_3$ is a group of permutations of six points.

::: figure fig:act-regular-action {fig=a3-act-regular-action width=0.95}
$S_3$ acting on itself by left multiplication, with $r = (1\ 2\ 3)$ and $s = (1\ 2)$. Each picture shows the permutation $x \mapsto gx$ of the six elements for one $g$. Only $e$ fixes a dot.
:::

## Every group is a permutation group

::: theorem thm:act-cayley (Cayley's theorem)
Every group $G$ is isomorphic to a subgroup of the symmetric group $S_G$. If $G$ is finite of order $n$, it is isomorphic to a subgroup of $S_n$.
:::

::: proof
Let $G$ act on itself by left multiplication. By @prop:act-action-hom this gives a homomorphism $\lambda : G \to S_G$ with $\lambda(g)(x) = gx$. Its kernel is the set of $g$ with $gx = x$ for all $x$; taking $x = e$ gives $g = e$. So $\lambda$ is one to one (@prop:hom-injective-kernel), and $G$ is isomorphic to its image, a subgroup of $S_G$. If $|G| = n$, number the elements of $G$ from 1 to $n$; this identifies $S_G$ with $S_n$.
:::

::: lean thm:act-cayley
:::

::: example ex:act-cayley-examples (Groups as permutation groups)
1. Number the elements of $\mathbb{Z}/4$ as $0 \mapsto 1$, $1 \mapsto 2$, $2 \mapsto 3$, $3 \mapsto 4$. Adding 1 is the permutation $(1\ 2\ 3\ 4)$, so $\mathbb{Z}/4$ is the subgroup $\langle (1\ 2\ 3\ 4) \rangle$ of $S_4$.
2. Number the elements $e, a, b, c$ of the Klein four-group $V_4$ (@def:grp-klein-four) from 1 to 4. Then $a$ acts as $(1\ 2)(3\ 4)$, $b$ as $(1\ 3)(2\ 4)$ and $c$ as $(1\ 4)(2\ 3)$. These three with $e$ form the normal subgroup $V$ of $S_4$ of @ex:hom-s4-mod-v.
3. $S_3$ is a subgroup of $S_6$ by @fig:act-regular-action, though it is also $S_3$ acting on 3 points. Cayley's theorem gives some embedding, not the smallest one.
:::

Cayley's theorem says that the axioms of a group lose nothing: every group, however it is given, is a group of permutations. It is the reason that programs for finite groups often work with permutations, as the packages of this book do.

## Actions on cosets

Left multiplication on $G$ is transitive with trivial stabilizers. The action on the left cosets of a subgroup $H$ is also transitive, with stabilizers the conjugates of $H$ (@ex:act-orbit-examples, part 6). If $H$ has index $n$, it gives a homomorphism to $S_n$ that can say much about $G$.

::: proposition prop:act-coset-action (The action on the cosets)
Let $H$ be a subgroup of index $n$ in $G$. The action of $G$ on the $n$ left cosets of $H$ gives a homomorphism $\rho : G \to S_n$. Its kernel is
$$ K = \bigcap_{a \in G} aHa^{-1} , $$
a normal subgroup of $G$ that lies in $H$, and $[G : K]$ divides $n!$.
:::

::: proof
The kernel of an action is the intersection of the stabilizers, and the stabilizer of $aH$ is $aHa^{-1}$. Taking $a = e$ shows $K \subseteq H$. The kernel of a homomorphism is normal (@prop:hom-kernel-normal). By the first isomorphism theorem, $G/K$ is isomorphic to a subgroup of $S_n$, so $[G : K]$ divides $|S_n| = n!$ by Lagrange's theorem.
:::

::: lean prop:act-coset-action
:::

For $n = 2$ this gives $[G : K] \leq 2 = [G : H]$, so $K = H$ and $H$ is normal, as @prop:hom-index-two says. The same argument works for the smallest prime that divides the order of the group.

::: corollary cor:act-smallest-prime-index (Index the smallest prime)
Let $G$ be a finite group and $p$ the smallest prime that divides $|G|$. Every subgroup of index $p$ in $G$ is normal.
:::

::: lean cor:act-smallest-prime-index
:::

The proof is @exr:act-smallest-prime-proof: compare the primes that divide $[H : K]$ with the primes that divide $(p - 1)!$. The condition on $p$ is needed. In $S_4$ the subgroup $D_4$ of the symmetries of a square has index 3, but it is not normal. $S_4$ has three such subgroups, one for each way to pair the four corners into two diagonals. Here 2 is the smallest prime that divides 24, not 3.

::: example ex:act-order-15 (A subgroup of index 3)
Let $G$ have order 15 and let $H$ be a subgroup of order 5, so of index 3. The smallest prime that divides 15 is 3, so $H$ is normal. Chapter 5 shows that such an $H$ exists, and Chapter 12 that every group of order 15 is cyclic.
:::

::: check chk:act-cayley
1. Write the element 2 of $\mathbb{Z}/4$ as a permutation of $\{1, 2, 3, 4\}$, with the numbering of @ex:act-cayley-examples.
2. Let $H = \langle (1\ 2) \rangle$ in $S_3$. Find the kernel of the action of $S_3$ on the three left cosets of $H$.
3. Why is a subgroup of index 2 in a group of order 10 normal? Is a subgroup of index 5 in a group of order 10 always normal?
:::
