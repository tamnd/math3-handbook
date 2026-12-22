---
title: Solutions
---

## Check yourself

::: answer chk:dzet-opening
1. The disc $x^2 + y^2 \leq 10$ has $37$ points, so $I(10) = 36/4 = 9$. The other count is $10 - 3 + 2 - 1 + 1 = 9$, from $d = 1, 3, 5, 7, 9$.
2. $\frac{2\pi}{2\sqrt8} = 1.11\ldots$. The character is $1, 1, -1, -1$ at $1, 3, 5, 7$, so the series is $1 + \frac13 - \frac15 - \frac17 + \frac19 + \frac1{11} - \cdots$.
3. The values that are not $0$ are $1$ and $-1$ in turn. So any sum of consecutive values is $-1$, $0$ or $1$.
:::

::: answer chk:dzet-series
1. It converges for $s > 0$, since the sums of the coefficients are bounded. For $s \leq 0$ the terms do not tend to $0$. It converges absolutely for $s > 1$.
2. $A(m) = 2\lfloor m/2\rfloor$ differs from $m$ by at most $1$. So $c = 1$ and $b = 0$. The function is $\sum 2(2k)^{-s} = 2^{1-s}\zeta(s)$.
3. The coefficient of $m^{-s}$ is the number of positive divisors of $m$.
:::

::: answer chk:dzet-counting
1. There are $(\lfloor t\rfloor + 1)^2$ points. This number lies between $t^2$ and $(t + 1)^2 = t^2 + 2t + 1 \leq t^2 + 3t$. So $C = 3$ is enough.
2. The covolume of $\Lambda$ is $2$, and the main term is $\frac{\pi}{2}t^2$.
3. In $k = \lfloor t\rfloor \geq 1$ and $t/k \leq 2$. For small $t$ one cell can already be too much.
:::

::: answer chk:dzet-ideals
1. Here $d_K = -20$ and $w_K = 2$, so $\kappa_K = \pi/\sqrt{20} = 0.702\ldots$. With $h_K = 2$ we expect about $1405$ ideals, and about half of them are principal.
2. With $\varepsilon = (1 + \sqrt5)/2$ the set $F$ is given by $1 \leq \lvert x_1/x_2\rvert < \varepsilon^2 = (3 + \sqrt5)/2$ and $x_2 \neq 0$.
3. Each principal ideal has exactly $w_K$ generators in $F$, so the lattice points count each ideal $w_K$ times.
:::

::: answer chk:dzet-formula
1. For $\mathbb{Q}(i)$ it is $\frac{2\pi}{4 \cdot 2} = \frac{\pi}{4}$. For $\mathbb{Q}(\sqrt2)$ it is $\frac{2\log(1 + \sqrt2)}{\sqrt8} = 0.623\ldots$.
2. The factors are $(1 - 2^{-s})^{-1}$, $(1 - 9^{-s})^{-1}$ and $(1 - 5^{-s})^{-2}$.
3. The residue is $\frac{8 \cdot 0.525\ldots}{2 \cdot 7} = 0.300\ldots$. All three embeddings of $K$ are real. The factor $(2\pi)^{r_2}$ comes from the angles of the complex coordinates, and here there are none.
:::

::: answer chk:dzet-l-functions
1. The number $2$ generates $(\mathbb{Z}/5\mathbb{Z})^\times$, so $\chi(2)$ is one of $1, i, -1, -i$. The first has the conductor $1$, the others have $5$.
2. From $3$ come the character $1$ and the one behind which $\chi_{-3}$ stands. From $5$ come four characters, one for each character modulo $5$.
3. $\zeta_K(s) = \zeta(s)L(s, \chi_{-4})L(s, \chi_8)L(s, \chi_{-8})$. The order of $3$ modulo $8$ is $2$, so its factor is $(1 - 9^{-s})^{-2}$. For $17 \equiv 1$ it is $(1 - 17^{-s})^{-4}$.
:::

