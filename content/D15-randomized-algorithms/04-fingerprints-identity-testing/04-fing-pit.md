---
title: Polynomial identity testing
---

Freivalds' test and the fingerprint test have the same plan. Each asks whether a polynomial is zero, and each answers by one value at a random point. In this section the polynomial is given by a program of additions, subtractions and multiplications. Such a program can be short while its polynomial has more terms than any computer can write.

## Circuits

::: definition def:fing-circuit (Arithmetic circuit) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $x_1, \dots, x_k$ be variables. An arithmetic circuit is a finite list of gates $g_1, g_2, \dots, g_s$. Each gate has one of three forms:

1. an input $x_j$, for some $j \in \{1, \dots, k\}$;
2. a constant $-1$, $0$ or $1$;
3. $g_a + g_b$, $g_a - g_b$ or $g_a \cdot g_b$, for some $a$ and $b$ smaller than the index of the gate.

Each gate computes a polynomial in $\mathbb{Z}[x_1, \dots, x_k]$, by the rules of its form. The circuit computes the polynomial of its last gate $g_s$. The size of the circuit is $s$, the number of gates.
:::

We write the circuit as its list. A gate of form 3 names two earlier gates, so the list of $s$ gates takes $O(s \log (s + k))$ bits. Other constants come from the three given ones: $2 = 1 + 1$, and so on.

::: definition def:fing-pit (Polynomial identity testing) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Polynomial identity testing is this problem. The input is an arithmetic circuit $C$. The answer is "zero" if the polynomial that $C$ computes is the zero polynomial, that is, if all its coefficients are $0$ after we expand it. Otherwise the answer is "not zero".
:::

The zero of the definition is the zero of the ring $\mathbb{Z}[x_1, \dots, x_k]$, not the zero function on some finite set. Over $\mathbb{F}_2$, the polynomial $x^2 - x$ is $0$ at both points, but it is not the zero polynomial. An identity $P = Q$ between two circuits is the question whether the circuit $P - Q$, with one more gate, computes zero.

Two bounds tell us what a circuit of size $s$ can compute. For each gate $g_i$:

1. the degree of $g_i$ is at most $2^{i-1}$;
2. if every variable takes an integer value in $\{1, \dots, K\}$ with $K \ge 2$, then the value of $g_i$ has absolute value at most $K^{2^{i-1}}$.

Both follow by induction on $i$. Inputs and constants have degree at most $1 = 2^0$ and absolute value at most $K$. For a gate of form 3, the two earlier gates have indices at most $i - 1$. So their degrees are at most $2^{i-2}$, and their values are at most $K^{2^{i-2}}$ in absolute value. A product has degree at most $2 \cdot 2^{i-2} = 2^{i-1}$ and absolute value at most $K^{2^{i-1}}$. A sum or a difference has degree at most $2^{i-2}$ and absolute value at most $2K^{2^{i-2}} \le K^{2^{i-1}}$, since $K^{2^{i-2}} \ge 2$.

The bounds are sharp in their growth. The circuit $g_1 = x$ and $g_i = g_{i-1} \cdot g_{i-1}$ computes $x^{2^{s-1}}$ with $s$ gates. So we cannot expand the polynomial of a circuit, and we cannot even write its value at a point with integer entries: at $x = 2$ this value has $2^{s-1} + 1$ bits. We compute the value modulo a prime instead.

::: example ex:fing-circuit-eleven (A circuit modulo 11)
Take the circuit of size $6$ with $g_1 = x$, $g_2 = y$, $g_3 = g_1 + g_2$, $g_4 = g_1 - g_2$, $g_5 = g_3 \cdot g_4$ and $g_6 = g_5 \cdot g_5$. It computes $(x^2 - y^2)^2$, of degree $4$. The degrees of the gates are $1, 1, 1, 1, 2, 4$, below the bounds $1, 2, 4, 8, 16, 32$. At the point $(3, 5)$ modulo $11$, the gates have the values $3, 5, 8, 9, 6, 3$. For example $g_4 = 3 - 5 = -2 \equiv 9$ and $g_5 = 8 \cdot 9 = 72 \equiv 6$. @fig:fing-circuit shows the circuit with these values.

