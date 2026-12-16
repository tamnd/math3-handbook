---
title: Exercises
---

::: exercise exr:rng-z18 {level=1}
In the ring $\mathbb{Z}/18$:

1. list the units with their inverses;
2. list the zero divisors, and for each one give a nonzero $b$ with $ab = 0$;
3. list the nilpotent and the idempotent elements.
:::

::: exercise exr:rng-subring-sets {level=1}
Which of these sets are subrings? Give a reason for each answer.

1. $\{a + b\sqrt{2} : a, b \in \mathbb{Q}\}$ in $\mathbb{R}$.
2. The rationals $a/b$ with $b$ odd, in $\mathbb{Q}$.
3. The polynomials $f$ with $f(0) = 0$, in $\mathbb{R}[x]$.
4. The polynomials $f$ with $f'(0) = 0$, in $\mathbb{R}[x]$.
5. The matrices $\begin{bmatrix} a & 2b \\ 2c & d \end{bmatrix}$ with $a, b, c, d \in \mathbb{Z}$, in $M_2(\mathbb{Z})$.
:::

::: exercise exr:rng-kernel-product {level=1}
Let $\varphi : \mathbb{Z} \to \mathbb{Z}/6 \times \mathbb{Z}/4$ send $a$ to $(a \bmod 6, a \bmod 4)$. Show that $\varphi$ is a ring homomorphism, and find its kernel. How many elements does its image have? Is $\varphi$ onto?
:::

::: exercise exr:rng-square-of-sum {level=1}
Find two matrices $A$ and $B$ in $M_2(\mathbb{Z})$ with $(A + B)^2 \neq A^2 + 2AB + B^2$. Show that in every ring, $(a + b)^2 = a^2 + 2ab + b^2$ exactly when $ab = ba$.
:::

::: exercise exr:rng-nilpotents-zn {level=2}
Let $n \geq 2$, and write $n = p_1^{e_1} \cdots p_r^{e_r}$ with distinct primes $p_i$.

1. Show that $a$ is nilpotent in $\mathbb{Z}/n$ exactly when $p_1 p_2 \cdots p_r$ divides $a$.
2. Deduce that $\mathbb{Z}/n$ has $n/(p_1 \cdots p_r)$ nilpotent elements. Check this with @fig:rng-nilpotent.
3. Show that a nilpotent $a$ satisfies $a^e = 0$, where $e$ is the largest of $e_1, \dots, e_r$, and that $e \leq n$.
:::

::: exercise exr:rng-complement-idempotent {level=2}
Let $e$ be an idempotent element of a ring $R$.

1. Show that $1 - e$ is idempotent and that $e(1 - e) = (1 - e)e = 0$.
2. Pair the idempotents of $\mathbb{Z}/12$, $\mathbb{Z}/36$ and $\mathbb{Z}/72$ in @fig:rng-nilpotent as $e$ and $1 - e$.
3. Let $R$ be commutative. Show that $a \mapsto (ae, a(1 - e))$ is a one to one map $R \to Re \times R(1 - e)$ that respects sums and products. Here $Re = \{ae : a \in R\}$ is a ring with identity $e$.
:::

::: exercise exr:rng-gaussian-units {level=2}
For $z = a + bi$ in $\mathbb{Z}[i]$, put $N(z) = a^2 + b^2 = z\bar z$.

1. Show that $N(zw) = N(z)N(w)$.
2. Show that $z$ is a unit of $\mathbb{Z}[i]$ exactly when $N(z) = 1$.
3. Deduce that $\mathbb{Z}[i]^{\times} = \{1, -1, i, -i\}$, and that this group is cyclic of order $4$.
:::

::: exercise exr:rng-finite-domain {level=2}
Let $R$ be a finite commutative ring with $1 \neq 0$ and no zero divisors. Show that $R$ is a field. (Hint: for $a \neq 0$, the map $x \mapsto ax$ from $R$ to $R$ is one to one.) Give an example to show that the word "finite" is needed.
:::

::: exercise exr:rng-ideals-zn {level=2}
Let $n \geq 1$, and let $\pi : \mathbb{Z} \to \mathbb{Z}/n$ be the reduction.

1. Let $I$ be an ideal of $\mathbb{Z}/n$. Show that $J = \{a \in \mathbb{Z} : \pi(a) \in I\}$ is an ideal of $\mathbb{Z}$ that contains $n\mathbb{Z}$.
2. Deduce that $I = (d)$ for a positive divisor $d$ of $n$, and that $d$ is unique.
3. List the ideals of $\mathbb{Z}/30$, and draw them as in @fig:rng-ideal-lattice.
:::

::: exercise exr:rng-nilpotent-unit {level=3}
Let $a$ be a nilpotent element of a ring $R$.

1. Show that $1 + a$ and $1 - a$ are units. (Hint: think of the geometric series.)
2. Let $R$ be commutative, and let $u$ be a unit. Show that $u + a$ is a unit.
3. Find the inverse of $1 + 6$ in $\mathbb{Z}/72$ by part 1, and the inverse of $I_3 + N$ in $M_3(\mathbb{R})$, where $N$ has $1$ in the places $(1, 2)$ and $(2, 3)$ and $0$ elsewhere.
4. Show by an example in $M_2(\mathbb{R})$ that part 2 fails without commutativity.
:::

::: exercise exr:rng-matrix-ideals {level=3}
Prove @prop:rng-matrix-ideals for every $n \geq 1$. Then show that for a commutative ring $R$, the two-sided ideals of $M_n(R)$ are the sets $M_n(I)$ of matrices with entries in an ideal $I$ of $R$. What are the two-sided ideals of $M_2(\mathbb{Z})$?
:::

