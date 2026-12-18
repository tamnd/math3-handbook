---
title: Solutions
---

## Check yourself

::: answer chk:aclo-closed
1. Over $\mathbb{F}_2$, $x^2 + x + 1$ takes the value 1 at 0 and at 1. Over $\mathbb{F}_5$, $a^4 = 1$ for $a \neq 0$, so $x^4 + 1$ takes the values 1 and 2 and has no root. It is still reducible: $x^4 + 1 = (x^2 + 2)(x^2 + 3)$ in $\mathbb{F}_5[x]$.
2. $\mathbb{C}$ is algebraically closed, so condition (1) holds, and condition (3) follows by @thm:aclo-closed-equiv. In $\mathbb{R}[x]$ the polynomial $x^2 + 1$ is irreducible, since a factorization would give a real root.
3. $\alpha^2 - 1 = \sqrt[3]{2}$, so $(\alpha^2 - 1)^3 = 2$. Expanding gives $x^6 - 3x^4 + 3x^2 - 3$, which has $\alpha$ as a root.
:::

::: answer chk:aclo-closure
1. $\mathbb{C}$ is not, since $\pi \in \mathbb{C}$ is not algebraic over $\mathbb{Q}(i)$. $\overline{\mathbb{Q}}$ is: it contains $\mathbb{Q}(i)$, it is algebraic over $\mathbb{Q}$ and so over $\mathbb{Q}(i)$, and it is algebraically closed by @prop:aclo-qbar-closed.
2. The monic polynomials are $x$ and $x + 1$ of degree 1, and $x^2$, $x^2 + 1$, $x^2 + x$, $x^2 + x + 1$ of degree 2, with one variable each. In the field $E_1$ the class of $x_x$ is 0, that of $x_{x+1}$ is 1, that of $x_{x^2}$ is 0 and that of $x_{x^2+1}$ is 1, since $x^2 + 1 = (x + 1)^2$. The class of $x_{x^2+x}$ is 0 or 1, depending on $\mathfrak{m}$. The class of $x_{x^2+x+1}$ is not in $\mathbb{F}_2$, since $x^2 + x + 1$ has no root there.
3. We need $5$, $8$ and $9$ to divide $n!$. The number $5! = 120$ is not divisible by 9, and $6! = 720 = 16 \cdot 45$ is divisible by all three. So $n = 6$.
:::

::: answer chk:aclo-countable
1. Seven numbers: $(\sqrt 3 - 1)/2 \approx 0.366$ from $2x^2 + 2x - 1$, $\sqrt 2 - 1 \approx 0.414$ from $x^2 + 2x - 1$, $1/2$ from $2x - 1$, $(\sqrt 5 - 1)/2 \approx 0.618$ from $x^2 + x - 1$, $\sqrt 2/2 \approx 0.707$ from $2x^2 - 1$, $\sqrt 3 - 1 \approx 0.732$ from $x^2 + 2x - 2$, and $(\sqrt{17} - 1)/4 \approx 0.781$ from $2x^2 + x - 2$.
2. $f = 2x - 1$ and $f' = 2$, so $M = 2$ and $c = 1/2$, with $d = 1$. For $p/q = 1/3$: $|1/2 - 1/3| = 1/6$ and $c/q = 1/6$. The bound holds with equality.
3. $L = 0.110001000000000000000001000000\dots$, with ones in the places 1, 2, 6 and 24. For $n = 4$, $n! = 24$ and $(n+1)! = 120$. The exponents are $96 - 120 = -24$ for $d = 4$ and $120 - 120 = 0$ for $d = 5$.
:::

::: answer chk:aclo-independence
1. If $f(x^2, y^3) = 0$, then the polynomial $f(X^2, Y^3)$ in $\mathbb{Q}[X, Y]$ is 0. Distinct monomials $X^aY^b$ of $f$ go to distinct monomials $X^{2a}Y^{3b}$, so $f = 0$. With $u = x^2$, $v = y^3$ and $w = xy$, the relation $w^6 = u^3v^2$ shows that the three are dependent.
2. $\{x, y\}$ is independent, and $x + y \in \mathbb{Q}(x, y)$ is algebraic over $\mathbb{Q}(x, y)$. By @lem:aclo-adjoin, $\{x, y, x + y\}$ is dependent. The polynomial $x_3 - x_1 - x_2$ vanishes on it.
3. $S' = \{x\}$. The element $t = xy$ lies in $\mathbb{Q}(x, y)$, so it is algebraic over $K(S)$. If it were algebraic over $\mathbb{Q}(x)$, then so would $y = t/x$ be. The polynomial $xY - t$ over $\mathbb{Q}(x, t)$ has the root $y$.
:::

