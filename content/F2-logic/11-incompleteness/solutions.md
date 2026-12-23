---
title: Solutions
---

## Check yourself

::: answer chk:inc-numbering
1. The string $\neg \neg \bot$ gives $\langle 2, 2, 1 \rangle = 2^3 \cdot 3^3 \cdot 5^2$. The string $< 0 \, 0$ gives $\langle 16, 12, 12 \rangle = 2^{17} \cdot 3^{13} \cdot 5^{13}$.
2. No: $7$ divides it and $5$ does not. Yes: $2 \cdot 3 \cdot 5 = \langle 0, 0, 0 \rangle$.
3. The checker must also answer "no" when an open assumption is not in $T$. A program that lists $T$ prints each axiom after a finite time, but it never says that a sentence is not an axiom, so the checker could wait forever.
:::

::: answer chk:inc-beta
1. The moduli are $3, 5, 7, 9$, and the remainders of $100$ are $1, 0, 2, 1$.
2. The proof shows that a common prime $p$ of $m_i$ and $m_j$ divides $j - i$, so $p \leq k$, and it needs $p$ to divide $d = s!$. This holds when $k \leq s$. With $s < k$ a prime between $s$ and $k$ can divide two moduli.
3. The formula is $\exists c \, \exists d \; \bigl( B(c, d, 0, \bar{1}) \wedge \forall i < x \; \exists w < S(c) \; ( B(c, d, i, w) \wedge B(c, d, S(i), w \cdot S(i)) ) \wedge B(c, d, x, y) \bigr)$.
:::

::: answer chk:inc-representable
1. By part 1 of @prop:pa-numerals, $\mathsf{Q} \vdash \bar{n} \cdot \bar{n} = \overline{n^2}$. With the rules for equality, $\mathsf{Q} \vdash \bar{n} \cdot \bar{n} = y \leftrightarrow y = \overline{n^2}$, and ${\forall}\mathrm{I}$ gives the universal closure in $y$.
2. $\mathrm{num}(2) = \langle 13, 13, 12 \rangle = 2^{14} \cdot 3^{14} \cdot 5^{13}$. The string $\neg = v_0 \, 0$ gives $m = \langle 2, 9, 17, 12 \rangle = 2^3 \cdot 3^{10} \cdot 5^{18} \cdot 7^{13}$. The number $\mathrm{diag}(m)$ belongs to the sentence $\neg (\bar{m} = 0)$, which contains the numeral of this $m$.
3. Not in general. Representation also asks for $\mathsf{Q} \vdash \neg \varphi(\bar{n})$ for each $n \notin R$, and truth of $\neg \varphi(\bar{n})$ in $\mathfrak{N}$ does not give a proof in $\mathsf{Q}$.
:::

::: answer chk:inc-diagonal
1. The fixed point $\sigma$ has $\mathsf{Q} \vdash \sigma \leftrightarrow \overline{\ulcorner \sigma \urcorner} = \overline{\ulcorner \sigma \urcorner}$, so it says that its number equals itself. $\mathsf{Q}$ proves it, and it is true in $\mathfrak{N}$.
2. In the converse direction it puts the numeral $\overline{\ulcorner \sigma \urcorner}$ in place of $y$ in $\mathrm{Diag}(\bar{m}, y) \wedge \psi(y)$.
3. In the step "$\mathrm{Diag}(\bar{m}, y)$, so $y = \overline{\ulcorner \sigma \urcorner}$", which is inside $\mathsf{Q}$ and so must hold in each model of $\mathsf{Q}$. If $\mathrm{Diag}$ only defined the graph in $\mathfrak{N}$, the argument would give $\mathfrak{N} \models \sigma \leftrightarrow \psi(\overline{\ulcorner \sigma \urcorner})$ and not a derivation from $\mathsf{Q}$.
:::

::: answer chk:inc-tarski
1. In the step from $\mathsf{Q} \vdash \lambda \leftrightarrow \neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner})$ to the truth of this biconditional in $\mathfrak{N}$, by soundness.
2. The true bounded sentences form a proper subset of $\mathrm{Tr}$. The theorem says that the whole set $\mathrm{Tr}$ is not definable, and a subset of it can be definable.
3. No. The set of Gödel numbers of sentences is decidable, so a formula $\mathrm{Sent}(y)$ defines it. If $\theta(y)$ defined $X$, then $\mathrm{Sent}(y) \wedge \neg \theta(y)$ would define $\mathrm{Tr}$.
:::

