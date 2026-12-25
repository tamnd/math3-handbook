---
title: Computing
---

## A search with symmetry

How do we find $c(3)$ with a program? The space $\mathbb{F}_3^3$ has 27 points, and $2^{27}$ subsets are too many for a slow test. Two ideas make the search short. We stop a branch when it cannot reach the record, and we use the symmetry of the space.

Let $A$ be a largest cap in $\mathbb{F}_3^n$. We claim that $A$ does not lie in a hyperplane $H$, where $H$ is given by an equation $a \cdot x = b$ with $a \ne 0$. Suppose that it does, and let $v \notin H$. A line through $v$ and a point of $A$ is not contained in $H$, so it has at most one point in $H$. So $A \cup \{v\}$ is a larger cap, a contradiction. Hence $A$ contains $n + 1$ points $v_0, \dots, v_n$ such that $v_1 - v_0, \dots, v_n - v_0$ is a basis. A translation and an invertible linear map send $v_0$ to 0 and the others to the unit points $e_1, \dots, e_n$. So there is a cap of the largest size that contains $0, e_1, \dots, e_n$.

::: algorithm alg:capm-search (A largest cap set)
Input: a dimension $n \ge 1$. The program keeps a cap $S$ and a set $R$ of free points. A free point forms no line with two points of $S$, and we have not decided on it yet.

1. Start with $S = \{0, e_1, \dots, e_n\}$, and let $R$ be the set of all other points that form no line with two points of $S$. The record is empty.
2. If $\lvert S \rvert + \lvert R \rvert$ is smaller than the size of the record, stop this branch.
3. If $R = \emptyset$, then compare $S$ with the record, keep the larger one, and stop this branch.
4. Take a point $r \in R$. In the first branch put $r$ into $S$, and remove from $R$ the point $r$ and the points $-r - s$ for all $s \in S$. In the second branch only remove $r$ from $R$. Go to step 2 in both branches.
:::

The search is correct. Each cap that contains the start set is reached: at each point $r$ of the cap we take the first branch and at each other free point the second. A branch that stops in step 2 contains no cap as large as the record. The program stores $R$ as the bits of one machine word. The points are the numbers $0, \dots, 3^n - 1$, and the coordinates are the digits to the base 3. The table `third` has the third points of all lines.

```go file=examples/D7/capsets/capsets.go region=search
var set []int
var try func(free uint32)
add := func(free uint32, p int) uint32 { // put p into the set, return the points that stay free
    free &^= 1 << p
    for _, a := range set {
        free &^= 1 << third[a][p]
    }
    set = append(set, p)
    return free
}
try = func(free uint32) {
    calls++
    if len(set)+bits.OnesCount32(free) < len(best) {
        return // not even all free points would reach the record
    }
    if free == 0 {
        if len(set) > len(best) {
            best, count = append([]int(nil), set...), 0
        }
        count++
        return
    }
    p := bits.TrailingZeros32(free)
    try(add(free, p)) // the sets with p
    set = set[:len(set)-1]
    try(free &^ (1 << p)) // the sets without p
}
free := add(uint32(1<<Pow(n)-1), 0)
for i := range n {
    free = add(free, Pow(i)) // the unit point with the coordinate i equal to 1
}
try(free)
```

| Dimension | largest size | largest caps with $0, e_1, \dots, e_n$ | calls of `try` |
| --- | --- | --- | --- |
| 1 | 2 | 1 | 1 |
| 2 | 4 | 3 | 7 |
| 3 | 9 | 18 | 633 |

For dimension 3 one of the caps with 9 points is $000$, $100$, $010$, $001$, $110$, $101$, $211$, $221$, $212$, where $abc$ stands for the point $(a, b, c)$. In dimension 4 this simple search is too slow.

::: pitfall pit:capm-record (Counting needs the strict test)
In step 2 the branch stops only if $\lvert S \rvert + \lvert R \rvert$ is *smaller* than the record. If we stop also when it is equal, we still find a largest cap, and faster. But then the program does not see the other caps of the same size, and the number in the third column is wrong.
:::

## Nine is the maximum in dimension 3

The value of the program can be checked by hand. The proof counts pairs of points in planes.

::: proposition prop:capm-small-caps (Small dimensions)
$c(1) = 2$, $c(2) = 4$ and $c(3) = 9$.
:::

