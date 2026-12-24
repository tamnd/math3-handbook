---
title: The ring of integers of a cyclotomic field
---

Kummer calculated in $\mathbb{Z}[\zeta_n]$ because its elements are easy to write down. A priori the ring of integers of $\mathbb{Q}(\zeta_n)$ could be larger. For quadratic fields the ring $\mathbb{Z}[\sqrt d]$ is too small when $d \equiv 1 \pmod 4$, and in Chapter 2 we saw a cubic field with no power basis. For $n = p$ a prime we proved the equality in @ex:nrmd-cyclotomic. We now prove it for all $n$, as Chapters 1, 2 and 4 promised.

## Which fields there are

The field $\mathbb{Q}(\zeta_n)$ has the degree $\varphi(n)$ over $\mathbb{Q}$ (A5, @thm:cycl-irreducible). For $n = 1$ and $n = 2$ it is $\mathbb{Q}$. If $n = 2s$ with an odd $s$, then $-\zeta_s$ has the order $2s$, so $\mathbb{Q}(\zeta_{2s}) = \mathbb{Q}(\zeta_s)$, and also $\mathbb{Z}[\zeta_{2s}] = \mathbb{Z}[\zeta_s]$. So we can leave out the numbers $n \equiv 2 \pmod 4$. The other $n$ give different fields, because by @ex:nfld-cyclotomic-w the number of roots of unity in $\mathbb{Q}(\zeta_n)$ is $n$ for even $n$ and $2n$ for odd $n$.

## Prime powers

Let $q = p^k$ be a power of a prime with $q > 2$, and let $m = \varphi(q) = p^{k-1}(p - 1)$. The minimal polynomial of $\zeta_q$ is
$$ \Phi_q(x) = \Phi_p\bigl(x^{q/p}\bigr) = 1 + x^{q/p} + x^{2q/p} + \dots + x^{(p-1)q/p} . $$

::: lemma lem:cyfd-lambda (The prime over $p$)
Let $\lambda = 1 - \zeta_q$. Then $\operatorname{N}(\lambda) = p$, and $(p) = (\lambda)^m$ in the ring of integers of $\mathbb{Q}(\zeta_q)$. So $p$ is totally ramified, and $(\lambda)$ is the only prime over $p$. Its residue field is $\mathbb{F}_p$.
:::

