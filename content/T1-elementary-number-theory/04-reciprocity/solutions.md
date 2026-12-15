---
title: Solutions
---

## Check yourself

::: answer chk:rcp-statement
1. $\left(\frac{13}{17}\right) = \left(\frac{17}{13}\right) = \left(\frac{4}{13}\right) = 1$. Both 7 and 19 are $\equiv 3 \pmod 4$, so $\left(\frac{7}{19}\right) = -\left(\frac{19}{7}\right) = -\left(\frac{5}{7}\right) = -\left(\frac{2}{5}\right) = 1$. And $-46 \equiv 5 \pmod{17}$, with $\left(\frac{5}{17}\right) = \left(\frac{2}{5}\right) = -1$.
2. Yes. $\left(\frac{2}{71}\right) = 1$ since $71 \equiv 7 \pmod 8$, $\left(\frac{3}{71}\right) = -\left(\frac{2}{3}\right) = 1$, and $\left(\frac{5}{71}\right) = \left(\frac{1}{5}\right) = 1$.
3. For $p = 2$, for $p = 3$ (where $-3 \equiv 0$), and for the primes $p \equiv 1 \pmod 3$. For $p > 3$, $\left(\frac{-3}{p}\right) = \left(\frac{p}{3}\right)$, as @exr:rcp-minus-three shows.
:::

::: answer chk:rcp-eisenstein
1. The values $\lfloor 3k/11 \rfloor$ for $k = 1, \dots, 5$ are $0, 0, 0, 1, 1$, so $T = 2$ and $\left(\frac{3}{11}\right) = 1$. Indeed $5^2 = 25 \equiv 3$.
2. The values $\lfloor 11k/7 \rfloor$ for $k = 1, 2, 3$ are $1, 3, 4$, so $T = 8$ and $\left(\frac{11}{7}\right) = 1$. These are the 8 points below the diagonal in @fig:rcp-opening.
:::

::: answer chk:rcp-lattice
1. The rectangle has the points $(1, 1)$, $(1, 2)$, $(1, 3)$. The diagonal $3y = 7x$ has height $7/3$ at $x = 1$, so 2 points lie below it and 1 above. The total 3 is odd, and indeed $\left(\frac{3}{7}\right) = -1$, $\left(\frac{7}{3}\right) = 1$.
2. $\sum_{k=1}^{5} \lfloor 13k/11 \rfloor = 1 + 2 + 3 + 4 + 5 = 15$ and $\sum_{l=1}^{6} \lfloor 11l/13 \rfloor = 0 + 1 + 2 + 3 + 4 + 5 = 15$. The sum $30 = 5 \cdot 6$ agrees with the proposition, and the product of the symbols is $(-1)^{30} = 1$.
:::

::: answer chk:rcp-gauss-sums
1. The squares modulo 7 are 1, 2, 4, so $g = \zeta + \zeta^2 - \zeta^3 + \zeta^4 - \zeta^5 - \zeta^6$. Since $7 \equiv 3 \pmod 4$, $g^2 = -7$.
2. The sum is $\zeta^2 - \zeta^4 - \zeta^6 + \zeta^8 = \zeta^2 - \zeta^4 - \zeta + \zeta^3 = -g$, and $\left(\frac{2}{5}\right) = -1$.
3. The terms $\left(\frac{a(1 - a)}{5}\right)$ for $a = 0, \dots, 4$ are $0, 0, -1, 1, -1$, since $a(1 - a) \equiv 0, 0, 3, 4, 3$. So $c_1 = -1 = -\varepsilon$.
:::

::: answer chk:rcp-gauss-proof
1. $(1 + x)^3 = 1 + 3x + 3x^2 + x^3 \equiv 1 + x^3 \pmod 3$.
2. $p^* = -3 \equiv 2 \pmod 5$ and $(p^*)^2 = 4 \equiv -1$. The proof gives $\left(\frac{5}{3}\right) = \left(\frac{-3}{5}\right) = -1$, and indeed $5 \equiv 2$ is not a square modulo 3.
:::

::: answer chk:rcp-jacobi
1. With the rules: $\left(\frac{21}{55}\right) = \left(\frac{55}{21}\right) = \left(\frac{13}{21}\right) = \left(\frac{21}{13}\right) = \left(\frac{8}{13}\right) = \left(\frac{2}{13}\right)^3 = -1$. With the definition: $\left(\frac{21}{5}\right) \left(\frac{21}{11}\right) = \left(\frac{1}{5}\right) \left(\frac{10}{11}\right) = 1 \cdot (-1) = -1$.
2. $21 \equiv 5 \pmod 8$, so $\left(\frac{2}{21}\right) = -1$. So 2 is not a square modulo 21; in fact it is not a square modulo 3.
3. The definition multiplies Legendre symbols over the prime factors of $n$, and these are defined only for odd primes. The factorization needs $n \geq 1$, and $n = 1$ gives the empty product 1.
:::

