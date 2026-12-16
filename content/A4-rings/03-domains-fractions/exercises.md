---
title: Exercises
---

::: exercise exr:idom-is-domain {level=1}
Which of these rings are integral domains? Give a reason for each answer.

1. $\mathbb{Z}/15$ and $\mathbb{Z}/13$.
2. $(\mathbb{Z}/4)[x]$.
3. $\mathbb{Q} \times \mathbb{Q}$.
4. The set of the complex numbers $a + 2bi$ with $a, b \in \mathbb{Z}$.
5. The ring of the diagonal $2 \times 2$ real matrices.
:::

::: exercise exr:idom-char-product {level=1}
1. Find the characteristic of $\mathbb{Z}/4 \times \mathbb{Z}/6$, of $\mathbb{Z}/5 \times \mathbb{Z}/5$ and of $\mathbb{Z} \times \mathbb{Z}/2$.
2. Let $R$ and $S$ be rings with positive characteristics $m$ and $n$. Show that $\operatorname{char}(R \times S) = \operatorname{lcm}(m, n)$.
3. Which of the three rings in part 1 are domains?
:::

::: exercise exr:idom-units-sqrt-minus-two {level=1}
In $\mathbb{Z}[\sqrt{-2}]$:

1. find the units;
2. find all elements of norm $2$, of norm $3$ and of norm $6$;
3. show that $2 + \sqrt{-2} = \sqrt{-2}\,(1 - \sqrt{-2})$, and compare the factorizations $6 = 2 \cdot 3$ and $6 = (2 + \sqrt{-2})(2 - \sqrt{-2})$ with those of $6$ in $\mathbb{Z}[\sqrt{-5}]$.
:::

::: exercise exr:idom-norm-mult {level=2}
1. Prove the identity $(a^2 - db^2)(c^2 - de^2) = (ac + dbe)^2 - d(ae + bc)^2$ by expanding both sides.
2. Take $d = -1$. Use $5 = 1^2 + 2^2$ and $13 = 2^2 + 3^2$ to write $65$ as a sum of two squares in two ways. (Hint: use $(1 + 2i)(2 + 3i)$ and $(1 + 2i)(2 - 3i)$.)
3. Take $d = 2$. Use $7 = 3^2 - 2 \cdot 1^2$ to find integers $u$ and $v$ with $49 = u^2 - 2v^2$ and $v \neq 0$.
:::

::: exercise exr:idom-sqrt3-units {level=2}
1. Show that $2 + \sqrt 3$ is a unit of $\mathbb{Z}[\sqrt 3]$, and deduce that $\mathbb{Z}[\sqrt 3]$ has infinitely many units.
2. Show that no element of $\mathbb{Z}[\sqrt 3]$ has norm $-1$. (Hint: work modulo $3$.)
3. Show that the units of $\mathbb{Z}[\sqrt 3]$ are the numbers $\pm(2 + \sqrt 3)^n$ with $n \in \mathbb{Z}$, by the method of @prop:idom-sqrt2-units.
:::

::: exercise exr:idom-finite-char {level=2}
Let $R$ be a finite ring with $n$ elements.

1. Show that $\operatorname{char} R$ is positive and divides $n$. (Hint: the additive order of $1$ in the group $(R, +)$.)
2. Let $R$ be a domain of characteristic $p$. Use Cauchy's theorem (@thm:act-cauchy) for the group $(R, +)$ to show that $n$ is a power of $p$, without the vector spaces of A2.
3. Find a ring with $12$ elements and characteristic $6$.
:::

::: exercise exr:idom-frac-gaussian {level=2}
1. Show that $\mathbb{Q}(i)$ is a subfield of $\mathbb{C}$ and that every element of $\mathbb{Q}(i)$ is a quotient of two Gaussian integers. Deduce that $\Phi : \operatorname{Frac} \mathbb{Z}[i] \to \mathbb{Q}(i)$ of @thm:idom-universal is an isomorphism.
2. Write $\dfrac{3 + 4i}{1 - 2i}$ and $\dfrac{2 + i}{1 + i}$ in the form $r + si$. Does $1 - 2i$ divide $3 + 4i$ in $\mathbb{Z}[i]$? Does $1 + i$ divide $2 + i$?
:::

