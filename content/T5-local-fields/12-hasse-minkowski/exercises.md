---
title: Exercises
---

::: exercise exr:lhmk-two-conics {level=1}
Decide for each equation if it has a rational solution other than $0$. Find a solution or a prime at which there is none.

1. $3x^2 + 7y^2 = 19z^2$
2. $5x^2 + 11y^2 = 21z^2$
:::

::: exercise exr:lhmk-bad-places {level=1}
Find all places at which $x^2 + y^2 = 21z^2$ has no zero.
:::

::: exercise exr:lhmk-small-squares {level=1}
Write $11$, $14$ and $19$ as sums of three squares of whole numbers, and $7$ as a sum of four. Which numbers between $100$ and $120$ are not sums of three squares?
:::

::: exercise exr:lhmk-only-real {level=1}
Give a form of rank $4$ over $\mathbb{Q}$ that has a zero in each $\mathbb{Q}_p$ and none in $\mathbb{R}$. Is this possible for rank $3$?
:::

::: exercise exr:lhmk-three-five {level=2}
1. Write down the signs $(3, 5)_v$ and $(3, 7)_v$ at all places as Legendre symbols or as signs at $2$.
2. Use only the product formula to find $\left(\frac35\right)$ from $\left(\frac53\right)$, and $\left(\frac37\right)$ from $\left(\frac73\right)$.
:::

::: exercise exr:lhmk-primes-two-squares {level=2}
1. Which primes $p$ have the form $x^2 + 2y^2$ with $x, y \in \mathbb{Q}$?
2. Show that these primes have this form with $x, y \in \mathbb{Z}$.
:::

::: exercise exr:lhmk-given-bad {level=2}
Find for each set a form $\langle a, b, -1 \rangle$ that has no zero exactly at the places of the set.

1. $\{3, 5\}$
2. $\{3, \infty\}$
3. $\{3, 5, 7, \infty\}$
:::

::: exercise exr:lhmk-all-points {level=2}
Start with the solution $(1, 4, 3)$ of $5x^2 + 7y^2 = 13z^2$.

1. Show that the triples
$$ \bigl( 7u^2 - 56uw - 5w^2,\ \ 20w^2 - 10uw - 28u^2,\ \ 3(7u^2 + 5w^2) \bigr) , \qquad (u, w) \in \mathbb{Z}^2 , \ (u, w) \neq (0, 0) , $$
are solutions, and that each solution other than $0$ is a rational multiple of one of them.
2. Which solution belongs to $(u, w) = (1, -1)$?
:::

::: exercise exr:lhmk-scaled-sum {level=2}
1. Show that $x^2 + y^2$ and $2x^2 + 2y^2$ are equivalent over $\mathbb{Q}$, and that $x^2 + y^2$ and $3x^2 + 3y^2$ are not.
2. For which $a \in \mathbb{Q}^\times$ are $x^2 + y^2$ and $ax^2 + ay^2$ equivalent over $\mathbb{Q}$?
:::

::: exercise exr:lhmk-four-rational {level=2}
Use the theorem to show that each positive rational number is a sum of four squares of rational numbers. Which places need an argument?
:::

::: exercise exr:lhmk-repair {level=3}
The form $Q = x^2 + 3y^2$ does not satisfy the condition @eq:lhmk-near.

1. For which $x \in \mathbb{Q}^2$ is there no $y \in \mathbb{Z}^2$ with $Q(x - y) < 1$?
2. Let $a$ and $b$ be odd with $a^2 + 3b^2 = 4n$. Show that $n$ is represented by $Q$ over $\mathbb{Z}$. Hint: $1 = Q\left(\frac12, \frac12\right)$, and forms of this type can be multiplied.
3. Conclude that a whole number that $Q$ represents over $\mathbb{Q}$ is represented over $\mathbb{Z}$. Which primes are these?
:::

::: exercise exr:lhmk-two-z-squared {level=3}
Show that a whole number $n \geq 1$ has the form $x^2 + y^2 + 2z^2$ with $x, y, z \in \mathbb{Z}$ exactly if $n$ does not have the form $4^a(16b + 14)$ with $a, b \geq 0$. Hint: look at $2n$.
:::

::: exercise exr:lhmk-definite-two-primes {level=3}
Let $p$ and $q$ be different primes.