::: answer chk:rcp-applications
1. 3, 7, 13, 19, 31 and 37: the prime 3 and the primes $\equiv 1 \pmod 3$.
2. $37 = 5^2 + 3 \cdot 2^2$ and $43 = 4^2 + 3 \cdot 3^2$.
3. For $F_1 = 5$: $3^2 = 9 \equiv -1 \pmod 5$. For $F_2 = 17$: $3^4 = 81 \equiv -4$, so $3^8 \equiv 16 \equiv -1 \pmod{17}$.
:::

## Exercises

::: solution exr:rcp-compute
$\left(\frac{17}{101}\right) = \left(\frac{101}{17}\right) = \left(\frac{16}{17}\right) = 1$. $\left(\frac{71}{73}\right) = \left(\frac{73}{71}\right) = \left(\frac{2}{71}\right) = 1$, since $71 \equiv 7 \pmod 8$. For the third, $\left(\frac{-1}{31}\right) = -1$, $\left(\frac{3}{31}\right) = -\left(\frac{31}{3}\right) = -1$ and $\left(\frac{7}{31}\right) = -\left(\frac{3}{7}\right) = \left(\frac{7}{3}\right) = 1$. So $\left(\frac{-21}{31}\right) = 1$, and indeed $14^2 = 196 \equiv -21 \pmod{31}$.
:::

::: solution exr:rcp-minus-three
$\left(\frac{-3}{p}\right) = \left(\frac{-1}{p}\right) \left(\frac{3}{p}\right) = (-1)^{(p-1)/2} \cdot (-1)^{(p-1)/2} \left(\frac{p}{3}\right) = \left(\frac{p}{3}\right)$. So $-3$ is a square exactly when $p \equiv 1 \pmod 3$. Below 50 these primes are 7, 13, 19, 31, 37 and 43.
:::

::: solution exr:rcp-gauss-five
Since $\zeta^4 = \bar\zeta$ and $\zeta^3 = \overline{\zeta^2}$, we get $\zeta + \zeta^4 = 2\cos 72^\circ$ and $\zeta^2 + \zeta^3 = 2\cos 144^\circ$. Now $\cos 144^\circ = -\cos 36^\circ = -(\sqrt 5 + 1)/4$. So $g = (\sqrt 5 - 1)/2 + (\sqrt 5 + 1)/2 = \sqrt 5$.
:::

::: solution exr:rcp-eisenstein-compute
For $(5/11)$ the values $\lfloor 5k/11 \rfloor$, $k = 1, \dots, 5$, are $0, 0, 1, 1, 2$. So $T = 4$ and the symbol is 1; indeed $4^2 = 16 \equiv 5$. For $(3/13)$ the values $\lfloor 3k/13 \rfloor$, $k = 1, \dots, 6$, are $0, 0, 0, 0, 1, 1$. So $T = 2$ and the symbol is 1; indeed $4^2 = 16 \equiv 3$.
:::

::: solution exr:rcp-seven
By reciprocity $\left(\frac{7}{p}\right) = (-1)^{(p-1)/2} \left(\frac{p}{7}\right)$, and the squares modulo 7 are 1, 2, 4. If $p \equiv 1 \pmod 4$, we need $p \equiv 1, 2, 4 \pmod 7$, which gives $p \equiv 1, 9, 25 \pmod{28}$. If $p \equiv 3 \pmod 4$, we need $p \equiv 3, 5, 6 \pmod 7$, which gives $p \equiv 3, 19, 27 \pmod{28}$. The six classes are $\pm 1$, $\pm 3$, $\pm 9$ modulo 28.
:::

::: solution exr:rcp-ten
$\left(\frac{10}{p}\right) = \left(\frac{2}{p}\right) \left(\frac{5}{p}\right)$, with $\left(\frac{2}{p}\right) = 1$ for $p \equiv \pm 1 \pmod 8$ and $\left(\frac{5}{p}\right) = 1$ for $p \equiv \pm 1 \pmod 5$. The product is 1 when both factors are 1, which gives $p \equiv 1, 9, 31, 39 \pmod{40}$, or both are $-1$, which gives $p \equiv 3, 13, 27, 37 \pmod{40}$. So 10 is a square for $p \equiv \pm 1, \pm 3, \pm 9, \pm 13 \pmod{40}$.
:::

::: solution exr:rcp-jacobi-compute
$2024 = 8 \cdot 253$ and $10007 \equiv 7 \pmod 8$, so the three halvings keep $t = 1$. The pairs are $(253, 10007)$; then $(140, 253)$ after the flip, since $253 \equiv 1 \pmod 4$; then $(35, 253)$ after two halvings; then $(8, 35)$ after the flip. Since $35 \equiv 3 \pmod 8$, the three halvings give $t = -1$ and the pair $(1, 35)$. The answer is $-1$. Since 10007 is prime, this is a Legendre symbol, and 2024 is not a square modulo 10007.
:::

