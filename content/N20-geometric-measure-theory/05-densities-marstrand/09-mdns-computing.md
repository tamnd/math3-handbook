---
title: Computing densities, loads and energies
---

## The quotient at a rational point

Let $D$ be a set of $q \ge 2$ digits in base $b$, and let $\nu$ be the natural measure of the set of the numbers in $[0, 1]$ that have an expansion with digits from $D$. It gives the same mass to each digit at each place. The mass of a ball is $F(x + r) - F(x - r)$, where $F(t) = \nu([0, t])$, because $\nu$ has no point masses. If $t \in [0, 1)$ has the first digit $a$ and the remainder $t' = bt - a$, then
$$ F(t) = \frac{\# \{ d \in D : d < a \}}{q} + \begin{cases} \frac1q F(t') & \text{if } a \in D , \\ 0 & \text{if } a \notin D . \end{cases} $$ {#eq:mdns-digit-rule}
For a rational $t$ with the denominator $N$, the remainders have the same denominator. So there are at most $N$ of them, and one of them repeats.

::: algorithm alg:mdns-density (The mass of a ball, exactly)
Input: $b$, $D$, and rational numbers $x$ and $r > 0$. Output: the exact mass $\nu(\overline{B}(x, r))$ and the quotient by $(2r)^s$ with $s = \log q/\log b$.
1. For $t = x + r$ and $t = x - r$ do steps 2 to 4. For $t \le 0$ take $F(t) = 0$, and for $t \ge 1$ take $F(t) = 1$.
2. Apply @eq:mdns-digit-rule again and again. Keep the sum $\Sigma$ of the first terms and the weight $w = q^{-k}$ after $k$ digits, and store both for each remainder.
3. If a digit is not in $D$, return $\Sigma$.
4. If a remainder $t'$ returns, with the old values $\Sigma_1, w_1$ and the new values $\Sigma_2, w_2$, then $\Sigma_1 + w_1 F(t') = \Sigma_2 + w_2 F(t')$. Solve this equation for $F(t')$ and return $\Sigma_1 + w_1 F(t')$.
5. Subtract the two values, and divide by $(2r)^s$.
:::

The arithmetic is exact up to the last division. For example, $\frac14$ has the remainders $\frac14, \frac34, \frac14$. The equation is $F(\frac14) = \frac14 + \frac14 F(\frac14)$, so $F(\frac14) = \frac13$.

```go file=examples/N20/densities/densities.go region=distribution
// Distribution returns the mass of [0, t] for the natural measure of the set
// of all numbers in [0, 1] with digits from the given list in the given base.
// The list has at least two digits. The remainders of a rational t repeat, and
// then the mass x beyond the repeated remainder solves a linear equation.
func Distribution(base int64, digits []int64, t *big.Rat) *big.Rat {
    one := big.NewRat(1, 1)
    if t.Sign() <= 0 {
        return new(big.Rat)
    }
    if t.Cmp(one) >= 0 {
        return one
    }
    sum, w := new(big.Rat), one
    seen := map[string][2]*big.Rat{}
    for {
        if p, ok := seen[t.RatString()]; ok {
            x := new(big.Rat).Sub(sum, p[0])
            x.Quo(x, new(big.Rat).Sub(p[1], w))
            return x.Add(p[0], x.Mul(x, p[1]))
        }
        seen[t.RatString()] = [2]*big.Rat{sum, w}
        u := new(big.Rat).Mul(t, big.NewRat(base, 1))
        a := new(big.Int).Quo(u.Num(), u.Denom()).Int64()
        t = u.Sub(u, big.NewRat(a, 1))
        below, hit := int64(0), false
        for _, d := range digits {
            if d < a {
                below++
            }
            hit = hit || d == a
        }
        w = new(big.Rat).Mul(w, big.NewRat(1, int64(len(digits))))
        sum = new(big.Rat).Add(sum, new(big.Rat).Mul(w, big.NewRat(below, 1)))
        if !hit {
            return sum
        }
    }
}
```

The tests find the extreme values of @sec:mdns-opening and @sec:mdns-density over a fine grid of one period. For sets in the plane we count squares: for the four-corner set and the ball with radius $r$ around the corner $0$, the function `Corner` adds the squares inside the ball, and it divides the squares that the circle cuts. This gives a lower and an upper bound for the mass.

## Loads

The function `Loads` is the construction of @lem:mdns-greedy for $s = 1$ in the unit square. All numbers are whole, in units of the smallest side.

```go file=examples/N20/densities/densities.go region=loads
// Loads puts a full load on the marked squares with the side 2^-level in the
// unit square, one after the other. A dyadic square with the side 2^-k has the
// capacity 2^-k. All loads are in units of 2^-level. The result has one map
// for each size: load[j] belongs to the squares with the side 2^(j-level).
func Loads(level int, marked [][2]int) []map[[2]int]int {
    load := make([]map[[2]int]int, level+1)
    for j := range load {
        load[j] = map[[2]int]int{}
    }
    for _, q := range marked {
        t := 1
        for j := range load {
            t = min(t, 1<<j-load[j][[2]int{q[0] >> j, q[1] >> j}])
        }
        for j := range load {
            load[j][[2]int{q[0] >> j, q[1] >> j}] += t
        }
    }
    return load
}
```

For the $21$ squares of @fig:mdns-frostman the total load is $7$ units of $\frac18$, in each of two orders. The test also checks that no dyadic square carries more than its capacity.

## Energies of finite stages

The step $k$ of the Cantor set has $2^k$ left end points. Give each of them the mass $2^{-k}$, and let $E_k(t)$ be the energy of order $t$ without the pairs $x = y$. With these pairs it would be $\infty$. We get

| $k$ | $E_k(0.5)$ | $E_k(s)$, $s = 0.6309$ | $E_k(0.7)$ |
| --- | --- | --- | --- |
| $4$ | $2.040$ | $2.650$ | $3.073$ |
| $6$ | $2.702$ | $3.988$ | $5.016$ |
| $8$ | $3.199$ | $5.327$ | $7.277$ |
| $10$ | $3.572$ | $6.665$ | $9.908$ |

The pairs in the same half are two copies of the step $k - 1$ with the ratio $\frac13$. So
$$ E_k(t) = \frac{3^t}{2} E_{k-1}(t) + J_k(t) , \qquad \tfrac12 \le J_k(t) \le \tfrac12 \cdot 3^t , $$ {#eq:mdns-energy-recursion}
where $J_k$ comes from the pairs in different halves, whose distance lies between $\frac13$ and $1$. The factor $\frac{3^t}{2}$ is less than $1$ exactly for $t < s$. Then the energies stay bounded. For $t = s$ they grow in a linear way, by about $1.34$ in two steps, and for $t > s$ they grow like $(3^t/2)^k$. The table alone would not show this for $t = 0.5$, since the factor $0.866$ is close to $1$. The recursion does.

::: check chk:mdns-computing
1. How many different remainders can $t = \frac{5}{36}$ have in base $3$?
2. Compute $F(\frac{1}{10})$ for the Cantor measure with @alg:mdns-density.
3. Why do we leave out the pairs $x = y$ in $E_k(t)$, and why is this not needed for $\nu$ itself?
:::