::: answer chk:dzet-quadratic
1. The character is $1$ at $1, 2, 4, 8$ with the sum $15$, and $-1$ at $7, 11, 13, 14$ with the sum $45$. So $h = 30/15 = 2$.
2. With $\omega = e(1/3)$ we have $G(1) = \omega - \omega^2 = i\sqrt3$, $G(2) = \omega^2 - \omega = -i\sqrt3$ and $G(3) = 1 - 1 = 0$.
3. $L(1, \chi_8) = \frac{2\log(1 + \sqrt2)}{\sqrt8} = 0.623\ldots$, and the series is $1 - \frac13 - \frac15 + \frac17 + \cdots$.
:::

::: answer chk:dzet-density
1. These are the classes $1$ and $9$ of the four classes modulo $10$ that are prime to $10$. The density is $\frac12$, and the primes split in $\mathbb{Q}(\sqrt5)$.
2. The field has degree $4$ and is Galois, so the density is $\frac14$. The conditions are $p \equiv \pm1 \pmod 8$ and $p \equiv \pm1 \pmod{12}$, that is, $p \equiv \pm1 \pmod{24}$.
3. They are the primes that split completely in the Galois closure, which has degree $6$. The density is $\frac16$.
:::

::: answer chk:dzet-functional-equation
1. When $r_1 + r_2 = 1$. These are $\mathbb{Q}$ and the imaginary quadratic fields. For $\mathbb{Q}(i)$ the value is $-\frac14$.
2. The numbers $\frac{a^2}{25} - \frac a5$ for $a = 1, 2, 3, 4$ are $-\frac{4}{25}, -\frac{6}{25}, -\frac{6}{25}, -\frac{4}{25}$, and $\chi_5(a)$ is $1, -1, -1, 1$. The sum is $\frac{12 - 8}{25}$. The constant $\frac16$ drops out.
3. It speaks of $h\log\varepsilon$. This product can be large with $h = 1$, when $\varepsilon$ is large.
:::

## Exercises

::: solution exr:dzet-gauss-ten
By @eq:dzet-gauss-coefficients they are $1, 1, 0, 1, 2, 0, 0, 1, 1, 2$. The ideals are $(1)$, $(1 + i)$, $(2)$, $(2 \pm i)$, $(2 + 2i)$, $(3)$ and $(3 \pm i)$ for the norms $1, 2, 4, 5, 8, 9, 10$.
:::

::: solution exr:dzet-eisenstein
Here $r_1 = 0$, $r_2 = 1$, $h_K = R_K = 1$, $w_K = 6$ and $d_K = -3$. The residue is $\frac{2\pi}{6\sqrt3} = \frac{\pi}{3\sqrt3} = 0.604\ldots$.
:::

::: solution exr:dzet-minus-seven
The squares modulo $7$ are $1, 2, 4$ with the sum $7$, and the other classes $3, 5, 6$ have the sum $14$. So $h(-7) = -\frac{7 - 14}{7} = 1$.
:::

::: solution exr:dzet-euler-five
The ring of integers is $\mathbb{Z}[\sqrt[3]2]$. Modulo $5$ we have $x^3 - 2 = (x - 3)(x^2 + 3x + 4)$, and the second factor has the discriminant $-7 \equiv 3$, which is not a square. So there are two primes, with the norms $5$ and $25$, and the factor is $(1 - 5^{-s})^{-1}(1 - 25^{-s})^{-1}$. The prime $2$ is totally ramified, with the factor $(1 - 2^{-s})^{-1}$. The cubes modulo $7$ are $0, 1, -1$, so $x^3 - 2$ has no root there and is irreducible. The factor is $(1 - 343^{-s})^{-1}$.
:::