::: answer chk:inc-statements
1. Each axiom of $\mathsf{PA}$ is true in $\mathfrak{N}$, so $\mathsf{PA}$ is $\omega$-consistent, and part 2 applies.
2. $T$ is true in $\mathfrak{N}$, since $G_{\mathsf{Q}}$ is true by part 1 for $\mathsf{Q}$. So $T$ is $\omega$-consistent, and it does not decide its own sentence $G_T$, which is built from $\mathrm{Prf}_T$ and differs from $G_{\mathsf{Q}}$.
3. An inconsistent theory proves $\bot$, and from $\bot$ each sentence follows by ${\bot}\mathrm{E}$. The hypothesis that $T$ is consistent excludes this case in both theorems.
:::

::: answer chk:inc-road
1. Its language has no multiplication, so it does not contain $\mathsf{Q}$.
2. $\mathfrak{M} \models \neg G_{\mathsf{PA}}$, so $\mathfrak{M} \models \mathrm{Prov}_{\mathsf{PA}}(\overline{\ulcorner G_{\mathsf{PA}} \urcorner})$, and such a $c$ exists. By part 1 of @thm:inc-first, $\mathsf{PA} \nvdash G_{\mathsf{PA}}$, so $\mathsf{Q} \vdash \neg \mathrm{Prf}_{\mathsf{PA}}(\bar{n}, \overline{\ulcorner G_{\mathsf{PA}} \urcorner})$ for each $n$. These sentences hold in $\mathfrak{M}$, so $c \neq \bar{n}^{\mathfrak{M}}$ for each $n$.
3. The proof of @cor:inc-church starts from a program that decides $T \vdash \sigma$, and it represents the set of theorems directly. The proof of @thm:inc-first needs the formula $\mathrm{Prf}_T$, which represents the derivations from $T$, and the checker of derivations needs a decidable set of axioms.
:::

## Exercises

::: solution exr:inc-code
1. $\forall v_0 = v_0 \, v_0$ gives $\langle 7, 17, 9, 17, 17 \rangle = 2^8 \cdot 3^{18} \cdot 5^{10} \cdot 7^{18} \cdot 11^{18}$. $< 0 \, S \, 0$ gives $\langle 16, 12, 13, 12 \rangle = 2^{17} \cdot 3^{13} \cdot 5^{14} \cdot 7^{13}$. $(\bot \to \bot)$ gives $\langle 10, 1, 5, 1, 11 \rangle = 2^{11} \cdot 3^2 \cdot 5^6 \cdot 7^2 \cdot 11^{12}$.
2. The exponents give $\langle 2, 9, 12, 12 \rangle$, the string $\neg = 0 \, 0$, which is $\neg (0 = 0)$.
:::

::: solution exr:inc-decode
1. $72 = \langle 2, 1 \rangle$, the formula $\neg \bot$.
2. $100$ is not a code: $5$ divides it and $3$ does not.
3. $108 = \langle 1, 2 \rangle$ is the string $\bot \neg$, which is not a formula.
4. $6 = \langle 0, 0 \rangle$ is a code, but no symbol has the number $0$, so it is not the number of a string.
5. The number is $\langle 9, 17, 12 \rangle$, the string $= v_0 \, 0$, which is the formula $x = 0$.
:::

::: solution exr:inc-beta-values
1. The moduli are $4, 7, 10, 13$, and the remainders of $1000$ are $0, 6, 0, 12$.
2. $763\,101 = 7 \cdot 109\,014 + 3 = 13 \cdot 58\,700 + 1 = 19 \cdot 40\,163 + 4 = 25 \cdot 30\,524 + 1 = 31 \cdot 24\,616 + 5$.
3. With $d = 0$ each modulus is $1$, and each remainder modulo $1$ is $0$.
:::

