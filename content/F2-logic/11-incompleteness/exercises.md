---
title: Exercises
---

::: exercise exr:inc-code {level=1}
1. Write the official strings of the formulas $\forall x \, (x = x)$, $0 < S(0)$ and $(\bot \to \bot)$, and their Gödel numbers as products of prime powers.
2. Which formula has the Gödel number $2^3 \cdot 3^{10} \cdot 5^{13} \cdot 7^{13}$?
:::

::: exercise exr:inc-decode {level=1}
For each number, decide whether it is the code of a sequence, whether it is the Gödel number of a string of symbols, and whether it is the Gödel number of a formula. Name the formula when there is one.

1. $72$
2. $100$
3. $108$
4. $2 \cdot 3$
5. $2^{10} \cdot 3^{18} \cdot 5^{13}$
:::

::: exercise exr:inc-beta-values {level=1}
1. Compute $\beta(1000, 3, i)$ for $i = 0, 1, 2, 3$.
2. Check that $\beta(763\,101, 6, i)$ is $3, 1, 4, 1, 5$ for $i = 0, \dots, 4$.
3. Show that $\beta(c, 0, i) = 0$ for all $c$ and $i$.
:::

::: exercise exr:inc-injective {level=2}
Change @def:inc-godel-number and use the exponent $a_i$ in place of $a_i + 1$.

1. Show that the sequences $(1)$ and $(1, 0)$ then have the same code.
2. Show that the new code is still injective on the sequences whose entries are all at least $1$, and so on the strings of symbols.
3. Show that it is injective on the sequences whose last entry is not $0$. Do the codes of derivations still determine the derivations?
:::

::: exercise exr:inc-find-beta {level=2}
1. Run @alg:inc-beta by hand on the sequence $2, 0, 1$. Give $s$, $d$, the moduli, and the values of $t$, $c$ and $M$ after each step.
2. Is the result the least $c$ with $\beta(c, d, i) = 2, 0, 1$ for this $d$?
:::

::: exercise exr:inc-double {level=2}
1. Show that the formula $y = x + x$ represents the function $n \mapsto 2n$ in $\mathsf{Q}$.
2. Show that the formula $x_1 < x_2$ represents the set $\{ (n, m) : n < m \}$ in $\mathsf{Q}$.
3. The Fibonacci numbers are $F_0 = 0$, $F_1 = 1$ and $F_{i + 2} = F_i + F_{i + 1}$. Write a formula in the style of @sec:inc-beta that defines the set $\{ (x, y) : y = F_x \}$ in $\mathfrak{N}$.
:::

::: exercise exr:inc-formula-codes {level=2}
Describe programs that decide membership in each set, and say where they use @prop:inc-coding-injective.

1. The set of Gödel numbers of formulas.
2. The set of Gödel numbers of sentences.
3. The set of Gödel numbers of the axioms of $\mathsf{Q}$.
:::

::: exercise exr:inc-con-pa {level=2}
Let $T = \mathsf{PA} \cup \{\neg \mathrm{Con}_{\mathsf{PA}}\}$.

1. Show that $T$ is consistent.
2. Show that $T$ is not $\omega$-consistent.
3. Is $T$ true in $\mathfrak{N}$? What does this say about part 2 of @thm:inc-first?
:::

::: exercise exr:inc-compute {level=2 compute=true}
Use the package examples/F2/godel.

1. Compute the Gödel number of the axiom Q1, $\forall x \, \neg (S(x) = 0)$. How many decimal digits does it have? Decode it again.
2. Compute $\mathrm{num}(n)$ for $n = 0, \dots, 5$, and the number of digits of each.
3. Run @alg:inc-beta on $3, 1, 4, 1, 5$, and compare its $c$ with the $c = 763\,101$ of @fig:inc-beta.
:::

::: exercise exr:inc-beta-lcm {level=3}
1. Show that the proof of @thm:inc-beta works with $d$ equal to the least common multiple of $1, 2, \dots, s$ in place of $s!$.
2. Show that $d = s$ does not always work: for the sequence $1, 0, 0, 0$, with $s = 3$, no $c$ has $\beta(c, 3, i) = 1, 0, 0, 0$.
:::

::: exercise exr:inc-diagonal-parameters {level=3}
Prove the diagonal lemma with parameters: for each formula $\psi(y, z_1, \dots, z_j)$ there is a formula $\chi(z_1, \dots, z_j)$ with
$$ \mathsf{Q} \vdash \chi \leftrightarrow \psi(\overline{\ulcorner \chi \urcorner}, z_1, \dots, z_j) . $$
Define the function $\mathrm{diag}$ for formulas with the free variables $x, z_1, \dots, z_j$, and follow the proof of @thm:inc-diagonal.
:::

::: exercise exr:inc-tarski-models {level=3}
1. Let $\mathfrak{M}$ be a model of $\mathsf{Q}$. Show that there is no formula $\mathrm{True}(y)$ such that for each sentence $\sigma$, $\mathfrak{M} \models \mathrm{True}(\overline{\ulcorner \sigma \urcorner})$ if and only if $\mathfrak{M} \models \sigma$.
2. Conclude that no formula $\mathrm{True}(y)$ has $\mathsf{Q} \vdash \mathrm{True}(\overline{\ulcorner \sigma \urcorner}) \leftrightarrow \sigma$ for each sentence $\sigma$.
:::

::: exercise exr:inc-th-not-listable {level=3}
1. Show that no program lists the sentences of $\operatorname{Th}(\mathfrak{N})$. Use that the theory is complete, @prop:inc-representability and @thm:inc-tarski.
2. Show that a program lists the true $\Sigma_1$ sentences of $\mathcal{L}_A$.
:::

::: exercise exr:inc-rosser {level=3}
Let $z \leq x$ stand for $\exists v \, (v + z = x)$.

1. Show by induction on $n$ that for each $n \in \mathbb{N}$, $\mathsf{Q} \vdash \forall z \, (z \leq \bar{n} \to z = \bar{0} \vee \dots \vee z = \bar{n})$ and $\mathsf{Q} \vdash \forall x \, (x = \bar{0} \vee \dots \vee x = \bar{n} \vee \bar{n} \leq x)$.
2. Prove @cor:inc-rosser.
:::

::: exercise exr:inc-godel-paper {level=4 source=godel1931}
Read section 2 of [@godel1931]. Compare its coding of symbols and of sequences with @def:inc-godel-number, and describe how it reaches the relation "$x$ is a provable formula" through a chain of definitions.
:::

::: exercise exr:inc-smith {level=4 source=smith2013}
Read the treatment of the derivability conditions in [@smith2013]. Explain why D1 holds for $\mathsf{Q}$, while the proof of D3 needs the induction axioms of $\mathsf{PA}$.
:::
