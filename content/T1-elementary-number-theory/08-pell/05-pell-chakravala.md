---
title: The chakravala method
---

Bhaskara II solved $x^2 - 61y^2 = 1$ five centuries before Europe without continued fractions. His **chakravala method**, the cyclic method, composes a running triple with a well chosen small one at each step.

## The step

Suppose $a^2 - d b^2 = k$ with $\gcd(a, b) = 1$. For any integer $m$, the triple $(m, 1, m^2 - d)$ is also a solution of its equation, and composition (@prop:pell-composition) gives
$$
(am + db)^2 - d(a + bm)^2 = k(m^2 - d) .
$$
If $k$ divides $a + bm$, everything can be divided by $k^2$. Bhaskara chose such an $m > 0$ with $|m^2 - d|$ as small as possible [@oconnor2002pe].

::: proposition prop:pell-chakravala (The chakravala step)
Let $a^2 - d b^2 = k \neq 0$ with $\gcd(a, b) = 1$, and let $m$ be an integer with $k \mid a + bm$. Then
$$
a' = \frac{am + db}{|k|}, \qquad b' = \frac{a + bm}{|k|}, \qquad k' = \frac{m^2 - d}{k}
$$
are integers with $a'^2 - d b'^2 = k'$ and $\gcd(a', b') = 1$.
:::

::: proof
A prime dividing $b$ and $k = a^2 - db^2$ divides $a$, so $\gcd(b, k) = 1$. Since $a \equiv -bm$ and $a^2 \equiv d b^2 \pmod k$, we get $b^2 (m^2 - d) \equiv 0 \pmod k$, so $k \mid m^2 - d$ and $k'$ is an integer. Next $am + db = m(a + bm) - b(m^2 - d)$ is divisible by $k$, so $a'$ is an integer. Dividing the composed identity by $k^2$ gives $a'^2 - d b'^2 = k'$. Finally $a b' - b a' = (a^2 - d b^2)/|k| = \pm 1$, so $\gcd(a', b') = 1$.
:::

The condition $k \mid a + bm$ fixes $m$ modulo $|k|$: since $\gcd(b, k) = 1$, it says $m \equiv -a b^{-1} \pmod{|k|}$. In that class, the $m$ with the least $|m^2 - d|$ is either the largest one below $\sqrt d$ or the least one above it. The method starts from the integer $a$ nearest to $\sqrt d$, with $b = 1$, and repeats the step until $k = 1$.

::: algorithm alg:pell-chakravala (The chakravala method)
1. given $d > 0$, not a square
2. let $a$ be the integer nearest to $\sqrt d$, $b = 1$ and $k = a^2 - d$
3. while $k \neq 1$
4. | find $m > 0$ with $m \equiv -a b^{-1} \pmod{|k|}$ and $|m^2 - d|$ least
5. | replace $(a, b, k)$ with $((am + db)/|k|, (a + bm)/|k|, (m^2 - d)/k)$
6. return $(a, b)$
:::

## Two examples

For $d = 67$ start with $a = 8$: $64 - 67 = -3$. The table lists each triple and the $m$ that led to it.

| step | $m$ | $a$ | $b$ | $k$ |
| --- | --- | --- | --- | --- |
| 0 | | 8 | 1 | $-3$ |
| 1 | 7 | 41 | 5 | 6 |
| 2 | 5 | 90 | 11 | $-7$ |
| 3 | 9 | 221 | 27 | $-2$ |
| 4 | 9 | 1899 | 232 | $-7$ |
| 5 | 5 | 3577 | 437 | 6 |
| 6 | 7 | 9053 | 1106 | $-3$ |
| 7 | 8 | 48842 | 5967 | 1 |

In step 1, $3 \mid 8 + m$ gives $m \equiv 1 \pmod 3$, and $m = 7$ makes $|m^2 - 67| = 18$ least. Then $a' = (56 + 67)/3 = 41$, $b' = (8 + 7)/3 = 5$ and $k' = -18/(-3) = 6$. The last line is the fundamental solution $48842^2 - 67 \cdot 5967^2 = 1$.

