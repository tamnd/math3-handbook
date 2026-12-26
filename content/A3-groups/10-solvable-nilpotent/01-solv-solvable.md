---
title: Solvable groups
---

The group $S_4$ is not abelian, but it comes apart into abelian layers. Its commutator subgroup is $A_4$ (@sec:hom-abelianization), and the quotient $S_4/A_4$ has order 2. The commutator subgroup of $A_4$ is the Klein group $V = \{e, (1\ 2)(3\ 4), (1\ 3)(2\ 4), (1\ 4)(2\ 3)\}$, and $A_4/V$ has order 3. The group $V$ is abelian, so its commutator subgroup is $\{e\}$. This gives the chain
$$ S_4 \supseteq A_4 \supseteq V \supseteq \{e\} $$
of orders $24, 12, 4, 1$, and each quotient $\mathbb{Z}/2$, $\mathbb{Z}/3$, $V$ is abelian. The group $S_5$ behaves differently. Its commutator subgroup is $A_5$, and the commutator subgroup of $A_5$ is $A_5$ again, so the chain stops at a group of order 60. This section gives these chains a name and finds out which groups have them.

## Series with abelian factors

::: definition def:solv-solvable (Solvable group)
A group $G$ is **solvable** when it has a subnormal series
$$ G = G_0 \supseteq G_1 \supseteq \dots \supseteq G_n = \{e\} $$
whose factors $G_i/G_{i+1}$ are all abelian.
:::

::: lean def:solv-solvable
:::

Every abelian group is solvable, with the series $G \supseteq \{e\}$. The group $S_3$ is solvable, with the series $S_3 \supseteq A_3 \supseteq \{e\}$ and the factors $\mathbb{Z}/2$ and $\mathbb{Z}/3$. The dihedral group $D_n$ is solvable for every $n$: the rotations $\langle r \rangle$ form a subgroup of index 2, which is normal (@prop:hom-index-two), and
$$ D_n \supseteq \langle r \rangle \supseteq \{e\} $$
has the factors $\mathbb{Z}/2$ and $\langle r \rangle \cong \mathbb{Z}/n$. A group of order $p^n$ with $p$ prime is solvable, since the series of @prop:jh-p-group-series has factors $\mathbb{Z}/p$.

To test a group for solvability you need not search through all its series. One series is enough to look at.

::: definition def:solv-derived-series (Derived series)
Let $G$ be a group. Put $G^{(0)} = G$ and $G^{(i+1)} = (G^{(i)})'$, the commutator subgroup of $G^{(i)}$ (@def:hom-commutator-subgroup). The chain
$$ G = G^{(0)} \supseteq G^{(1)} \supseteq G^{(2)} \supseteq \dots $$
is the **derived series** of $G$.
:::

::: lean def:solv-derived-series
:::

So $G^{(1)} = G'$, and $G^{(2)} = G''$. For $S_4$ the derived series is $S_4 \supseteq A_4 \supseteq V \supseteq \{e\}$, as in @fig:solv-derived-s4. Each term of the derived series is normal in $G$, and not only in the term before it.

::: figure fig:solv-derived-s4 {fig=a3-solv-derived-s4 width=0.85}
The derived series of $S_4$. The bars have the heights $24, 12, 4, 1$ of $S_4$, $A_4$, $V$ and $\{e\}$, and each arrow carries the abelian quotient of one term by the next.
:::

::: lemma lem:solv-derived-normal (The derived series is normal)
Let $G$ be a group, and let $\varphi$ be an automorphism of $G$. Then $\varphi(G^{(i)}) = G^{(i)}$ for every $i$. In particular, each $G^{(i)}$ is a normal subgroup of $G$.
:::

::: proof
A homomorphism maps a commutator to a commutator: $\varphi([a, b]) = \varphi(a)\varphi(b)\varphi(a)^{-1}\varphi(b)^{-1} = [\varphi(a), \varphi(b)]$. We show $\varphi(G^{(i)}) \subseteq G^{(i)}$ by induction on $i$. For $i = 0$ there is nothing to prove. If $\varphi(G^{(i)}) \subseteq G^{(i)}$, then $\varphi$ maps each commutator $[a, b]$ with $a, b \in G^{(i)}$ to a commutator of two elements of $G^{(i)}$. These commutators generate $G^{(i+1)}$, so $\varphi(G^{(i+1)}) \subseteq G^{(i+1)}$. The same holds for $\varphi^{-1}$, which gives $G^{(i)} \subseteq \varphi(G^{(i)})$. For $g \in G$, conjugation $x \mapsto gxg^{-1}$ is an automorphism, so $gG^{(i)}g^{-1} = G^{(i)}$.
:::

