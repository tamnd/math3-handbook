---
title: Irreducible and prime elements
---

F1 defines a prime number in two ways that turn out to agree. A prime $p$ has no divisors except $\pm 1$ and $\pm p$, and Euclid's lemma says that $p \mid ab$ implies $p \mid a$ or $p \mid b$. In a general domain the two properties are different, and each one gets its own name.

## The two definitions

::: definition def:ufd-irreducible (Irreducible element)
An element $p$ of a domain $R$ is an **irreducible element** when $p$ is not zero and not a unit, and $p = ab$ implies that $a$ or $b$ is a unit.
:::

::: lean def:ufd-irreducible
:::

::: definition def:ufd-prime (Prime element)
An element $p$ of a domain $R$ is a **prime element** when $p$ is not zero and not a unit, and $p \mid ab$ implies $p \mid a$ or $p \mid b$.
:::

::: lean def:ufd-prime
:::

So an irreducible element has only the trivial factorizations $p = u \cdot (u^{-1}p)$. In $\mathbb{Z}$ the irreducible elements are the numbers $\pm p$ for the primes $p$, and by @thm:euclid-lemma they are also the prime elements. In $F[x]$ the irreducible elements are the [[irreducible-polynomial|irreducible polynomials]] of A2, and @lem:minp-euclid shows that they are prime too. Both properties pass to associates (@exr:ufd-associate-of-prime).

The prime elements match the prime ideals of Chapter 2.

::: proposition prop:ufd-prime-ideal (Prime elements and prime ideals)
A nonzero element $p$ of a domain $R$ is prime exactly when the principal ideal $(p)$ is a prime ideal.
:::

::: proof
By @def:rquo-prime-ideal, $(p)$ is prime when $(p) \neq R$, and $ab \in (p)$ implies $a \in (p)$ or $b \in (p)$. Now $(p) \neq R$ means that $p$ is not a unit, and $x \in (p)$ means $p \mid x$. So the two conditions say the same thing.
:::

::: lean prop:ufd-prime-ideal
:::

::: proposition prop:ufd-prime-irreducible (A prime element is irreducible)
In a domain every prime element is irreducible.
:::

::: proof
Let $p$ be prime and $p = ab$. Then $p \mid ab$, so $p \mid a$ or $p \mid b$. Say $p \mid a$, so $a = pc$. Then $p = pcb$, and cancellation of $p \neq 0$ gives $cb = 1$. So $b$ is a unit. The case $p \mid b$ is the same.
:::

::: lean prop:ufd-prime-irreducible
:::

The converse fails. The norm finds the counterexample.

## The ring of the numbers a + b√−5

In $R = \mathbb{Z}[\sqrt{-5}]$ the norm is $N(a + b\sqrt{-5}) = a^2 + 5b^2$. It is multiplicative, and the units are $1$ and $-1$, the elements of norm 1 (@prop:idom-units-norm). If $x = yz$, then $N(x) = N(y) N(z)$, so the norm turns a factorization in $R$ into a factorization of a positive integer.

::: proposition prop:ufd-sqrt-minus-five (Factorization fails in Z[√−5])
In $\mathbb{Z}[\sqrt{-5}]$ the elements $2$, $3$, $1 + \sqrt{-5}$ and $1 - \sqrt{-5}$ are irreducible, and none of them is prime. The element $6$ has the two factorizations
$$ 6 = 2 \cdot 3 = (1 + \sqrt{-5})(1 - \sqrt{-5}) , $$
and no factor on the left is an associate of a factor on the right.
:::

::: proof
The four elements have the norms 4, 9, 6 and 6. No element has norm 2 or 3, since $a^2 + 5b^2 \leq 3$ forces $b = 0$, and then $a^2 \in \{2, 3\}$ has no integer solution (@fig:ufd-sqrt-minus-five).

Suppose that one of the four elements is $yz$ with neither factor a unit. Then $N(y) > 1$ and $N(z) > 1$, and $N(y) N(z)$ is 4, 9 or 6. So one of $N(y)$ and $N(z)$ is 2 or 3, which is impossible. So all four are irreducible.

Now $2$ divides $6 = (1 + \sqrt{-5})(1 - \sqrt{-5})$. But $2$ divides neither factor, since $\tfrac12 (1 \pm \sqrt{-5})$ is not in $R$. So $2$ is not prime. In the same way $3$ divides the product and neither factor, and $1 \pm \sqrt{-5}$ divides $2 \cdot 3$ and neither $2$ nor $3$, by the norms: $6 \nmid 4$ and $6 \nmid 9$. Finally, associates have the same norm, and the norms 4 and 9 differ from 6.
:::

::: lean prop:ufd-sqrt-minus-five
:::

::: figure fig:ufd-sqrt-minus-five {fig=a4-ufd-sqrt-minus-five width=0.85}
The lattice $\mathbb{Z}[\sqrt{-5}]$ in the plane, the point $a + b\sqrt{-5}$ at $(a, b\sqrt 5)$. The circles have radius $\sqrt n$ for the norms $n = 1, \dots, 9$. Solid circles carry points of the lattice, and dashed circles carry none. The circles of norm 2 and 3 are dashed, so the elements of norm 4, 6 and 9 cannot split.
:::

So in $\mathbb{Z}[\sqrt{-5}]$ an irreducible element need not be prime, and factorization into irreducible elements is not unique. The rest of the chapter finds conditions on a domain under which both problems go away.

::: pitfall pit:ufd-norm-not-prime (A prime norm and a prime element)
If $N(x)$ is a prime number, then $x$ is irreducible, since the norm of a proper factor would be a proper factor of $N(x)$. The converse is false: $3$ is irreducible in $\mathbb{Z}[\sqrt{-5}]$ with norm 9, and in $\mathbb{Z}[i]$ the prime element $3$ has norm 9 too.
:::

::: check chk:ufd-irreducible
1. Is $5$ irreducible in $\mathbb{Z}[i]$? Is $1 + 2i$?
2. Show that $\sqrt{-5}$ is irreducible and prime in $\mathbb{Z}[\sqrt{-5}]$. Hint: compute $\mathbb{Z}[\sqrt{-5}]/(\sqrt{-5})$.
3. Is $x$ irreducible in $\mathbb{Z}[x]$? Is $2x$?
4. Find all elements of norm 9 in $\mathbb{Z}[\sqrt{-5}]$. Which of them are associates of $3$? Find a factorization of $9$ other than $3 \cdot 3$.
:::
