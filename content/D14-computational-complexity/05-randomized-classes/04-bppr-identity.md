---
title: Is this circuit zero?
---

Is $(x + y)(x - y) - (x^2 - y^2)$ the zero polynomial? We can expand it and see. Now take a product of $100$ sums such as $(x_1 + x_2)(x_3 + x_4) \cdots$. Expanded, it has $2^{100}$ terms. A short rule for a polynomial can stand for a sum that nobody can write down.

::: definition def:bppr-pit (Arithmetic circuits and identity testing) {lean="none: Mathlib has no arithmetic circuits"}
An *arithmetic circuit* of size $s$ is a list of $s$ gates. Each gate is a variable $x_j$, or the constant $1$, or has the form $g + h$, $g - h$ or $g \times h$, where $g$ and $h$ are earlier gates and may be the same. Each gate computes a polynomial with integer coefficients, and the last one is the polynomial of the circuit. [[polynomial-identity-testing|**Polynomial identity testing**]] is the question if the polynomial of a given circuit is zero. The set $\mathrm{PIT}$ has the circuits for which the answer is yes.
:::

To compare two circuits, test their difference. The word for a circuit of size $s$ has length at least $s$.

Zero means here that all coefficients are $0$. Over the integers this is the same as to have the value $0$ at every integer point (@thm:gmx-schwartz-zippel with large sets).

The natural test is to choose a point with coins and to compute the value there. If the polynomial is not zero, then by @thm:gmx-schwartz-zippel the value is $0$ only for few points of a large box. But how large are the numbers?

::: example ex:bppr-tower (A hundred squarings)
Take the gates $1$ and $1 + 1$, and then $100$ gates that square the gate before. The circuit has $102$ gates and no variable. Its values are $2, 2^2, 2^4, 2^8, \dots$, and the last one is $2^{2^{100}}$. This number has about $3.8 \cdot 10^{29}$ decimal digits. No computer can write it.

Its value modulo $101$ takes $100$ squarings of numbers below $101$. Fermat's little theorem gives the result by hand: $2^{100} \equiv 1 \pmod{101}$. The exponent $2^{100}$ is $76$ modulo $100$. So $2^{2^{100}} \equiv 2^{76} \equiv 81 \pmod{101}$.
:::

So the machine also chooses an integer $k$ with coins, and it computes modulo $k$. The modulus must not divide the value. A number with exponentially many digits can have many divisors, but only few of them compared to the number of all primes with $O(s)$ digits.

::: lemma lem:bppr-circuit-size (Degree and values) {lean="none: Mathlib has no arithmetic circuits"}
Let $B \geq 2$, and let the gates of a circuit be $g_1, \dots, g_s$. The polynomial of $g_i$ has degree at most $2^{i - 1}$. If each variable has an integer value of absolute value at most $B$, then the value of $g_i$ has absolute value at most $B^{2^{i - 1}}$.
:::

::: proof
We use induction on $i$. The first gate is a variable or $1$. Let $i > 1$, and let $g_i$ come from two earlier gates. Their degrees are at most $2^{i - 2}$, so the degree of $g_i$ is at most $2 \cdot 2^{i - 2} = 2^{i - 1}$. Their values are at most $V = B^{2^{i - 2}}$ in absolute value. The value of $g_i$ is at most $\max(2V, V^2) = V^2 = B^{2^{i - 1}}$, because $V \geq 2$.
:::

::: theorem thm:bppr-pit (Identity testing with coins) {lean="none: Mathlib has the lemma of Schwartz and Zippel, but no circuits and no such classes"}
$\mathrm{PIT} \in \mathrm{coRP}$.

One round of the test works as follows on a circuit $C$ of size $s$. Choose each variable uniformly from $\{ 0, \dots, 2^{s + 1} - 1 \}$ and an integer $k$ uniformly from $\{ 1, \dots, 2^{2s + 4} \}$. Compute the value of $C$ modulo $k$, and say "not zero" if it is not $0$. If the polynomial of $C$ is not zero, then one round finds this with probability at least $\frac{3}{32 (s + 2)}$, and at least one of $8(s + 2)$ rounds finds it with probability more than $\frac12$.
:::

The idea: with a good probability the value at the point is not $0$. Then it has at most $s \, 2^s$ prime divisors, but there are more than twice as many primes in the interval of $k$. No test of primality is needed. It is enough that $k$ is often a prime that does not divide the value.

::: proof
*The time.* A round has at most $s$ variables, and all numbers have $O(s)$ digits, because we reduce modulo $k$ after each gate. So the $8(s + 2)$ rounds take polynomial time. The sizes of both intervals are powers of two, so coins give the choices exactly.