::: exercise exr:rng-boolean {level=3}
A ring $R$ is Boolean when $a^2 = a$ for every $a$ in $R$, as in the ring of subsets of a set.

1. Show that $a + a = 0$ for every $a$ in a Boolean ring. (Hint: expand $(a + a)^2$.)
2. Show that a Boolean ring is commutative. (Hint: expand $(a + b)^2$.)
3. Show that a Boolean ring with no zero divisors is $\mathbb{Z}/2$.
:::

::: exercise exr:rng-gaussian-to-z5 {level=3}
Let $m \geq 2$.

1. Show that a ring homomorphism $\varphi : \mathbb{Z}[i] \to \mathbb{Z}/m$ is fixed by $x = \varphi(i)$, and that $x^2 = -1$ in $\mathbb{Z}/m$.
2. Conversely, let $x^2 = -1$ in $\mathbb{Z}/m$. Show that $a + bi \mapsto a + bx \bmod m$ is a ring homomorphism.
3. Find all ring homomorphisms $\mathbb{Z}[i] \to \mathbb{Z}/5$, $\mathbb{Z}[i] \to \mathbb{Z}/3$ and $\mathbb{Z}[i] \to \mathbb{Z}/13$.
:::

::: exercise exr:rng-quaternions-division {level=3}
For quaternions $p$ and $q$, show that $\overline{pq} = \bar q \bar p$ and $q\bar q = \bar q q = N(q)$, where $N(q) = a^2 + b^2 + c^2 + d^2$ for $q = a + bi + cj + dk$. Deduce that $N(pq) = N(p)N(q)$ and that $\mathbb{H}$ is a division ring. Find the inverse of $1 + i + j + k$.
:::

::: exercise exr:rng-hamilton {level=4 source=hamilton1844}
Hamilton wrote his rules for the units $i$, $j$ and $k$ as $i^2 = j^2 = k^2 = ijk = -1$.

1. Assume that the product of quaternions is associative and that $\pm 1$ commute with $i$, $j$ and $k$. From the four equations, derive $ij = k$, $jk = i$, $ki = j$ and $ji = -k$, $kj = -i$, $ik = -j$.
2. Show that $(bi + cj + dk)^2 = -(b^2 + c^2 + d^2)$. Deduce that the polynomial $x^2 + 1$ has infinitely many roots in $\mathbb{H}$. Why can this not happen in a field?
3. Use $N(pq) = N(p)N(q)$ to show that a product of two sums of four squares of integers is a sum of four squares of integers.
4. Hamilton first tried to multiply triples $a + bi + cj$. Show that there is no product on $\mathbb{R}^3$ that makes it a division ring with $\mathbb{R}$ as a subring of the center and with $i^2 = -1$. (Hint: for $ij = x + yi + zj$, multiply on the left by $i$ and compare the coefficients.)
:::

::: exercise exr:rng-wedderburn {level=4 source=witt1931}
Wedderburn's theorem says that a finite division ring $D$ is commutative. Witt's proof uses the class equation of A3 (@thm:act-class-equation). Let $Z$ be the center of $D$.

1. Show that $Z$ is a field, with $q$ elements for some $q \geq 2$. Show that $D$ is a vector space over $Z$, so that $|D| = q^n$ for some $n \geq 1$.
2. For $a$ in $D$, show that $C(a) = \{x \in D : xa = ax\}$ is a division ring that contains $Z$, with $q^d$ elements for some $d$ that divides $n$.
3. Write the class equation of the group $D^{\times}$ as $q^n - 1 = (q - 1) + \sum_a (q^n - 1)/(q^{d_a} - 1)$, a sum over representatives of the classes with more than one element, with $d_a < n$.
4. Let $\Phi_n(x) = \prod (x - \zeta)$ over the complex numbers $\zeta$ of order exactly $n$ in $\mathbb{C}^{\times}$. Accept that $\Phi_n$ has integer coefficients, and that $x^n - 1 = \prod_{e \mid n} \Phi_e(x)$. Show that the integer $\Phi_n(q)$ divides $q - 1$.
5. Show that $|\Phi_n(q)| > q - 1$ when $n \geq 2$, and conclude that $n = 1$ and $D = Z$.
:::

::: exercise exr:rng-classify-compute {level=2 compute=true}
Use the package `zn` of @alg:rng-classify.

1. For each $n \leq 100$, count the units, the zero divisors, the nilpotents and the idempotents of $\mathbb{Z}/n$. Check the counts against @prop:rng-zn-unit-or-zero-divisor, @exr:rng-nilpotents-zn and the rule that $\mathbb{Z}/n$ has $2^r$ idempotents when $n$ has $r$ distinct prime factors.
2. Which $n \leq 100$ give the most nilpotents, and which give the most idempotents?
3. For which $n \leq 100$ are there more zero divisors than units? Describe these $n$, and prove your description.
:::

## Talk about it

- The integers are a ring with few units and no zero divisors, and $\mathbb{Z}/12$ has many of both. Discuss with a friend why reduction modulo $n$ makes zero divisors appear, and why a prime $n$ makes none.
- Explain to a friend who knows groups why a ring homomorphism must send $1$ to $1$, with the map $a \mapsto (a, 0)$ as the example. Ask them whether a group homomorphism needs a similar rule.
- Ideals are not subrings, and the only ideal that contains $1$ is the whole ring. Talk about why the kernel, and not the image, is the right model for an ideal.
- A small project: draw the ideals of $\mathbb{Z}/n$ for several $n$, as in @fig:rng-ideal-lattice. For which $n$ do the ideals form a chain, and for which $n$ do they form the picture of the subsets of a set?
