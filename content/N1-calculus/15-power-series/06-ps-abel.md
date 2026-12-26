---
title: Abel's theorem
---

The series $L(x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \cdots$ of @eq:ps-log-series has the radius 1, and at $x = 1$ it is the alternating harmonic series $1 - \frac12 + \frac13 - \cdots$, which converges by @thm:alternating-series-test. Inside $(-1, 1)$ the sum is $\ln(1 + x)$ (Chapter 16), which tends to $\ln 2$ as $x \to 1$. Is the sum at $x = 1$ equal to $\ln 2$? @thm:ps-uniform cannot decide, but Abel's theorem can: if the series converges at an end point, its sum there is the limit from inside.

::: theorem thm:abel (Abel's theorem)
Let $\sum_{n=0}^\infty c_n$ converge with the sum $s$. Then $\sum c_n x^n$ converges for $|x| < 1$, and its sum $f$ satisfies
$$ \lim_{x \to 1^-} f(x) = s . $$
:::

::: proof
The series converges at $x = 1$, so it converges absolutely for $|x| < 1$ by @lem:ps-domination. Let $s_n = c_0 + \dots + c_n$, and put $s_{-1} = 0$, so that $c_n = s_n - s_{n-1}$ for $n \ge 0$.

First we sum by parts. For $|x| < 1$ and $N \ge 1$,
$$ \sum_{n=0}^N c_n x^n = \sum_{n=0}^N s_n x^n - x \sum_{n=0}^{N-1} s_n x^n = (1 - x) \sum_{n=0}^{N-1} s_n x^n + s_N x^N . $$
The sequence $(s_n)$ converges, so it is bounded, $|s_n| \le B$. So $\sum s_n x^n$ converges absolutely by comparison with $\sum B |x|^n$, and $s_N x^N \to 0$. Let $N \to \infty$:
$$ f(x) = (1 - x) \sum_{n=0}^\infty s_n x^n . $$
Since $(1 - x) \sum_{n=0}^\infty x^n = 1$, we can write $s = (1 - x) \sum s x^n$ and subtract:
$$ f(x) - s = (1 - x) \sum_{n=0}^\infty (s_n - s) x^n . $$ {#eq:ps-abel-identity}
Let $\varepsilon > 0$. Choose $N$ with $|s_n - s| < \varepsilon/2$ for $n > N$, and put $C = \sum_{n=0}^N |s_n - s|$. For $0 < x < 1$, split the series at $N$:
$$ |f(x) - s| \le (1 - x) C + (1 - x) \sum_{n > N} \frac{\varepsilon}{2} x^n \le (1 - x) C + \frac{\varepsilon}{2} , $$
because $(1 - x) \sum_{n > N} x^n \le (1 - x) \sum_{n \ge 0} x^n = 1$. Put $\delta = \varepsilon/(2C + 1)$. For $1 - \delta < x < 1$ we get $(1 - x) C < \varepsilon/2$, so $|f(x) - s| < \varepsilon$. This is the one-sided limit of @def:one-sided-limit.
:::

::: lean thm:abel
:::

With $x/R$ or $-x/R$ in place of $x$, the theorem holds at both ends of any radius $R$: the sum is continuous on the interval of convergence, end points included.

::: example ex:ps-log2-leibniz (Two classical sums)
1. The series $L(1) = \sum (-1)^{n+1}/n$ converges. By @thm:abel and the continuity of $\ln$ (Chapter 16),
$$ 1 - \frac12 + \frac13 - \frac14 + \cdots = \lim_{x \to 1^-} \ln(1 + x) = \ln 2 . $$
2. The series $A(1) = \sum (-1)^n/(2n + 1)$ of @eq:ps-arctan-series converges by @thm:alternating-series-test. By @thm:abel and $\arctan 1 = \pi/4$ (Chapter 16),
$$ 1 - \frac13 + \frac15 - \frac17 + \cdots = \frac{\pi}{4} . $$
:::

::: example ex:ps-abel-converse (The converse fails)
The series $\sum (-1)^n x^n$ has the sum $1/(1 + x) \to \frac12$ as $x \to 1^-$. At $x = 1$ it is $1 - 1 + 1 - \cdots$, which diverges. @fig:ps-abel compares this with the convergent case.
:::

::: figure fig:ps-abel {fig=n1-abel-limit width=1}
Two sums as $x \to 1^-$. (a) $L(x) = \ln(1 + x)$ tends to $\ln 2$, and the partial sums $s_1, \dots, s_8$ of $1 - \frac12 + \frac13 - \cdots$, right of $x = 1$, close in on the same value. (b) $1/(1 + x)$ tends to $\frac12$, but the partial sums of $1 - 1 + 1 - \cdots$ jump between 1 and 0 and have no limit.
:::

Alfred Tauber proved in 1897 that the converse holds if $n c_n \to 0$ [@tauber1897], see @exr:ps-tauber.

### Fast series for $\pi$

The series of @ex:ps-log2-leibniz for $\pi/4$ is slow: six correct digits need about half a million terms. For small $x$ the terms of $A(x)$ shrink by the factor $x^2$, as @fig:ps-arctan shows. So we write $\pi/4$ with values of $A$ at small points, by Machin's formula, which Chapter 16 proves:
$$ \frac{\pi}{4} = 4 \arctan \frac15 - \arctan \frac{1}{239} . $$ {#eq:ps-machin}

::: figure fig:ps-arctan {fig=n1-arctan-series width=1}
The partial sums of $x - x^3/3 + x^5/5 - \cdots$ of degree 1, 3, 9 and 21, and the sum $A(x) = \arctan x$. At $x = \frac15$ all of them agree with $A$ to the eye. At $x = 1$ they approach $\pi/4$ slowly, and for $|x| > 1$ they swing away from the function.
:::

With $\arctan(1/m) = \sum_{k \ge 0} (-1)^k / \bigl((2k + 1) m^{2k+1}\bigr)$, each term for $m = 5$ is about $25$ times smaller than the one before, and for $m = 239$ about $57000$ times. A computer works with integers: it multiplies everything by $S = 10^{n + g}$, where $n$ is the count of digits and $g$ is the count of guard digits. It rounds each term down.

::: algorithm alg:machin (Digits of $\pi$ by Machin's formula)
1. given the number $n$ of digits, set $g = 10$ and $S = 10^{n + g}$
2. for $m = 5$ and for $m = 239$
3. | set $t = \lfloor S/m \rfloor$, $a_m = 0$ and $k = 0$
4. | while $t > 0$
5. | | add $(-1)^k \lfloor t/(2k + 1) \rfloor$ to $a_m$
6. | | set $t = \lfloor t/m^2 \rfloor$ and $k = k + 1$
7. | set $K_m = k$
8. set $P = 16 a_5 - 4 a_{239}$ and $E = 16(K_5 + 1) + 4(K_{239} + 1)$
9. if $\lfloor (P - E)/10^g \rfloor = \lfloor (P + E)/10^g \rfloor$, return this integer; otherwise run again with a larger $g$
:::

::: lean alg:machin
:::

::: proposition prop:ps-machin-correct (The digits are correct)
If @alg:machin returns an integer $D$, then $D = \lfloor 10^n \pi \rfloor$, so $D$ is 3 followed by the first $n$ decimal digits of $\pi$.
:::

::: proof
For integers $u \ge 0$ and $b, c \ge 1$, $\lfloor \lfloor u/b \rfloor / c \rfloor = \lfloor u/(bc) \rfloor$. So in the loop $t = \lfloor S/m^{2k+1} \rfloor$, and the number added in step 5 is $\lfloor S/((2k + 1) m^{2k+1}) \rfloor$, the exact term $S/((2k + 1) m^{2k+1})$ of $S \arctan(1/m)$ rounded down, with an error in $[0, 1)$. The loop stops when $t = 0$, that is when $S/m^{2k+1} < 1$ for $k = K_m$. The terms of the series alternate and decrease, so by @eq:ser-alternating-bound the tail from the term $K_m$ on is less than the term $K_m$ itself, which is less than 1. Together, $|a_m - S \arctan(1/m)| < K_m + 1$. By @eq:ps-machin, $S\pi = 16 S \arctan \frac15 - 4 S \arctan \frac{1}{239}$, so $|P - S\pi| < E$. Divide by $10^g$: the number $10^n \pi$ lies strictly between $(P - E)/10^g$ and $(P + E)/10^g$. So $\lfloor 10^n \pi \rfloor$ lies between the two equal integer parts of step 9.
:::

::: lean prop:ps-machin-correct
:::

The Go function `ArctanInv` is the loop of steps 3 to 6 with integers of `math/big`.

```go file=examples/N1/machin/machin.go region=arctan
m2 := big.NewInt(m * m)
t := new(big.Int).Quo(scale, big.NewInt(m)) // t = floor(S/m)
a = new(big.Int)
term := new(big.Int)
for k = 0; t.Sign() > 0; k++ {
    term.Quo(t, big.NewInt(2*k+1)) // floor(S/((2k+1) m^(2k+1)))
    if k%2 == 0 {
        a.Add(a, term)
    } else {
        a.Sub(a, term)
    }
    t.Quo(t, m2) // t = floor(S/m^(2k+3))
}
```

For $n = 1000$ the program uses $K_5 = 722$ and $K_{239} = 212$ terms, so $E = 12420$, and $|P/S - \pi| < 1.25 \times 10^{-1006}$. Step 9 succeeds with $g = 10$. The example `ExamplePi` prints the counts, the bound, and the first and last 50 digits:

```text
terms: 722 212 bound: 12420
first: 3.14159265358979323846264338327950288419716939937510
last:  18577805321712268066130019278766111959092164201989
```

The test checks the first 50 digits, the six nines from the 762nd decimal digit, and that 1100 digits extend the 1000.

::: pitfall pit:ps-abel-converse
Abel's theorem needs the convergence of $\sum c_n$ as a hypothesis. A limit of $f(x)$ as $x \to 1^-$ does not prove it, as @ex:ps-abel-converse shows.
:::

::: check chk:ps-abel
1. For $\sum_{n=0}^\infty x^n$, which hypothesis of @thm:abel fails at $x = 1$? What does the sum do as $x \to 1^-$?
2. Find $\lim_{x \to 1^-} \sum_{n=0}^\infty (-1)^n x^{2n}$. Does $\sum (-1)^n$ converge?
3. How many terms of the series for $\arctan \frac15$ does @alg:machin use for $n = 100$ digits? Use $S/5^{2k+1} < 1$ with $S = 10^{110}$.
:::