::: proof
The first two values are from @sec:capm-opening. A cap with 9 points in dimension 3 is in the list above, and @exr:capm-bowl has another one. Suppose that $A \subseteq \mathbb{F}_3^3$ is a cap with 10 points.

For each $a \ne 0$ in $\mathbb{F}_3^3$ the three planes $a \cdot x = 0, 1, 2$ are parallel and cover the space. The vectors $a$ and $-a$ give the same three planes, so there are $\frac{27 - 1}{2} = 13$ such classes. Each plane contains at most 4 points of $A$, because $c(2) = 4$. So the three planes of a class contain $4, 4, 2$ or $4, 3, 3$ points of $A$. The number of pairs of points of $A$ in a common plane of the class is $6 + 6 + 1 = 13$ in the first case and $6 + 3 + 3 = 12$ in the second.

Now let $x \ne y$ be two points of $A$. They lie in a common plane of the class of $a$ if and only if $a \cdot (x - y) = 0$. This equation has $9 - 1$ solutions $a \ne 0$, so this happens in 4 classes. Let $s$ be the number of classes of the first kind. Then
$$ 4 \binom{10}{2} = 13 s + 12 (13 - s) , \qquad \text{so} \qquad 180 = 156 + s \quad \text{and} \quad s = 24 . $$
But there are only 13 classes. So there is no cap with 10 points.
:::

The same method with triples of points gives $c(4) = 20$ (@exr:capm-dimension-four).

## The numbers $M(n)$

The numbers of monomials of each degree are the coefficients of $(1 + t + \dots + t^d)^n$, with $d = 2$ for caps. The program multiplies $n$ times by $1 + t + \dots + t^d$ with whole numbers of any size.

```go file=examples/D7/capsets/capsets.go region=degrees
coef := []*big.Int{big.NewInt(1)}
for range n { // multiply by 1 + x + ... + x^d
    next := make([]*big.Int, len(coef)+d)
    for i := range next {
        next[i] = new(big.Int)
    }
    for i, c := range coef {
        for j := 0; j <= d; j++ {
            next[i+j].Add(next[i+j], c)
        }
    }
    coef = next
}
```

| $n$ | 10 | 20 | 50 | 100 | 200 | 500 |
| --- | --- | --- | --- | --- | --- | --- |
| $M(n)^{1/n}$ | 2.3526 | 2.5441 | 2.6489 | 2.6882 | 2.7195 | 2.7384 |
| $3M(n)/3^n$ | 0.264 | 0.111 | 0.00595 | $5.15 \cdot 10^{-5}$ | $8.95 \cdot 10^{-9}$ | $4.62 \cdot 10^{-20}$ |

The roots come near to the base $2.7551$ only slowly. So for a given $n$ the exact number $M(n)$ is much better than $2.7552^n$. For $n = 10$ it is $5193$, and $2.7552^{10}$ is about $25\,200$.

## Random caps

What does a simple random choice give? We go through all points in a random order and take each point that forms no line with two points taken before. The result is a cap to which no point can be added. With 1000 random orders for each dimension the sizes were:

| Dimension | smallest | mean | largest | $c(n)$ |
| --- | --- | --- | --- | --- |
| 2 | 4 | 4 | 4 | 4 |
| 3 | 8 | 8.29 | 9 | 9 |
| 4 | 16 | 17.21 | 18 | 20 |
| 5 | 33 | 35.64 | 39 | 45 |

In dimension 4 none of the 1000 orders reached the 20 points of @fig:capm-opening. The large caps have a structure that a random choice does not find. The products of the program are checked in the same package:

```go file=examples/D7/capsets/capsets.go region=product
ab := make([]int, 0, len(a)*len(b))
for _, x := range a {
    for _, y := range b {
        ab = append(ab, x+Pow(m)*y) // the coordinates of x, then those of y
    }
}
```

The tests check that the three sets with 12, 112 and 112 points of @sec:capm-constructions fit together, and that the union of the $m = 2$ products in dimension 12 has $2688$ points and no line.

::: check chk:capm-computing
1. In dimension 2, which points are free after the start with $0, e_1, e_2$? Why are there exactly three largest caps that contain the start set?
2. The number of all caps with 4 points in the plane is 54. How does this follow from the 3 in the table?
3. Does the counting proof of @prop:capm-small-caps give a contradiction for a cap with 9 points?
:::