The gate $g_5$ computes $(x + y)(x - y)$. The identity $(x + y)(x - y) = x^2 - y^2$ is true: at $(3, 5)$ both sides give $6$ modulo $11$, since $9 - 25 = -16 \equiv 6$. They agree at every point, because the difference of the two sides is the zero polynomial. A random point can never refute a true identity.

Now test the false identity $(x + y)^2 = x^2 + y^2$. The difference is $2xy$, of degree $2$. Over $\mathbb{F}_{11}$ it is $0$ exactly when $x = 0$ or $y = 0$. These are $11 + 11 - 1 = 21$ of the $121$ points. @thm:gmx-schwartz-zippel gives the bound $\frac{2}{11} = \frac{22}{121}$, so it is almost exact here.
:::

::: figure fig:fing-circuit {fig=d15-fing-circuit width=0.85}
The circuit of size $6$ for $(x^2 - y^2)^2$. The inputs $x$ and $y$ are at the bottom and the output gate is at the top. Each gate shows its operation, its name $g_k$ on the left, and its value at $(3, 5)$ modulo $11$ on the right: the values are $3, 5, 8, 9, 6, 3$. The top gate takes the product of $g_5$ with itself.
:::

## Many primes

The test needs a random prime of $t$ bits. We need a lower bound on the number $\pi(N)$ of the primes $p \le N$. T1 Elementary Number Theory proves sharper bounds in its Chapter 10. The bound below is weaker, but it fits in a few lines.

::: lemma lem:fing-many-primes (Primes up to a power of two) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
For every integer $t \ge 1$,
$$ \pi(2^t) \ge \frac{2^t - t - 1}{t} . $$
:::

::: proof
Let $k = 2^{t-1}$, so that $2k = 2^t$. Write the central binomial coefficient $\binom{2k}{k} = \frac{(2k)!}{k! \, k!}$ as a product of primes, by @thm:fundamental-theorem-arithmetic. A prime $p > 2k$ divides none of the factors of $(2k)!$, so it does not divide $\binom{2k}{k}$.

Fix a prime $p \le 2k$. For each $j \ge 1$, exactly $\lfloor n/p^j \rfloor$ of the numbers $1, \dots, n$ are multiples of $p^j$. A number $m \le n$ is counted once for each $j$ with $p^j \mid m$. So the exponent of $p$ in $n!$ is $\sum_{j \ge 1} \lfloor n/p^j \rfloor$. The exponent of $p$ in $\binom{2k}{k}$ is therefore
$$ e_p = \sum_{j \ge 1} \Bigl( \Bigl\lfloor \frac{2k}{p^j} \Bigr\rfloor
   - 2 \Bigl\lfloor \frac{k}{p^j} \Bigr\rfloor \Bigr) . $$
For each real $y$, the number $\lfloor 2y \rfloor - 2\lfloor y \rfloor$ is $0$ or $1$. The term for $j$ is $0$ when $p^j > 2k$. So $e_p$ is at most the number of $j \ge 1$ with $p^j \le 2k$, and $p^{e_p} \le 2k$.

Hence $\binom{2k}{k} \le (2k)^{\pi(2k)}$. By @prop:central-binomial-bounds, $\binom{2k}{k} \ge \frac{4^k}{2k + 1}$. With $2k = 2^t$ and $4^k = 2^{2^t}$ we get
$$ \frac{2^{2^t}}{2^t + 1} \le 2^{t \pi(2^t)} . $$
We take $\log_2$ of both sides and use $\log_2(2^t + 1) \le t + 1$. This gives $2^t - t - 1 \le t \, \pi(2^t)$.
:::

## The test

We recall the tool from D3 Chapter 10. Let $F$ be a field, and let $P \in F[x_1, \dots, x_k]$ be a nonzero polynomial of total degree $d$. Let $S \subseteq F$ be finite, and choose $a_1, \dots, a_k$ independently and uniformly from $S$. The lemma of Schwartz and Zippel (@thm:gmx-schwartz-zippel) says that $P(a_1, \dots, a_k) = 0$ with probability at most $d/|S|$. For a circuit we know $d \le 2^{s-1}$, so a set $S$ with $2^{s+1}$ elements gives the bound $\frac{1}{4}$. The values at such points can be huge, and a random prime keeps them small.