::: solution exr:dzet-half-plane
1. The difference is $s\int_m^{m+1}x^{-s-1}\,dx$, and $\lvert x^{-s-1}\rvert = x^{-\sigma-1}$.
2. With $a_m = A(m) - A(m-1)$ we get
$$ \sum_{m=M+1}^{N}\frac{a_m}{m^s} = \frac{A(N)}{N^s} - \frac{A(M)}{(M+1)^s} + \sum_{m=M+1}^{N-1}A(m)\bigl(m^{-s} - (m+1)^{-s}\bigr) . $$
Let $\sigma > b$. The first two terms are at most $2CM^{b-\sigma}$. For $m \leq x$ we have $\lvert A(m)\rvert \leq Cm^b \leq Cx^b$, so the last sum is at most $C\lvert s\rvert\int_M^\infty x^{b-\sigma-1}\,dx = C\lvert s\rvert\frac{M^{b-\sigma}}{\sigma - b}$. On a compact subset of the half plane there are numbers $\delta > 0$ and $R$ with $\sigma \geq b + \delta$ and $\lvert s\rvert \leq R$. There the sum is at most $(2C + CR/\delta)M^{-\delta}$, and this tends to $0$ for $M \to \infty$. So the series converges uniformly there, and by the theorem of Weierstrass the sum is holomorphic.
3. The partial sums of $\sum a_mm^{-s_0}$ converge, so they are bounded, and $b = 0$ is allowed. By part 1 the series $\sum(a_mm^{-s_0})m^{-(s-s_0)}$ converges for $\operatorname{Re}(s - s_0) > 0$, uniformly on compact subsets.
:::

::: solution exr:dzet-euler
Let $\sigma = \operatorname{Re} s > 1$. The sum of $(\operatorname{N}\mathfrak{p})^{-\sigma}$ over all prime ideals is at most $\zeta_K(\sigma)$, so it is finite, and the product converges absolutely. No factor is $0$, so the product is not $0$. For $X \geq 1$ there are finitely many $\mathfrak{p}$ with $\operatorname{N}\mathfrak{p} \leq X$. We multiply their geometric series $\sum_k(\operatorname{N}\mathfrak{p})^{-ks}$. The norm is multiplicative, so the product is the sum of $(\operatorname{N}\mathfrak{a})^{-s}$ over all ideals $\mathfrak{a}$ that are products of these $\mathfrak{p}$, and each occurs one time by unique factorization. All ideals of norm at most $X$ are among them. So the product differs from $\zeta_K(s)$ by at most the sum of $(\operatorname{N}\mathfrak{a})^{-\sigma}$ over $\operatorname{N}\mathfrak{a} > X$. This tends to $0$.
:::

::: solution exr:dzet-minus-163
We have $\chi(p) = -1$ for $p \leq 37$, so for $m \leq 40$ the value $\chi(m)$ is $1$ or $-1$ when $m$ has an even or an odd number of prime factors, counted with multiplicity. The series is
$$ 1 - \tfrac12 - \tfrac13 + \tfrac14 - \tfrac15 + \tfrac16 - \tfrac17 - \tfrac18 + \tfrac19 + \tfrac1{10} - \tfrac1{11} - \tfrac1{12} - \cdots = \frac{\pi}{\sqrt{163}} = 0.246\ldots . $$
The residue is small because the discriminant is large and $h_K = 1$. In terms of ideals: all small primes are inert, so the only ideals of norm below $41$ are $(1), (2), \dots, (6)$.
:::

::: solution exr:dzet-quadratic
Both sides are Euler products that converge absolutely for $\operatorname{Re} s > 1$, so we compare the factors at $p$. On the right it is $(1 - p^{-s})^{-1}(1 - \chi_d(p)p^{-s})^{-1}$. If $p$ splits, there are two primes of norm $p$, and $\chi_d(p) = 1$. Both sides are $(1 - p^{-s})^{-2}$. If $p$ is inert, there is one prime of norm $p^2$, and $\chi_d(p) = -1$. Both sides are $(1 - p^{-2s})^{-1}$. If $p$ is ramified, there is one prime of norm $p$, and $\chi_d(p) = 0$. Both sides are $(1 - p^{-s})^{-1}$.
:::

::: solution exr:dzet-disc
The $N(t)$ squares have together the area $N(t)$. A point of a square has at most the distance $\frac{\sqrt2}{2}$ from its center. So the squares lie in the disc of radius $t + \frac{\sqrt2}{2}$. They cover the disc of radius $t - \frac{\sqrt2}{2}$, because each point of the plane lies in some square with an integral center. Hence
$$ \lvert N(t) - \pi t^2\rvert \leq \pi\left(\sqrt2\,t + \tfrac12\right) \leq \pi\left(\sqrt2 + \tfrac12\right)t < 7t . $$
:::

