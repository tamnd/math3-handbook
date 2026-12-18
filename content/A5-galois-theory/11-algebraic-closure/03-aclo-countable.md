---
title: Countable algebraic numbers and Liouville's theorem
---

Is every complex number algebraic? Cantor answered in 1874 by counting: the algebraic numbers can be listed, and the real numbers cannot. Thirty years earlier Liouville had found explicit numbers that are not algebraic, by showing that fractions approach them too fast. This section gives both arguments.

## Counting the algebraic numbers

::: definition def:aclo-transcendental (Transcendental number)
A complex number is a **transcendental number** when it is not algebraic over $\mathbb{Q}$, that is, when it is a root of no nonzero polynomial with rational coefficients.
:::

This is the case $K = \mathbb{Q}$, $L = \mathbb{C}$ of a [[transcendental-element|transcendental element]] (@def:fext-algebraic). The complex transcendental numbers form the set $\mathbb{C} \setminus \overline{\mathbb{Q}}$.

::: proposition prop:aclo-countable (The algebraic numbers are countable)
The field $\overline{\mathbb{Q}}$ is countable. So the set of real transcendental numbers is uncountable, and in particular it is not empty.
:::

::: proof
Clearing denominators, every algebraic number is a root of a nonzero polynomial with integer coefficients. The set $\mathbb{Z}[x]$ is countable (@ex:card-polynomials). A nonzero polynomial of degree $n$ has at most $n$ roots in $\mathbb{C}$. So $\overline{\mathbb{Q}}$ is a union of countably many finite sets, and it is countable by @prop:card-countable-union.

The set $\mathbb{R}$ is uncountable (@ex:card-reals-uncountable), and it is the union of $\mathbb{R} \cap \overline{\mathbb{Q}}$ and the real transcendental numbers. If both were countable, then $\mathbb{R}$ would be countable. So the real transcendental numbers form an uncountable set.
:::

The proof is a proof of existence. It does not name a single transcendental number. It can be made into a construction. The height of an integer polynomial is the largest absolute value of a coefficient. List the real algebraic numbers by the heights of their polynomials, and then build a real number that differs from the $k$-th number in the $k$-th decimal digit, as in Cantor's diagonal argument (@thm:cantor-diagonal). The list is effective, by the following algorithm.

::: algorithm alg:aclo-enumerate (List the real algebraic numbers)
1. for $h = 1, 2, 3, \dots$:
2. | for each polynomial $f$ with integer coefficients, degree between 1 and $h$, and every coefficient in $\{-h, \dots, h\}$:
3. | | find the real roots of $f$, by bisection between the roots of $f'$
4. | output the real roots found at stage $h$ that were not output before, in increasing order
:::

Every real algebraic number is a root of some integer polynomial, which appears at a stage $h$ at least its degree and its largest coefficient. Each stage is finite. Stage 1 outputs $-1, 0, 1$. Stage 2 adds 28 numbers, such as $\pm 1/2$, $\pm \sqrt 2$ and the golden ratio $(1 + \sqrt 5)/2$. The package `transcend` runs the stages with `AlgebraicPoints`.

```go file=examples/A5/transcend/transcend.go region=enumerate
// Polys returns the integer polynomials of degree 1 to d and height at most
// h whose leading coefficient is positive. A polynomial and its negative
// have the same roots, so this list has all the roots.
func Polys(d, h int) []Poly {
    var out []Poly
    for deg := 1; deg <= d; deg++ {
        f := make(Poly, deg+1)
        var fill func(i int)
        fill = func(i int) {
            if i == deg {
                for a := 1; a <= h; a++ {
                    f[deg] = a
                    out = append(out, append(Poly(nil), f...))
                }
                return
            }
            for a := -h; a <= h; a++ {
                f[i] = a
                fill(i + 1)
            }
        }
        fill(0)
    }
    return out
}

// RealRoots returns the real roots of f, each once and in increasing
// order. The roots of the derivative cut the line into intervals on which
// f is monotone, and each interval where f changes sign holds one root,
// found by bisection.
func RealRoots(f Poly) []float64 {
    c := make([]float64, f.Degree()+1)
    for i := range c {
        c[i] = float64(f[i])
    }
    return realRoots(c)
}

// AlgebraicPoints returns the distinct real roots of the polynomials of
// degree at most d and height at most h, in increasing order. These are the
// real roots of the integer polynomials of degree at most d and height at most h.
func AlgebraicPoints(d, h int) []float64 {
    var all []float64
    for _, f := range Polys(d, h) {
        all = append(all, RealRoots(f)...)
    }
    return dedup(all)
}
```