::: answer chk:aclo-bases
1. The field is $\mathbb{Q}(x, y, z)$, since $xy/z$ lies in it. A basis is $\{x, y, z\}$, and the transcendence degree is 3.
2. The rows are $(2x, -2y)$ and $(1, -1)$, with determinant $2y - 2x \neq 0$. The rank is 2, so the two are independent. Indeed $x + y = (x^2 - y^2)/(x - y)$, so they generate $\mathbb{Q}(x, y)$.
3. An algebraic closure of $\mathbb{Q}(t)$ is countable by @exr:aclo-countable-closure, and $\mathbb{C}$ is not. In terms of degrees, it has transcendence degree 1 over $\mathbb{Q}$, and $\mathbb{C}$ has uncountable transcendence degree.
:::

::: answer chk:aclo-luroth
1. $t^3$ and $t + 1$ are coprime, so the degree is $\max(3, 1) = 3$. For $(2t + 1)/(t - 3)$, $ad - bc = -6 - 1 = -7 \neq 0$, so the degree is 1 and $\mathbb{Q}(u) = \mathbb{Q}(t)$.
2. Put $s = t^2$. Then $M = \mathbb{Q}(s^3, s^2 + s) \subseteq \mathbb{Q}(s)$. The degree $[\mathbb{Q}(s) : M]$ divides $[\mathbb{Q}(s) : \mathbb{Q}(s^3)] = 3$ and $[\mathbb{Q}(s) : \mathbb{Q}(s^2 + s)] = 2$, so it is 1. So $u = t^2$.
3. $x = (1 - 1/9)/(1 + 1/9) = 4/5$ and $y = (2/3)/(10/9) = 3/5$. With $t = q/p = 1/3$ the formula gives $(8, 6, 10)$, twice the triple $(4, 3, 5)$.
:::

## Exercises

::: solution exr:aclo-real-algebraic
$x^2 + 1$ has no root in $A \subseteq \mathbb{R}$. Let $\alpha \in \overline{\mathbb{Q}}$. Its conjugate $\bar\alpha$ is a root of the same rational polynomial, so $\bar\alpha \in \overline{\mathbb{Q}}$. Since $i \in \overline{\mathbb{Q}}$, the real numbers $a = (\alpha + \bar\alpha)/2$ and $b = (\alpha - \bar\alpha)/2i$ lie in $\overline{\mathbb{Q}}$, so in $A$. Then $\alpha = a + bi \in A(i)$. Conversely $A(i) \subseteq \overline{\mathbb{Q}}$. So $\overline{\mathbb{Q}} = A(i)$, and $[\overline{\mathbb{Q}} : A] = 2$.
:::

::: solution exr:aclo-qpi
No: $\pi$ is transcendental by @prop:aclo-hermite-lindemann. So $\{\pi\}$ is a transcendence basis, and the transcendence degree is 1. The map $t \mapsto \pi$ is an isomorphism $\mathbb{Q}(t) \to \mathbb{Q}(\pi)$, so $[\mathbb{Q}(\pi) : \mathbb{Q}(\pi^2)] = [\mathbb{Q}(t) : \mathbb{Q}(t^2)] = 2$ by @lem:aclo-rational-degree. Yes: $\pi^2$ is transcendental too, so both fields are isomorphic to $\mathbb{Q}(t)$.
:::