::: lean lem:solv-derived-normal
:::

::: proposition prop:solv-derived-criterion (The derived series decides)
A group $G$ is solvable exactly when $G^{(n)} = \{e\}$ for some $n$. More precisely, if $G = G_0 \supseteq \dots \supseteq G_n = \{e\}$ is a subnormal series with abelian factors, then $G^{(i)} \subseteq G_i$ for every $i$.
:::

::: proof
Suppose that $G^{(n)} = \{e\}$. By @prop:hom-abelianization, $G^{(i+1)}$ is normal in $G^{(i)}$ and the quotient $G^{(i)}/G^{(i+1)}$ is abelian. So the derived series is a subnormal series with abelian factors, and $G$ is solvable.

Conversely, let $G_0 \supseteq \dots \supseteq G_n$ be a subnormal series with abelian factors. We show $G^{(i)} \subseteq G_i$ by induction on $i$. For $i = 0$ both sides are $G$. Suppose that $G^{(i)} \subseteq G_i$. Every commutator of two elements of $G^{(i)}$ is then a commutator of two elements of $G_i$, so $G^{(i+1)} \subseteq G_i'$. The quotient $G_i/G_{i+1}$ is abelian, so @prop:hom-abelianization gives $G_i' \subseteq G_{i+1}$. Hence $G^{(i+1)} \subseteq G_{i+1}$. For $i = n$ this gives $G^{(n)} \subseteq \{e\}$.
:::

::: lean prop:solv-derived-criterion
:::

The derived series is the fastest way down: no series with abelian factors can reach $\{e\}$ in fewer steps. The number of steps that it takes is the derived length of $G$. The group $S_4$ has derived length 3, an abelian group other than $\{e\}$ has derived length 1, and $S_3$ and $D_n$ have derived length 2 when they are not abelian.

For a finite group, solvability can also be read from the composition factors of Chapter 9.

::: proposition prop:solv-composition (Solvable groups and composition factors)
A finite group $G$ is solvable exactly when all its composition factors are cyclic of prime order.
:::

::: proof
If all composition factors are of prime order, a composition series is a subnormal series with abelian factors. Conversely, let $G$ be solvable, and take a subnormal series with abelian factors. Each factor $G_i/G_{i+1}$ is a finite abelian group, and it has a composition series. By the correspondence theorem (@thm:hom-correspondence), its terms are $H/G_{i+1}$ for subgroups $H$ with $G_{i+1} \subseteq H \subseteq G_i$. By the third isomorphism theorem (@thm:hom-third-isomorphism), these subgroups $H$ fill the step from $G_i$ to $G_{i+1}$ with factors that are simple and abelian. An abelian simple group is cyclic of prime order (@sec:alt-simplicity). Doing this for each $i$ gives a composition series of $G$ whose factors all have prime order. By the Jordan-Hölder theorem (@thm:jh-jordan-holder), every composition series of $G$ has the same factors.
:::

## Symmetric groups

The groups $S_1$ and $S_2$ are abelian, and $S_3$ and $S_4$ are solvable by the series above. From $n = 5$ on, the derived series of $S_n$ stops at $A_n$, as @fig:solv-s5-stuck shows for $n = 5$.

::: theorem thm:solv-sn (Solvable symmetric groups)
The symmetric group $S_n$ is solvable exactly when $n \leq 4$. For $n \geq 5$, $S_n' = A_n$ and $A_n' = A_n$.
:::

::: proof
For $n \leq 4$ we found a series with abelian factors above. Let $n \geq 5$. The quotient $S_n/A_n$ has order 2, so it is abelian, and $S_n' \subseteq A_n$ by @prop:hom-abelianization. The subgroup $S_n'$ is normal in $S_n$, and it is not $\{e\}$, since $S_n$ is not abelian. By @cor:alt-normal-sn, $S_n' = A_n$. Next, $A_n'$ is a normal subgroup of $A_n$, and $A_n$ is simple (@thm:alt-an-simple). So $A_n' = \{e\}$ or $A_n' = A_n$. The first would make $A_n$ abelian, but $(1\ 2\ 3)$ and $(1\ 2\ 4)$ do not commute. So $A_n' = A_n$. Then $S_n^{(i)} = A_n \neq \{e\}$ for all $i \geq 1$, and $S_n$ is not solvable by @prop:solv-derived-criterion.
:::

::: lean thm:solv-sn
:::

::: figure fig:solv-s5-stuck {fig=a3-solv-s5-stuck width=0.85}
The derived series of $S_5$. The first step goes from 120 to 60 with the quotient $\mathbb{Z}/2$. After that the commutator subgroup of $A_5$ is $A_5$ again, and the series never reaches $\{e\}$.
:::