::: proof
The norm of $\lambda$ is the product of its conjugates $1 - \zeta_q^a$ with $1 \leq a < q$ and $p \nmid a$. This is $\Phi_q(1) = p$. For such an $a$ choose $b \geq 1$ with $ab \equiv 1 \pmod q$. Then
$$ \frac{1 - \zeta_q^a}{1 - \zeta_q} = 1 + \zeta_q + \dots + \zeta_q^{a-1} , \qquad \frac{1 - \zeta_q}{1 - \zeta_q^a} = \frac{1 - \zeta_q^{ab}}{1 - \zeta_q^a} = 1 + \zeta_q^a + \dots + \zeta_q^{a(b-1)} . $$ {#eq:cyfd-ratio}
So the quotient and its inverse are both integers, and the quotient is a unit. Hence $p$ is a unit times $\lambda^m$, and $(p) = (\lambda)^m$. The degree is $m$, so $\sum e_i f_i = m$ (@thm:ramk-fundamental) leaves only one prime with $e = m$ and $f = 1$.
:::

::: lean lem:cyfd-lambda
:::

::: proposition prop:cyfd-prime-power (Integers for a prime power)
The ring of integers of $\mathbb{Q}(\zeta_q)$ is $\mathbb{Z}[\zeta_q]$, and the discriminant is $\pm$ a power of $p$.
:::

::: proof
First we look at the discriminant $D$ of $1, \zeta_q, \dots, \zeta_q^{m-1}$. By @prop:nrmd-power-basis it is $\pm\operatorname{N}(\Phi_q'(\zeta_q))$. We differentiate $x^q - 1 = \Phi_q(x)h(x)$, where $h(x) = x^{q/p} - 1$, and put $x = \zeta_q$. This gives $q\zeta_q^{q-1} = \Phi_q'(\zeta_q)h(\zeta_q)$. All three factors are integers, so $\operatorname{N}(\Phi_q'(\zeta_q))$ divides $\operatorname{N}(q) = q^m$. So $D$ is $\pm$ a power of $p$. By @thm:nrmd-index the index of $\mathbb{Z}[\zeta_q]$ in the ring of integers has a square that divides $D$, so the index is a power of $p$.

Now we show that $p$ does not divide the index. The ring $\mathbb{Z}[\zeta_q]$ is also $\mathbb{Z}[\zeta_q - 1]$, and the minimal polynomial of $\zeta_q - 1$ is $g(x) = \Phi_q(x + 1)$. Modulo $p$ we have $\Phi_q(x) \cdot (x - 1)^{q/p} = (x - 1)^q$, so $\Phi_q(x) \equiv (x - 1)^m$ and $g(x) \equiv x^m$. The constant term is $g(0) = \Phi_q(1) = p$. So $g$ is an Eisenstein polynomial at $p$, and by @lem:nrmd-eisenstein $p$ does not divide the index. The index is $1$.
:::

::: lean prop:cyfd-prime-power
:::

## The general case

The passage from prime powers to all $n$ uses the composite of two fields with coprime discriminants.

::: theorem thm:cyfd-integers (Integers of cyclotomic fields)
For every $n \geq 1$ the ring of integers of $\mathbb{Q}(\zeta_n)$ is $\mathbb{Z}[\zeta_n]$, and the numbers $1, \zeta_n, \dots, \zeta_n^{\varphi(n)-1}$ are an integral basis. Only primes that divide $n$ can divide the discriminant.
:::

::: proof
We use induction on the number of primes that divide $n$. For $n = 1$ and $n = 2$ the ring is $\mathbb{Z}$. For a prime power $n > 2$ the statement is @prop:cyfd-prime-power. Now let $n = qs$ with a prime power $q = p^k > 1$, $p \nmid s$ and $s > 1$. Let $K = \mathbb{Q}(\zeta_q)$ and $L = \mathbb{Q}(\zeta_s)$.

By A5, @prop:cycl-compositum the composite $KL$ is $\mathbb{Q}(\zeta_n)$. Its degree is $\varphi(n) = \varphi(q)\varphi(s)$, the product of the degrees. The discriminant of $K$ is $\pm$ a power of $p$ or $1$, and by induction the discriminant of $L$ has only prime factors of $s$. So the two discriminants are coprime. By @thm:nrmd-composite the products $\zeta_q^i\zeta_s^j$ are an integral basis of $\mathbb{Q}(\zeta_n)$, and the discriminant is $d_K^{\varphi(s)}d_L^{\varphi(q)}$. Its prime factors divide $n$. Each product $\zeta_q^i\zeta_s^j$ is a power of $\zeta_n$, so the ring of integers is contained in $\mathbb{Z}[\zeta_n]$. The other inclusion is clear, because $\zeta_n$ is an integer. The powers $\zeta_n^i$ with $i < \varphi(n)$ generate the group $\mathbb{Z}[\zeta_n]$, since $\Phi_n$ is monic, and they are linearly independent.
:::

::: lean thm:cyfd-integers
:::

So $\mathbb{Q}(\zeta_n)$ has a power integral basis for every $n$. The proof also gives a formula for the discriminant.

::: proposition prop:cyfd-discriminant (Discriminant of a cyclotomic field)
For $n \geq 3$ the discriminant of $\mathbb{Q}(\zeta_n)$ is
$$ d = (-1)^{\varphi(n)/2} \, \frac{n^{\varphi(n)}}{\prod_{p \mid n} p^{\varphi(n)/(p-1)}} , $$ {#eq:cyfd-discriminant}
where the product is over the primes that divide $n$.
:::

::: lean prop:cyfd-discriminant
:::

@exr:cyfd-discriminant asks for the proof. For the sign, note that $\mathbb{Q}(\zeta_n)$ has no real embedding for $n \geq 3$, so $r_2 = \varphi(n)/2$, and @prop:nrmd-sign gives the sign. For $n = 1$ and $n = 2$ the discriminant is $1$.

::: example ex:cyfd-discriminants (Small cyclotomic fields)
| $n$ | $\varphi(n)$ | formula | discriminant |
|---|---|---|---|
| $5$ | $4$ | $5^4/5$ | $125$ |
| $7$ | $6$ | $-7^6/7$ | $-16807$ |
| $8$ | $4$ | $8^4/2^4$ | $256$ |
| $9$ | $6$ | $-9^6/3^3$ | $-19683$ |
| $12$ | $4$ | $12^4/(2^4 \cdot 3^2)$ | $144$ |

For $n = 12$ the field is the composite of $\mathbb{Q}(i)$ and $\mathbb{Q}(\sqrt{-3})$. The discriminants are $-4$ and $-3$, and $(-4)^2(-3)^2 = 144$. For $n = 6$ the formula gives $-6^2/(2^2 \cdot 3) = -3$. This is the discriminant of $\mathbb{Q}(\zeta_3)$, as it must be.
:::

::: corollary cor:cyfd-ramified (Ramified primes)
Let $n \not\equiv 2 \pmod 4$. A prime $p$ is ramified in $\mathbb{Q}(\zeta_n)$ exactly when $p$ divides $n$.
:::

::: proof
If $p \nmid n$, then $p$ is unramified by @thm:ramk-cyclotomic. Let $p \mid n$, and let $q$ be the largest power of $p$ that divides $n$. By hypothesis $q > 2$, so $\varphi(q) > 1$. The prime $p$ is totally ramified in $\mathbb{Q}(\zeta_q)$, so by @eq:ramk-tower-ef it is ramified in $\mathbb{Q}(\zeta_n)$.
:::

::: lean cor:cyfd-ramified
:::

In the rest of the chapter an integral basis other than $1, \zeta, \dots, \zeta^{p-2}$ is sometimes better. For $\zeta = \zeta_p$ with $p$ odd the only relation between the $p$ powers of $\zeta$ is $1 + \zeta + \dots + \zeta^{p-1} = 0$, up to a factor.

::: lemma lem:cyfd-basis (Any $p - 1$ powers) {lean="none: the proof that any p minus 1 of the powers of a root of unity form a basis needs a determinant computation that Mathlib does not have"}
Any $p - 1$ of the numbers $1, \zeta, \dots, \zeta^{p-1}$ are an integral basis of $\mathbb{Q}(\zeta_p)$. If a sum $\sum_{i=0}^{p-1} a_i\zeta^i$ with integers $a_i$ is divisible by $p$ in $\mathbb{Z}[\zeta]$ and one of the $a_i$ is $0$, then $p$ divides all $a_i$.
:::

::: proof
The missing power is minus the sum of the others. So the $p - 1$ chosen numbers generate the group $\mathbb{Z}[\zeta]$, which is free of rank $p - 1$. So they are a basis. An element is divisible by $p$ exactly when all its coordinates in an integral basis are divisible by $p$. We use the basis without the power whose coefficient $a_i$ is $0$.
:::

::: check chk:cyfd-integers
1. Find the discriminant of $\mathbb{Q}(\zeta_{16})$ and of $\mathbb{Q}(\zeta_{20})$.
2. Is $\frac{1 + \sqrt5}{2}$ in $\mathbb{Z}[\zeta_5]$? Write it as a sum of powers of $\zeta_5$.
3. In $\mathbb{Z}[\zeta_5]$ the number $1 + \zeta + \zeta^2 + \zeta^3 + \zeta^4$ is divisible by $5$, but its coefficients are not. Why does this not contradict @lem:cyfd-basis?
:::