::: solution exr:inc-injective
1. Both codes are $2^1 = 2^1 \cdot 3^0$.
2. If each entry is at least $1$, then each of $p_1, \dots, p_k$ divides the code, so $k$ is the index of the largest prime that divides it, and the entries are the exponents. Each symbol number is at least $1$.
3. If the last entry is not $0$, then $p_k$ divides the code and is the largest prime that divides it. So $k$ is determined, and the entries are the exponents. The last entry of a derivation code is the number of a formula or of a premise, so it is at least $2$. By induction on the tree, the codes still determine the derivations.
:::

::: solution exr:inc-find-beta
1. $s = 2$, $d = 2! = 2$, and the moduli are $3, 5, 7$. Step $i = 0$: $t = 2$, so $c = 2$ and $M = 3$. Step $i = 1$: $2 + 3t \equiv 0 \pmod 5$ gives $t = 1$, so $c = 5$ and $M = 15$. Step $i = 2$: $5 + 15 t \equiv 1 \pmod 7$, and $15 \equiv 1$, so $t = 3$, $c = 50$ and $M = 105$.
2. Yes. By the Chinese remainder theorem, the numbers with these three remainders form one class modulo $105$, and $50$ is the least of them.
:::

::: solution exr:inc-double
1. By part 1 of @prop:pa-numerals, $\mathsf{Q} \vdash \bar{n} + \bar{n} = \overline{2n}$. With the rules for equality, $\mathsf{Q} \vdash y = \bar{n} + \bar{n} \leftrightarrow y = \overline{2n}$ for a variable $y$, and ${\forall}\mathrm{I}$ gives the claim.
2. This is part 4 of @prop:pa-numerals.
3. Use a sequence $a_0, \dots, a_{x + 1}$ with $a_i = F_i$:
$$ \begin{aligned} \exists c \, \exists d \; \Bigl( &B(c, d, 0, 0) \wedge B(c, d, \bar{1}, \bar{1}) \\ &\wedge \forall i < x \; \exists u < S(c) \; \exists w < S(c) \; \bigl( B(c, d, i, u) \wedge B(c, d, S(i), w) \wedge B(c, d, S(S(i)), u + w) \bigr) \\ &\wedge B(c, d, x, y) \Bigr) . \end{aligned} $$
:::

::: solution exr:inc-formula-codes
1. Run @alg:inc-decode. Step 1 uses part 2 of @prop:inc-coding-injective to test whether the number is a code. Each step stops, so the algorithm decides.
2. Decode the number, then compute the free variables of the formula by recursion on its build, and answer yes if there are none.
3. Compute the eight Gödel numbers of the axioms once, and compare. By part 3 of @prop:inc-coding-injective, a number belongs to an axiom if and only if it is one of the eight numbers.
:::

::: solution exr:inc-con-pa
1. If $T \vdash \bot$, then $\mathsf{PA} \vdash \neg \neg \mathrm{Con}_{\mathsf{PA}}$ by ${\neg}\mathrm{I}$, and so $\mathsf{PA} \vdash \mathrm{Con}_{\mathsf{PA}}$. This contradicts @thm:inc-second, since $\mathsf{PA}$ is consistent.
2. Let $\varphi(x) = \mathrm{Prf}_{\mathsf{PA}}(x, \bar{4})$. Since $\neg \mathrm{Con}_{\mathsf{PA}}$ is $\neg \neg \exists x \, \varphi(x)$, $T \vdash \exists x \, \varphi(x)$. No $n$ codes a derivation of $\bot$ from $\mathsf{PA}$, so $\mathsf{Q} \vdash \neg \varphi(\bar{n})$ for each $n$.
3. No: $\mathsf{PA}$ is consistent, so $\neg \mathrm{Con}_{\mathsf{PA}}$ is false in $\mathfrak{N}$. So $T$ is consistent, contains $\mathsf{Q}$, has a decidable set of axioms, and is not $\omega$-consistent. Consistency does not give $\omega$-consistency, and part 2 of @thm:inc-first does not apply to $T$.
:::