::: solution exr:aclo-basis-examples
1. The field is algebraic over $\mathbb{Q}(x, y, z)$, since $\sqrt{xy}$ is a root of $X^2 - xy$ and $(x + y)/z$ lies in $\mathbb{Q}(x, y, z)$. A basis is $\{x, y, z\}$, and the degree is 3.
2. The field is algebraic over $\mathbb{Q}(x)$, so the degree is 1 with the basis $\{x\}$. It equals $\mathbb{Q}(x^{1/6})$, since $x^{1/6} = x^{1/2}/x^{1/3}$, so $\{x^{1/6}\}$ is another basis.
3. The field contains $x = ((x + y) + (x - y))/2$ and $y$, so it is $\mathbb{Q}(x, y)$, of degree 2. Both $\{x, y\}$ and $\{x + y, x - y\}$ are bases.
:::

::: solution exr:aclo-sin-one
Suppose that $\sin 1$ is algebraic. Then $\cos 1$ is a root of $X^2 - (1 - \sin^2 1)$, whose coefficients are algebraic, so $\cos 1 \in \overline{\mathbb{Q}}$ by @prop:aclo-qbar-closed. Then $e^i = \cos 1 + i \sin 1$ is algebraic. But $i$ is algebraic and nonzero, so $e^i$ is transcendental by @prop:aclo-hermite-lindemann. The same argument works for $\cos 1$. If $\ln 3$ were algebraic, it would be nonzero, and $e^{\ln 3} = 3$ would be transcendental.
:::

::: solution exr:aclo-fp-count
An element of degree less than 4 over $\mathbb{F}_2$ lies in a proper subfield of $\mathbb{F}_{16}$, which is $\mathbb{F}_4$ or $\mathbb{F}_2$. So there are $16 - 4 = 12$ elements of degree exactly 4. An element of degree a proper divisor of 12 lies in $\mathbb{F}_{2^6}$ or $\mathbb{F}_{2^4}$, whose intersection is $\mathbb{F}_{2^2}$. So there are $4096 - (64 + 16 - 4) = 4020$ elements of degree exactly 12. Each monic irreducible polynomial of degree 12 has 12 of them as roots, so there are $4020/12 = 335$ such polynomials.
:::

::: solution exr:aclo-two-factorial
Let $b \geq 2$, $q_n = b^{n!}$ and $p_n/q_n = \sum_{k=1}^{n} b^{-k!}$. The rest of the series is positive and at most
$$ \sum_{j \geq (n+1)!} b^{-j} = \frac{b}{b - 1}\,b^{-(n+1)!} \leq \frac{2}{q_n^{\,n+1}} . $$
The first inequality is strict, since the series skips many powers. Given $m$, take $n \geq m$. Since $q_n \geq 2$, $2/q_n^{n+1} \leq 1/q_n^n \leq 1/q_n^m$. So $0 < |x - p_n/q_n| < 1/q_n^m$ with $q_n \geq 2$. For $b = 2$ this is the first statement.
:::

::: solution exr:aclo-symmetric-independent
Let $E = \mathbb{Q}(x + y, xy)$. The elements $x$ and $y$ are roots of $T^2 - (x + y)T + xy \in E[T]$, so $\mathbb{Q}(x, y)$ is algebraic over $E$. By @thm:aclo-degree-invariant, part 1, the set $\{x + y, xy\}$ contains a transcendence basis $B$ of $E$, and then $\mathbb{Q}(x, y)$ is algebraic over $\mathbb{Q}(B)$. So $B$ is a transcendence basis of $\mathbb{Q}(x, y)$, and $|B| = 2$. So $B = \{x + y, xy\}$, which is independent. For three variables, $x_1, x_2, x_3$ are the roots of $T^3 - e_1T^2 + e_2T - e_3$, and the same argument gives $|B| = 3$.
:::

::: solution exr:aclo-cone
Write $R = \mathbb{Q}[x, y]$. The quotient $R[z]/(z^2 - x^2 - y^2)$ is a free $R$-module with basis $1, z$, so $R$ maps into it injectively, and $x$ and $y$ are independent in $F$. The field $F$ is $\mathbb{Q}(x, y)(z)$ with $z^2 = x^2 + y^2$, algebraic over $\mathbb{Q}(x, y)$. So $\operatorname{trdeg}_{\mathbb{Q}} F = 2$.