::: solution exr:dzet-zeta-eight
By @prop:cyfd-splitting they are the odd primes of order $1$ modulo $8$, that is, $p \equiv 1 \pmod 8$. The first five are $17, 41, 73, 89, 97$. The density is $\frac14$. The three quadratic fields have the characters $\chi_{-4}$, $\chi_8$, $\chi_{-8}$, and the product of these three is $1$ at each odd prime. For $p \not\equiv 1 \pmod 8$ not all three values are $1$, so two are $-1$ and one is $1$. In detail, $5$ gives $\mathbb{Q}(i)$, $7$ gives $\mathbb{Q}(\sqrt2)$ and $3$ gives $\mathbb{Q}(\sqrt{-2})$.
:::

::: solution exr:dzet-half-sum
Let $D = \lvert d\rvert$, $S = \sum_{0<a<D}a\chi_d(a) = -hD$, and let $H$ and $T$ be the sums of $\chi_d(a)$ and of $a\chi_d(a)$ over $0 < a < D/2$.

*Odd $d$.* With $\chi_d(D - a) = -\chi_d(a)$ the pairs $a, D - a$ give $S = 2T - DH$. Each even number below $D$ is $2a$ and each odd number is $D - 2a$ with $0 < a < D/2$. So
$$ S = \chi_d(2)\sum_{0<a<D/2}\bigl(2a - (D - 2a)\bigr)\chi_d(a) = \chi_d(2)(4T - DH) . $$
Since $\chi_d(2) = \pm1$, we get $\chi_d(2)S = 4T - DH$ and $2S = 4T - 2DH$. The difference is $(\chi_d(2) - 2)S = DH$, and with $S = -hD$ this is $(2 - \chi_d(2))h = H$.

*Even $d$.* Here $d = d_1d_2$ with $d_1 \in \{-4, 8, -8\}$ and $d_2$ odd. We have $D/2 = \frac{\lvert d_1\rvert}{2}\lvert d_2\rvert$. So $a + D/2$ is $a$ modulo $\lvert d_2\rvert$ and $a + \frac{\lvert d_1\rvert}{2}$ modulo $\lvert d_1\rvert$. For odd $a$ this changes the sign of $\chi_{d_1}$, as in the proof of @thm:dzet-gauss-sum. Hence
$$ S = \sum_{0<a<D/2}\bigl(a - (a + D/2)\bigr)\chi_d(a) = -\frac D2H , $$
since even numbers and $D/2$ have the value $0$. So $h = \frac H2$, and $\chi_d(2) = 0$.
:::

::: solution exr:dzet-residues
Let $d = -p$. This is a fundamental discriminant with $\chi_d(a) = \left(\frac ap\right)$, and $d < -4$. The sum in @eq:dzet-half-sum is the number of residues minus the number of non-residues below $p/2$. It is $(2 - \chi_d(2))h$ with $h \geq 1$ and $\chi_d(2) = \pm1$, so it is positive. For $p \equiv 3 \pmod 8$ we have $d \equiv 5 \pmod 8$, so $\chi_d(2) = -1$, and the sum is $3h$.
:::

::: solution exr:dzet-bauer
The composite $M = KL$ is Galois over $\mathbb{Q}$. Let $H_K$ and $H_L$ be the groups of $M$ over $K$ and over $L$. Then $H_K \cap H_L = 1$. By @prop:ramk-split-subfield $p$ splits completely in $K$ and in $L$ exactly when each decomposition group $D(\mathfrak{P})$ lies in $H_K$ and in $H_L$. This means that $D(\mathfrak{P}) = 1$, that is, $p$ splits completely in $M$.

