---
title: Rational roots
---

The rational root theorem of S17 says that a rational root $p/q$ in lowest terms of an integer polynomial has $p \mid a_0$ and $q \mid a_n$ (@thm:rrt-rational-root). S17 proves it by clearing denominators and using Euclid's lemma. Here the same statement follows from Gauss's lemma, and it holds over every UFD.

## The theorem over a UFD

As before, $R$ is a UFD and $K = \operatorname{Frac} R$. Every element of $K$ can be written as $a/b$ with $a, b \in R$ and $\gcd(a, b) \sim 1$: write any fraction, and cancel the gcd of the numerator and the denominator.

::: corollary cor:pring-rational-roots (Roots in the field of fractions)
Let $f = a_0 + a_1 x + \dots + a_n x^n$ in $R[x]$ with $n \geq 1$ and $a_n \neq 0$. Let $a/b \in K$ be a root of $f$, with $a, b \in R$ and $\gcd(a, b) \sim 1$. Then $a \mid a_0$ and $b \mid a_n$. In particular, when $f$ is monic, every root of $f$ in $K$ lies in $R$.
:::

::: proof
By the factor theorem over the field $K$ (@prop:pring-factor-theorem), $x - a/b$ divides $f$ in $K[x]$, so $bx - a$ does too. The polynomial $bx - a$ is primitive, since its coefficients have gcd $1$. By @lem:pring-divides-primitive, $f = (bx - a) g$ with $g = c_0 + \dots + c_{n-1} x^{n-1}$ in $R[x]$. Compare the leading coefficients and the constant terms: $a_n = b c_{n-1}$ and $a_0 = -a c_0$. So $b \mid a_n$ and $a \mid a_0$. If $f$ is monic, then $b \mid 1$, so $b$ is a unit and $a/b \in R$.
:::

::: lean cor:pring-rational-roots
:::

For $R = \mathbb{Z}$ this is @thm:rrt-rational-root, and the monic case is @cor:rrt-monic. The proof here uses no inequalities and no Euclid's lemma, only Gauss's lemma, so it also works over $F[t]$.

::: example ex:pring-rational-roots (Roots that are not there)
1. A rational root of $x^2 - 2$ would be an integer, since the polynomial is monic, and it would divide $2$. None of $\pm 1$, $\pm 2$ is a root, so $\sqrt 2$ is irrational. The same argument shows that $\sqrt m$ is irrational for every positive integer $m$ that is not a square.
2. Let $R = \mathbb{Q}[t]$ and $f = x^2 - t$ in $R[x]$. A root of $f$ in $K = \mathbb{Q}(t)$ would be a polynomial $r(t)$ with $r^2 = t$. Then $2 \deg r = 1$, which is impossible. So $t$ has no square root in $\mathbb{Q}(t)$.
:::

## Finding all rational roots

Over $\mathbb{Z}$ the theorem gives a finite list of candidates. If $a_0 = 0$, then $0$ is a root, and we divide $f$ by the largest power of $x$ that divides it. After that $a_0 \neq 0$, and every rational root is $\pm p/q$ with $p$ a positive divisor of $a_0$ and $q$ a positive divisor of $a_n$.

::: algorithm alg:pring-rational-roots (All rational roots of an integer polynomial)
1. if $a_0 = 0$
2. | record the root $0$
3. | $f \gets f / x^k$, where $x^k$ is the largest power of $x$ that divides $f$
4. for each positive divisor $p$ of $a_0$
5. | for each positive divisor $q$ of $a_n$ with $\gcd(p, q) = 1$
6. | | for each sign $s$ in $\{1, -1\}$
7. | | | if $f(sp/q) = 0$, record the root $sp/q$
8. return the recorded roots in increasing order
:::

Each root is recorded once, since each fraction in lowest terms is met once in steps 4 to 6. The number of values to test is at most twice the number of divisors of $a_0$ times the number of divisors of $a_n$. The package finds the divisors by trial division up to the square root, which is fast for small coefficients. For large coefficients the hard step is to factor $a_0$ and $a_n$.

```go file=examples/A4/zpoly/zpoly.go region=roots
// RationalRoots returns the distinct rational roots of f in increasing
// order. By the rational root theorem, a root p/q in lowest terms of a
// polynomial with a_0 != 0 has p | a_0 and q | a_n. A factor x^k of f gives
// the root 0 and is removed first. It panics when f is the zero polynomial.
func RationalRoots(f Poly) []*big.Rat {
    if f.IsZero() {
        panic("zpoly: every number is a root of the zero polynomial")
    }
    var roots []*big.Rat
    k := 0
    for f.c[k].Sign() == 0 {
        k++
    }
    if k > 0 {
        roots = append(roots, new(big.Rat))
        f = Poly{f.c[k:]} // f / x^k
    }
    a0, an := f.c[0], f.Lead()
    g := new(big.Int)
    for _, p := range divisors(a0) {
        for _, q := range divisors(an) {
            if g.GCD(nil, nil, p, q).Cmp(big.NewInt(1)) != 0 {
                continue // p/q is not in lowest terms
            }
            for _, s := range []int64{1, -1} {
                r := new(big.Rat).SetFrac(new(big.Int).Mul(p, big.NewInt(s)), q)
                if f.EvalRat(r).Sign() == 0 {
                    roots = append(roots, r)
                }
            }
        }
    }
    sort.Slice(roots, func(i, j int) bool { return roots[i].Cmp(roots[j]) < 0 })
    return roots
}
```

::: example ex:pring-rational-roots-run (A run of the search)
Let $f = 6x^3 - 5x^2 - 2x + 1$. Here $a_0 = 1$ and $a_3 = 6$, so $p = 1$ and $q \in \{1, 2, 3, 6\}$, and there are eight candidates $\pm 1, \pm \tfrac12, \pm \tfrac13, \pm \tfrac16$ (@fig:pring-rational-roots). The values are
$$ f(1) = 0, \quad f(\tfrac13) = 0, \quad f(-\tfrac12) = 0 , $$
and the other five values are not zero. A cubic has at most three roots (@thm:pring-roots), so these are all. By the factor theorem and Gauss's lemma, the factors $x - 1$, $3x - 1$ and $2x + 1$ divide $f$ in $\mathbb{Z}[x]$, and
$$ 6x^3 - 5x^2 - 2x + 1 = (x - 1)(3x - 1)(2x + 1) . $$
The tests of the package build products of known linear factors $qx - p$, times $x^2 + 1$, and check that the search finds exactly the roots $p/q$.
:::

::: figure fig:pring-rational-roots {fig=a4-pring-rational-roots width=0.9}
The eight candidates $\pm 1, \pm \tfrac12, \pm \tfrac13, \pm \tfrac16$ for the rational roots of $6x^3 - 5x^2 - 2x + 1$, on a number line above the graph of the polynomial. The three candidates $-\tfrac12$, $\tfrac13$ and $1$ are roots and are drawn filled. The other five are drawn hollow.
:::

::: check chk:pring-rational-roots
1. List the candidates for the rational roots of $2x^3 + x^2 - 2x - 1$, and find the roots.
2. Show that $x^3 + x + 1$ has no rational root.
3. Show that $\sqrt[3]{5}$ is irrational.
:::