In $F$, $z \neq 0$. Let $u = x/z$ and $v = y/z$, so $u^2 + v^2 = 1$ and $F = \mathbb{Q}(z, u, v)$. The field $F$ is algebraic over $\mathbb{Q}(z, u)$, since $v^2 = 1 - u^2$, so $\{z, u\}$ is a transcendence basis, and $u$ is transcendental over $K = \mathbb{Q}(z)$. So $K(u, v)$ is the function field of the circle over $K$. By @prop:aclo-circle, $K(u, v) = K(t)$ with
$$ t = \frac{v}{1 + u} = \frac{y/z}{1 + x/z} = \frac{y}{z + x} . $$
So $F = \mathbb{Q}(z, t)$. It has transcendence degree 2 and two generators, so $z$ and $t$ are independent, and $F$ is purely transcendental.
:::

::: solution exr:aclo-t-squared
For $u = t^2$, @lem:aclo-rational-degree with $f = t^2$, $g = 1$ gives degree 2 and the minimal polynomial $X^2 - t^2$. For $u = t^3/(t + 1)$, the polynomials $t^3$ and $t + 1$ are coprime, since $-1$ is not a root of $t^3$. The degree is $\max(3, 1) = 3$, and the minimal polynomial is $X^3 - u(X + 1) = X^3 - uX - u$. For $u = (at + b)/(ct + d)$ with $ad - bc \neq 0$ the numerator and denominator are coprime and $u \notin \mathbb{Q}$, so the degree is 1 and $\mathbb{Q}(u) = \mathbb{Q}(t)$. If $ad - bc = 0$, then $u$ is a constant or undefined.
:::

::: solution exr:aclo-countable-closure
Let $E/K$ be algebraic with $K$ countable. The ring $K[x]$ is countable, since a polynomial is a finite list of elements of $K$ (@prop:card-finite-sequences). Each $\alpha \in E$ is a root of a nonzero polynomial in $K[x]$, and each such polynomial has finitely many roots in $E$. So $E$ is a countable union of finite sets, and it is countable by @prop:card-countable-union. This applies to $\overline{\mathbb{F}}_p$ and $\overline{\mathbb{Q}}$, and to an algebraic closure of $\mathbb{Q}(t)$, since $\mathbb{Q}(t)$ is countable as a set of quotients of pairs of polynomials. The field $\mathbb{C}$ is uncountable, so it is isomorphic to none of them.
:::

::: solution exr:aclo-compute
1. `Digits(30)` is `110001000000000000000001000000`. The partial sums are $p_1/q_1 = 1/10$, $p_2/q_2 = 11/100$, $p_3/q_3 = 110001/10^6$ and $p_4/q_4 = 110001000000000000000001/10^{24}$.
2. The exponent $d \cdot n! - (n+1)!$ is, for $d = 2, 3, 4$: $0, 1, 2$ for $n = 1$; $-2, 0, 2$ for $n = 2$; $-12, -6, 0$ for $n = 3$; $-72, -48, -24$ for $n = 4$. The quantity lies between $10^e$ and $2 \cdot 10^e$ for the exponent $e$. So it is below $10^{-20}$ exactly for $n = 4$ and $d = 2, 3, 4$.
3. `SqrtTwoMin(1000)` is $0.3431\dots = 6 - 4\sqrt 2$, attained at $q = 2$. The bound is $1/(2\sqrt 2 + 1) = 0.2612\dots$, so it holds with room to spare.
4. With `Elementary(3, k)` and `PowerSum(3, 2)` the rank is 3, so the degree is 3. The single polynomial $x^2 + y^2 + z^2$ gives rank 1, and degree 1.
:::

::: solution exr:aclo-lean
The lemma gives a Liouville number for $m = 10$, with the side condition $2 \leq 10$ proved by `norm_num`. Then `Liouville.transcendental` turns it into transcendence over $\mathbb{Z}$.

```lean
example : Transcendental ℤ (liouvilleNumber 10) := by
  exact (liouville_liouvilleNumber (by norm_num)).transcendental
```
:::

