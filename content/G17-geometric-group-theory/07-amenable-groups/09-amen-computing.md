---
title: Computing
---

The three numbers $h(G, S)$, $\|A\|$ and $p_{2n}(1)$ belong to an infinite graph. A computer can treat finite pieces of it. Which side of the truth do we get?

::: proposition prop:amen-finite-bounds (Bounds from finite pieces)
1. Let $\lambda_R$ be the largest value of $\langle Af, f \rangle$ for functions $f$ with $\|f\| = 1$ that are $0$ outside the ball $B(R)$. Then $\lambda_R$ increases with $R$, and $\lambda_R \to \|A\|$.
2. The roots $p_{2n}(1)^{1/2n}$ increase with $n$, and their limit is $\|A\|$.
3. Each finite nonempty set $F$ gives $h(G, S) \leq |\partial F| / |F|$ and $\|A\| \geq 1 - |\partial F| / (|S| \, |F|)$.
:::

::: proof
*1.* A larger ball allows more functions. Each $f$ with finite support is $0$ outside some ball, and $|\langle Af, f \rangle| \leq \langle A|f|, |f| \rangle$. These $f$ are enough for the norm, as we saw in Section 7.6. *2.* In the proof of @thm:amen-return $p_{2n}(1)^{1/2n}$ is the geometric mean of the first $n$ quotients, and the quotients increase. *3.* This is the definition of $h$ and @eq:amen-indicator.
:::

So all three methods give a lower bound for $\|A\|$. If a group is amenable, they can show that $\|A\|$ is near to $1$. They never prove that a group is not amenable. For this we need an argument that treats the whole group, such as a map as in @thm:amen-two-to-one.

::: algorithm alg:amen-returns (Exact return counts)
Input: a normal form for the elements, the generators $S$, and $n$. Output: the number $c_{2k}$ of the words of length $2k$ with the value $1$, for $k \leq n$.

1. Start with the function $w_0 = \delta_1$. It counts the words of length $0$ by their value.
2. For $k = 1, \dots, n$ compute $w_k(y) = \sum_{s \in S} w_{k-1}(ys^{-1})$ and $c_{2k} = \sum_x w_k(x)^2$.
:::

Step 2 is correct, since a word of length $2k$ with the value $1$ is a word with the value $x$ and a word with the value $x^{-1}$, and both kinds are equally many. So we need only the ball $B(n)$ for the return counts up to $2n$.

```go file=examples/G17/amenable/amenable.go region=returns
// Returns gives, for k = 0, ..., n, the number of words of length 2k over
// gens whose product is 1. It needs len(gens)^n < 2^64. The list gens
// contains the inverse of each of its elements.
func Returns[E comparable](one E, gens []E, mul func(g, s E) E, n int) []*big.Int {
    words := map[E]uint64{one: 1} // the number of words of length k that end at x
    counts := []*big.Int{big.NewInt(1)}
    for k := 1; k <= n; k++ {
        next := map[E]uint64{}
        for x, c := range words {
            for _, s := range gens {
                next[mul(x, s)] += c
            }
        }
        words = next
        sum, sq := new(big.Int), new(big.Int)
        for _, c := range words {
            sq.SetUint64(c)
            sum.Add(sum, sq.Mul(sq, sq))
        }
        counts = append(counts, sum)
    }
    return counts
}
```

::: algorithm alg:amen-ratio (Least ratio in a family)
Input: finite nonempty sets $F_1, \dots, F_m$ and the generators. Output: an $i$ for which $|\partial F_i| / |F_i|$ is least, with this ratio as a fraction.

1. For each $i$ count the pairs $(x, s)$ with $x \in F_i$ and $xs \notin F_i$, as in @eq:amen-count.
2. Compare the fractions exactly.
:::

```go file=examples/G17/amenable/amenable.go region=ratio
// Boundary counts the edges of the Cayley graph that leave the finite set f.
func Boundary[E comparable](f map[E]bool, gens []E, mul func(g, s E) E) int {
    edges := 0
    for x := range f {
        for _, s := range gens {
            if !f[mul(x, s)] {
                edges++
            }
        }
    }
    return edges
}

// Least returns the index of a set with the least ratio of boundary to size
// in a family of finite nonempty sets, and this ratio as a fraction.
func Least[E comparable](sets []map[E]bool, gens []E, mul func(g, s E) E) (int, *big.Rat) {
    best, least := -1, new(big.Rat)
    for i, f := range sets {
        r := big.NewRat(int64(Boundary(f, gens, mul)), int64(len(f)))
        if best < 0 || r.Cmp(least) < 0 {
            best, least = i, r
        }
    }
    return best, least
}
```

For the sets $F_1, \dots, F_{10}$ of @ex:amen-lamplighter the program returns the last one and the ratio $\frac15$. In the Heisenberg group take the box of the elements $x^py^qz^r$ in the form $(p, q, r)$ with $0 \leq p, q < n$ and $0 \leq r < n^2$. The generators $x^{\pm 1}$ change $p$, and $2n^3$ edges leave the box in these directions. The generator $y$ changes $q$ to $q + 1$ and $r$ to $r + p$. It leaves the box from the $n^3$ elements with $q = n - 1$, and from $(n - 1) \sum_p p = \frac12n(n - 1)^2$ others. With $y^{-1}$ we count the same edges from the other side of the box. Together
$$ \frac{|\partial F|}{|F|} = \frac{4n^3 + n(n - 1)^2}{n^4} < \frac5n . $$ {#eq:amen-heisenberg}
For $n = 10$ these are $4810$ edges for $10000$ elements. The next table has the roots from @alg:amen-returns and the bounds $\lambda_R$ from an iteration $f \mapsto \frac12(f + Af)$ on the ball.

| Lower bound for $\lVert A \rVert$ | $\mathbb{Z}^2$ | Heisenberg | $L_2$ | $F_2$ |
| --- | --- | --- | --- | --- |
| root of $p_{10}(1)$ | 0.7555 | 0.6793 | 0.7565 | 0.6726 |
| root of $p_{20}(1)$ | 0.8406 | 0.7672 | 0.8218 | 0.7336 |
| root of $p_{40}(1)$ | 0.9014 | 0.8460 | 0.8741 | 0.7798 |
| $\lambda_5$ | | 0.8623 | | 0.7958 |
| $\lambda_{10}$ | | 0.9604 | | 0.8404 |
| $\lVert A \rVert$ | 1 | 1 | 1 | 0.8660 |

For the same radius the ball gives a better bound than the roots, since the best $f$ is chosen for it. After $40$ steps the root for the Heisenberg group is still below $\frac{\sqrt3}{2}$, so this number does not even exclude the norm of the free group. The bound $\lambda_{10}$ does.

::: pitfall
The relations of a group can be long. For the first three return counts the Heisenberg group gives $4$, $28$ and $232$, as $F_2$ does, since its shortest relation that is not a consequence of $ss^{-1} = 1$ has the length $8$. Small balls do not decide whether a group is amenable.
:::

::: check chk:amen-computing
1. Which bound for $h$ of the Heisenberg group does $\lambda_{10} = 0.9604$ give by @thm:amen-cheeger? Is the box with $n = 10$ better?
2. Compute $c_2$ and $c_4$ for $\mathbb{Z}$ with @alg:amen-returns by hand.
3. A program finds $p_{2n}(1)^{1/2n} = 0.97$ for a group. Can the group be non-amenable?
:::
