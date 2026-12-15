---
title: The Solovay-Strassen test
---

Euler's criterion (@thm:qres-euler-criterion) gives a finer test than Fermat's theorem. For an odd prime $n$ and $\gcd(a, n) = 1$,
$$
a^{(n-1)/2} \equiv \left(\frac{a}{n}\right) \pmod n .
$$
For a composite odd $n$ the right side still makes sense as a Jacobi symbol (@def:rcp-jacobi), and @alg:rcp-jacobi computes it by reciprocity, without the factors of $n$. Call a unit $a$ an Euler liar for $n$ if the congruence holds. The **Solovay-Strassen test** of 1977 picks random bases $a$ and answers "composite" as soon as $\gcd(a, n) > 1$ or the congruence fails [@solovay1977].

```go file=examples/T1/primality/primality.go region=solovay
// Euler reports whether the odd n >= 3 passes the Solovay-Strassen test to
// the base a, that is, whether a^((n-1)/2) ≡ (a/n) (mod n) with the Jacobi
// symbol (a/n), and (a/n) is not 0.
func Euler(n, a uint64) bool {
    j := qres.Jacobi(a, n)
    x := modarith.PowMod(a, (n-1)/2, n)
    return (j == 1 && x == 1) || (j == -1 && x == n-1)
}
```

The square of the congruence is $a^{n-1} \equiv 1$, so each Euler liar is a Fermat liar. The gain is that no composite number lies for every base.

::: proposition prop:prt-solovay (Euler liars are at most half)
Let $n$ be an odd composite number. Then at most $\varphi(n)/2$ of the units modulo $n$ are Euler liars.
:::

::: proof
First suppose that some unit $b$ is not an Euler liar. If $a$ is a liar, then $(ab)^{(n-1)/2} \equiv \left(\frac{a}{n}\right) b^{(n-1)/2}$ and $\left(\frac{ab}{n}\right) = \left(\frac{a}{n}\right)\left(\frac{b}{n}\right)$, by @prop:rcp-jacobi-rules. Since $\left(\frac{a}{n}\right) = \pm 1$, the product $ab$ is not a liar. So $a \mapsto ab$ maps the liars one to one into the other units, and the liars are at most half of the units.

It remains to find $b$. Suppose first that $p^e$ exactly divides $n$ with $e \geq 2$. By @thm:ord-which-n there is a primitive root $g$ modulo $p^e$, of order $p^{e-1}(p - 1)$. By @thm:zn-crt-map there is $b$ with $b \equiv g \pmod{p^e}$ and $b \equiv 1 \pmod{n/p^e}$. If $b$ were a liar, then $b^{n-1} \equiv 1 \pmod n$, so $p^{e-1}(p - 1) \mid n - 1$ and $p \mid n - 1$, which is false.

Otherwise $n$ is squarefree, and $n = pm$ with a prime $p$ and $m \geq 3$ coprime to $p$. Let $c$ be a quadratic nonresidue modulo $p$, and choose $b \equiv c \pmod p$ and $b \equiv 1 \pmod m$. Then $\left(\frac{b}{n}\right) = \left(\frac{c}{p}\right)\left(\frac{1}{m}\right) = -1$. If $b$ were a liar, then $b^{(n-1)/2} \equiv -1 \pmod m$. But $b \equiv 1 \pmod m$ gives $b^{(n-1)/2} \equiv 1 \pmod m$, and $1 \not\equiv -1$ since $m \geq 3$.
:::

So for a composite $n$ each round answers "probably prime" with probability at most $1/2$, and $t$ independent rounds with probability at most $2^{-t}$. For 561, 320 units are Fermat liars but only 80 are Euler liars. The base 2 is one of them, since $2^{280} \equiv 1$ and $\left(\frac{2}{561}\right) = 1$ because $561 \equiv 1 \pmod 8$. The test of the next section needs no Jacobi symbol and lies less often.

::: check chk:prt-solovay
1. Show that 5 is not an Euler liar for 561, given $5^{280} \equiv 67 \pmod{561}$.
2. Show that $1$ and $n - 1$ are Euler liars for every odd $n \equiv 1 \pmod 4$.
3. Why must the test reject a base with $\left(\frac{a}{n}\right) = 0$, even if $a^{(n-1)/2} \equiv 0 \pmod n$? Try $n = 9$ and $a = 3$.
:::
