---
title: Exercises
---

::: exercise exr:pa-numerals {level=1}
Work in $\mathsf{Q}$ and name the axiom at each step.

1. Derive $\bar{2} + \bar{2} = \bar{4}$ and $\bar{2} \cdot \bar{2} = \bar{4}$.
2. Derive $\bar{1} \neq \bar{3}$.
3. Derive $\bar{1} < \bar{3}$, with a witness $z$ for Q8.
:::

::: exercise exr:pa-bounded {level=1}
1. Which of these formulas are bounded? $\exists y < x \; (y \cdot y = x)$; $\forall y \, (y < x \to y + y < x + x)$; $\exists y < y \; (x = y)$; $\exists y \, (x < y)$.
2. Write bounded formulas that say: $x$ divides $y$; $x$ is a square; $z$ is the greatest common divisor of $x$ and $y$.
3. Use @prop:pa-delta-zero-absolute to show that $\mathsf{Q} \vdash \exists y < \bar{5} \; (y \cdot y = \bar{9})$.
:::

::: exercise exr:pa-periodic {level=1}
Which of these subsets of $\mathbb{N}$ are periodic from some point on? Which are definable in $\mathfrak{N}_+$?

1. The multiples of $3$.
2. The numbers whose last decimal digit is $7$.
3. The prime numbers.
4. $\{0, 1, 5\} \cup \{ n : n \geq 10 \}$.
5. The powers of $2$.
:::

::: exercise exr:pa-successor {level=2}
1. Prove $\mathsf{PA} \vdash S(x) \neq x$ by induction on $x$.
2. Prove $\mathsf{PA} \vdash x + y = x \to y = 0$ and $\mathsf{PA} \vdash x + y = 0 \to (x = 0 \wedge y = 0)$.
3. Show that $\mathsf{Q}$ does not prove $x + y = x \to y = 0$.
:::

::: exercise exr:pa-q-model {level=2}
Let $\mathfrak{M}$ be the model of $\mathsf{Q}$ in @prop:pa-q-not-commutative.

1. Check Q7 for $x = a$ and $y = 3$, and for $x = 2$ and $y = b$.
2. Does $\mathfrak{M}$ satisfy $\forall x \, (0 + x = x)$? Does it satisfy $\forall x \, \forall y \, (x \cdot y = y \cdot x)$?
3. Find a formula $\varphi(x, y)$ such that $\mathfrak{M}$ does not satisfy $\mathrm{I}_\varphi$.
:::

::: exercise exr:pa-sigma-one {level=2}
1. Let $\sigma$ be the $\Sigma_1$ sentence $\exists x \, (x \cdot x = \bar{2} \cdot x + \bar{8})$. Show that $\mathsf{Q} \vdash \sigma$, and give the witness.
2. The sentence $\exists x \, (S(x) = x)$ is $\Sigma_1$ and false in $\mathfrak{N}$. Show that $\mathsf{Q}$ does not prove its negation.
3. Does $\mathsf{PA}$ prove the negation?
:::

::: exercise exr:pa-no-sup {level=2}
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$.

1. Show that the standard part has no least upper bound in $M$: each nonstandard upper bound $c$ has a smaller one.
2. Show that the set of nonstandard elements has no least element.
3. Why does part 2 not contradict @prop:pa-least-number?
:::

::: exercise exr:pa-descending {level=2}
Let $c$ be a nonstandard element of a model of $\mathsf{PA}$.

1. Build a sequence $c = c_0 > c_1 > c_2 > \dots$ of nonstandard elements, each in a lower block than the one before.
2. Build a sequence $c < c_1' < c_2' < \dots$ of elements, each in a higher block than the one before.
3. In $\mathbb{N}$ each strictly decreasing sequence is finite. Which part of the proof of this fact fails in $\mathfrak{M}$?
:::

::: exercise exr:pa-goodstein-hand {level=2}
1. Write $35$ and $100$ in hereditary base-$2$ notation.
2. Compute the first four terms of the Goodstein sequence from $5$.
3. Show that the sequence from $m$ satisfies $g_1 > g_0$ for each $m \geq 4$.
:::

::: exercise exr:pa-compute {level=2 compute=true}
Use the functions `Goodstein`, `Hereditary` and `Sat` of examples/F2/arith.

1. Print the sequences from $1$, $2$ and $3$ to the end, and the first $20$ terms from $4$, each with its hereditary notation in the current base.
2. From which step on does the sequence from $4$ have a term above $10^4$? Above $10^5$?
3. Use `Sat` to list the $x < 100$ that satisfy $\forall y < x \; \forall z < x \; \neg (y \cdot z = x)$. Why does the list contain $0$ and $1$?
:::

