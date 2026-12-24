---
title: Sizes in a number field
---

A nonzero integer has absolute value at least $1$. All proofs of this volume rest on this fact. How small can a nonzero element of a [[number-field|number field]] be? The number $\sqrt2 - 1 = 0.4142\ldots$ is an algebraic integer, and its powers tend to $0$. But then the conjugate $-\sqrt2 - 1$ has large powers. So we must watch all conjugates, and also the denominator.

Let $K \subset \mathbb{C}$ be a number field of degree $d$, and let $\sigma_1, \dots, \sigma_d$ be its embeddings into $\mathbb{C}$. For $x \in K$ the house $\operatorname{house}(x)$ is the largest of the numbers $\lvert\sigma_i(x)\rvert$ (@def:nfld-house and @prop:nfld-embeddings). The denominator $\operatorname{den}(x)$ of $x$ is the least integer $m \geq 1$ for which $mx$ is an algebraic integer. It exists by @prop:nfld-fractions.

::: lemma lem:dgsc-sizes (Rules for the house and the denominator) {lean="none: elementary rules, used on paper only"}
Let $x, y \in K$.

1. The integers $m$ for which $mx$ is an algebraic integer are the multiples of $\operatorname{den}(x)$.
2. $\operatorname{den}(x + y)$ divides the least common multiple of $\operatorname{den}(x)$ and $\operatorname{den}(y)$, and $\operatorname{den}(xy)$ divides $\operatorname{den}(x)\operatorname{den}(y)$.
3. $\operatorname{house}(x + y) \leq \operatorname{house}(x) + \operatorname{house}(y)$ and $\operatorname{house}(xy) \leq \operatorname{house}(x)\operatorname{house}(y)$.
:::

::: proof
(1) The set of these integers is closed under addition and under multiplication by integers. So it is an ideal of $\mathbb{Z}$, and its least positive element generates it. (2) If $m$ is the least common multiple, then $mx$ and $my$ are algebraic integers, and so is $m(x + y)$. If $k = \operatorname{den}(x)$ and $l = \operatorname{den}(y)$, then $klxy = (kx)(ly)$ is an algebraic integer. Now use part 1. (3) This is @prop:nfld-house.
:::

The rules are inequalities, and cancellation can make the left sides much smaller. For $x = \sqrt2$ and $y = 1 - \sqrt2$ the sum has the house $1$, and the bound is $\sqrt2 + 1 + \sqrt2$.

## A nonzero number is not too small

::: lemma lem:dgsc-liouville (Liouville's inequality) {lean="none: Mathlib has the product formula for the norm but not this inequality"}
Let $K \subset \mathbb{C}$ be a number field of degree $d$, and let $x \in K$, $x \neq 0$. Then
$$ \lvert x\rvert \geq \operatorname{den}(x)^{-d}\operatorname{house}(x)^{-(d-1)} . $$ {#eq:dgsc-liouville}
Here $\lvert x\rvert$ is the absolute value of $\mathbb{C}$. The inequality is also true for $\lvert\sigma_i(x)\rvert$ with each embedding $\sigma_i$.
:::

::: proof
Let $m = \operatorname{den}(x)$. The norm $N$ of the algebraic integer $mx$ is a rational integer, and it is not zero. It is the product over the embeddings (@prop:nrmd-embeddings). So
$$ 1 \leq \lvert N\rvert = \prod_{i=1}^d\lvert\sigma_i(mx)\rvert = m^d\prod_{i=1}^d\lvert\sigma_i(x)\rvert . $$
Choose one factor. The inclusion $K \subset \mathbb{C}$ is one of the embeddings, and it gives the factor $\lvert x\rvert$. Each of the $d - 1$ other factors is at most $\operatorname{house}(x)$. This gives $1 \leq m^d\lvert x\rvert\operatorname{house}(x)^{d-1}$.
:::

This is **Liouville's inequality**. For $d = 1$ it says that a nonzero fraction with the denominator $m$ is at least $1/m$ in absolute value. In general it needs two facts on $x$: a bound for a denominator, and a bound for *all* conjugates.

In the applications we know an integer $D \geq 1$ for which $Dx$ is an algebraic integer, and a number $H \geq \operatorname{house}(x)$. Then $\lvert x\rvert \geq D^{-d}H^{-(d-1)}$, because $D \geq \operatorname{den}(x)$. If $H \geq 1$, then also $\lvert x\rvert \geq (DH)^{-d}$. This form is shorter and a little weaker.

::: pitfall pit:dgsc-house (The house can be less than one)
The inequality $\lvert x\rvert \geq (\operatorname{den}(x)\operatorname{house}(x))^{-d}$ is false for some $x$. For $x = \frac13$ and $d = 1$ the right side is $1$. It is true if $\operatorname{house}(x) \geq 1$, for example for each nonzero algebraic integer (@prop:nfld-house). In general replace the house by $\max(1, \operatorname{house}(x))$.
:::

::: example ex:dgsc-golden (One number of degree two)
Let $x = \frac{1 + \sqrt5}{3}$. The sum of $x$ and its conjugate is $\frac23$, and the product is $-\frac49$. So the minimal polynomial is $x^2 - \frac23x - \frac49$, and $mx$ has the polynomial $x^2 - \frac{2m}{3}x - \frac{4m^2}{9}$. Its coefficients are integers if and only if $3$ divides $m$. So $\operatorname{den}(x) = 3$.

The conjugate is $\frac{1 - \sqrt5}{3} = -0.41202\ldots$, so $\operatorname{house}(x) = x = 1.07868\ldots$ For $d = 2$ @eq:dgsc-liouville gives the lower bound $1/(9 \cdot 1.07868\ldots) = 0.10300\ldots$ for both conjugates. The smaller one has absolute value $0.41202\ldots$
:::

The exponent $d$ cannot be improved in general. If $p/q$ is a fraction near a real number $\beta$ of degree $d$, then $x = \beta - \frac pq$ has a denominator of the size $q$ and a bounded house. So $\lvert x\rvert \geq cq^{-d}$, and this is the theorem of Liouville from A5 (@thm:aclo-liouville). For $d = 2$ the convergents of $\beta$ show that the order of size is right.

::: check chk:dgsc-sizes
1. Find the house and the denominator of $\frac{\sqrt2}{6}$.
2. Let $x = (\sqrt2 - 1)^{10}$. What does @eq:dgsc-liouville say, and what is the size of $x$?
3. Why is $\operatorname{den}(\sqrt2\cdot\sqrt2/2)$ not equal to $\operatorname{den}(\sqrt2)\operatorname{den}(\sqrt2/2)$?
:::
