---
title: A proof without volumes
---

The first proof used the geometry of numbers of Chapter 5. Adolf Hurwitz found another proof in 1895 [@hurwitz1895a]. It rests on a weak form of the division with remainder. We prove this lemma with the pigeonhole principle.

## Almost a division

In a ring with a division with remainder we find for $a$ and $b \neq 0$ a $w$ such that $a - wb$ is smaller than $b$. In most rings $\mathcal{O}_K$ this fails, because the numbers $a/b$ can be far from every integer. But one of the first multiples of $a/b$ is always close to an integer.

::: lemma lem:fcls-hurwitz (Hurwitz's division lemma)
Let $K$ be a number field. There is a positive integer $T$ such that for all $a, b \in \mathcal{O}_K$ with $b \neq 0$ there are an integer $t$ with $1 \leq t \leq T$ and a $w \in \mathcal{O}_K$ with
$$ \lvert\operatorname{N}(ta - wb)\rvert < \lvert\operatorname{N}(b)\rvert . $$
:::

::: lean lem:fcls-hurwitz
:::

This is **Hurwitz's division lemma**. For $T = 1$ it is a division with remainder for the norm. The idea is as follows. Let $\gamma = a/b$, and write the multiples $0, \gamma, 2\gamma, \dots$ in the coordinates of an integral basis $\omega_1, \dots, \omega_n$. Their fractional parts are points of the unit cube. We cut the cube into $m^n$ equal small cubes. Among $m^n + 1$ multiples two are in the same small cube, and the difference of these two is a multiple $t\gamma$ with $1 \leq t \leq m^n$ that is close to an integer $w$. @exr:fcls-hurwitz carries this out and gives the value
$$ T = m^n \quad \text{with} \quad m \geq C = \max_{\sigma}\sum_{i=1}^n \lvert\sigma(\omega_i)\rvert , $$ {#eq:fcls-hurwitz-constant}
where $\sigma$ runs through the embeddings of $K$ in $\mathbb{C}$.

For an imaginary quadratic field the lemma has a picture. Divide by $b$ and put $z = a/b$. The norm is the square of the absolute value, so the lemma asks for $\lvert tz - w \rvert < 1$, that is,
$$ \Bigl\lvert z - \frac wt \Bigr\rvert < \frac1t . $$
So the open discs of radius $1/t$ around the points $w/t$ with $w \in \mathcal{O}_K$ and $t \leq T$ must cover all points of $K$. It is enough that they cover the plane. @fig:fcls-hurwitz shows this for $\mathbb{Q}(\sqrt{-5})$.

::: figure fig:fcls-hurwitz {fig=t2-fcls-hurwitz width=0.85}
The integers of $\mathbb{Q}(\sqrt{-5})$ in the complex plane. On the left, the discs of radius $1$ around the integers leave gaps, so there is no division with remainder. On the right, the discs of radius $\frac12$ around the halves of integers fill the gaps, so $T = 2$ is enough.
:::

## From the lemma to finiteness

::: proposition prop:fcls-divisors (Classes of divisors of one ideal)
Let $T$ be a number as in @lem:fcls-hurwitz. Then every class of $\operatorname{Cl}(K)$ contains an ideal of $\mathcal{O}_K$ that divides the ideal $(T!)$. So $\operatorname{Cl}(K)$ is finite.
:::

::: proof
Let $\mathfrak{a}$ be a nonzero ideal of $\mathcal{O}_K$ in the given class. The numbers $\lvert\operatorname{N}(\beta)\rvert$ with $0 \neq \beta \in \mathfrak{a}$ are positive integers. Choose $b \in \mathfrak{a}$ where this number is least.

Let $a \in \mathfrak{a}$. The lemma gives $t \leq T$ and $w \in \mathcal{O}_K$ with $\lvert\operatorname{N}(ta - wb)\rvert < \lvert\operatorname{N}(b)\rvert$. The number $ta - wb$ is in $\mathfrak{a}$, because $a$ and $b$ are. By the choice of $b$ it is $0$. So $ta = wb$ is in $(b)$. The number $t$ depends on $a$, but it divides $T!$ in every case. So $T!\,a \in (b)$ for all $a \in \mathfrak{a}$, that is,
$$ T!\,\mathfrak{a} \subseteq (b) . $$
Now put $\mathfrak{c} = T!\,b^{-1}\mathfrak{a}$. By the inclusion, $\mathfrak{c} \subseteq \mathcal{O}_K$, and $\mathfrak{c}$ is an ideal of $\mathcal{O}_K$. It is $\mathfrak{a}$ times an element of $K^\times$, so it is in the class of $\mathfrak{a}$. Since $b \in \mathfrak{a}$, we have $T! \in \mathfrak{c}$. So $(T!) \subseteq \mathfrak{c}$, and $\mathfrak{c}$ divides $(T!)$ (@prop:idfn-divides).

By the unique factorization of ideals, $(T!)$ has only finitely many divisors. So there are only finitely many classes.
:::

::: lean prop:fcls-divisors
:::

The proof uses no volume and no discriminant. It needs only a finite basis of $\mathcal{O}_K$, the norm with its integer values, and the unique factorization of ideals. The same argument also works for the coordinate rings of smooth affine curves over finite fields.

## Comparing the two proofs

::: example ex:fcls-two-bounds (Both proofs for $\mathbb{Q}(\sqrt{-5})$)
With the basis $1, \sqrt{-5}$ we have $C = 1 + \sqrt5 = 3.236\ldots$, so $m = 4$ and $T = 4^2 = 16$ in @eq:fcls-hurwitz-constant. The proposition says that every class contains a divisor of $(16!)$, and $16! = 20922789888000$. This ideal has many divisors, with norms up to $(16!)^2$. The first proof needs only the ideals of norm at most $M_K = 2.847\ldots$, and there are two of them.

But @fig:fcls-hurwitz shows that $T = 2$ is enough here. Then every class contains a divisor of $(2) = \mathfrak{p}_2^2$. The divisors are $\mathcal{O}_K$, $\mathfrak{p}_2$ and $(2)$, and we get $h_K \leq 2$ at once.
:::

To see that the discs cover the plane, it is enough to look at one cell. By symmetry and translation let $z = x + yi$ with $0 \leq x \leq \frac12$ and $0 \leq y \leq \frac12\sqrt5$. If $x^2 + y^2 < 1$, then $z$ is in the disc around $0$. Otherwise $y \geq \sqrt{1 - x^2} \geq \frac12\sqrt3$. So $z$ has a vertical distance of at most $\frac12\sqrt5 - \frac12\sqrt3 < 0.26$ from the line $y = \frac12\sqrt5$. The points $\frac12\sqrt{-5}$ and $\frac12(1 + \sqrt{-5})$ lie on this line, and one of them has a horizontal distance of at most $\frac14$ from $z$. So $z$ is at a distance less than $\frac12$ from it.

In general the first proof gives the better bound, and it is the one for computations. The second proof needs less theory, and it is the one that Mathlib uses: this library of Lean derives the finiteness from a lemma of this kind (see the notes).

::: check chk:fcls-second-proof
1. Compute $C$, $m$ and $T$ from @eq:fcls-hurwitz-constant for $\mathbb{Q}(i)$ with the basis $1, i$. Which $T$ is best possible?
2. Why does the proof use $T!$ and not $T$?
3. Where does the proof of @prop:fcls-divisors use that $\mathfrak{a}$ is an ideal, and not only an additive group?
:::