::: exercise exr:pa-arith-laws {level=3}
Prove the remaining parts of @prop:pa-add-commutative and @prop:pa-order in $\mathsf{PA}$.

1. Cancellation: $x + z = y + z \to x = y$.
2. The laws of multiplication: $x \cdot (y + z) = x \cdot y + x \cdot z$, $0 \cdot x = 0$, $S(x) \cdot y = x \cdot y + y$, $x \cdot y = y \cdot x$ and $(x \cdot y) \cdot z = x \cdot (y \cdot z)$, in an order in which each step uses the earlier ones.
3. Part 5 of @prop:pa-order.
:::

::: exercise exr:pa-underspill {level=3}
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$, and let $\varphi(x, \bar{b})$ be a formula with parameters.

1. Prove *underspill*: if $\varphi$ holds at each nonstandard element, then there is $n \in \mathbb{N}$ such that $\varphi$ holds at each $a \geq \bar{n}$.
2. Show that if $\varphi$ holds at arbitrarily large standard elements, then it holds at some nonstandard element. Hint: apply overspill to $\exists y \, (x \leq y \wedge \varphi(y, \bar{b}))$.
:::

::: exercise exr:pa-nonstandard-prime {level=3}
Let $\mathfrak{M}$ be a nonstandard model of $\mathsf{PA}$, and let $\pi(x)$ be the bounded formula for "$x$ is prime" of @sec:pa-proves.

1. Show that $\mathfrak{M} \models \exists p \, (\bar{n} < p \wedge \pi(p))$ for each $n \in \mathbb{N}$.
2. Use @thm:pa-overspill to find a nonstandard $p$ with $\mathfrak{M} \models \pi[p]$.
3. Show that $p$ has no divisor in $\mathfrak{M}$ other than $1$ and $p$, and that $p$ is not divisible by any standard $\bar{n}$ with $n \geq 2$.
:::

::: exercise exr:pa-divisible-induction {level=3}
1. Prove in $\mathsf{PA}$, by induction on $x$, that $\forall x \, \exists y \, (y \neq 0 \wedge \forall z \, ((z \neq 0 \wedge z \leq x) \to \exists w \, (z \cdot w = y)))$.
2. Use part 1 with a nonstandard $x$ to give a second proof of @prop:pa-divisible-element, without overspill.
3. Let $d$ be as in @prop:pa-divisible-element. Show that the elements $d + \bar{1}$, $2d + \bar{1}$, $3d + \bar{1}$ have no standard divisor except $\bar{1}$.
:::

::: exercise exr:pa-order-only {level=3}
The order of a nonstandard model of $\operatorname{Th}(\mathbb{N}, <)$ need not have the type of @thm:pa-order-type.

1. Use @exr:dfn-ehrenfeucht to show that $\mathbb{N} + \mathbb{Z}$ is a model of $\operatorname{Th}(\mathbb{N}, <)$ with exactly one nonstandard block.
2. Name the steps of the proof of @thm:pa-order-type that use addition, and say which of them fails for $\mathbb{N} + \mathbb{Z}$.
3. Is $\mathbb{N} + \mathbb{Z} + \mathbb{Z}$ also a model of $\operatorname{Th}(\mathbb{N}, <)$? Give a reason.
:::

::: exercise exr:pa-paris-harrington {level=4 source=paris1977}
[@paris1977] proves that the strengthened finite Ramsey theorem of @sec:pa-independent is not provable in $\mathsf{PA}$. Prove the easy half: derive the strengthened theorem from the infinite Ramsey theorem by compactness. Assume that for some $n$, $k$ and $m$ no $N$ works, and take for each $N$ a bad coloring. Use @thm:lsk-compactness or [[konig-lemma|König's lemma]] to build a coloring of the $n$-element subsets of $\mathbb{N}$ with no large set of one color.
:::

::: exercise exr:pa-kirby-paris {level=4 source=kirby1982}
[@kirby1982] proves part 2 of @thm:pa-goodstein. Read the proof of part 1 with ordinals below $\varepsilon_0$, the least ordinal $\alpha$ with $\omega^{\alpha} = \alpha$. Write out the ordinal for each term of the sequence from $4$ for the first five terms, and show that the ordinals decrease. Then explain, after the paper, why the proof cannot be carried out in $\mathsf{PA}$.
:::

::: exercise exr:pa-tennenbaum {level=4 source=kaye1991}
[@kaye1991] proves @thm:pa-tennenbaum. Follow its proof for addition. Two sets $A$ and $B$ of natural numbers with no common element are *computably inseparable* when no decidable set contains $A$ and misses $B$. Take such sets, and use overspill to find an element $c$ such that the set $C$ of the $n$ for which the $n$-th prime divides $c$ contains $A$ and misses $B$. Show that a program for $+^{\mathfrak{M}}$ would decide $C$.
:::