*A zero polynomial.* Then the value is $0$ modulo each $k$, and the test never says "not zero". The test errs only on one side.

*The point.* Let the polynomial $f$ of $C$ be nonzero. By the lemma its degree is at most $2^{s - 1}$. By @thm:gmx-schwartz-zippel, for the field $\mathbb{Q}$ and the set $\{ 0, \dots, 2^{s + 1} - 1 \}$, the value $v = f(a)$ at the random point $a$ satisfies
$$ \Pr[v = 0] \leq \frac{2^{s - 1}}{2^{s + 1}} = \frac14 . $$

*The divisors.* Let $v \neq 0$. By the lemma with $B = 2^{s + 1}$ we have $|v| \leq 2^{(s + 1) 2^{s - 1}}$. A product of $j$ different primes is at least $2^j$. So $v$ has at most $(s + 1) \, 2^{s - 1}$ different prime divisors.

*The primes.* Put $m = 2^{2s + 3}$. By @lem:spcx-primes there are at least $\frac{m}{\log(2m)} = \frac{2^{2s + 3}}{2s + 4}$ primes up to $2m = 2^{2s + 4}$. At most half of them divide $v$, if
$$ (s + 1) \, 2^{s - 1} \leq \frac12 \cdot \frac{2^{2s + 3}}{2s + 4} , \quad \text{that is,} \quad (s + 1)(2s + 4) \leq 2^{s + 3} . $$ {#eq:bppr-half}
For $s = 1$ this says $12 \leq 16$. From $s$ to $s + 1$ the left side grows by the factor $\frac{s + 3}{s + 1} \leq 2$, and the right side by $2$. So @eq:bppr-half holds for all $s \geq 1$.

*One round.* The integer $k$ is a prime that does not divide $v$ with probability at least
$$ \frac12 \cdot \frac{2^{2s + 3}}{2s + 4} \cdot \frac{1}{2^{2s + 4}} = \frac{1}{8 (s + 2)} . $$
Then the value modulo $k$ is not $0$. Since the point and $k$ are independent, one round finds a nonzero value with probability at least $\frac34 \cdot \frac{1}{8(s + 2)} = \frac{3}{32(s + 2)}$.

*All rounds.* By $1 - u \leq e^{-u}$ all $8(s + 2)$ rounds fail with probability at most $e^{-3/4} < 0.48$.
:::

The program uses these numbers without change. Its function `Value` computes all gates modulo $k$.

```go file=examples/D14/random/random.go region=identity
// Value is the value of the circuit at the point a modulo k.
func (c Circuit) Value(a []*big.Int, k *big.Int) *big.Int {
    v := make([]*big.Int, len(c))
    for i, g := range c {
        v[i] = new(big.Int)
        switch g.Op {
        case 'x':
            v[i].Set(a[g.I])
        case '1':
            v[i].SetInt64(1)
        case '+':
            v[i].Add(v[g.I], v[g.J])
        case '-':
            v[i].Sub(v[g.I], v[g.J])
        case '*':
            v[i].Mul(v[g.I], v[g.J])
        }
        v[i].Mod(v[i], k)
    }
    return v[len(c)-1]
}

// IsZero makes 8(s+2) rounds. It is true for each circuit of the zero polynomial,
// and false with probability at least 1/2 for each other circuit.
func (c Circuit) IsZero(vars int, rng *rand.Rand) bool {
    s := len(c)
    a := make([]*big.Int, vars)
    for range 8 * (s + 2) {
        for j := range a {
            a[j] = randomBits(s+1, rng)
        }
        k := randomBits(2*s+4, rng)
        if c.Value(a, k.Add(k, big.NewInt(1))).Sign() != 0 {
            return false
        }
    }
    return true
}
```

The theorem is a tool for other problems. If a question can be written as "this polynomial is not zero", and a small circuit computes the polynomial, then a machine with coins answers it. The determinant of a matrix has a circuit of polynomial size, and @exr:bppr-matching uses this for perfect matchings.

Is $\mathrm{PIT}$ in $\mathrm{P}$? This was open on 25 December 2026. A proof would have consequences far from this problem (@sec:bppr-coins).

::: check chk:bppr-identity
1. Give a circuit with $5$ gates whose polynomial has degree $8$.
2. A circuit of size $s$ gets the point $(0, \dots, 0)$ in place of a random point. For which nonzero polynomial does the test now fail?
3. What happens in the test if $k = 1$? Does it spoil the theorem?
:::