::: solution exr:inc-compute
1. The official string is $\forall v_0 \, \neg = S v_0 \, 0$, with the number $\langle 7, 17, 2, 9, 13, 17, 12 \rangle = 2^8 \cdot 3^{18} \cdot 5^3 \cdot 7^{10} \cdot 11^{14} \cdot 13^{18} \cdot 17^{13}$. It has $73$ digits and starts with $148\,124\,492\,391$. Decode returns the axiom.
2. $\mathrm{num}(0) = 2^{13} = 8192$ and $\mathrm{num}(1) = 2^{14} \cdot 3^{13}$. The numbers of digits for $n = 0, \dots, 5$ are $4, 11, 20, 32, 47, 62$.
3. The algorithm returns $d = 120$ and $c = 1\,041\,664\,367\,186$. Both pairs code the sequence. The proof takes $d = s!$, which is far larger than needed here.
:::

::: solution exr:inc-beta-lcm
1. Let $d$ be the least common multiple of $1, \dots, s$. If a prime $p$ divides $m_i$ and $m_j$ with $i < j$, then $p$ divides $j - i$ as before, so $p \leq s$ and $p$ divides $d$. Then $p$ divides $m_i - (i + 1) d = 1$, which is false. Also $a_i \leq s \leq d < m_i$. The rest of the proof is unchanged.
2. The moduli are $4, 7, 10, 13$. The entry $\beta(c, 3, 0) = 1$ needs $c$ odd, and $\beta(c, 3, 2) = 0$ needs $10$ to divide $c$. No $c$ has both properties.
:::

::: solution exr:inc-diagonal-parameters
Rename variables so that $x$ and $y$ are different from $z_1, \dots, z_j$ and $x$ does not occur in $\psi$. For the number $m$ of a formula whose free variables are among $x, z_1, \dots, z_j$, let $\mathrm{diag}(m)$ be the number of the formula with $\bar{m}$ in place of the free occurrences of $x$, and let $\mathrm{diag}(m) = 0$ otherwise. A program computes it, so a formula $\mathrm{Diag}$ represents it. Let $\chi_0(x, z_1, \dots, z_j) = \exists y \, (\mathrm{Diag}(x, y) \wedge \psi(y, z_1, \dots, z_j))$, $m = \ulcorner \chi_0 \urcorner$ and $\chi = \chi_0(\bar{m}, z_1, \dots, z_j)$. Then $\mathrm{diag}(m) = \ulcorner \chi \urcorner$ and $\mathsf{Q} \vdash \forall y \, (\mathrm{Diag}(\bar{m}, y) \leftrightarrow y = \overline{\ulcorner \chi \urcorner})$. The two derivations of the proof of @thm:inc-diagonal go through with $z_1, \dots, z_j$ as free variables, since no rule in them binds these variables.
:::

::: solution exr:inc-tarski-models
1. Let $\lambda$ be a fixed point of $\neg \mathrm{True}(y)$. Since $\mathfrak{M} \models \mathsf{Q}$, soundness gives $\mathfrak{M} \models \lambda \leftrightarrow \neg \mathrm{True}(\overline{\ulcorner \lambda \urcorner})$. With the property of $\mathrm{True}$, $\mathfrak{M} \models \lambda$ if and only if $\mathfrak{M} \not\models \lambda$.
2. Such a formula would have the property of part 1 in $\mathfrak{N}$, which is a model of $\mathsf{Q}$.
:::

::: solution exr:inc-th-not-listable
1. Suppose a program lists $\operatorname{Th}(\mathfrak{N})$. For a number $n$, decode it. If it is not a sentence, answer no. If it is a sentence $\sigma$, run the list until $\sigma$ or $\neg \sigma$ appears, which happens since one of them is true, and answer yes if $\sigma$ appears. This decides $\mathrm{Tr}$. By part 2 of @prop:inc-representability a formula $\theta$ represents $\mathrm{Tr}$ in $\mathsf{Q}$, and since $\mathfrak{N} \models \mathsf{Q}$, $\theta$ defines $\mathrm{Tr}$ in $\mathfrak{N}$. This contradicts @thm:inc-tarski.
2. Go through all pairs $(n, k)$ in a fixed order. For each pair, decode $n$ and test whether it is a sentence $\exists x \, \varphi(x)$ with $\varphi$ bounded. If so, decide $\mathfrak{N} \models \varphi(\bar{k})$ with @alg:pa-delta-zero, and print $n$ when the answer is yes. A true $\Sigma_1$ sentence has a witness $k$, so its number is printed, and no other number is printed.
:::

