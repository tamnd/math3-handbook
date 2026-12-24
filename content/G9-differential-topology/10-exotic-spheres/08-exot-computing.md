---
title: Computing
---

The proofs are done, and what remains is arithmetic with integers and fractions. We let a program do it. It takes the two numbers of a manifold $W$ and gives the two numbers of its boundary. A second program computes the orders of the groups $bP_{4k}$.

## The numbers of a boundary

::: algorithm alg:exot-numbers (The numbers modulo 7 and 28)
Input: the integers $p = p_1^2[W]$ and $\sigma = \sigma(W)$ of a compact oriented 8-manifold $W$ whose boundary $\Sigma$ is a homotopy sphere. For the bundle $W_{h,1-h}$ put $k = 2h - 1$, $p = 4k^2$ and $\sigma = 1$.

1. $\ell$ is the remainder of $2p - \sigma$ modulo $7$.
2. Divide $p - 4\sigma$ by $32$. If the division leaves a remainder, stop: $W$ is not 3-connected, or the input is wrong.
3. Take the quotient modulo $28$.

Output: $\ell(\Sigma)$ and $28\mu(\Sigma)$.
:::

*Why it is correct.* Step 1 is @eq:exot-invariant. For a 3-connected $W$ @thm:exot-eells-kuiper says that $28\mu = (p - 4\sigma)/32$ is an integer, and Steps 2 and 3 compute it modulo $28$. For the bundles $p$ and $\sigma$ come from the proof of @thm:exot-seven-spheres. In Go the remainder of a negative number can be negative, so the function `mod` corrects it.

```go file=examples/G9/spheres/numbers.go region=numbers
// Bounding holds the two numbers of a compact oriented 8-manifold W whose
// boundary is a homotopy sphere: the square of the first Pontryagin class
// and the signature.
type Bounding struct {
    P1Square, Signature int64
}

// Bundle returns the numbers of the disc bundle with the boundary M(h, 1-h).
func Bundle(h int64) Bounding {
    k := 2*h - 1
    return Bounding{P1Square: 4 * k * k, Signature: 1}
}

// Mod7 returns Milnor's invariant 2 p - s modulo 7.
func (w Bounding) Mod7() int64 {
    return mod(2*w.P1Square-w.Signature, 7)
}

// Mod28 returns (p - 4 s)/32 modulo 28, which is 28 times the number of Eells
// and Kuiper. It returns false if 32 does not divide p - 4 s.
func (w Bounding) Mod28() (int64, bool) {
    d := w.P1Square - 4*w.Signature
    return mod(d/32, 28), d%32 == 0
}

func mod(a, n int64) int64 { return (a%n + n) % n }
```

The numbers are small, so `int64` is enough. The next function goes through all $h$ with $|h| \leq 100$ and counts the values. The function after it keeps one number of each pair $m$, $-m$.

```go file=examples/G9/spheres/numbers.go region=classes
// Values returns the set of all Mod28 values of the bundles with |h| <= top
// in increasing order, and how often each value occurs.
func Values(top int64) ([]int64, map[int64]int) {
    count := map[int64]int{}
    for h := -top; h <= top; h++ {
        m, _ := Bundle(h).Mod28()
        count[m]++
    }
    var list []int64
    for m := range count {
        list = append(list, m)
    }
    sort.Slice(list, func(i, j int) bool { return list[i] < list[j] })
    return list, count
}

// WithoutOrientation returns one number for each pair m, -m modulo 28 that
// meets the list: the smaller one of the two.
func WithoutOrientation(list []int64) []int64 {
    seen := map[int64]bool{}
    var out []int64
    for _, m := range list {
        if r := min(m, mod(-m, 28)); !seen[r] {
            seen[r] = true
            out = append(out, r)
        }
    }
    sort.Slice(out, func(i, j int) bool { return out[i] < out[j] })
    return out
}
```

For the $201$ bundles we get the following numbers. The third row gives the least $h \geq 1$ with this value, and the last row says how many of the $201$ numbers $h$ have it.

| $28\mu$ | 0 | 1 | 3 | 6 | 7 | 8 | 10 | 13 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | 0 | 1 | 3 | 6 | 0 | 1 | 3 | 6 |
| least $h \geq 1$ | 1 | 2 | 3 | 4 | 14 | 9 | 5 | 18 |
| number of $h$ | 12 | 14 | 14 | 6 | 16 | 14 | 13 | 8 |

| $28\mu$ | 14 | 15 | 17 | 20 | 21 | 22 | 24 | 27 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | 0 | 1 | 3 | 6 | 0 | 1 | 3 | 6 |
| least $h \geq 1$ | 21 | 6 | 10 | 25 | 7 | 13 | 17 | 11 |
| number of $h$ | 16 | 14 | 14 | 8 | 14 | 16 | 16 | 6 |

These are the $16$ values of @eq:exot-sixteen. The function $h(h-1)/2$ modulo $28$ has the period $56$, so larger $h$ give no new values. Without orientation $11$ classes remain, as in @ex:exot-sixteen.

So $12$ of the $201$ bundles are the standard sphere $S^7$. They belong to $h = -63, -56, -55, -48, -7, 0, 1, 8, 49, 56, 57$ and $64$. For $46$ others $\ell = 0$ and $28\mu$ is $7$, $14$ or $21$. These are exotic, and Milnor's number does not see it. The remaining $143$ bundles have $\ell \neq 0$, and @thm:exot-seven-spheres proves that they are exotic. For them we need no stated theorem beyond the facts of @thm:exot-pontryagin-facts.

