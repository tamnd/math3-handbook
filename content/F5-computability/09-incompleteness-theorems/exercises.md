---
title: Exercises
---

::: exercise exr:ginc-is-sigma-one {level=1}
Which of these formulas are $\Sigma_1$, and which are equivalent in $\mathfrak{N}$ to a $\Sigma_1$ formula?

1. $\exists z \, (x \cdot z = y)$.
2. $\forall z < y \, \exists u \, (u + z = y)$.
3. $\neg \exists u \, (u \cdot u = x)$.
4. $\forall z \, \exists u \, (z < u \wedge x < u)$.
:::

::: exercise exr:ginc-composite {level=1}
Write a bounded formula $\gamma(x)$ that defines the composite numbers in $\mathfrak{N}$. Explain why $\mathsf{Q} \vdash \gamma(\overline{91})$ and $\mathsf{Q} \vdash \neg \gamma(\overline{13})$.
:::

::: exercise exr:ginc-two-plus-two {level=1}
Prove $\bar{2} + \bar{2} = \bar{4}$ from the axioms Q4 and Q5 of @def:pa-robinson, and name the axiom used at each line.
:::

::: exercise exr:ginc-search {level=1}
`Search` tries the codes $z = 0, 1, 2, \dots$ and reads $z$ as the pair $(x, y)$ with $\pi(x, y) = z$ (@alg:rgm-pair). Which pair does it find first for $\exists x \, \exists y \, (x + y = \bar{3} \wedge x \cdot y = \bar{2})$, and at which code?
:::

::: exercise exr:ginc-factorial {level=2}
Write a $\Sigma_1$ formula for the graph $y = x!$ of the factorial, with the formula $B(c, d, i, w)$ of F2 for the $\beta$ function. Do not go through a register program.
:::

::: exercise exr:ginc-q-theorems-ce {level=2}
Show that the theorems of $\mathsf{Q}$ form a c.e. set that is not decidable. Is the set of sentences that $\mathsf{Q}$ refutes c.e.? Is it decidable?
:::

::: exercise exr:ginc-pi-one {level=2}
Show that $\mathsf{Q}$ does not prove the true $\Pi_1$ sentence $\forall x \, (\bar{0} + x = x)$. Take for a model $\mathbb{N}$ with two new elements $a$ and $b$, and define $S$, $+$ and $\cdot$ on them by hand.
:::

::: exercise exr:ginc-presburger-fails {level=2}
Presburger arithmetic $\mathsf{Pr}$, in the language of $(\mathbb{N}, 0, S, +, <)$, is decidable (@thm:pa-presburger-complete). Where does the proof of @thm:ginc-undecidable fail for it? Which sets does it leave undefined?
:::

::: exercise exr:ginc-self-inconsistent {level=2}
Let $T$ be $\mathsf{PA} + \neg \mathrm{Con}_{\mathsf{PA}}$. Show that $T$ is consistent, that $T \vdash \neg \mathrm{Con}_T$, and that $T$ has no standard model.
:::

::: exercise exr:ginc-lob-cases {level=2}
Let $T$ be as in @thm:ginc-lob and consistent. For which of the sentences $\bar{0} = \bar{0}$, $\bot$ and $\mathrm{Con}_T$ does $T$ prove $\Box \varphi \to \varphi$?
:::

::: exercise exr:ginc-graph-sigma-one {level=3}
Show that a partial function $f \colon \mathbb{N}^k \rightharpoonup \mathbb{N}$ is computable exactly when its graph is $\Sigma_1$. Show also that a total $f$ is computable exactly when its graph is decidable.
:::

::: exercise exr:ginc-represented-computable {level=3}
Prove the converse of @thm:ginc-representability: every total function $f \colon \mathbb{N} \to \mathbb{N}$ that is representable in $\mathsf{Q}$ is computable.
:::

::: exercise exr:ginc-productive {level=3}
Let $T \supseteq \mathsf{Q}$ have c.e. axioms and true theorems, and let $W_i = \{ e : T \vdash \neg \kappa(\bar{e}) \}$. Show that $\neg \kappa(\bar{i})$ is true and not provable in $T$. So the true unprovable sentence of @prop:ginc-th-n-not-ce can be computed from $T$.
:::

::: exercise exr:ginc-lob-from-second {level=3}
Derive Löb's theorem from the second theorem. Suppose $T \vdash \Box \varphi \to \varphi$ and $T \nvdash \varphi$, and apply the second theorem to $T + \neg \varphi$. Use that $\mathsf{PA}$ proves $\mathrm{Con}_{T + \neg \varphi} \leftrightarrow \neg \Box \varphi$, the deduction theorem made formal.
:::

::: exercise exr:ginc-godel1931 {level=4 source=godel1931}
Gödel assumed $\omega$-consistency: no $\varphi(x)$ has $T \vdash \exists x \, \varphi(x)$ and $T \vdash \neg \varphi(\bar{n})$ for every $n$. Let $T \supseteq \mathsf{Q}$ have decidable axioms, and let $T \vdash G \leftrightarrow \neg \Box G$. Show that $T \nvdash \neg G$ when no false $\Sigma_1$ sentence is a theorem of $T$, a weaker hypothesis. Show that the theory of @exr:ginc-self-inconsistent is consistent and not $\omega$-consistent.
:::

::: exercise exr:ginc-tennenbaum1959 {level=4 source=tennenbaum1959}
Tennenbaum's theorem speaks of $+$ and $\cdot$, not of the order. Build a computable linear order on $\mathbb{N}$ of the type of a countable nonstandard model of $\mathsf{PA}$: $\mathbb{N}$ followed by $\mathbb{Q}$ copies of $\mathbb{Z}$ (@thm:pa-order-type).
:::

::: exercise exr:ginc-compute {level=2 compute=true}
Use the Go package `examples/F5/arith`.

1. Run `Formula` on the programs `Add`, `Mult` and `Monus` of `examples/F5/regm`, for addition, multiplication and truncated subtraction, with $k = 2$. Count the atoms $B$ with `Count`, and check with `IsSigmaOne` that each formula is $\Sigma_1$.
2. Build the witnesses on the input $(2, 1)$ with `Witness`. Report $t$ and the number of digits of $d$ and of $c$.
3. Check with `Check` that each formula holds at the right output and fails at a wrong one, for all inputs with $x + y \leq 3$.
:::

::: exercise exr:ginc-lean-beta {level=2 lean=true}
In Lean with Mathlib, prove `Nat.beta (Nat.unbeta [2, 7, 1]) 1 = 7` from `Nat.beta_unbeta_coe`. Which step of @alg:ginc-witness does `Nat.unbeta` carry out?
:::

::: lean exr:ginc-lean-beta
:::