The counts grow fast. The polynomials of degree at most 2 with coefficients in $\{-1, 0, 1\}$ have 7 distinct real roots, $0$, $\pm 1$, $\pm\varphi$ and $\pm 1/\varphi$ with $\varphi = (1 + \sqrt 5)/2$. With degree at most 3 and coefficients in $\{-2, \dots, 2\}$ there are 187, the points of @fig:aclo-opening.

@fig:aclo-diagonal runs the diagonal construction on the first eight numbers of the list between 0 and 1.

::: figure fig:aclo-diagonal {fig=a5-aclo-diagonal width=0.95}
The first eight algebraic numbers between 0 and 1 in the order of @alg:aclo-enumerate, with their first eight decimal digits. The diagonal digits are boxed. The number below the line replaces each diagonal digit $a$ by $a + 1$ when $a \leq 7$ and by 1 when $a \geq 8$. So it differs from the $k$-th number in the $k$-th digit, and it has no digit 0 or 9. Run along the whole list, the construction gives a number between 0 and 1 that is in no place of the list, so it is transcendental.
:::

## Liouville's theorem

An irrational number $\alpha$ can be approximated by fractions $p/q$ as closely as we like. The question is how close a fraction with denominator $q$ can come. For $\sqrt 2$ the answer is "not closer than about $0.34/q^2$, and provably not closer than $0.26/q^2$". The reason is algebraic: $p^2 - 2q^2$ is a nonzero integer, so it is at least 1 in absolute value.

::: example ex:aclo-sqrt2 (How well fractions approach the square root of 2)
Let $p/q$ be a fraction with $|\sqrt 2 - p/q| < 1$. Then
$$ \Big|\sqrt 2 - \frac pq\Big| = \frac{|2q^2 - p^2|}{q^2\,|\sqrt 2 + p/q|} \geq \frac{1}{q^2(2\sqrt 2 + 1)} \approx \frac{0.261}{q^2} . $$
The best fractions are the convergents $1/1$, $3/2$, $7/5$, $17/12$, $41/29$, $99/70$ of the continued fraction of $\sqrt 2$. The values of $q^2|\sqrt 2 - p/q|$ for them are $0.414$, $0.343$, $0.355$, $0.353$, $0.3536$ and $0.3535$. They tend to $1/(2\sqrt 2) \approx 0.3536$, and the least of them, $6 - 4\sqrt 2 \approx 0.343$ at $q = 2$, is above the bound $0.261$.
:::

Liouville saw that the same argument works for every algebraic number, with $q^2$ replaced by $q^d$ for an algebraic number of degree $d$.