::: exercise exr:idom-frac-x2 {level=2}
Let $F$ be a field, and let $R = F[x^2]$ be the set of the polynomials in $F[x]$ that have only even powers of $x$.

1. Show that $R$ is a subring of $F[x]$, so a domain.
2. By @cor:idom-smallest-field, $\operatorname{Frac} R$ is a copy of the set $L$ of the quotients $f/g$ in $F(x)$ with $f, g \in R$. Show that $x \notin L$.
3. Let $\operatorname{char} F \neq 2$. Show that $L$ is the set of the $h$ in $F(x)$ with $h(-x) = h(x)$. (Hint: multiply the numerator and the denominator of $h = f/g$ by $g(-x)$.)
:::

::: exercise exr:idom-zp-ideals {level=2}
Let $p$ be a prime.

1. Show that every nonzero ideal of $\mathbb{Z}_{(p)}$ is $p^k\mathbb{Z}_{(p)}$ for exactly one $k \geq 0$. (Hint: take an element of the ideal with the least $k$ in @eq:idom-zp-form.)
2. Deduce that every ideal of $\mathbb{Z}_{(p)}$ is principal, and that the ideals form a chain.
3. Show that $\mathbb{Z}_{(p)}/p\mathbb{Z}_{(p)}$ is a field with $p$ elements.
:::

::: exercise exr:idom-universal-localization {level=3}
Let $R$ be a domain, and let $S$ be a multiplicative set with $0 \notin S$. Let $\varphi : R \to T$ be a ring homomorphism to a commutative ring $T$ such that $\varphi(s)$ is a unit of $T$ for every $s$ in $S$.

1. Show that there is exactly one ring homomorphism $\Phi : S^{-1}R \to T$ with $\Phi(a/1) = \varphi(a)$ for all $a$ in $R$, and that $\Phi(a/s) = \varphi(a)\varphi(s)^{-1}$.
2. Explain why @thm:idom-universal is the case $S = R \setminus \{0\}$.
3. Find the ring homomorphisms from $\mathbb{Z}[\tfrac12]$ to $\mathbb{Z}/5$, and show that there is none from $\mathbb{Z}[\tfrac12]$ to $\mathbb{Z}/4$.
:::

::: exercise exr:idom-frobenius-onto {level=3}
Let $p$ be a prime.

1. Let $F$ be a finite field of characteristic $p$. Show that every element of $F$ has exactly one $p$-th root in $F$. In $\mathbb{F}_9$ of @ex:idom-frobenius-f9, find the cube root of $\alpha$.
2. Show that $x$ is not a $p$-th power in $\mathbb{F}_p(x)$. (Hint: compare degrees in $f^p = xg^p$.)
3. Deduce that the Frobenius map of the infinite field $\mathbb{F}_p(x)$ is one to one but not onto.
:::

::: exercise exr:idom-finite-ideals {level=3}
Let $R$ be an integral domain with only finitely many ideals.

1. For $a \neq 0$ in $R$, show that $(a^n) = (a^{n+1})$ for some $n \geq 1$.
2. Deduce that $a$ is a unit, so that $R$ is a field.
3. Give an example of a ring with finitely many ideals that is not a field.
:::

::: exercise exr:idom-subrings-q {level=3}
Let $A$ be a subring of $\mathbb{Q}$. Note that $A$ contains $\mathbb{Z}$, since it contains $1$.