Let $C$ be a circuit of size $s$ in $k \le s$ variables. Put
$$ t = 2s + 6, \qquad M = 2^t, \qquad K = 2^{s+1} . $$
The test below checks whether a number is prime with the algorithm of Agrawal, Kayal and Saxena [@agrawal2004]. This algorithm is deterministic and runs in time polynomial in the number of bits.

::: algorithm alg:fing-circuit-test (Random test for a circuit)
1. choose $a_1, \dots, a_k$ independently and uniformly from $\{1, \dots, K\}$
2. repeat at most $4t$ times: choose $q$ uniformly from $\{1, \dots, M\}$; stop if $q$ is a prime with $q > K$
3. if no such $q$ was found, output "zero" and stop
4. compute the values of $g_1, \dots, g_s$ at $(a_1, \dots, a_k)$ modulo $q$, one gate after the other
5. output "not zero" if the value of $g_s$ is not $0$ modulo $q$, and "zero" otherwise
:::

Every number in the test has at most $t = 2s + 6$ bits. Line 2 runs the prime test at most $4t$ times, and line 4 does $s$ operations modulo $q$. So the test runs in time polynomial in $s$.

::: proposition prop:fing-circuit-test (Polynomial identity testing is in coRP) {lean="none: planned for Math3/D15/Ch04Fingerprints.lean, which is not written yet"}
Let $C$ be an arithmetic circuit of size $s \ge 1$. If $C$ computes the zero polynomial, then @alg:fing-circuit-test outputs "zero". If $C$ computes a nonzero polynomial, then it outputs "not zero" with probability greater than $\frac{1}{2}$.
:::

::: proof
Let $c = C(a_1, \dots, a_k)$, an integer. The value of $g_s$ modulo $q$ is $c \bmod q$.

If $C$ computes the zero polynomial, then $c = 0$. So the test outputs "zero" in line 3 or in line 5.

Let $C$ compute a nonzero polynomial $P$. The test errs only in one of three events.

$E_1$: line 2 finds no prime. Each try gives a prime in $(K, M]$ with probability $(\pi(M) - \pi(K))/M$. By @lem:fing-many-primes, $\pi(M) - \pi(K) \ge \frac{M - t - 1}{t} - K$. We show that this is at least $\frac{M}{2t}$, that is, $M \ge 2tK + 2(t + 1)$. Since $K \ge 4$, we have $2(t + 1) \le tK$, so it is enough that $3tK \le M$. This reads $3(2s + 6) 2^{s+1} \le 2^{2s+6}$, that is, $3(s + 3) \le 2^{s+4}$, which is true for all $s \ge 0$. So each try fails with probability at most $1 - \frac{1}{2t}$. The tries are independent, and $1 - y \le e^{-y}$, so
$$ \mathbb{P}(E_1) \le \Bigl(1 - \frac{1}{2t}\Bigr)^{4t} \le e^{-2} < 0.136 . $$

$E_2$: $c = 0$. The degree of $P$ is at most $2^{s-1}$, so @thm:gmx-schwartz-zippel over $\mathbb{Q}$ with $S = \{1, \dots, K\}$ gives $\mathbb{P}(E_2) \le 2^{s-1}/2^{s+1} = \frac{1}{4}$.

$E_3$: $c \ne 0$, line 2 finds $q$, and $q$ divides $c$. Fix $a$ with $c \ne 0$. By bound 2 above, $|c| \le K^{2^{s-1}}$. Let $r$ be the number of different primes larger than $K$ that divide $c$. Their product divides $c$, so $K^r < |c|$, and $r < 2^{s-1}$. The first try that succeeds gives a prime that is uniform on the primes in $(K, M]$, and the tries do not depend on $a$. So
$$ \mathbb{P}(E_3) \le \frac{2^{s-1}}{\pi(M) - \pi(K)} \le \frac{2^{s-1} \cdot 2t}{2^{2s+6}}
   = \frac{s + 3}{2^{s+6}} \le \frac{1}{32} . $$