::: solution exr:rcp-jacobi-21
$\left(\frac{a}{21}\right) = \left(\frac{a}{3}\right) \left(\frac{a}{7}\right)$ is 1 for $a = 1, 4, 5, 16, 17, 20$. The squares of the twelve units are 1, 4 and 16. The units 5, 17 and 20 are in the first list only: for them both factors are $-1$.
:::

::: solution exr:rcp-8k3
$P = p_1 \cdots p_r$ is odd, so $P^2 \equiv 1$ and $N \equiv 3 \pmod 8$. A prime $q \mid N$ is odd and has $P^2 \equiv -2 \pmod q$, so $\left(\frac{-2}{q}\right) = \left(\frac{-1}{q}\right) \left(\frac{2}{q}\right) = 1$. The two factors are equal exactly for $q \equiv 1, 3 \pmod 8$. If every prime factor were $\equiv 1 \pmod 8$, then $N \equiv 1$. So some $q \equiv 3 \pmod 8$ divides $N$, and $q$ is not a $p_i$, since then $q \mid 2$. Start with $p_1 = 3$ and repeat.
:::

::: solution exr:rcp-5k4
$N$ is odd and $N \equiv -1 \pmod 5$. A prime $q \mid N$ is odd, $q \neq 5$, and $q > n$, since $q \leq n$ would give $q \mid n!$ and $q \mid 1$. From $5 (n!)^2 \equiv 1 \pmod q$, $\left(\frac{5}{q}\right) = \left(\frac{5 (n!)^2}{q}\right) = 1$. By reciprocity $\left(\frac{q}{5}\right) = 1$, so $q \equiv \pm 1 \pmod 5$. If all prime factors were $\equiv 1$, then $N \equiv 1 \pmod 5$. So some prime factor is $\equiv 4 \pmod 5$, and it exceeds $n$. Since $n$ is arbitrary, there are infinitely many such primes.
:::

