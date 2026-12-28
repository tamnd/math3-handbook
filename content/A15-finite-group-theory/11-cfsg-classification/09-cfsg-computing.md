---
title: Computing
---

Suppose that a computer has found a simple permutation group and its order. What is the group? With the classification this is a search in a list. For most orders there is only one answer.

## The order of a simple group

::: theorem thm:cfsg-orders (Simple groups with the same order) {lean="none: stated without proof, it needs the classification"}
Let $S$ and $T$ be nonabelian finite simple groups with $|S| = |T|$ that are not isomorphic. Then, by the classification, $S$ and $T$ are, in some order,

1. $A_8$ and $\mathrm{PSL}_3(4)$, or
2. $\mathrm{P}\Omega_{2m+1}(q)$ and $\mathrm{PSp}_{2m}(q)$ for some $m \ge 3$ and some odd $q$.

Each of these pairs consists of two groups of the same order that are not isomorphic.
:::

*This is not proved here*; see [@kimmerle1990]. With the classification it is a statement about the formulas of @thm:liet-table. Artin compared the orders of the linear groups in 1955 [@artin1955], when many families were not yet known. No three different simple groups have the same order.

The two groups in part 2 belong to the types $B_m$ and $C_m$. In the table both have the same product and the same divisor 2. For $m = 2$ the two groups are isomorphic, and for even $q$ also.

