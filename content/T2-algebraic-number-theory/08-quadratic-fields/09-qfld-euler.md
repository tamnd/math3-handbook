---
title: Euler's polynomial
---

In 1772 Euler remarked that $x^2 - x + 41$ is a prime for $x = 1, \dots, 40$ [@euler1772]. With $n = x - 1$ this is $n^2 + n + 41$ for $n = 0, \dots, 39$. Forty primes in a row from one polynomial (@fig:qfld-euler) need a reason. The reason is that a field has class number $1$.

## Primes and principal ideals

The value $n^2 + n + q$ is the norm of $n + \omega$ with $\omega = (1 + \sqrt{1 - 4q})/2$. If all values up to some bound are primes, then small primes do not divide a norm, so they are inert. A field with no small ideals has few classes.

::: theorem thm:qfld-rabinowitsch (Rabinowitsch) {lean="none: the criterion of Rabinowitsch needs class number one for the discriminant 1 minus 4q and the splitting of small primes, a long proof that Mathlib does not have"}
Let $q \geq 2$ be an integer for which $d = 1 - 4q$ is a fundamental discriminant. Then $n^2 + n + q$ is a prime for all integers $0 \leq n \leq q - 2$ if and only if $h(d) = 1$.
:::

::: proof
For $\omega = (1 + \sqrt d)/2$ we have $\operatorname{N}(x + y\omega) = x^2 + xy + qy^2$.

*Let $h(d) = 1$.* Suppose that $v = n^2 + n + q$ is not a prime for some $0 \leq n \leq q - 2$. Then $1 < v \leq (q - 2)(q - 1) + q = q^2 - 2q + 2 < q^2$ for $q > 1$. So $v$ has a prime factor $p < q$. The product of $n + \omega$ and its conjugate is divisible by $p$, but neither factor is. So $p\mathcal{O}_K$ is not a prime ideal, and there is an ideal of norm $p$. It is principal, so $p = x^2 + xy + qy^2$ with integers $x, y$, or $4p = (2x + y)^2 + (4q - 1)y^2$. Here $y \neq 0$, since $p$ is not a square. Hence $4p \geq 4q - 1$, so $p \geq q$. This is a contradiction.

*Let all the values be primes.* Suppose that $h(d) > 1$. By @prop:idfn-class-bound every class contains an ideal of $\mathcal{O}_K$ of norm at most $\sqrt{\lvert d \rvert/3}$. So some prime ideal of norm at most this bound is not principal. An inert prime is principal, so this ideal has a prime norm $p$, and by @prop:idfn-quadratic-ideals it is $\mathbb{Z}p + \mathbb{Z}(b + \omega)$ with $0 \leq b \leq p - 1$ and $p \mid \operatorname{N}(b + \omega) = b^2 + b + q$. We have
$$ p \leq \sqrt{\frac{4q - 1}{3}} < q, \qquad \text{since } 3q^2 - 4q + 1 = (3q - 1)(q - 1) > 0 . $$
So $b \leq q - 2$, and $b^2 + b + q$ is a prime by assumption. It is divisible by $p$, so it is $p$. But $b^2 + b + q \geq q > p$. This is a contradiction.
:::

For $q = 2$ the theorem says that the one value $n = 0$ gives the prime $2$, and $h(-7) = 1$. The bound $q - 2$ is the best possible, since for $n = q - 1$ the value is $q^2$.

::: figure fig:qfld-euler {fig=t2-qfld-euler width=0.9}
The values $n^2 + n + 41$ for $0 \leq n \leq 45$. A filled point is a prime, and a hollow point is a value that is not prime. The first two of these are $41^2$ at $n = 40$ and $41 \cdot 43$ at $n = 41$.
:::

::: example ex:qfld-lucky (The lucky numbers of Euler)
The fundamental discriminants $1 - 4q$ with $q \geq 2$ and class number $1$ in the range $\lvert d \rvert < 10000$ are $-7, -11, -19, -43, -67, -163$. They give $q = 2, 3, 5, 11, 17, 41$. For $q = 41$ the values $n^2 + n + 41$ run from $41$ to $39 \cdot 40 + 41 = 1601$, and all $40$ of them are primes (@fig:qfld-euler). For $q = 7$ the number $1 - 4q = -27$ is not a fundamental discriminant, and $n = 1$ gives $9$. For $q = 6$ we have $h(-23) = 3$, and $n = 0$ gives $6$.
:::

## How class numbers grow

Is there a larger $q$, with $1 - 4q$ fundamental, for which $n^2 + n + q$ is a prime for all $0 \leq n \leq q - 2$? By the theorem this asks for another field with class number $1$. The answer took more than a century, and we state it without a proof.

::: theorem thm:qfld-class-number-one (Heegner, Baker, Stark) {lean="none: Mathlib does not have the theorem of Heegner, Baker and Stark"}
There are exactly nine imaginary quadratic fields with class number $1$. Their discriminants are
$$ -3, \ -4, \ -7, \ -8, \ -11, \ -19, \ -43, \ -67, \ -163 . $$
:::

Proofs are due to Heegner [@heegner1952], Baker [@baker1966] and Stark [@stark1967]. @fig:qfld-class-numbers shows the class numbers for $-1000 < d < 0$. There are $305$ fundamental discriminants in this range. The largest class number is $36$, at $d = -959$. All nine fields of the theorem are on the left. The class number is $2$ for the $18$ discriminants
$$ \begin{gathered} -15, -20, -24, -35, -40, -51, -52, -88, -91, \\ -115, -123, -148, -187, -232, -235, -267, -403, -427 , \end{gathered} $$
and for no other one down to $-10000$.

::: figure fig:qfld-class-numbers {fig=t2-qfld-class-numbers width=0.95}
The class numbers $h(d)$ of the $305$ fundamental discriminants with $-1000 < d < 0$. The larger points are the nine fields with $h(d) = 1$ and the eighteen fields with $h(d) = 2$. The curve is $\sqrt{\lvert d \rvert}$.
:::

The picture suggests that $h(d)$ grows like $\sqrt{\lvert d \rvert}$, with large jumps. Siegel proved a statement of this kind [@siegel1935]. For every $\delta > 0$ there is a constant $c > 0$ with $h(d) > c\lvert d \rvert^{1/2 - \delta}$ for all fundamental $d < 0$. So each class number belongs to finitely many imaginary fields. The proof gives no way to compute $c$.

For real fields the picture is different. Of the $302$ fundamental discriminants with $0 < d < 1000$, there are $176$ with class number $1$. It is not known whether there are infinitely many real quadratic fields with class number $1$. The reason for the difference is the unit $\varepsilon$, which can be large. A long cycle uses up many reduced forms.

::: check chk:qfld-euler
1. Show directly that $n^2 + n + 17$ is prime for $0 \leq n \leq 15$. Which class number does this give?
2. Show that $n^2 + n + 41$ is divisible by $41$ for infinitely many $n$, and by no prime $p < 41$ for any $n$.
3. For $q = 11$ find the first $n > 9$ for which $n^2 + n + 11$ is a prime again.
:::