::: theorem thm:aclo-liouville (Liouville's theorem)
Let $\alpha$ be a real algebraic number of degree $d \geq 1$. Then there is a constant $c > 0$ such that
$$ \Big|\alpha - \frac pq\Big| \geq \frac{c}{q^d} $$
for all integers $p$ and $q \geq 1$ with $p/q \neq \alpha$.
:::

::: proof
Let $f \in \mathbb{Z}[x]$ be the minimal polynomial of $\alpha$ multiplied by a common denominator of its coefficients. It has degree $d$ and it is irreducible over $\mathbb{Q}$. Its only rational root is $\alpha$ when $d = 1$, and it has no rational root when $d \geq 2$.

Let $M$ be the largest value of $|f'|$ on the interval $[\alpha - 1, \alpha + 1]$. It is positive, since $f'$ is a nonzero polynomial. Let $c = \min(1, 1/M)$, and let $p/q \neq \alpha$ with $q \geq 1$.

If $|\alpha - p/q| \geq 1$, then $|\alpha - p/q| \geq 1 \geq c/q^d$. Otherwise $p/q$ lies in the interval. Then $f(p/q) \neq 0$, and $q^d f(p/q)$ is an integer, since each term $a_i p^i q^{d-i}$ is. So $|f(p/q)| \geq 1/q^d$. By the mean value theorem there is a $\xi$ between $\alpha$ and $p/q$ with
$$ \frac{1}{q^d} \leq |f(p/q)| = |f(p/q) - f(\alpha)| = |f'(\xi)|\,\Big|\frac pq - \alpha\Big| \leq M\,\Big|\alpha - \frac pq\Big| . $$
So $|\alpha - p/q| \geq 1/(Mq^d) \geq c/q^d$.
:::

For $\alpha = \sqrt 2$ the proof uses $f = x^2 - 2$ and $M = 2(\sqrt 2 + 1)$, so $c = 1/(2\sqrt 2 + 2) \approx 0.207$. The direct argument of @ex:aclo-sqrt2 gives the better constant $0.261$. The theorem does not try to find the best constant. What matters is the exponent $d$.

## Liouville numbers

::: definition def:aclo-liouville (Liouville number)
A real number $x$ is a **Liouville number** when for every $n \geq 1$ there are integers $p$ and $q \geq 2$ with
$$ 0 < \Big|x - \frac pq\Big| < \frac{1}{q^n} . $$
:::

::: corollary cor:aclo-liouville-transcendental (Liouville numbers are transcendental)
Every Liouville number is transcendental.
:::

::: proof
Suppose that $x$ is a Liouville number and algebraic of degree $d$. Let $c$ be the constant of @thm:aclo-liouville, and choose $n > d$ with $2^{n-d} > 1/c$. Take $p$ and $q \geq 2$ with $0 < |x - p/q| < 1/q^n$. Then $p/q \neq x$, and
$$ \frac{c}{q^d} \leq \Big|x - \frac pq\Big| < \frac{1}{q^n} = \frac{1}{q^d\,q^{n-d}} \leq \frac{1}{q^d\,2^{n-d}} < \frac{c}{q^d} . $$
This is a contradiction.
:::

::: example ex:aclo-liouville-constant (Liouville's number)
Let
$$ L = \sum_{k=1}^{\infty} 10^{-k!} = 0.110001000000000000000001000\dots $$
with a digit 1 in the places $1, 2, 6, 24, 120, \dots$ and 0 elsewhere. Let $p_n/q_n$ be the partial sum up to $k = n$, so $q_n = 10^{n!}$. For $n = 3$ this is $p_3/q_3 = 110001/10^6$. The rest of the series starts at the place $(n + 1)!$, so
$$ 0 < L - \frac{p_n}{q_n} < 2 \cdot 10^{-(n+1)!} = \frac{2}{q_n^{\,n+1}} . $$
Given $m$, take $n \geq m$. Since $q_n \geq 10$, we get $2/q_n^{n+1} < 1/q_n^n \leq 1/q_n^m$. So $L$ is a Liouville number, and it is transcendental by @cor:aclo-liouville-transcendental.
:::

The size of the error is easy to read off. The number $q_n^d\,|L - p_n/q_n|$ is about $10^{d \cdot n! - (n+1)!}$. For $n = 3$ the exponents are $-12$, $-6$ and $0$ for $d = 2, 3, 4$. So $q_3^3|L - p_3/q_3| \approx 10^{-6}$, and as $n$ grows, $q_n^3|L - p_n/q_n|$ tends to 0. So it falls below the constant $c$ of any cubic irrational. For each $d$ the exponent tends to $-\infty$ as $n$ grows, which is why no degree $d$ is possible (@fig:aclo-liouville).

::: algorithm alg:aclo-liouville (Partial sums of Liouville's number and their errors)
1. $q \gets 10^{n!}$, and $p \gets \sum_{k=1}^{n} 10^{n! - k!}$, so that $p/q = \sum_{k=1}^{n} 10^{-k!}$
2. return $p$, $q$ and the exponent $d \cdot n! - (n+1)!$, the logarithm to base 10 of $q^d|L - p/q|$ up to a factor less than 2
:::

```go file=examples/A5/transcend/transcend.go region=liouville
// LiouvillePartial returns p and q = 10^(n!) with p/q the sum of 10^(-k!)
// for k = 1 to n, the n-th partial sum of Liouville's number.
func LiouvillePartial(n int) (p, q *big.Int) {
    ten := big.NewInt(10)
    q = new(big.Int).Exp(ten, big.NewInt(int64(factorial(n))), nil)
    p = new(big.Int)
    for k := 1; k <= n; k++ {
        e := factorial(n) - factorial(k)
        p.Add(p, new(big.Int).Exp(ten, big.NewInt(int64(e)), nil))
    }
    return p, q
}

// LogScaledError returns log10 of q^d |x - p/q| for the n-th partial sum
// p/q of Liouville's number x. The tail x - p/q is the sum of 10^(-k!) for
// k > n; the terms after the first change the logarithm by less than
// 10^(-(n+2)! + (n+1)!), so the first term gives the value.
func LogScaledError(n, d int) float64 {
    return float64(d*factorial(n) - factorial(n+1))
}
```

::: figure fig:aclo-liouville {fig=a5-aclo-liouville width=0.9}
The partial sums $p_n/q_n$ of Liouville's number for $n = 1, \dots, 4$. The horizontal axis is $\log_{10} q_n = n!$, and the vertical axis is $-\log_{10}|L - p_n/q_n|$, which is about $(n+1)!$. The lines of slope $d = 2, 3, 4$, shifted down by $\log_{10}$ of the constant $c$, are the limits that Liouville's theorem allows for an algebraic number of degree $d$. The height $(n+1)! - d \cdot n!$ of a point above the line of slope $d$ tends to infinity, and the point for $n = 4$ lies above all three lines.
:::

::: pitfall pit:aclo-not-liouville (Most transcendental numbers are not Liouville numbers)
Liouville's theorem gives a test that proves transcendence for few numbers. The Liouville numbers are uncountable, but they have length zero on the real line, while the transcendental numbers fill almost all of it. The numbers $e$ and $\pi$ are not Liouville numbers, and their transcendence needs other methods.
:::

## The numbers e and pi

Hermite proved in 1873 that $e$ is transcendental [@hermite1873], and Lindemann proved in 1882 that $\pi$ is [@lindemann1882]. Both proofs use integrals of polynomials times $e^{-x}$. We state the results without proof. S16 used the second to show that the circle cannot be squared (@thm:cns-lindemann).

::: proposition prop:aclo-hermite-lindemann (Hermite and Lindemann) {lean="none: the proofs of Hermite and Lindemann are quoted for their consequences, and they need analysis beyond this volume"}
The numbers $e$ and $\pi$ are transcendental. More generally, if $\alpha \neq 0$ is algebraic, then $e^\alpha$ is transcendental.
:::

The second sentence gives the first: take $\alpha = 1$. For $\pi$, take $\alpha = i\pi$: then $e^{i\pi} = -1$ is algebraic, so $i\pi$ is not algebraic, and neither is $\pi$, since $i$ is algebraic. The same statement shows that $\ln 2$ is transcendental, since $e^{\ln 2} = 2$, and that $\sin 1$ is, by @exr:aclo-sin-one.

::: check chk:aclo-countable
1. Which numbers does stage 2 of @alg:aclo-enumerate output between 0 and 1? For each, give a polynomial of degree at most 2 with coefficients in $\{-2, \dots, 2\}$ that has it as a root.
2. Find the constant $c$ of the proof of @thm:aclo-liouville for $\alpha = 1/2$, and check the inequality for $p/q = 1/3$.
3. Write the first 30 digits of $L$, and compute the exponent $d \cdot n! - (n+1)!$ for $n = 4$ and $d = 4, 5$.
:::