::: solution exr:inc-rosser
1. First claim, induction on $n$. Let $v + z = 0$. If $z \neq 0$, then $z = S(w)$ by Q3, and $v + S(w) = S(v + w) \neq 0$ by Q5 and Q1, a contradiction. For $n + 1$, let $v + z = S(\bar{n})$. If $z \neq 0$, then $z = S(w)$, $S(v + w) = S(\bar{n})$, and $v + w = \bar{n}$ by Q2. By the claim for $n$, $w$ is one of $\bar{0}, \dots, \bar{n}$, so $z$ is one of $\bar{1}, \dots, \overline{n + 1}$. Second claim: for $n = 0$, $x + 0 = x$ by Q4, so $\bar{0} \leq x$. For $n + 1$, if $x \neq 0$, then $x = S(y)$. By the claim for $n$, $y$ is one of $\bar{0}, \dots, \bar{n}$, or $v + \bar{n} = y$ for some $v$, and then $x = S(v + \bar{n}) = v + S(\bar{n})$ by Q5.
2. Since $\mathrm{Neg}$ represents negation, $\mathsf{Q} \vdash R_T \leftrightarrow \forall x \, (\mathrm{Prf}_T(x, \overline{\ulcorner R_T \urcorner}) \to \exists z \, (z \leq x \wedge \mathrm{Prf}_T(z, \overline{\ulcorner \neg R_T \urcorner})))$. Suppose $T \vdash R_T$ with a derivation of code $n$. As $T$ is consistent, $T \nvdash \neg R_T$, so $\mathsf{Q} \vdash \neg \mathrm{Prf}_T(\bar{k}, \overline{\ulcorner \neg R_T \urcorner})$ for each $k$. Put $x = \bar{n}$: a witness $z \leq \bar{n}$ is one of $\bar{0}, \dots, \bar{n}$ by part 1, and each is refuted. So $T \vdash \neg R_T$, and $T$ is inconsistent. Suppose $T \vdash \neg R_T$ with a derivation of code $n$. Then $T \nvdash R_T$, so $\mathsf{Q}$ refutes $\mathrm{Prf}_T(\bar{k}, \overline{\ulcorner R_T \urcorner})$ for each $k$, and $\mathsf{Q} \vdash \mathrm{Prf}_T(\bar{n}, \overline{\ulcorner \neg R_T \urcorner})$. Take $x$ with $\mathrm{Prf}_T(x, \overline{\ulcorner R_T \urcorner})$. By part 1, $x$ is one of $\bar{0}, \dots, \bar{n}$, which is refuted, or $\bar{n} \leq x$, and then $z = \bar{n}$ is a witness. So $\mathsf{Q} \vdash R_T$, and $T$ is inconsistent.
:::

::: solution exr:inc-godel-paper
The paper works in a system of types built on the natural numbers, not in $\mathcal{L}_A$. It gives the basic signs the odd numbers from $1$ to $13$, and the variables powers of the primes above $13$. A sequence $n_1, \dots, n_k$ gets the number $2^{n_1} \cdot 3^{n_2} \cdots p_k^{n_k}$, with the exponent $n_i$: each sign has a number at least $1$, so nothing is lost. A proof is a sequence of formulas, coded as a sequence of codes. Then a chain of definitions, each from earlier ones by recursion and bounded quantifiers, reaches divisibility, primes and the operations on sequences. It continues with variables, formulas, substitution, axioms, immediate consequence and the relation "$x$ is a proof of $y$". The last definition, "$y$ is provable", adds an unbounded quantifier over $x$.
:::

::: solution exr:inc-smith
D1 is the first item of @sec:inc-statements. It uses only that $\mathrm{Prf}_T$ represents the derivations from $T$ in $\mathsf{Q}$, so it holds for each $T$ that contains $\mathsf{Q}$. D3 is D1 carried out inside $T$: it asks $T$ to prove that each true $\Sigma_1$ sentence is provable. The proof of this fact is an induction on the build of the formula, and inside $T$ it becomes a use of the induction schema. $\mathsf{Q}$ has no induction axioms, and this is why @prop:inc-derivability-conditions asks $T$ to contain $\mathsf{PA}$.
:::
