---
title: Uses of the theorem
---

How does one use @thm:onan-scott? To prove something for all primitive groups, one can prove it for each of the five types. Our first example is the list of the maximal subgroups of $A_n$ and $S_n$.

## Maximal subgroups of the symmetric groups

::: corollary cor:onan-maximal-symmetric (Maximal subgroups of $A_n$ and $S_n$) {lean="none: not in Mathlib"}
Let $n \ge 5$, let $A$ be $A_n$ or $S_n$, and let $G \ne A_n$ be a maximal subgroup of $A$. Then $G = A \cap M$ for one of these subgroups $M$ of $S_n$, up to conjugacy in $S_n$:

(a) $M = S_a \times S_b$ with $n = a + b$ and $1 \le a < b$, the stabilizer of a set of $a$ points;

(b) $M = S_a \wr S_b$ with $n = ab$ and $a, b \ge 2$, the stabilizer of a partition into $b$ sets of $a$ points;

(c) $M = \mathrm{AGL}_d(p)$ with $n = p^d$;

(d) $M = W(T, k)$ with $n = |T|^{k-1}$, for a nonabelian simple group $T$ and $k \ge 2$;

(e) $M = S_m \wr S_l$ in product action with $n = m^l$, $m \ge 5$ and $l \ge 2$;

(f) $M = G$ is a primitive group of almost simple type.
:::

The corollary does not say that each group in (a) to (f) is maximal. The proof uses the simple idea that a maximal subgroup is equal to each reasonable group above it.

::: proof
We have $A_n \not\le G$. For $A = A_n$ this is clear, since $G \ne A$. For $A = S_n$ a subgroup that contains $A_n$ is $A_n$ or $S_n$.

*The principle.* Let $G \le M \le S_n$ and $A_n \not\le M$. Then $A \cap M \ne A$, and $G \le A \cap M$. As $G$ is maximal, $G = A \cap M$.

*A test for $A_n \not\le M$.* Let $R \ne 1$ be a normal subgroup of $M$ that is neither $A_n$ nor $S_n$. Then $A_n \not\le M$. Indeed, otherwise $M$ would be $A_n$ or $S_n$, and $R$ would be one of their normal subgroups (@thm:alt-an-simple, @cor:alt-normal-sn).

*$G$ is not transitive.* Then $G$ preserves a set of $a$ points with $1 \le a \le n/2$. Let $M$ be the stabilizer of this set in $S_n$. The transitive group $A_n$ does not lie in $M$, so $G = A \cap M$. Suppose that $a = n/2$. The stabilizer $M'$ of the partition into the set and its complement contains $M$ with index 2. The group $A_n$ is primitive, so $A_n \not\le M'$, and by the principle $G = A \cap M'$. As $n \ge 5$, we have $a \ge 3$, and $M$ contains odd permutations. So $A \cap M$ and $A \cap M'$ have different orders, a contradiction. Hence $a < n/2$, and this is (a).

*$G$ is transitive and not primitive.* Then $G$ preserves a partition as in (b). The stabilizer $M$ of the partition is $S_a \wr S_b$ by @thm:prim-imprimitive. It does not contain the primitive group $A_n$. So $G = A \cap M$.

*$G$ is primitive.* We use the type of $G$ and @thm:onan-scott.

If $G$ is affine, then $G \le M = \mathrm{AGL}_d(p)$ by @thm:prim-affine. The translations form an abelian normal subgroup of $M$. By the test $A_n \not\le M$, and $G = A \cap M$. This is (c).

If $G$ is almost simple, we have (f).

If $G$ is of diagonal type, then $G \le M = W(T, k)$. This group has the normal subgroup $T^k$ with $k \ge 2$. It is neither $A_n$ nor $S_n$: it is not simple, and it is its own commutator subgroup, while $S_n$ is not. So $G = A \cap M$, and this is (d).