1. Let $a/b \in A$ in lowest terms. Show that $1/b \in A$. (Hint: use Bézout's theorem, @thm:bezout.)
2. Let $P$ be the set of the primes $p$ with $1/p \in A$, and let $S$ be the set of the products of primes in $P$, with $1$ as the empty product. Show that $S$ is a multiplicative set and that $A = S^{-1}\mathbb{Z}$.
3. Deduce that the subrings of $\mathbb{Q}$ correspond one to one to the sets of primes. Which set gives $\mathbb{Z}$, which gives $\mathbb{Q}$, and which gives $\mathbb{Z}_{(3)}$?
:::

::: exercise exr:idom-gauss-fermat {level=4 source=gauss1801}
Gauss gave a proof of Fermat's theorem by the binomial theorem in his *Disquisitiones Arithmeticae* of 1801.

1. Let $a_1, \dots, a_k$ be elements of a commutative ring of prime characteristic $p$. Show that $(a_1 + \dots + a_k)^p = a_1^p + \dots + a_k^p$.
2. Deduce that $a^p \equiv a \pmod p$ for every integer $a \geq 0$, by writing $a = 1 + 1 + \dots + 1$.
3. Gauss used the multinomial coefficients instead: show directly that $p$ divides the coefficient $p!/(e_1! \cdots e_k!)$ of $a_1^{e_1} \cdots a_k^{e_k}$ in $(a_1 + \dots + a_k)^p$, unless one $e_j$ equals $p$.
4. Count the strings of length $p$ over an alphabet of $a$ letters that are not all one letter, and group them by the cyclic shifts. Deduce $a^p \equiv a \pmod p$ a third time.
:::

::: exercise exr:idom-pell {level=4 source=lenstra2002}
Let $d > 1$ be an integer that is not a square.

1. Show that the solutions of $x^2 - dy^2 = 1$ in integers are the elements $x + y\sqrt d$ of norm $1$ in $\mathbb{Z}[\sqrt d]$, and that they form a subgroup of index $1$ or $2$ in $\mathbb{Z}[\sqrt d]^{\times}$.
2. Accept that there is a unit $u \neq \pm 1$, as the number theory volume proves. Show that there is a least unit $\varepsilon > 1$, and that the units are the numbers $\pm \varepsilon^n$ with $n \in \mathbb{Z}$.
3. For $d = 7$, find $\varepsilon$ by a search over $b = 1, 2, 3, \dots$, and show that no unit has norm $-1$.
4. For $d = 61$, accept that $\varepsilon = 29718 + 3805\sqrt{61}$. Check that $N(\varepsilon) = -1$, and find the least solution of $x^2 - 61y^2 = 1$ in positive integers.
:::

::: exercise exr:idom-units-compute {level=2 compute=true}
Use the package `quadint` of @alg:idom-factor-norm.

1. For $d = 2, 3, 5, 6, 7, 13$, list the units of $\mathbb{Z}[\sqrt d]$ with $\lvert b \rvert \leq 10^5$. Find the least unit $\varepsilon > 1$, and check that every unit in the list is $\pm \varepsilon^n$.
2. For which of these $d$ is there a unit of norm $-1$?
3. For $d = -5$, list the factorizations of $6$, $9$, $14$ and $21$. Which of them have more than one factorization?
:::

## Talk about it

- Cancellation is so natural in $\mathbb{Z}$ that it is easy to forget it is a theorem. Discuss with a friend where you used cancellation in school algebra, and which of these steps fail modulo $6$.
- The proof that a finite domain is a field does not find the inverse. Talk about how one would find $a^{-1}$ in practice, in $\mathbb{Z}/p$ and in $\mathbb{F}_9$.
- Explain to a friend why the rationals, the rational functions and $\mathbb{Q}(i)$ are three cases of one construction, and why the construction fails for $\mathbb{Z}/6$.
- A small project: for each $d$ from $-10$ to $-1$, find the elements of $\mathbb{Z}[\sqrt d]$ of norm at most $30$, and look for numbers with two different factorizations.