*The plumbing.* The test of the program also contains $E_8$. It finds that the determinant is $1$, that all leading minors are positive, and that the inverse matrix has integral entries. With $p = 0$ and $\sigma = 8$ the algorithm gives $\ell = 6$ and $28\mu = 27$.

## The orders of the groups of boundaries

@eq:exot-bp-order needs the Bernoulli numbers. They begin with $B_0 = 1$, and for $m \geq 1$
$$ B_m = -\frac{1}{m+1} \sum_{i=0}^{m-1} \binom{m+1}{i} B_i . $$ {#eq:exot-bernoulli}

::: algorithm alg:exot-boundary-orders (The order of $bP_{4k}$)
Input: an integer $K \geq 2$.

1. Put $B_0 = 1$. For $m = 1, \dots, 2K$ compute $B_m$ with @eq:exot-bernoulli.
2. For $k = 2, \dots, K$ write $4|B_{2k}|/k$ as a fraction in lowest terms. Multiply its numerator by $2^{2k-2}(2^{2k-1} - 1)$.

Output: the orders of $bP_8, bP_{12}, \dots, bP_{4K}$.
:::

*Why it is correct.* The Bernoulli numbers are defined by $x/(e^x - 1) = \sum B_m x^m/m!$. Multiply this by $e^x - 1 = \sum_{r \geq 1} x^r/r!$ and compare the coefficients of $x^{m+1}$ on both sides. For $m \geq 1$ this gives $\sum_{i=0}^{m} \binom{m+1}{i} B_i = 0$. The term with $i = m$ is $(m+1)B_m$, and @eq:exot-bernoulli follows. Step 2 is @eq:exot-bp-order.

The numerator needs exact fractions: a rounded number has no numerator. The type `big.Rat` of Go keeps each fraction in lowest terms.

```go file=examples/G9/spheres/orders.go region=bernoulli
// Bernoulli returns the numbers B_0, B_1, ..., B_top with B_1 = -1/2. They
// come from the rule that binom(m+1, 0) B_0 + ... + binom(m+1, m) B_m = 0 for
// all m >= 1.
func Bernoulli(top int) []*big.Rat {
    b := []*big.Rat{big.NewRat(1, 1)}
    for m := 1; m <= top; m++ {
        sum := new(big.Rat)
        for i, bi := range b {
            c := new(big.Int).Binomial(int64(m+1), int64(i))
            sum.Add(sum, new(big.Rat).Mul(new(big.Rat).SetInt(c), bi))
        }
        b = append(b, sum.Mul(sum, big.NewRat(-1, int64(m+1))))
    }
    return b
}
```

```go file=examples/G9/spheres/orders.go region=orders
// BoundaryOrder returns the order of the group of homotopy spheres of
// dimension 4k-1 that bound a parallelizable manifold, for k >= 2. The
// argument b2k is the Bernoulli number B_2k.
func BoundaryOrder(k int, b2k *big.Rat) *big.Int {
    c := new(big.Rat).Mul(big.NewRat(4, int64(k)), new(big.Rat).Abs(b2k))
    one := big.NewInt(1)
    order := new(big.Int).Lsh(one, uint(2*k-1))
    order.Sub(order, one)
    order.Lsh(order, uint(2*k-2))
    return order.Mul(order, c.Num())
}

// BoundaryOrders returns the orders for k = 2, ..., top. Entry i belongs to
// k = i + 2, and so to the dimension 4i + 7.
func BoundaryOrders(top int) []*big.Int {
    b := Bernoulli(2 * top)
    var list []*big.Int
    for k := 2; k <= top; k++ {
        list = append(list, BoundaryOrder(k, b[2*k]))
    }
    return list
}
```

| $k$ | dimension $4k - 1$ | $2^{2k-2}(2^{2k-1} - 1)$ | numerator of $4\lvert B_{2k} \rvert/k$ | order of $bP_{4k}$ |
| --- | --- | --- | --- | --- |
| 2 | 7 | 28 | 1 | 28 |
| 3 | 11 | 496 | 2 | 992 |
| 4 | 15 | 8128 | 1 | 8128 |
| 5 | 19 | 130816 | 2 | 261632 |
| 6 | 23 | 2096128 | 691 | 1448424448 |
| 7 | 27 | 33550336 | 2 | 67100672 |
| 8 | 31 | 536854528 | 3617 | 1941802827776 |
| 9 | 35 | 8589869056 | 87734 | 753623571759104 |
| 10 | 39 | 137438691328 | 174611 | 23998307331473408 |

The first four rows are @ex:exot-bp-orders. For $k = 6$ the prime number $691$ appears. It is the numerator of $|B_{12}| = \frac{691}{2730}$. For large $k$ the order grows faster than each power of a fixed number, because the Bernoulli numbers do. In dimension $39$ there are already more than $10^{16}$ exotic spheres.

::: check chk:exot-computing
1. Use @alg:exot-numbers for $M_{5,-4}$. Do the two results fit to each other?
2. Show directly that $32$ divides $p - 4\sigma$ for all bundles $W_{h,1-h}$.
3. A friend forgets the numerator in Step 2 of @alg:exot-boundary-orders. For which $k$ in the table is the result still right? What does he get for $k = 3$?
:::