Bhaskara stopped earlier. Once $k = -2$ at step 3, Brahmagupta's rule finishes in one move: composing $(221, 27)$ with itself gives norm $4$, and dividing by 2 gives a solution of norm 1 (@exr:pell-brahmagupta-two). For $d = 61$ the method takes 13 steps through $k = 3, -4, -5, 5, 4, -3, -1, -3, 4, 5, -5, -4, 3, 1$ to $(1766319049, 226153980)$.

## Relation to continued fractions

Each pair $(a, b)$ of the chakravala for $d = 61$ is a convergent of $\sqrt{61}$: the first ones are $8/1$, $39/5$, $164/21$, $453/58$, $1523/195$, $5639/722$, $29718/3805$. Some convergents are skipped, such as $7/1$, $125/16$ and $1070/137$. So the chakravala moves along the convergents with longer strides. @fig:pell-chakravala compares the two counts of steps for $d \leq 200$.

::: figure fig:pell-chakravala {fig=t1-pell-chakravala width=0.75}
For each non-square $d \leq 200$, the number of convergents up to the fundamental solution against the number of chakravala steps. No point lies above the dashed diagonal, so the chakravala never takes more steps; for $d = 61$ it takes 13 against 22.
:::

The Go function `Chakravala` follows @alg:pell-chakravala with big integers. It keeps all the triples so that the tests can inspect them.

```go file=examples/T1/pell/pell.go region=chakravala
// Chakravala runs Bhaskara's cyclic method for d > 0 not a square. It starts
// from the integer a nearest to the square root of d, with b = 1 and
// k = a^2 - d. Each step picks m > 0 with k | a + bm and |m^2 - d| least,
// and replaces (a, b, k) by ((am + db)/|k|, (a + bm)/|k|, (m^2 - d)/k).
// It stops at k = 1 and returns all the triples.
func Chakravala(d int64) []Step {
    r, _ := contfrac.Sqrt(d)
    a := r
    if (r+1)*(r+1)-d < d-r*r {
        a = r + 1
    }
    steps := []Step{{big.NewInt(a), big.NewInt(1), a*a - d}}
    D := big.NewInt(d)
    for steps[len(steps)-1].K != 1 {
        s := steps[len(steps)-1]
        k := s.K
        ak := abs(k)
        K := big.NewInt(ak)
        // m = -a b^(-1) mod |k|; b and k are coprime
        res := big.NewInt(0)
        if ak > 1 {
            inv := new(big.Int).ModInverse(new(big.Int).Mod(s.B, K), K)
            res.Mul(inv, s.A).Neg(res).Mod(res, K)
        }
        rm := res.Int64()
        m := r - ((r-rm)%ak+ak)%ak // largest m <= r in the class of rm
        if m <= 0 || abs(m*m-d) > abs((m+ak)*(m+ak)-d) {
            m += ak
        }
        M := big.NewInt(m)
        na := new(big.Int).Mul(s.A, M)
        na.Add(na, new(big.Int).Mul(D, s.B)).Quo(na, K)
        nb := new(big.Int).Mul(s.B, M)
        nb.Add(nb, s.A).Quo(nb, K)
        steps = append(steps, Step{na, nb, (m*m - d) / k})
    }
    return steps
}
```

The tests check for all $d \leq 2000$ that the method stops, that it reaches the fundamental solution, that every triple satisfies $a^2 - d b^2 = k$, and that every pair $(a, b)$ is a convergent of $\sqrt d$. We do not prove here that the method always ends. Bhaskara knew it from experience, and the tests confirm it for $d \leq 2000$.

::: check chk:pell-chakravala
1. Run the chakravala for $d = 13$, starting from $a = 4$. How many steps does it take?
2. In step 2 for $d = 67$, check that $m = 5$ is the right choice.
3. Why must $k$ and $b$ be coprime for the step to make sense?
:::
