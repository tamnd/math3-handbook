---
title: Three numbers and their primes
---

Let $\operatorname{rad}(n)$ be the product of the different primes that divide $n$. For $3 + 125 = 128$ we have $\operatorname{rad}(abc) = 2 \cdot 3 \cdot 5 = 30$, much less than $c$. For $2 + 3^{10} \cdot 109 = 23^5 = 6436343$ it is $2 \cdot 3 \cdot 23 \cdot 109 = 15042$, and $c = \operatorname{rad}(abc)^{1.6299\ldots}$. Such triples are rare. Among the $151896$ equations $a + b = c$ with coprime $1 \leq a \leq b$ and $c < 1000$, only $31$ have $\operatorname{rad}(abc) < c$ (@fig:dsun-abc).

::: figure fig:dsun-abc {fig=t8-dsun-abc width=0.85}
Triples $a + b = c$ of coprime positive integers with $c < 1000$, at the point $(\log\operatorname{rad}(abc), \log c)$, thinned out below the line. The highest quotient $\log c/\log\operatorname{rad}(abc)$ is $1.4266$, at $3 + 125 = 128$.
:::

## The conjecture

Masser and Oesterlé asked in 1985 if the radical controls $c$. The **abc conjecture** says: for every $\varepsilon > 0$ there is a number $K_\varepsilon$ such that all coprime positive integers with $a + b = c$ satisfy
$$ c < K_\varepsilon\operatorname{rad}(abc)^{1+\varepsilon} . $$ {#eq:dsun-abc}
Apart from one disputed proof, it is open in the refereed literature that we know (2026-12-25). The notes say what is claimed. It is false for $\varepsilon = 0$: $a = 1$, $c = 9^{2^k}$ and $b = c - 1$ have $2^{k+3} \mid b$, so $\operatorname{rad}(abc) \leq 3b/2^{k+2} < 3c/2^{k+2}$.

## The theorem for polynomials

For polynomials the analogue is a theorem, with the degree in place of $\log$. For $f \neq 0$ in $k[t]$ let $\operatorname{rad}(f)$ be the product of its different monic irreducible factors. Over an algebraic closure its degree is the number of different zeros of $f$.

::: theorem thm:dsun-mason-stothers (Mason and Stothers) {lean="none: Mathlib has it for a + b + c = 0 as the theorem Polynomial.abc; the tie is not made yet"}
Let $k$ be a field of characteristic $0$, and let $a, b, c \in k[t]$ be nonzero, coprime and not all constant, with $a + b = c$. Then
$$ \max(\deg a, \deg b, \deg c) \leq \deg\operatorname{rad}(abc) - 1 . $$
:::

::: proof
Let $W = ab' - a'b$. Since $c = a + b$, also $W = ac' - a'c = cb' - c'b$. Suppose that $W = 0$. Then $a$ divides $a'b$, and $a$ and $b$ are coprime, so $a$ divides $a'$, which has a smaller degree. So $a' = 0$, and in the same way $b' = 0$. In characteristic $0$ all three are then constant, against the hypothesis. So $W \neq 0$.

If $\pi^e$ with $e \geq 1$ is the exact power of an irreducible $\pi$ in $a$, then $\pi^{e-1}$ divides $a$ and $a'$, so it divides $W$. The same holds for $b$ and $c$. As $a$, $b$, $c$ are pairwise coprime, $abc/\operatorname{rad}(abc)$ divides $W$. Its degree is at most $\deg W \leq \deg a + \deg b - 1$, so $\deg c \leq \deg\operatorname{rad}(abc) - 1$. The other two expressions for $W$ give the same bound for $\deg b$ and $\deg a$.
:::

This is the **Mason-Stothers theorem** [@stothers1981; @mason1984]. It is sharp: $t^2 + (1 - t^2) = 1$ has $\operatorname{rad}(abc) = t(t^2 - 1)$ up to a constant, of degree $3 = 2 + 1$. In characteristic $p$ it fails for $t^{p^e} + (1 - t)^{p^e} = 1$, since the derivatives vanish.

::: corollary cor:dsun-fermat-polynomials (Fermat's equation for polynomials) {lean="none: Mathlib has it as the theorem Polynomial.flt; the tie is not made yet"}
Let $k$ be a field of characteristic $0$ and $n \geq 3$. There are no nonzero coprime polynomials $a, b, c \in k[t]$, not all constant, with $a^n + b^n = c^n$.
:::

::: proof
Let $D$ be the largest of the three degrees. As $\operatorname{rad}(a^nb^nc^n) = \operatorname{rad}(abc)$ has degree at most $3D$, @thm:dsun-mason-stothers gives $nD \leq 3D - 1$, which is false for $n \geq 3$.
:::

## What the conjecture gives

*Roth's theorem.* Take $\sqrt[3]2$, and let $p/q > 0$ be in lowest terms with $m = p^3 - 2q^3$. The numbers $p^3$, $2q^3$ and $\lvert m\rvert$ satisfy an equation $a + b = c$, after division by $2$ if $p$ is even. The largest of them is at least $q^3$, so @eq:dsun-abc gives $q^3 < K_\varepsilon(2pq\lvert m\rvert)^{1+\varepsilon}$. If $\lvert\sqrt[3]2 - p/q\rvert < 1$, then $p < 3q$, and so $\lvert m\rvert \geq c_\varepsilon q^{3/(1+\varepsilon)-2}$. Since $\lvert m\rvert \leq c\,q^3\lvert\sqrt[3]2 - p/q\rvert$ with a fixed $c$, this is Roth's exponent $2$, up to $\varepsilon$. A formula for $K_\varepsilon$ would make the constant computable. For a general algebraic number the conjecture over number fields gives the same [@bombierigubler2006, Chapter 12].

*Catalan's equation.* Let $x^p - y^q = 1$ with $x, y, p, q \geq 2$. For $p = q = 2$ there is no solution. Otherwise $\frac1p + \frac1q \leq \frac56$, and $y < x^{p/q}$. So @eq:dsun-abc with $\varepsilon = \frac1{10}$ and $K = K_{1/10}$ gives $x^p < K(xy)^{11/10} < Kx^{11p/12}$, and $x^p < K^{12}$. So there are finitely many solutions. Tijdeman's theorem (@thm:dbak-tijdeman) gives this without the conjecture, and Mihăilescu showed that $3^2 - 2^3 = 1$ is the only solution [@mihailescu2004]. @exr:dsun-abc-fermat treats Fermat's equation.

::: check chk:dsun-abc
1. Compute $\operatorname{rad}(abc)$ for $1 + 8 = 9$. Is it less than $9$?
2. Check @thm:dsun-mason-stothers for $t^3 + (1 - t^3) = 1$.
3. Where does the proof of @thm:dsun-mason-stothers use characteristic $0$?
:::