Now assume that the primes that split completely in $K$ do so in $L$, up to finitely many. Then they split completely in $M$, up to finitely many. By @thm:dzet-split-density $\frac{1}{[K:\mathbb{Q}]} \leq \frac{1}{[M:\mathbb{Q}]}$. So $[M : \mathbb{Q}] \leq [K : \mathbb{Q}]$, and $K \subseteq M$ gives $M = K$ and $L \subseteq K$. If the same primes split completely in both, then $L \subseteq K$ and $K \subseteq L$.
:::

::: solution exr:dzet-no-root
Let $a$ be a root of $f$, $K = \mathbb{Q}(a)$, $n = [K : \mathbb{Q}] \geq 2$, and let $L$ be the Galois closure of $K$, of degree $N$. For all but finitely many $p$ the prime $p$ does not divide the index of $\mathbb{Z}[a]$, and $f$ has no multiple root modulo $p$. For these $p$ the number of roots of $f$ modulo $p$ is $n_1(p)$ by @thm:ramk-kummer-dedekind. Suppose that $n_1(p) \geq 1$ for all $p$ outside a finite set. The primes that split completely in $K$ are those that split completely in $L$, and they have $n_1(p) = n$. So by @thm:dzet-split-density
$$ \sum_p\frac{n_1(p)}{p^s} \geq \sum_p\frac{1}{p^s} + (n - 1)\sum_{p \text{ split}}\frac{1}{p^s} + O(1) = \left(1 + \frac{n-1}{N} + o(1)\right)\log\frac{1}{s-1} $$
for $s \to 1$. By @lem:dzet-degree-one the left side is $\log\frac{1}{s-1} + O(1)$. This is a contradiction.
:::

::: solution exr:dzet-cube-coefficients
The number $a_{p^k}$ is the number of ways to write $k$ as a sum of the residue degrees over $p$, one summand $f_ik_i$ with $k_i \geq 0$ for each prime.

- For $p = 2$ and $p = 3$ there is one prime of degree $1$, and $a_{p^k} = 1$.
- For $p \equiv 2 \pmod 3$, $p \neq 2$, the map $x \mapsto x^3$ is a bijection modulo $p$. So there is one root, and the degrees are $1$ and $2$. Then $a_{p^k} = \lfloor k/2\rfloor + 1$.
- For $p \equiv 1 \pmod 3$ there are three roots or none. If $2$ is a cube modulo $p$, then $a_{p^k} = \binom{k+2}{2}$. If not, there is one prime of degree $3$, and $a_{p^k}$ is $1$ for $3 \mid k$ and $0$ otherwise.

The coefficients are multiplicative. Since $2$ is not a cube modulo $7$, we have $a_7 = 0$, and all others of $a_1, \dots, a_{12}$ are $1$. So $I_K(10) = 9$. We have $775 = 25 \cdot 31$ with $a_{25} = 2$, and $4^3 = 64 \equiv 2 \pmod{31}$ gives $a_{31} = 3$. So $a_{775} = 6$.
:::

::: solution exr:dzet-perlis
1. Since $\left(\frac{-1}{p}\right)\left(\frac2p\right) = \left(\frac{-2}{p}\right)$, one of $2, -2, -1$ is a square modulo $p$. If $\pm2 = u^2$, then $u^8 = 16$. If $-1 = i^2$, then $(1 + i)^2 = 2i$ and $(1 + i)^8 = 16$. So $16 = t^8$ modulo $p$. For $p \nmid 6$ the discriminants of $x^8 - 3$ and $x^8 - 48$ are prime to $p$, so @thm:ramk-kummer-dedekind applies to $\mathbb{Z}[\alpha]$ and to $\mathbb{Z}[\beta]$. Modulo $p$ we have $x^8 - 48 = t^8\bigl((x/t)^8 - 3\bigr)$. So the irreducible factors of the two polynomials correspond, with the same degrees.

2. *The prime $3$.* Both polynomials are Eisenstein polynomials at $3$. So $3$ is totally ramified in $K$ and in $L$.

*The prime $2$ in $K$.* The polynomial $(x + 1)^8 - 3$ has the constant term $-2$, and all coefficients between the first and the last are even. It is an Eisenstein polynomial at $2$, so $2$ is totally ramified in $K$.