::: solution exr:aclo-countable-construction
Each $E_n$ is finite over $E_{n-1}$, so the union $E$ is algebraic over $K$ by @thm:fext-algebraic-tower. It is a field, as a union of a chain. Let $f \in E[x]$ have degree at least 1, and let $\beta$ be a root of $f$ in some extension of $E$ (@cor:rquo-root-exists). Then $\beta$ is algebraic over $E$, so over $K$, by @thm:fext-algebraic-tower. Its minimal polynomial over $K$ is monic of degree at least 1, so it is $f_N$ for some $N$. The polynomial $f_N$ splits over $E_N$ as $\prod_i (x - \gamma_i)$, and $\beta$ is one of its roots, so $\beta = \gamma_i$ for some $i$. So $\beta \in E_N \subseteq E$, and $E$ is algebraically closed.
:::

::: solution exr:aclo-cbrt2
If $|\alpha - p/q| \geq 1$, the bound holds. Otherwise $|p/q| < \alpha + 1$. The integer $p^3 - 2q^3$ is not 0, since $\alpha$ is irrational, so
$$ \Big|\alpha - \frac pq\Big| = \frac{|p^3 - 2q^3|}{q^3\,|p^2/q^2 + \alpha p/q + \alpha^2|} \geq \frac{1}{q^3\big((\alpha + 1)^2 + \alpha(\alpha + 1) + \alpha^2\big)} . $$
The denominator is $(3\alpha^2 + 3\alpha + 1)q^3 \approx 9.54\,q^3$, which gives $0.105/q^3$. The proof of @thm:aclo-liouville uses $f = x^3 - 2$ and $M = 3(\alpha + 1)^2 \approx 15.32$, so it gives only $c \approx 0.065$. The true least value of $q^3|\alpha - p/q|$ for $q \leq 2000$ is $0.2599$, at $p = q = 1$.
:::

::: solution exr:aclo-tower-additive
The sets are disjoint, since each element of $B$ lies in $L$ and is algebraic over $L$, while $C$ is independent over $L$.

Independence. Let $f$ be a polynomial over $K$ with $f(b_1, \dots, b_r, c_1, \dots, c_s) = 0$ for distinct $b_i \in B$ and $c_j \in C$. Write $f = \sum_\gamma g_\gamma(X)\,Y^\gamma$ as a sum over monomials $Y^\gamma$ in the $c$-variables. Since $C$ is independent over $L$ and $g_\gamma(b) \in L$, all $g_\gamma(b) = 0$. Since $B$ is independent over $K$, all $g_\gamma = 0$. So $f = 0$.

Algebraic. The elements of $M$ algebraic over $K(B \cup C)$ form a field. It contains $C$, and it contains $L$, since $L$ is algebraic over $K(B)$. So it contains $L(C)$. The field $M$ is algebraic over $L(C)$, so it is algebraic over $K(B \cup C)$ by @thm:fext-algebraic-tower. So $B \cup C$ is a transcendence basis, and $|B \cup C| = |B| + |C|$ since the union is disjoint.
:::