::: example ex:cfsg-smallest-pair (The smallest pair of part 2)
Let $m = 3$ and $q = 3$. Both $\mathrm{P}\Omega_7(3)$ and $\mathrm{PSp}_6(3)$ have the order
$$
\tfrac12 \cdot 3^9 (3^2 - 1)(3^4 - 1)(3^6 - 1) = \tfrac12 \cdot 19683 \cdot 8 \cdot 80 \cdot 728 = 4585351680 .
$$ {#eq:cfsg-smallest-pair}
The elements of order 2 tell them apart. In $\mathrm{P}\Omega_7(3)$ such an element has the eigenvalue $-1$ on a space of dimension 2, 4 or 6, and all three dimensions occur. So there are at least three conjugacy classes. In $\mathrm{PSp}_6(3)$ there are two. One comes from the matrices $g \ne \pm 1$ with $g^2 = 1$, and the other from those with $g^2 = -1$.
:::

## From an order to a name

The list is infinite, so the search needs a bound. For a fixed type the order is a product of polynomials in $q$, divided by a small number $c$. The product increases with $q$. So there is at most one $q$ for each $c$, and a search by halving intervals finds it. The number $n$ need not be factored.

::: algorithm alg:cfsg-recognize (The names for an order) {lean="none: checked by the Go tests"}
Input: a natural number $n$. Output: all nonabelian finite simple groups of order $n$, up to isomorphism.

1. Compare $n$ with $k!/2$ for $k = 5, 6, \dots$ as long as $k!/2 \le n$.
2. Take a type of @thm:liet-table with its number $m$, and a value $c$ that the last column can have. Let $F(q)$ be the third column. If $F(2) > cn$, leave this type. Otherwise find the largest integer $q$ with $F(q) \le cn$.
3. Test whether $F(q) = cn$, whether $q$ is a power of a prime, and whether $c$ is the right number for this $q$. Write the group down if all this is true and the table allows $q$ for this type. Leave out the exceptions of the theorem and the second names of Section 11.2.
4. Repeat steps 2 and 3 for all types and all $c$. There are finitely many, because $F(2)$ grows fast with $m$ and $c \le m + 1$.
5. Compare $n$ with the orders of the 26 sporadic groups and with 17971200.
:::

Steps 1 to 5 find every group of order $n$ on the list of @thm:cfsg-classification. That the list has all simple groups is the classification. So the output is complete only if we use this theorem.

```go file=examples/A15/cfsg/recognize.go region=recognize
    for k, order := int64(5), big.NewInt(60); order.Cmp(n) <= 0; {
        if order.Cmp(n) == 0 {
            names = append(names, fmt.Sprintf("A_%d", k))
        }
        k++
        order = new(big.Int).Mul(order, big.NewInt(k))
    }
    for _, f := range families(n) {
        _, _, values := f.formula()
        for _, c := range values {
            product := new(big.Int).Mul(n, big.NewInt(int64(c)))
            q := largest(product, f.Universal)
            if f.Universal(q).Cmp(product) != 0 || f.Center(q) != c {
                continue
            }
            if p, e := PrimePower(q); e > 0 && f.allowed(q, p, e) {
                names = append(names, f.Name(q))
            }
        }
    }
    for _, s := range append(Sporadic(), Simple{"2F_4(2)'", Tits}) {
        if s.Order.Cmp(n) == 0 {
            names = append(names, s.Name)
        }
    }
```

`TestRecognize` runs this for the order of each simple group below $10^8$ and of each sporadic group, and it gets the right names back. `TestBelow` counts the groups of order below 1000000. It finds 56 groups and 55 orders, as Section 11.1 said.

::: example ex:cfsg-25920 (A simple group of order 25920)
Let $S$ be simple with $|S| = 25920 = 2^6 \cdot 3^4 \cdot 5$. We search by hand and use the full powers of primes, as in @ex:cfsg-7920. No number $k!/2$ is 25920, since $8!/2 = 20160$ and $9!/2 = 181440$. In the table $q^N$ must be $64$, $81$ or $5$.

- For $N = 1$ the groups $\mathrm{PSL}_2(q)$ with $q = 64, 81, 5$ have the orders 262080, 265680 and 60.
- For $N = 2$ only $\mathrm{Sz}(8)$ is possible, and it has the order 29120.
- For $N = 3$ we have $q = 4$. The orders are 20160 for $\mathrm{PSL}_3(4)$ and 62400 for $\mathrm{PSU}_3(4)$. The type ${}^2G_2$ needs a power of 3.
- For $N = 4$ we have $q = 3$. The group $\mathrm{PSp}_4(3)$ has the order $3^4 \cdot 8 \cdot 80/2 = 25920$.
- For $N = 6$ we have $q = 2$. The types are $A_3$, ${}^2A_3$ and $G_2$, and the numbers are $20160$, $25920$ and $12096$.

No sporadic group has this order, and neither has a derived group of an exception. Hence $S$ is $\mathrm{PSp}_4(3)$ or $\mathrm{PSU}_4(2)$. By the table in Section 11.2 these are two names of one group.
:::

## From a permutation group to a name

Let $G$ be given by permutations. A stabilizer chain gives $|G|$ (@alg:alt-schreier-sims), and @alg:cfsg-recognize gives the names. If there is only one name, we are done. If there are two, we need one more property of $G$. For the order 20160 the elements of order 15 decide.

- An element of order 15 in $A_8$ is a product of a cycle of length 3 and a cycle of length 5. There are $\binom{8}{3} \cdot 2 \cdot 4! = 2688$ of them. This is the share $2688/20160 = 2/15$ of the group.
- The group $\mathrm{PSL}_3(4)$ has no element of order 15. `TestNameGroup` looks at all its elements.

So the program takes 100 random elements from the chain. One element of order 15 proves that the group is $A_8$. If there is none, the answer is $\mathrm{PSL}_3(4)$. This answer is wrong with a probability of at most $(13/15)^{100} < 10^{-6}$. As in @alg:prim-giant, the error is on one side only.

```go file=examples/A15/cfsg/recognize.go region=name
    g := permgroup.New(len(gens[0]), gens)
    names := Recognize(g.Order())
    if len(names) == 2 && names[0] == "A_8" {
        for range 100 {
            if g.Random(r).Order() == 15 {
                return names[:1]
            }
        }
        return names[1:] // wrong with probability (13/15)^100 at most
    }
```

For the two shuffles of twelve cards the program finds the order 95040 and prints $M_{12}$. For pairs of part 2 in @thm:cfsg-orders it returns both names.

::: pitfall pit:cfsg-not-simple (The group must be simple)
The order names a group only among the *simple* groups. The cyclic group $\mathbb{Z}/60$ has the order of $A_5$. So one must know first that $G$ is simple, for example from its action on blocks and from its normal subgroups. The program does not test this.
:::

A name is not the end. To compute in $G$ one also wants an isomorphism from $G$ to the known group, in both directions. This is called *constructive recognition*, and it needs other methods.

::: check chk:cfsg-computing
1. A simple group has the order $5616 = 2^4 \cdot 3^3 \cdot 13$. Find its name by hand.
2. The program answers "$A_8$" for one simple group and "$\mathrm{PSL}_3(4)$" for another one. Which of the two answers can be wrong?
3. A group of order 7920 is given. Is it $M_{11}$?
:::