The last step uses $s + 3 \le 2^{s+1}$. By the union bound (@thm:union-bound), the test errs with probability at most $0.136 + 0.25 + 0.032 < 0.42$.
:::

The error is one-sided, as in Freivalds' test. The answer "not zero" is always right, since it shows a point and a prime at which $P$ is not $0$. Only the answer "zero" can be wrong. In the language of D14 Computational Complexity, Chapter 5, the problem is in the class coRP. Runs of the test are independent, so $j$ runs that all say "zero" leave an error below $0.42^j$.

```go file=examples/D15/fingerprint/fingerprint.go region=circuit
// EvalMod returns the values of all gates of the circuit at the point x, modulo p. The last gate is the output.
func EvalMod(c []Gate, x []int64, p int64) []int64 {
    v := make([]int64, len(c))
    for k, g := range c {
        switch g.Op {
        case 'x':
            v[k] = ((x[g.Var] % p) + p) % p
        case 'c':
            v[k] = ((g.Const % p) + p) % p
        case '+':
            v[k] = (v[g.L] + v[g.R]) % p
        case '-':
            v[k] = (v[g.L] - v[g.R] + p) % p
        case '*':
            v[k] = v[g.L] * v[g.R] % p
        }
    }
    return v
}
```

::: pitfall pit:fing-small-field (A field that is too small)
@thm:gmx-schwartz-zippel needs a set $S$ larger than the degree. A circuit of size $s$ can have degree $2^{s-1}$. So a fixed small field such as $\mathbb{F}_{11}$ does not work: the circuit $x, x^2, x^4, x^8, x^{10}, x^{11}, x^{11} - x$ has $7$ gates, and its value is $0$ at all points of $\mathbb{F}_{11}$. This is why the test takes its numbers from $\{1, \dots, 2^{s+1}\}$ and its prime from about $2^{2s+6}$ numbers.
:::

::: example ex:fing-circuit-run (The test on the circuit of the pitfall)
The circuit of @pit:fing-small-field computes $P = x^{11} - x$, which is not the zero polynomial over $\mathbb{Q}$. Its size is $s = 7$, so $t = 20$, $M = 2^{20}$ and $K = 2^8 = 256$.

Say line 1 gives $a = 2$ and line 2 gives the prime $q = 1009$. Line 4 computes the gates modulo $1009$: $2, 4, 16, 256$, then $256 \cdot 4 = 1024 \equiv 15$, then $15 \cdot 2 = 30$, and last $30 - 2 = 28$. So the test outputs "not zero". As a check, $2^{11} - 2 = 2046 = 2 \cdot 1009 + 28$.

We now bound the three events of the proof for this circuit. There are $\pi(2^{20}) - \pi(256) = 82025 - 54 = 81971$ primes in $(256, 2^{20}]$, which we counted with a sieve. So one try in line 2 finds a prime with probability about $0.078$, and all $80$ tries fail with probability about $0.0015$. The value $a^{11} - a$ is $0$ for $a \in \{1, \dots, 256\}$ only at $a = 1$, so $\mathbb{P}(E_2) = \frac{1}{256}$. For $a \ge 2$ we have $0 < a^{11} - a < 256^{11}$, so at most $10$ primes above $256$ divide it, and $\mathbb{P}(E_3) \le 10/81971 < 1.3 \cdot 10^{-4}$. The bounds of the proof, $0.136$ and $\frac{1}{4}$ and $\frac{1}{32}$, hold for all circuits of size $7$, and this circuit is far from the worst.
:::

::: check chk:fing-pit

1. How many gates does a circuit need for $(x + y)^{1024}$ by repeated squaring? Compare the degree with the bound $2^{s-1}$.
2. For a circuit of size $s = 10$, give $t$, $K$ and the number of tries in line 2 of @alg:fing-circuit-test.
3. The test says "not zero". Can this answer be wrong?
:::
