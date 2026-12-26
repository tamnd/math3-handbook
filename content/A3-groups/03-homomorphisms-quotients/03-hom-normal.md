---
title: Normal subgroups
---

In @sec:cos-cosets the left and the right cosets of $\langle (1\ 2) \rangle$ in $S_3$ differ (@fig:cos-left-right). For the rotations $A_3 = \langle (1\ 2\ 3) \rangle$ they agree: both partitions are $A_3$ and the set of the three transpositions. Subgroups whose left and right cosets agree are the ones that we can divide by, as @sec:hom-quotients shows.

## Definition and tests

::: definition def:hom-normal (Normal subgroup)
A subgroup $N$ of a group $G$ is a **normal subgroup** when $gNg^{-1} = N$ for every $g$ in $G$, where $gNg^{-1} = \{gng^{-1} : n \in N\}$. We write $N \trianglelefteq G$.
:::

::: lean def:hom-normal
:::

::: proposition prop:hom-normal-test (Tests for normality)
For a subgroup $N$ of $G$ the following are equivalent:

1. $gng^{-1} \in N$ for all $g \in G$ and $n \in N$;
2. $gNg^{-1} = N$ for all $g \in G$, so $N$ is normal;
3. $gN = Ng$ for all $g \in G$;
4. every left coset of $N$ is a right coset of $N$.
:::

::: proof
($1 \Rightarrow 2$) Part 1 gives $gNg^{-1} \subseteq N$ for every $g$. Applied to $g^{-1}$ it gives $g^{-1}Ng \subseteq N$, and conjugating by $g$ gives $N \subseteq gNg^{-1}$.

($2 \Rightarrow 3$) Multiply $gNg^{-1} = N$ on the right by $g$: each element $gn$ of $gN$ equals $(gng^{-1})g$, which lies in $Ng$, and in the same way $Ng \subseteq gN$.

($3 \Rightarrow 4$) The left coset $gN$ is the right coset $Ng$.

($4 \Rightarrow 1$) Suppose $gN = Ng'$ for some $g'$. The coset $gN$ contains $g$, and so does the right coset $Ng$. Right cosets form a partition, so $Ng' = Ng$, and $gN = Ng$. Then for $n$ in $N$, $gn = n'g$ for some $n'$ in $N$, and $gng^{-1} = n' \in N$.
:::

::: lean prop:hom-normal-test
:::

Test 1 is the one to use in practice. It says that $N$ is closed under conjugation by all of $G$: a normal subgroup is a union of whole conjugacy classes. In @fig:hom-conjugation the reflection $s$ of the hexagon has the conjugate $r^2 s$, so $\langle s \rangle$ is not normal in $D_6$.

::: proposition prop:hom-kernel-normal (Kernels are normal)
The kernel of a homomorphism $\varphi : G \to H$ is a normal subgroup of $G$.
:::

::: proof
If $\varphi(n) = e$, then $\varphi(gng^{-1}) = \varphi(g)\,e\,\varphi(g)^{-1} = e$.
:::

::: lean prop:hom-kernel-normal
:::

::: proposition prop:hom-index-two (Index two)
A subgroup $N$ of index 2 in $G$ is normal.
:::

::: proof
There are two left cosets, $N$ and its complement $G \setminus N$, and in the same way two right cosets, $N$ and $G \setminus N$. So for $g$ in $N$, $gN = N = Ng$, and for $g$ not in $N$, $gN = G \setminus N = Ng$. Test 3 of @prop:hom-normal-test holds.
:::

::: lean prop:hom-index-two
:::

::: example ex:hom-normal-examples (Normal subgroups)
1. Every subgroup of an abelian group is normal, since $gng^{-1} = n$. The subgroups $\{e\}$ and $G$ of any group are normal.
2. The center $Z(G)$ is normal, since $gzg^{-1} = z$ for $z$ in it.
3. $\mathrm{SL}_n(\mathbb{R})$ is normal in $\mathrm{GL}_n(\mathbb{R})$, and $A_n$ is normal in $S_n$, as kernels of $\det$ and $\operatorname{sgn}$.
4. The rotations $\langle r \rangle$ have index 2 in $D_n$, so they form a normal subgroup.
5. $\langle (1\ 2) \rangle$ is not normal in $S_3$: its conjugate $(1\ 3)(1\ 2)(1\ 3)^{-1} = (3\ 2)$ is not in it.
6. In $S_4$ the subgroup $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$ is normal. By @ex:hom-conjugate-permutations a conjugate of a product of two disjoint transpositions is again one, and $V$ holds all three of them.
:::

## Normal is not transitive

::: pitfall pit:hom-normal-not-transitive (A normal subgroup of a normal subgroup)
If $K \trianglelefteq N$ and $N \trianglelefteq G$, then $K$ need not be normal in $G$. In $D_4$, let $N = \{e, r^2, s, r^2 s\}$ and $K = \langle s \rangle = \{e, s\}$. Then $N$ has index 2 in $D_4$ and $K$ has index 2 in $N$, so both are normal by @prop:hom-index-two. But $rsr^{-1} = r^2 s$ is not in $K$, so $K$ is not normal in $D_4$.
:::

## A test with generators

To test a subgroup for normality by part 1 of @prop:hom-normal-test, we need not try every $g$ and every $n$.

::: algorithm alg:hom-normal-test (Normality test)
Input: a finite group $G$ with generators $g_1, \dots, g_k$, and a subgroup $N$ with generators $n_1, \dots, n_l$. Output: whether $N$ is normal in $G$.

1. For each $i$ from 1 to $k$ and each $j$ from 1 to $l$:
2. | if $g_i n_j g_i^{-1}$ is not in $N$, return "not normal".
3. Return "normal".
:::

The test is correct. If every $g_i n_j g_i^{-1}$ lies in $N$, the homomorphism $c_{g_i}$ sends a set of generators of $N$ into $N$. So it sends every word in them into $N$, and $g_i N g_i^{-1} \subseteq N$. Since $c_{gh} = c_g c_h$, the set of $g$ with $gNg^{-1} \subseteq N$ is closed under products. In a finite group the inverse of $g$ is a power of $g$, so this set contains $\langle g_1, \dots, g_k \rangle = G$. The package `quotient` runs the loop on a Cayley table, where `t[a][b]` is the product $ab$:

```go file=examples/A3/quotient/quotient.go region=normal
for _, g := range gGens {
    for _, x := range nGens {
        y := t[t[g][x]][inv[g]] // g x g^(-1)
        if !slices.Contains(n, y) {
            return false
        }
    }
}
```

The tests of the package compare this test with the full test of every $g$ and $n$ on all subgroups of four groups. Of the 6 subgroups of $S_3$, 3 are normal. Of the 10 subgroups of $D_4$, 6 are normal, of the 10 subgroups of $A_4$, 3 are, and of the 30 subgroups of $S_4$, 4 are: $\{e\}$, $V$, $A_4$ and $S_4$.

::: check chk:hom-normal
1. Is $\langle r^2 \rangle$ normal in $D_4$? Is $\langle s \rangle$?
2. Show that $\{1, -1, i, -i\}$ is normal in $Q_8$.
3. Let $N \le G$ and suppose that $N$ is the only subgroup of its order. Why is $N$ normal?
:::