If $G$ is of product type, then $G \le H \wr S_l \le M = \operatorname{Sym}(Y) \wr S_l$ with $m = |Y|$. The socle of $H$ is not solvable, so $m \ge 5$ (@thm:solv-sn). The group $\operatorname{Alt}(Y)^l$ is normal in $M$, and the test applies as before. This is (e).

If $G$ is of twisted wreath type, then $N = \operatorname{Soc}(G) \cong T^k$ is regular. We identify $X$ with $N$ such that $N$ acts by left translations. Let $M$ be the normalizer of $N$ in $\operatorname{Sym}(X)$. Then $G \le M$, and the test with $R = N$ gives $G = A \cap M$. By @thm:prim-holomorph $M$ contains the group $C$ of the right translations. It is isomorphic to $N$, and it centralizes $N$. As $C$ is a power of a nonabelian simple group, it is its own commutator subgroup, so $C \le A_n \le A$. Hence $C \le G$. This contradicts $C_G(N) = 1$ from @prop:onan-embedding. So this type does not occur.
:::

For $n = 5$ the list for $S_5$ is short: $S_1 \times S_4$, $S_2 \times S_3$ and $\mathrm{AGL}_1(5)$, besides $A_5$. For $n = 8$ and $A = A_8$ the group $A \cap (S_2 \wr S_4)$ of case (b) is not maximal. It lies in a group $\mathrm{AGL}_3(2)$, which is contained in $A_8$ [@basile2001]. The group $\mathrm{AGL}_3(2)$ itself is maximal in $A_8$, see @exr:onan-agl-maximal.

When are the groups in the list maximal? For (a) and (b) the answer is short [@basile2001]. The groups $A \cap (S_a \times S_b)$ with $a \ne b$ are maximal in $A$. The groups $A \cap (S_a \wr S_b)$ are maximal, except for $A = A_8$ with $a = 2$ and $b = 4$. For the primitive groups in (c) to (f) Liebeck, Praeger and Saxl decided which of them are maximal [@liebeck1987]. The result, the *theorem of Liebeck, Praeger and Saxl*, lists the exceptions, and it uses the classification of the finite simple groups. We do not prove it here.

## Five types or eight

Other books divide the primitive groups into eight types. This finer division was suggested by Kovács and first used by Praeger [@praeger1990; @praegerschneider2015]. It separates the groups with two minimal normal subgroups from the others, and it divides the product type by the group $H$ of @lem:onan-coordinates. The table compares the names.

| Our type | Finer type | Condition |
| --- | --- | --- |
| affine | HA | none |
| almost simple | AS | none |
| diagonal | HS | $k = 2$ and top group $1$ |
| diagonal | SD | one minimal normal subgroup |
| product | PA | $H$ is almost simple |
| product | HC | $H$ is of type HS |
| product | CD | $H$ is of type SD |
| twisted wreath | TW | none |

From top to bottom the letters are short for holomorph of an abelian group, almost simple, holomorph of a simple group and simple diagonal. Then follow product action, holomorph of a compound group, compound diagonal and twisted wreath. A primitive group has two minimal normal subgroups if and only if it is of type HS or HC. In these two types and in type HA the group contains a regular normal subgroup $M$ with $\lambda(M)\rho(M) \le G \le \operatorname{Hol}(M)$.

## Quasiprimitive groups

A **quasiprimitive group** is a transitive group in which each normal subgroup other than $1$ is transitive. Every primitive group is quasiprimitive by @thm:prim-normal-transitive. The converse is false: @pit:prim-quasiprimitive shows $A_5$ on the 12 corners of an icosahedron. In the same way each transitive action of a simple group is quasiprimitive.

Why this weaker condition? Let $G$ act transitively on the vertices of a graph. The orbits of a normal subgroup form a smaller graph, on which $G$ acts again. If $G$ is quasiprimitive, no normal subgroup other than $1$ gives a smaller graph with more than one vertex. Praeger proved a theorem of the O'Nan-Scott kind for these groups [@praeger1993]. We state it in the form of [@fawcett2021] and do not prove it here. A finite quasiprimitive group has at most two minimal normal subgroups, so its socle is again $T^k$. The types are the same, with weaker conditions:

- in the almost simple type $T$ may be regular;
- in the diagonal type the top group is only transitive on the $k$ factors, or $k = 2$ and it is $1$;
- in the product type $H$ is only quasiprimitive, and for almost simple $H$ the action need not be the product action;
- in the twisted wreath type the socle is regular, and $G_x$ is only transitive on the $k \ge 2$ factors.

## Finding the type by a program

The proof of the theorem is also a method. For a small group that is given by permutations each step can be computed.

::: algorithm alg:onan-type (Type of a primitive group) {lean="none: checked by the Go tests"}
Input: a primitive group $G$ on $\{0, \dots, n - 1\}$, as the list of its elements. Output: the type and the number $k$.

1. Compute $N = \operatorname{Soc}(G)$. If $N$ is abelian, return *affine* and the number $d$ with $|N| = p^d$.
2. Compute the simple factors $T_1, \dots, T_k$ of $N$. If $k = 1$, return *almost simple*.
3. Compute the stabilizer $N_0$ of the point $0$. If $|N_0| = 1$, return *twisted wreath*.
4. Compute the order $q$ of the projection of $N_0$ to $T_1$. If $q = |T_1| = |N_0|$, return *diagonal*.
5. Otherwise return *product*.
:::

*The algorithm is correct.* The steps 1 to 3 read off types 1, 2 and 5 from the table of @thm:onan-scott. In type 3 the projection of $N_0 \cong T$ to $T_1$ is bijective, so step 4 finds $q = |T_1| = |N_0|$. In type 4 the group $N_0$ is a direct product of $l \ge 2$ nontrivial groups. If $q = |T_1|$, then we are in Case C2 of the proof, and $|N_0| = |T|^l > q$. So step 4 does not return the wrong type. The projection of $N_0$ to $T_1$ has the kernel $N_0 \cap C(T_1)$, and this gives $q$.

```go file=examples/A15/onan/type.go region=type
// Find returns the type of the primitive group g and the number k of simple
// factors of its socle (alg:onan-type). It does not test that g is primitive.
func Find(g *fitting.Group) (t Type, k int) {
    n := g.Socle()
    if n.In(g.Centralizer(n)) {
        return Affine, len(factors(n.Len()))
    }
    ts := g.Components() // the simple factors T_1, ..., T_k of the socle
    m := Fixer(g, n, 0)  // the stabilizer of a point in the socle
    // The elements of m with trivial first coordinate commute with T_1.
    kernel := fitting.Meet(m, g.Centralizer(ts[0]))
    switch image := m.Len() / kernel.Len(); {
    case len(ts) == 1:
        return AlmostSimple, 1
    case m.Len() == 1:
        return Twisted, len(ts)
    case image == ts[0].Len() && m.Len() == image:
        return Diagonal, len(ts)
    default:
        return Product, len(ts)
    }
}
```

The simple factors of $N$ are the components of $G$ in the sense of Chapter 7. This holds because $C_G(N) = 1$, so $G$ has no solvable normal subgroup other than $1$. The tests run the program on all groups of @ex:onan-small, on the five groups of @ex:onan-a5-sixty, and on the groups with socle $A_5 \times A_5$ of degree 25 and 36.

For large degrees nobody lists the elements. Good programs find generators of the socle first, with methods from @thm:prim-minimal-block and from random elements. The type then follows from orders of subgroups as above.

::: check chk:onan-uses
1. Which of the groups (a) to (f) exist for $n = 7$ and $A = S_7$? Leave out (f).
2. Which of the eight finer types has the group $A_5 \times A_5$ on 60 points?
3. Let $C = \langle (1\ 2) \rangle$. Is $S_5$ quasiprimitive on the 60 cosets of $C$? Is it primitive?
:::