::: solution exr:aclo-c-subfield
Let $B$ be a transcendence basis of $\mathbb{C}/\mathbb{Q}$. It is infinite, since $\mathbb{C}$ is uncountable. Take $b \in B$ and $B' = B \setminus \{b\}$, so $|B'| = |B|$. Let $L'$ be the set of complex numbers algebraic over $\mathbb{Q}(B')$. It is algebraically closed by @prop:aclo-qbar-closed, and $B'$ is a transcendence basis of $L'/\mathbb{Q}$. So $\operatorname{trdeg}_{\mathbb{Q}} L' = |B'| = |B|$, and $L' \cong \mathbb{C}$ by @prop:aclo-closed-isomorphic. But $b \notin L'$, since $b$ is transcendental over $\mathbb{Q}(B')$. So $L'$ is a proper subfield.
:::

::: solution exr:aclo-galois-qbar
Let $F_n = \mathbb{Q}(\sqrt{p_1}, \dots, \sqrt{p_n})$. By the assumption, $x^2 - p_{n+1}$ is the minimal polynomial of $\sqrt{p_{n+1}}$ over $F_n$. Build $\sigma_n \colon F_n \to F_n$ by induction. Let $\sigma_0$ be the identity of $\mathbb{Q}$. Given $\sigma_n$, which fixes $p_{n+1}$, @thm:splf-extension extends it to $F_{n+1}$ with $\sqrt{p_{n+1}} \mapsto \varepsilon_{n+1}\sqrt{p_{n+1}}$. Each $\sigma_n$ is an automorphism of $F_n$, and $\sigma_{n+1}$ extends $\sigma_n$. Their union is an automorphism $\sigma$ of $F$. Different sign sequences give different $\sigma$, and there are uncountably many sequences.

By @thm:aclo-uniqueness with $L = C = \overline{\mathbb{Q}}$ and $K = F$, each $\sigma$ extends to a homomorphism $\tau \colon \overline{\mathbb{Q}} \to \overline{\mathbb{Q}}$. Part 2 applies, since $\overline{\mathbb{Q}}$ is algebraic over $\sigma(F) = F$, so $\tau$ is an automorphism. Different $\sigma$ give different $\tau$.
:::

::: solution exr:aclo-luroth-subfield
With $w = t + 1/t$ we have $a = t^2 + t^{-2} = w^2 - 2$ and $b = t^3 + t^{-3} = w^3 - 3w = w(a - 1)$. So $M \subseteq \mathbb{Q}(w)$, and $w = b/(a - 1) \in M$, since $a \neq 1$. So $M = \mathbb{Q}(w)$ with $u = t + 1/t = (t^2 + 1)/t$, and $[\mathbb{Q}(t) : M] = 2$ by @lem:aclo-rational-degree. In general @thm:aclo-luroth gives $M = \mathbb{Q}(u)$ with $u \notin \mathbb{Q}$. Then $u$ is transcendental by @lem:aclo-rational-degree, and $\mathbb{Q}(u) \cong \mathbb{Q}(t)$ by @prop:fext-transcendental.
:::

::: solution exr:aclo-liouville-1844
Let $x = \sum_k a_k 10^{-k!}$ and let $p_n/q_n$ be the partial sum up to $n$, with $q_n = 10^{n!}$. The rest is positive and at most $2\sum_{k > n} 10^{-k!} < 4 \cdot 10^{-(n+1)!} = 4/q_n^{n+1}$. Since $q_n \geq 10$, this is less than $1/q_n^n$, and the argument of @ex:aclo-liouville-constant applies. The decimal expansion of $x$ has the digit $a_k$ in the place $k!$ and 0 elsewhere, with no 9, so different sequences give different numbers. The sequences in $\{1, 2\}$ form an uncountable set, so there are uncountably many Liouville numbers.

For density, let $x$ be a Liouville number and $r = a/b$ rational with $b \geq 1$. Given $m$, take $p/q$ with $0 < |x - p/q| < 1/q^n$, where $n$ is so large that $2^{n - m} \geq b^m$. Then $x + r - (pb + aq)/(qb) = x - p/q$, and $1/q^n \leq 1/(qb)^m$, since $q^{n-m} \geq 2^{n-m} \geq b^m$. So $x + r$ is a Liouville number. The numbers $x + r$, $r \in \mathbb{Q}$, are dense in $\mathbb{R}$.
:::

::: solution exr:aclo-cantor-1874
A polynomial of height $N$ has $n \leq N$ and $|a_i| \leq N$, so there are finitely many of them. The roots of the polynomials of height at most $N$ form a finite set, and listing these sets for $N = 1, 2, \dots$ lists all real algebraic numbers.

Height 1: $x$, with root 0. Height 2: $x - 1$ and $x + 1$, with roots $\pm 1$; the polynomial $x^2$ is reducible. Height 3: $x \pm 2$ and $2x \pm 1$, with roots $\pm 2$ and $\pm 1/2$, and $x^2 + 1$ with no real root. The polynomials $x^2 - 1$, $x^2 \pm x$ and $x^3$ are reducible, and $2x^2$ is not primitive. Height 4 has 12 real numbers: $\pm 3$ and $\pm 1/3$ from $x \pm 3$ and $3x \pm 1$, $\pm\sqrt 2$ from $x^2 - 2$, $\pm \sqrt 2/2$ from $2x^2 - 1$, and $(\pm 1 \pm \sqrt 5)/2$ from $x^2 \pm x - 1$.
:::
