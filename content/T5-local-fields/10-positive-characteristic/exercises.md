---
title: Exercises
---

::: exercise exr:lpos-reduce {level=1}
Find the reduced form of $t^{-4} + t^{-2} + t$ over $\mathbb{F}_2((t))$. Then find all solutions of $y^2 + y = t^{-4} + t^{-2} + t$ in this field.
:::

::: exercise exr:lpos-splitting {level=1}
Which places of $\mathbb{F}_5(t)$ of degree $1$ split in the extension by $\sqrt{t^2 + 2}$, and which are inert or ramified? Compute $L(u, t^2 + 2)$ from the answer.
:::

::: exercise exr:lpos-symbol {level=1}
Compute $\left(\frac{t^2 + 1}{t^2 + t + 2}\right)$ over $\mathbb{F}_3$ in two ways: with @cor:lpos-jacobi, and with a computation in the field with nine elements.
:::

::: exercise exr:lpos-ct2 {level=1}
Compute $C_{t^2}(x)$ and $C_{t^3}(x)$ for each $q$. For $q = 2$ find $C_{t^3 + t + 1}(x)$, and check that the inner coefficients are divisible by $t^3 + t + 1$.
:::

::: exercise exr:lpos-count {level=2}
Let $K = \mathbb{F}_2((t))$ and $m \geq 1$.

1. How many separable extensions of $K$ of degree $2$ in $\bar K$ are unramified or have a break of at most $m$?
2. How many have the break $m$ exactly?
3. Check Serre's mass formula (@thm:lunr-mass) for $n = 2$. Here the sum has infinitely many terms.
:::

::: exercise exr:lpos-two-types {level=2}
Let $K = \mathbb{F}_p((t))$, and let $\Pi$ be a root of $x^p - t$, and $y$ a root of $x^p - x - t^{-1}$. Show that $K(\Pi)$ and $K(y)$ are totally ramified of degree $p$. For each of them find the number of automorphisms over $K$, the image of the trace, and a power series that gives $t$ as a function of a uniformizer. Are the two fields isomorphic? Are they isomorphic over $K$?
:::

::: exercise exr:lpos-minus-one {level=2}
For a local field $K$ let $s$ be the least number of squares in $K$ with the sum $-1$. Find $s$ in these cases.

1. $K$ has the characteristic $2$.
2. The residue field of $K$ has $q$ elements, and $q$ is odd.
3. $K = \mathbb{Q}_2$. Hint: is there a primitive zero of $x^2 + y^2 + z^2 + w^2$ modulo $8$?
4. $K = \mathbb{Q}_2(\zeta_3)$.
:::

::: exercise exr:lpos-l-small {level=2}
Let $q$ be odd and $g \in \mathbb{F}_q[t]$ squarefree with the leading coefficient $c$. Compute $L(u, g)$ for all $g$ of degree $1$ and for all $g$ of degree $2$. How many solutions does $y^2 = g(x)$ have in $\mathbb{F}_q^2$ if $g$ has degree $2$?
:::

::: exercise exr:lpos-carlitz-infinity {level=2}
Let $P = t$ and $\lambda \neq 0$ in $\Lambda_P$. Find $F(\lambda)$ as an extension by a root. Show that it is totally ramified at $t$ and at $\infty$, and that the ramification at $\infty$ is tame. Which group do we get for $\mathbb{Q}(\zeta_p)$ at the real place of $\mathbb{Q}$?
:::

::: exercise exr:lpos-warning {level=2}
1. Let $N(x_1, \dots, x_d)$ be the norm of $x_1\omega_1 + \dots + x_d\omega_d$ for a basis $\omega_1, \dots, \omega_d$ of $\mathbb{F}_{q^d}$ over $\mathbb{F}_q$. Show that $N$ is a form of degree $d$ with only the trivial zero in $\mathbb{F}_q^d$.
2. Let $c \in \mathbb{F}_q^\times$. How many zeros does $N(x) - c$ have in $\mathbb{F}_q^d$? Is the number divisible by $p$?
3. For given degrees $d_1, \dots, d_m$ find forms in $d_1 + \dots + d_m$ variables that have only the trivial common zero.
:::

::: exercise exr:lpos-frobenius {level=3}
Let $P$ and $Q$ be different monic irreducible polynomials, $M = F(\Lambda_P)$ and $w$ a place of $M$ over $Q$ with the residue field $\ell$.

1. Show that different elements of $\Lambda_P$ have different classes in $\ell$.
2. There is an automorphism $\varphi$ of $M/F$ that maps $w$ to itself and gives $x \mapsto x^{\lvert Q \rvert}$ on $\ell$. Show that $\varphi = \sigma_Q$, that is, $\varphi(\lambda) = C_Q(\lambda)$.
3. Show that the residue degree $f$ of $w$ is the order of $Q$ in $(A/P)^\times$. For which $Q$ do all places over $Q$ have $f = 1$?
:::

::: exercise exr:lpos-reciprocity-again {level=3}
Let $q$ be odd, let $P$ and $Q$ be different monic irreducible polynomials, $d = \deg P$ and $0 \neq \lambda \in \Lambda_P$. Let $w$ be the product of the $C_b(\lambda)$ over all monic $b \in A$ with $\deg b < d$.