::: solution exr:rcp-test-pairs
There are 167 odd primes below 1000 and $\binom{167}{2} = 13861$ pairs. Of the primes, 87 are $\equiv 3 \pmod 4$, which gives $\binom{87}{2} = 3741$ pairs with opposite symbols. A program lists the primes with a sieve, computes each symbol as $a^{(p-1)/2} \bmod p$ by repeated squaring, and compares $\left(\frac{p}{q}\right) \left(\frac{q}{p}\right)$ with $(-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$. `TestReciprocity` in `jacobi_test.go` does the same with the function `Legendre` of Chapter 3.
:::

::: solution exr:rcp-gauss-square-direct
1. $g_b g_{-b} = \left(\frac{b}{p}\right) \left(\frac{-b}{p}\right) g^2 = \left(\frac{-1}{p}\right) g^2$, since $\left(\frac{b}{p}\right)^2 = 1$.
2. $\sum_b g_b g_{-b} = \sum_{a, c} \left(\frac{ac}{p}\right) \sum_{b=1}^{p-1} \zeta^{b(a-c)}$. The inner sum is $p - 1$ if $a = c$ and $-1$ otherwise, since the $p$-th roots of unity add up to 0.
3. The terms with $a = c$ give $(p - 1)(p - 1)$. The terms with $a \neq c$ give $-\sum_{a \neq c} \left(\frac{ac}{p}\right) = -\bigl(\sum_a \left(\frac{a}{p}\right)\bigr)^2 + (p - 1) = p - 1$. The total is $p(p - 1)$. With part 1, $(p - 1) \left(\frac{-1}{p}\right) g^2 = p(p - 1)$, so $g^2 = \left(\frac{-1}{p}\right) p$.
:::

::: solution exr:rcp-squares-count
1. The shifts form a cyclic group of order $q$, so each orbit of solutions has 1 or $q$ members. The orbits with one member are the constant solutions $(x, \dots, x)$ with $q x^2 \equiv 1 \pmod p$. There are $1 + \left(\frac{q^{-1}}{p}\right) = 1 + \left(\frac{q}{p}\right)$ of them. So $N \equiv 1 + \left(\frac{q}{p}\right) \pmod q$.
2. By Fermat $p^{q-1} \equiv 1$, and by Euler's criterion $p^{(q-1)/2} \equiv \left(\frac{p}{q}\right) \pmod q$. Also $\left(\frac{(-1)^{(q-1)/2}}{p}\right) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$. So $1 + \left(\frac{q}{p}\right) \equiv 1 + \left(\frac{p}{q}\right) (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}} \pmod q$. Both sides are 0 or 2 and $q \geq 3$, so they are equal. This is the law.
:::

::: solution exr:rcp-fermat-divisors
From $2^{2^m} \equiv -1 \pmod q$, the order of 2 modulo $q$ is $2^{m+1}$, so $2^{m+1} \mid q - 1$. Since $m \geq 2$, $q \equiv 1 \pmod 8$, so 2 is a square and $2^{(q-1)/2} \equiv 1$. Then the order $2^{m+1}$ divides $(q - 1)/2$, which gives the claim. For $F_5$ the factors are $\equiv 1 \pmod{128}$, and $641 = 5 \cdot 128 + 1$. Below 700 the candidates are 129, 257, 385, 513 and 641, and only 257 and 641 are prime. So Euler needed two trial divisions.
:::

::: solution exr:rcp-composite-test
Write $n = p^k m$ with $k$ odd and $p \nmid m$. Choose a nonresidue $b$ modulo $p$, and by the Chinese remainder theorem an $a$ with $a \equiv b \pmod p$ and $a \equiv 1 \pmod m$. Then $a$ is a unit modulo $n$, and $\left(\frac{a}{n}\right) = \left(\frac{b}{p}\right)^k \left(\frac{1}{m}\right) = (-1)^k = -1$.
:::

::: solution exr:rcp-eisenstein-even
1. If $r_u$ is even, $(-1)^{r_u} r_u = r_u$ is even and between 2 and $p - 1$. If $r_u$ is odd, $-r_u \equiv p - r_u$, which is even and between 2 and $p - 1$. If two of the numbers agree, then $au \equiv \pm av$ and $p \mid u \mp v$. But $u - v$ is less than $p$ in size, and $u + v$ is even, so $u + v \neq p$. Hence $u = v$, and the $(p - 1)/2$ numbers fill the even numbers.
2. The product of the $r_u$ is $\equiv \prod au = a^{(p-1)/2} \prod u$, and by part 1 the product of the $(-1)^{r_u} r_u$ is $\equiv \prod u$. So $a^{(p-1)/2} (-1)^{\sum r_u} \equiv 1$, and Euler's criterion gives the first formula. Since $au$ is even and $p$ is odd, $r_u \equiv \lfloor au/p \rfloor \pmod 2$, which gives the second.
3. For $u = 2, 4, 6$ the values $\lfloor 2u/7 \rfloor$ are $0, 1, 1$, with sum 2. So $\left(\frac{2}{7}\right) = 1$, and indeed $3^2 \equiv 2 \pmod 7$.
:::

::: solution exr:rcp-rousseau
1. The first coordinates give $((p - 1)!)^{(q-1)/2} \equiv (-1)^{(q-1)/2}$ by Wilson's theorem. Wilson's theorem modulo $q$ also gives $\bigl(\frac{q-1}{2}\bigr)!^2 \equiv (-1)^{(q+1)/2}$, so the second coordinates give $\bigl(\frac{q-1}{2}\bigr)!^{p-1} \equiv (-1)^{\frac{p-1}{2} \cdot \frac{q+1}{2}}$.
2. Modulo $p$, the numbers $1 \leq x \leq (pq - 1)/2$ prime to $p$ are $(q - 1)/2$ full runs $1, \dots, p - 1$ and then $1, \dots, (p - 1)/2$. Their product is $\equiv (-1)^{(q-1)/2} \bigl(\frac{p-1}{2}\bigr)!$. The multiples $q, 2q, \dots, \frac{p-1}{2} q$ of $q$ must be removed, with product $q^{(p-1)/2} \bigl(\frac{p-1}{2}\bigr)! \equiv \left(\frac{q}{p}\right) \bigl(\frac{p-1}{2}\bigr)!$. Dividing gives the claim modulo $p$, and the claim modulo $q$ is the same with $p$ and $q$ exchanged.
3. Each element of $S$ is $\pm$ an element of $T$, so the products differ by a sign $\varepsilon = \pm 1$, the same in both coordinates. Modulo $p$ this gives $\left(\frac{q}{p}\right) = \varepsilon$. Modulo $q$ it gives $\left(\frac{p}{q}\right) = \varepsilon (-1)^{\frac{p-1}{2} \cdot \frac{q+1}{2} - \frac{p-1}{2}} = \varepsilon (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}}$. Multiply the two.
:::

::: solution exr:rcp-lemmermeyer
The first proof (1801) is an induction on the primes. The second (1801) uses the genera of binary quadratic forms. The third (1808) and fifth (1818) count with Gauss's lemma. The fourth (1811) and sixth (1818) use Gauss sums. The seventh and eighth were found in his papers and printed after his death; they work with polynomials modulo $p$, close to finite fields. @sec:rcp-lattice follows the third proof in Eisenstein's form, and @sec:rcp-gauss-proof follows the sixth.
:::
