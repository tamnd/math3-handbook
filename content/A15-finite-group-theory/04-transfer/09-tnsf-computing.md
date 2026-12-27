---
title: Computing the transfer
---

A permutation group of order one million has a short list of generators, but we do not want to write down its elements. How much of the group must a program see to compute the transfer to a subgroup $H$? Only one representative for each coset of $H$. If $H$ is a Sylow subgroup, this can be much less than the group.

## The transfer of a permutation

::: algorithm alg:tnsf-transfer (Transfer of a permutation group) {lean="none: checked by the Go tests"}
Input: generators of a permutation group $G$ on finitely many points, generators of a subgroup $H$ of index $n$, and an element $g \in G$. Output: an element of $H$ in the coset $V_{G \to H}(g) \in H/H'$.

1. Compute a stabilizer chain for $H$. With it one can decide if a permutation lies in $H$.
2. *Representatives.* Start with the list $t_1 = 1$. For each $t_i$ in the list and each generator $x$ of $G$ compute $xt_i$. If no $t_j$ in the list satisfies $t_j^{-1}xt_i \in H$, append $xt_i$ to the list. Stop at the end of the list.
3. *Corrections.* Put $v = 1$. For each $i$ find the index $j$ with $h = t_j^{-1}gt_i \in H$, and replace $v$ by $vh$.
4. The answer is $v$.
:::

Step 2 finds all cosets, because the generators of $G$ connect them: the list ends with a set of cosets that is closed under multiplication by the generators, and $G$ is transitive on the cosets. Stabilizer chains are in A3 (@alg:alt-schreier-sims). Step 3 is the definition of the transfer. In Go it is a short loop, where `tr.Coset(x)` returns the index of the coset of $x$.

```go file=examples/A15/transfer/transfer.go region=transfer
v := perm.Identity(len(g))
for _, t := range tr.T {
    x := perm.Mul(g, t)                   // g t_i
    u := tr.T[tr.Coset(x)]                // t_i'
    v = perm.Mul(v, perm.Mul(u.Inv(), x)) // times h_i
}
return v
```

To compare two values one must decide if they are equal modulo $H'$. For this the program computes generators of $H'$, namely the commutators of the generators of $H$ and their conjugates, until nothing new appears.

The program finds a coset by trying all $t_j$. So a run costs about $n^2$ tests whether a permutation lies in $H$. This is no problem for an index of a few thousand. For larger indices one stores for each coset a label that is easy to compute. If $H$ is the stabilizer of a point, the label is the image of this point.

## The largest abelian p-quotient

What does the transfer to a Sylow subgroup know about the group? It knows every quotient that is an abelian $p$-group.

::: proposition prop:tnsf-largest-quotient (The largest abelian p-quotient) {lean="none: not in Mathlib in this form"}
Let $P$ be a Sylow $p$-subgroup of a finite group $G$, and let $V : G \to P/P'$ be the transfer. If $M$ is a normal subgroup of $G$ such that $G/M$ is an abelian $p$-group, then $\ker V \le M$. So $V(G) \cong G/\ker V$ is the largest quotient of $G$ that is an abelian $p$-group.
:::

::: proof
Let $\varphi : G \to G/M$ be the projection, and let $k = |G : P|$. Take representatives $t_i$ with $gt_i = t_{i'}h_i$. Then $\varphi(h_i) = \varphi(t_{i'})^{-1}\varphi(g)\varphi(t_i)$. In the product over all $i$ the $\varphi(t_i)$ cancel, because $G/M$ is abelian. So
$$
\varphi(h_1 \cdots h_k) = \varphi(g)^k .
$$ {#eq:tnsf-quotient-power}
Let $g \in \ker V$. Then $h_1 \cdots h_k \in P'$. The homomorphism $\varphi$ is trivial on $P'$, so $\varphi(g)^k = 1$. As $k$ is prime to $p$, we get $\varphi(g) = 1$ and $g \in M$. Conversely $G/\ker V$ is isomorphic to a subgroup of $P/P'$, so it is an abelian $p$-group.
:::

The proof shows more. Up to the power map $\varphi(g) \mapsto \varphi(g)^k$, every homomorphism from $G$ to an abelian $p$-group factors through the transfer. In this sense nothing is lost at the prime $p$.

The program finds a Sylow subgroup by adding random $p$-elements that normalize the subgroup found so far. Then it computes the transfer of each generator of $G$, and the order of the group that these values and $P'$ generate. The tests contain the following groups.

| $G$ | order | $p$ | index of $P$ | order of $V(G)$ |
| --- | --- | --- | --- | --- |
| $S_4$ | 24 | 2 | 3 | 2 |
| $A_4$ | 12 | 3 | 4 | 3 |
| $\mathrm{GL}_2(5)$ | 480 | 2 | 15 | 4 |
| $\mathrm{GL}_2(5)$ | 480 | 3 | 160 | 1 |
| $S_3 \times S_3 \times S_3$ | 216 | 2 | 27 | 8 |
| $S_6$ | 720 | 2 | 45 | 2 |
| $M_{11}$ | 7920 | 2 | 495 | 1 |

In $\mathrm{GL}_2(5)$ the quotient of order 4 is the determinant, with values in $\mathbb{F}_5^\times$. In the last row $M_{11}$ is a group of permutations of eleven points, one of the Mathieu groups. The program shows only that it has no normal subgroup of index 2. That it is simple needs the other primes and more, and Chapter 11 proves it.

::: example ex:tnsf-gl25 (The determinant as a transfer)
Let $G = \mathrm{GL}_2(5)$, and let $Z$ be its center, the four scalar matrices. The index is 120, and by @thm:tnsf-center the transfer is $g \mapsto g^{120}$. All elements of $G$ have an order that divides 120, so this transfer is trivial. The transfer to a Sylow 2-subgroup is much better: it finds the full determinant. A transfer to a small subgroup is a product of many factors, and here nothing is left of them. An index prime to $p$ is what @prop:tnsf-largest-quotient needs, and only then is the power map harmless.
:::

In class field theory the transfer is the bridge between the ideal classes of a number field and those of an extension [@artin1929]. In this book it returns in Chapter 5. There the question is which elements of $P$ lie in $P \cap G'$ when $P$ is not abelian.

::: check chk:tnsf-computing
1. How many cosets does @alg:tnsf-transfer list for $G = S_6$ and a Sylow 3-subgroup? What is the image of the transfer?
2. In the table the image for $\mathrm{GL}_2(5)$ and $p = 3$ has order 1. What does this say about the normal subgroups of $\mathrm{GL}_2(5)$?
3. Change @alg:tnsf-transfer such that it returns the cycles of $g$ on the cosets and uses @lem:tnsf-evaluation. Which step still costs $n$ searches?
:::