*The prime $2$ in $L$.* In the same way $(x + 1)^4 - 3$ shows that $2$ is totally ramified in $M$. Let $\mathfrak{q}$ be the prime over $2$. The number $\pi = b - 1$ is a root of this polynomial, its norm is $\pm2$, and $(\pi) = \mathfrak{q}$. From $3 = (1 + \pi)^4$ we get
$$ \pi^4 = 2(1 - 2\pi - 3\pi^2 - 2\pi^3) , $$
and $2$ is $\pi^4$ times a unit at $\mathfrak{q}$, so $2/\pi^4 \equiv 1 \pmod{\pi^2}$. Hence $u = 2b/\pi^4 \equiv b = 1 + \pi \pmod{\pi^2}$. Since $\beta^2 = 2\alpha^2 = 2b$, the field $M$ lies in $L$, and $L = M(\beta) = M(\sqrt u)$ with $\sqrt u = \beta/\pi^2$. The degree is $[L : M] = 2$. Let $\mathfrak{Q}$ be a prime of $L$ over $\mathfrak{q}$, with the ramification index $e$ over $\mathfrak{q}$. The number $u - 1 = (\sqrt u - 1)(\sqrt u + 1)$ has the valuation $1$ at $\mathfrak{q}$, so it has the valuation $e$ at $\mathfrak{Q}$. One of the factors lies in $\mathfrak{Q}$, and so does the other, since they differ by $2$. So $e \geq 2$. Then $\mathfrak{Q}$ is the only prime over $\mathfrak{q}$, and its residue degree is $1$.

3. By parts 1 and 2 the Euler factors of $\zeta_K$ and $\zeta_L$ agree at each prime. So $\zeta_K = \zeta_L$. Suppose that $K$ and $L$ are isomorphic. Then $K$ contains a root of $x^8 - 48$. It is real, since $K \subset \mathbb{R}$, so it is $\pm\beta$. Then $\sqrt2 = \beta/\alpha$ lies in $K$. The field $M$ does not contain $\sqrt2$. If it did, then $M = \mathbb{Q}(\sqrt2, \sqrt3)$ would be Galois over $\mathbb{Q}$, but the root $ib$ of $x^4 - 3$ is not in $M \subset \mathbb{R}$. So $M(\sqrt2) = K = M(\sqrt b)$, because $[K : M] = 2$ and $\alpha = \sqrt b$. Two quadratic extensions $M(\sqrt2)$ and $M(\sqrt b)$ are equal only if $2b$ is a square in $M$. But then $\beta \in M$ and $L = M$. This is a contradiction.
:::

::: solution exr:dzet-compute-hr
The program of @alg:dzet-ideal-count gives $I_K(10^5)$, and @eq:dzet-hr with $X = 10^5$ in place of the limit gives

| polynomial | $x^3 - 2$ | $x^3 - x - 1$ | $x^3 + x^2 - 2x - 1$ | $x^3 - x^2 - 3x - 3$ |
| --- | --- | --- | --- | --- |
| $I_K(10^5)$ | $81471$ | $36820$ | $30037$ | $114204$ |
| $h_KR_K \approx$ | $1.3475$ | $0.2810$ | $0.5256$ | $3.1482$ |

The regulators are $1.347\ldots$ and $0.281\ldots$ for the first two fields and $0.525\ldots$ for the third. For the fourth, which is $\mathbb{Q}(\sqrt[3]{10})$, it is $3.148\ldots$ (@ex:unth-pure-cubics, @exr:unth-minus-23, @prop:unth-real-cubic). So the class numbers should be $1$.
:::

::: solution exr:dzet-lean
The power of a limit is the limit of the powers, and $(s - 1)^2\zeta(s)^2 = \bigl((s - 1)\zeta(s)\bigr)^2$.

```lean
import Mathlib.NumberTheory.LSeries.RiemannZeta

open Filter Topology in
example : Tendsto (fun s : ℂ => (s - 1) ^ 2 * riemannZeta s ^ 2)
    (𝓝[≠] 1) (𝓝 1) := by
  have h := riemannZeta_residue_one.pow 2
  simpa [mul_pow] using h
```
:::
