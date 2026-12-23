---
title: A discriminant in three local parts
---

Let $h(x) = x^3 - 10$ and $E = \mathbb{Q}(\sqrt[3]{10})$. The discriminant of $x^3 - m$ is $-27m^2$, so
$$ \operatorname{disc}h = -2700 = -2^2 \cdot 3^3 \cdot 5^2 , \qquad d_E = -300 = -2^2 \cdot 3 \cdot 5^2 . $$ {#eq:ldif-opening}
The second number is in @prop:nrmd-pure-cubic, since $10 \equiv 1 \pmod 9$. In T2 its proof needs an integral basis, and here the basis contains the strange number $\frac13(1 + \sqrt[3]{10} + \sqrt[3]{10}^{\,2})$. We now look at the completions of $E$ instead. They are in @ex:lext-cube-root-ten.

*The primes $2$ and $5$.* Over $\mathbb{Q}_2$ and over $\mathbb{Q}_5$ the polynomial $x^3 - 10$ is an Eisenstein polynomial. So there is one completion $L$, and $\mathcal{O}_L = \mathbb{Z}_p[\sqrt[3]{10}]$ by @thm:lunr-eisenstein. The basis $1, x, x^2$ of this ring has the discriminant $-2700$. This gives the exponent $2$ for $p = 2$ and also for $p = 5$.

*The prime $3$.* Here $10 = c^3$ with $c \in \mathbb{Z}_3$. So
$$ x^3 - 10 = (x - c)(x^2 + cx + c^2) , $$ {#eq:ldif-opening-three}
and there are two completions, $\mathbb{Q}_3$ and $\mathbb{Q}_3(\zeta_3)$. The quadratic factor has the discriminant $c^2 - 4c^2 = -3c^2$, and $c$ is a unit. So the second completion gives the exponent $1$. The first one gives $0$.

But the polynomial has the exponent $3$. Where are the other two factors $3$? The value of the quadratic factor at $c$ is $3c^2$. The discriminant of a product $h_1h_2$ is $\operatorname{disc}(h_1)\operatorname{disc}(h_2)$ times the square of the product of all differences between a root of $h_1(x)$ and a root of $h_2(x)$. This square is $(3c^2)^2 = 9c^4$. So
$$ -2700 = 1 \cdot (-3c^2) \cdot 9c^4 . $$
The factor $9$ does not belong to one of the two fields. It says that the roots of the two factors are near to each other, that is, that $x^3 - 10$ is a bad polynomial for the prime $3$.

*The other primes.* For $p \neq 2, 3, 5$ the discriminant $-2700$ is a unit in $\mathbb{Z}_p$, and the exponent is $0$.

If we collect the exponents of the fields, we get $2^2 \cdot 3 \cdot 5^2 = 300$. This is $\lvert d_E \rvert$. The computation suggests a program.

1. Define the discriminant for an extension of $\mathbb{Q}_p$, and find rules for it (@sec:ldif-different).
2. Compute it from one polynomial (@sec:ldif-derivative) or from the Galois group (@sec:ldif-hilbert). How large can it be (@sec:ldif-exponent)?
3. Prove that $\lvert d_E \rvert$ is always the product of the local parts (@sec:ldif-local-global), and use this for whole families of fields (@sec:ldif-pure, @sec:ldif-finite).

::: check chk:ldif-opening
1. Do the same for $x^3 - 2$. Which primes occur, and which polynomial do you use for $p = 3$?
2. Let $m \equiv \pm1 \pmod 9$ be squarefree and $m > 1$. Which power of $3$ divides the discriminant of $\mathbb{Q}(\sqrt[3]m)$, and which power divides the discriminant of $x^3 - m$?
3. Find the local parts of the discriminant of $\mathbb{Q}(\sqrt{-5})$.
:::