1. Show that $w^{q - 1} = (-1)^dP$. So $M = F(\Lambda_P)$ contains a square root of $P^* = (-1)^dP$.
2. Show that $\sigma_b(\sqrt{P^*}) = \left(\frac bP\right)\sqrt{P^*}$ for each $b \in A$ that is not divisible by $P$. Hint: a cyclic group of even order has only one homomorphism onto $\{\pm1\}$.
3. Use @exr:lpos-frobenius to show $\left(\frac QP\right) = \left(\frac{P^*}Q\right)$, and derive @thm:lpos-reciprocity.
:::

::: exercise exr:lpos-power-classes {level=3}
Let $K = \mathbb{F}_q((t))$.

1. Show that the group $K^\times/K^{\times p}$ is infinite. Hint: consider $1 + t^m$ with $p \nmid m$.
2. Let $L$ and $M$ be cyclic extensions of $K$ of degree $p$ with different breaks $m \geq 1$ and $n \geq 1$. Show that $N_{L/K}(L^\times) \neq N_{M/K}(M^\times)$.
3. Conclude that infinitely many subgroups of index $p$ in $K^\times$ are norm groups. How many subgroups of index $p$ does $\mathbb{Q}_p^\times$ have?
:::

::: exercise exr:lpos-global-lang {level=3}
1. Show that $F = \mathbb{F}_q(t)$ is a $C_2$ field. Hint: take polynomials of degree at most $N$ as in the proof of @thm:lpos-lang. The form now has an exact nontrivial zero for large $N$.
2. Derive @thm:lpos-lang from part 1, with approximations of the coefficients and @prop:lhen-compactness.
3. Give a form of degree $2$ in four variables over $\mathbb{F}_3(t)$ with only the trivial zero.
:::

::: exercise exr:lpos-nine {level=3}
1. Let $L$ be the unramified extension of $\mathbb{Q}_p$ of degree $3$ with the basis $1, \theta, \theta^2$ of $\mathcal{O}_L$. Let $N(x_1, x_2, x_3)$ be the norm of $x_1 + x_2\theta + x_3\theta^2$. Construct from $N$ a cubic form in nine variables with only the trivial zero in $\mathbb{Q}_p$.
2. Compute $N$ for $p = 2$ and a root $\theta$ of $x^3 + x + 1$.
3. Generalize part 1 to a form of degree $d$ in $d^2$ variables over any local field.
:::

::: exercise exr:lpos-weil-cubic {level=4 source=rosen2002}
Let $q$ be odd, and let $g \in \mathbb{F}_q[t]$ be monic and squarefree of degree $3$. We write $L(u, g) = 1 + a_1u + a_2u^2 = (1 - \alpha u)(1 - \beta u)$ with $\alpha, \beta \in \mathbb{C}$.

1. Show that $a_1$ is the sum of $\chi(g(x))$ over $x \in \mathbb{F}_q$.
2. Let $e : \mathbb{F}_q \to \mathbb{C}^\times$ be a nontrivial homomorphism of the additive group. For $b \in A$ let $c_2(b)$ be the coefficient of $t^2$ in the remainder of $b$ modulo $g$. Consider the sum $G$ of $\left(\frac bg\right)e(c_2(b))$ over all classes $b$ modulo $g$. Show that $\lvert G \rvert = q^{3/2}$ and that $\lvert G \rvert = \sqrt q\,\lvert a_2 \rvert$. So $\lvert \alpha\beta \rvert = q$.
3. Let $k \geq 1$. Show that $g$, as a polynomial over $\mathbb{F}_{q^k}$, has the L-function $(1 - \alpha^ku)(1 - \beta^ku)$.
4. Suppose that there is a constant $C$ such that for each $k \geq 1$ the number of pairs $(x, y)$ in $\mathbb{F}_{q^k}$ with $y^2 = g(x)$ differs from $q^k$ by at most $Cq^{k/2}$. Show that $\lvert \alpha \rvert = \lvert \beta \rvert = \sqrt q$, and that one may take $C = 2$.
:::

::: exercise exr:lpos-compute-l {level=2 compute=true}
1. Compute $L(u, g)$ for all monic squarefree $g$ of degree $3$ over $\mathbb{F}_7$. How often does each $a_1$ occur? Is the bound of Weil reached?
2. Do the same for degree $5$ over $\mathbb{F}_3$. Which relations hold between the coefficients $a_1, a_2, a_3, a_4$? What do they mean for the zeros?
:::

::: exercise exr:lpos-lean {level=2 lean=true}
Prove in Lean that a form of degree $d \geq 1$ in more than $d$ variables over a finite field has a nontrivial zero. Mathlib has the theorem of Chevalley and Warning as `char_dvd_card_solutions`.
:::

::: lean exr:lpos-lean
:::

## Talk about it

1. *Which column is the model?* Many theorems were found first for numbers and then for polynomials, and some the other way round. Take the reciprocity law, the Riemann hypothesis and the conjecture of Artin. In which column was the first proof, and what did the other column learn from it?
2. *Counting as a proof.* The proof of Lang's theorem counts unknowns and equations. Where did you see such a proof before in this course? What can it show, and what can it never show?
3. *One wrong prime.* The conjecture of Artin fails for $d = 4$ and $p = 2$, and it holds for almost all $p$. Is the conjecture then wrong or almost right? How would you state it today?
4. *Teach it.* Explain in five minutes to a person who knows only remainders modulo $4$ and modulo $16$ why Terjanian's form has no nontrivial zero.
5. *A small project.* Write a program that decides if a quadratic form in four variables over $\mathbb{F}_3[t]$ with small coefficients has a nontrivial zero of small degree. Take random forms, and draw how the share of forms with a zero depends on the degree that you allow.