## Computing the derived series

For a group of permutations given by generators, we compute the derived series without listing the elements. Two facts make this possible. Let $G = \langle S \rangle$.

1. The commutator subgroup $G'$ is the smallest normal subgroup of $G$ that contains the commutators $[s, t]$ with $s, t \in S$. Call it $N$. Then $N \subseteq G'$, since $G'$ is normal and contains these commutators. In $G/N$ the images of the generators commute in pairs, so $G/N$ is abelian, and $G' \subseteq N$ by @prop:hom-abelianization.
2. A subgroup $H = \langle T \rangle$ is normal in $G$ when $s t s^{-1} \in H$ for all $s \in S$ and $t \in T$. Then $sHs^{-1} \subseteq H$ for each generator $s$. In a finite group, $s^{-1}$ is a power of $s$, so the same holds for $s^{-1}$, and so for every element of $G$.

::: algorithm alg:solv-derived-series (Derived series)
Input: a set $S$ of permutations that generates a group $G$. Output: the orders of the terms of the derived series of $G$.

1. Put $T$ equal to the commutators $[s, t]$ with $s, t \in S$, without the identity. Let $H = \langle T \rangle$.
2. For each $t \in T$ and $s \in S$, test whether $s t s^{-1} \in H$. If not, add $s t s^{-1}$ to $T$ and enlarge $H$. Repeat until every test passes. Then $H = G'$.
3. Record $|H|$. If $|H| = 1$, stop: $G$ is solvable. If $|H| = |G|$, stop: $G' = G$, and $G$ is not solvable. Otherwise replace $S$ by $T$ and $G$ by $H$, and go to step 1.
:::

The tests and the orders come from a stabilizer chain built by the Schreier-Sims algorithm (@alg:alt-schreier-sims). The package `solvable` computes the normal closure of step 2 as follows.

```go file=examples/A3/solvable/solvable.go region=closure
var gens []perm.Perm
for _, x := range s {
    if !isIdentity(x) {
        gens = append(gens, x)
    }
}
h := New(g.N, gens)
for i := 0; i < len(h.Gens); i++ {
    for _, y := range g.Gens {
        c := perm.Mul(perm.Mul(y, h.Gens[i]), y.Inv())
        if !h.Chain.Contains(c) {
            h = New(g.N, append(h.Gens, c))
        }
    }
}
return h
```

The loop runs over the generators of $H$ while new ones arrive at the end of the list, so it stops only when $H$ is closed under conjugation by every generator of $G$. The derived series repeats this step.

```go file=examples/A3/solvable/solvable.go region=derived
orders := []*big.Int{g.Order()}
for {
    h := Derived(g)
    if h.Order().Cmp(g.Order()) == 0 {
        return orders // G' = G: the series is stuck
    }
    orders = append(orders, h.Order())
    if h.Order().Cmp(big.NewInt(1)) == 0 {
        return orders // G is solvable
    }
    g = h
}
```

The tests in `examples/A3/solvable/` give the following orders. The cube group is the group of the Rubik cube of @sec:alt-puzzles, generated by the six turns of the faces.

| Group | Orders of the derived series |
|---|---|
| $S_4$ | $24, 12, 4, 1$ |
| $S_5$ | $120, 60$, then $A_5' = A_5$ |
| $S_6$ | $720, 360$, then $A_6' = A_6$ |
| $D_4$, $Q_8$ | $8, 2, 1$ |
| $D_6$ | $12, 3, 1$ |
| $D_8$ | $16, 4, 1$ |
| Heisenberg group mod 3 | $27, 3, 1$ |
| cube group | $43\,252\,003\,274\,489\,856\,000$, $21\,626\,001\,637\,244\,928\,000$, then $G'' = G'$ |

The commutator subgroup of the cube group has index 2, and it is its own commutator subgroup. So the cube group is not solvable. The index 2 has a reason that you can see on the cube. A quarter turn moves four corners in a 4-cycle, so the sign of the permutation of the eight corners is a homomorphism from the cube group onto $\{\pm 1\}$. Its kernel has index 2 and contains $G'$ by @prop:hom-abelianization, so the kernel is $G'$.

::: check chk:solv-solvable
1. Write down the derived series of $D_4$ and of $\mathbb{Z}/2 \times S_3$.
2. Is $A_4 \times \mathbb{Z}/5$ solvable? Is $A_5 \times \mathbb{Z}/2$?
3. Why does every term of a series with abelian factors contain the corresponding term of the derived series?
:::