1. Show that no positive definite form of rank $3$ over $\mathbb{Q}$ has exactly two primes at which it has no zero.
2. Show that there is a positive definite form of rank $4$ over $\mathbb{Q}$ that has no zero in $\mathbb{Q}_p$ and none in $\mathbb{Q}_q$. It must have a zero in $\mathbb{Q}_\ell$ for each other prime $\ell$.
3. Can the discriminant in part 2 be $1$?
:::

::: exercise exr:lhmk-three-factors {level=3}
Let $p$ be a prime with $p \equiv 1 \pmod 8$, and let $q$ be a prime with $\left(\frac qp\right) = 1$. Let $f = (x^2 - p)(x^2 - q)(x^2 - pq)$.

1. Show that $f$ has a zero in $\mathbb{R}$ and in $\mathbb{Q}_\ell$ for each prime $\ell$, and none in $\mathbb{Q}$. Find the smallest example.
2. Does this contradict the case $n = 2$ of @thm:lhmk-hasse-minkowski?
:::

::: exercise exr:lhmk-other-primes {level=3}
Let $q$ be a prime with $q \equiv 1 \pmod{16}$. We look at $2y^2 = x^4 - qz^4$.

1. Show that this equation has a solution other than $0$ in $\mathbb{R}$ and in each $\mathbb{Q}_p$.
2. Show that there is none in $\mathbb{Q}$ if $2$ is not a fourth power modulo $q$. Check this condition for $q = 97$.
3. For $q = 113$ the number $2$ is a fourth power modulo $q$. Find a solution in whole numbers.
:::

::: exercise exr:lhmk-rank-four-again {level=4 source=serre1973}
Let $K$ be a field of characteristic other than $2$, let $Q$ be a nondegenerate form of rank $4$ over $K$, and let $d \in K^\times$ be a representative of its discriminant.

1. Let $d$ be a square. Show that $Q$ is isotropic if and only if the restriction of $Q$ to a given nondegenerate subspace of dimension $3$ is isotropic.
2. Let $d$ not be a square. Show that $Q$ is isotropic over $K$ if and only if it is isotropic over $L = K(\sqrt d)$. Hint: write a zero over $L$ as $u + \sqrt d\,w$ with $u, w \in K^4$, and look at the discriminant of the plane with the basis $(u, w)$.
3. Suppose that @thm:lhmk-global-fields is known for rank $3$ over each field $\mathbb{Q}(\sqrt d)$ and over $\mathbb{Q}$. Derive @thm:lhmk-hasse-minkowski for rank $4$ without @thm:lhmk-given-symbols.
:::

::: exercise exr:lhmk-compute-share {level=2 compute=true}
Consider the forms $\langle a, b, c \rangle$ with whole numbers $a, b, c \neq 0$ of absolute value at most $N$. Which share of them has a rational zero, for $N = 10$, $25$ and $50$? Explain why the share gets smaller.
:::

::: exercise exr:lhmk-lean {level=2 lean=true}
Prove in Lean that $x^2 + y^2 = 3z^2$ has no solution in integers other than $0$. Use residues modulo $3$ and induction on $\lvert z \rvert$. Why is there then no rational solution either?
:::

::: lean exr:lhmk-lean
:::

## Talk about it

1. *What does a local answer cost?* For an equation in many variables, compare the work of a search for a rational zero with the work of the local conditions. Which part of @alg:lhmk-decide is slow for large numbers, and what happens to this part from rank $5$ on?
2. *One law in two forms.* Compare the reciprocity law with its supplements and the product formula. Which one would you rather prove, use or remember? What does a formula without cases hide?
3. *Failure as a source.* The principle fails for $2y^2 = x^4 - 17z^4$. Is this bad news? Discuss how a failure can lead to a new object that measures it.
4. *Teach it.* Take a person who knows remainders, but no $p$-adic numbers. Explain in five minutes why $x^2 + y^2 = 3z^2$ has no solution other than $0$. Then explain why the same method cannot work for the equation of Lind and Reichardt.
5. *A small project.* Write a program that turns a rational solution of $x^2 + y^2 + z^2 = n$ into a whole solution with the lemma of Davenport and Cassels. Start with random rational solutions with large denominators, and draw how fast the denominators get smaller.
