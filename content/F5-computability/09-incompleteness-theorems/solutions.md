---
title: Solutions
---

## Check yourself

::: answer chk:ginc-sigma-one
1. No, it begins with a bounded $\forall$. But it is equivalent to the bounded formula $\forall x < \bar{5} \, \exists y < \bar{6} \, (x + y = \bar{5})$, since $y \leq 5$.
2. Yes. It is a true $\Sigma_1$ sentence with the witness $\bar{2}$, and $S(\bar{2})$ is the numeral $\bar{3}$.
3. No. It is false in $\mathfrak{N}$, and $\mathfrak{N} \models \mathsf{Q}$. Q1 even refutes it.
:::

::: answer chk:ginc-definable
1. $5$: one for the label $\ell(0)$ and one for each of the $4$ registers.
2. A halt has no next configuration. A disjunct for it would let a run that halted go on with any configuration, and $\mathrm{Fin}$ could then read a wrong output.
3. No. A $\Sigma_1$ set is c.e. by @thm:ginc-ce-sigma-one, and $\overline{K}$ is not c.e. (@prop:cenum-k-ce).
:::

::: answer chk:ginc-representability
1. By Q5 twice and Q4: $a + S(S(0)) = S(a + S(0)) = S(S(a + 0)) = S(S(a))$. For $\bar{2} + a$ the recursion of Q5 would have to run on $a$, which needs induction.
2. It makes $\theta(\bar{n}, u, \bar{j})$ force $u$ to be one of $\bar{0}, \dots, \bar{j}$. Then $\mathsf{Q}$ checks finitely many cases, instead of facing a nonstandard $u$.
3. Part 2 with $n = 3$ gives $x \preceq \bar{3}$ or $\bar{3} \preceq x$. In the first case $x$ is one of $\bar{0}, \dots, \bar{3}$ by part 1. For $x = \bar{3}$, $\bar{0} + x = \bar{3}$; for $x = \bar{k}$ with $k \leq 2$, $\overline{2 - k} + \bar{k} = \bar{2}$ by @prop:pa-numerals.
:::

::: answer chk:ginc-halting
1. $\omega$-consistency, which part 2 of @thm:inc-first needs to rule out $T \vdash \neg G_T$. It also allows c.e. axioms instead of decidable ones.
2. Not when $T$ is consistent. The rule for a tie only makes the algorithm defined for every $T$.
3. Yes. The program $P_{22}$ never halts, so $22 \notin K$.
:::

::: answer chk:ginc-undecidable
1. No. It is undecidable by @prop:ginc-q-essentially, but it has decidable consistent extensions, such as the theory of a one-element structure.
2. There is none: $\mathsf{Q}$ is essentially undecidable (@prop:ginc-q-essentially).
3. The formula that picks out $\mathbb{N}$ inside $\mathbb{Z}$ uses squares, and the product of $\mathfrak{N}$ must be the restriction of a definable operation of $\mathbb{Z}$.
:::

::: answer chk:ginc-second
1. Neither, as written. It is $\neg \Box \bot$, and $\mathsf{PA}$ proves $\Box \bot$ equivalent to a $\Sigma_1$ sentence (@sec:ginc-second). So $\mathrm{Con}_T$ is equivalent in $\mathsf{PA}$ to a $\Pi_1$ sentence.
2. Yes. $T \vdash \Box H \to H$, so $T \vdash H$ by @thm:ginc-lob.
3. D1 and D2, twice each. D3 is used once.
:::

::: answer chk:ginc-tennenbaum
1. To have $\bar{n} < N$ and $\bar{w} < N$ for all $n, w \in \mathbb{N}$, so that every standard witness counts below $N$.
2. $\bar{0}^{\mathfrak{M}}$ and $\bar{1}^{\mathfrak{M}}$ are fixed numbers, and $\overline{n + 1}^{\mathfrak{M}} = \bar{n}^{\mathfrak{M}} +^{\mathfrak{M}} \bar{1}^{\mathfrak{M}}$ by Q4 and Q5.
3. Yes: $S^{\mathfrak{M}}(x) = x +^{\mathfrak{M}} \bar{1}^{\mathfrak{M}}$.
:::

## Exercises

::: solution exr:ginc-is-sigma-one
1. $\Sigma_1$.
2. Not $\Sigma_1$, since the bounded $\forall$ comes first. It is equivalent to the bounded $\forall z < y \, \exists u < S(y) \, (u + z = y)$, so to a $\Sigma_1$ formula.
3. Not $\Sigma_1$; it is equivalent to the $\Pi_1$ formula $\forall u \, \neg (u \cdot u = x)$. Since $u \leq u \cdot u$ for $u \geq 1$, it is also equivalent to the bounded $\forall u < S(x) \, \neg (u \cdot u = x)$.
4. It holds for every $x$ in $\mathfrak{N}$, so it is equivalent to $x = x$, although it is not $\Sigma_1$ as written.
:::

::: solution exr:ginc-composite
Let $\gamma(x)$ be $\exists y < x \, \exists z < x \, (\bar{1} < y \wedge \bar{1} < z \wedge x = y \cdot z)$; a factorization $x = yz$ with $y, z > 1$ has $y, z < x$. It is bounded, so $\Sigma_1$. Both sentences are bounded and decided by @prop:pa-delta-zero-absolute: $\gamma(\overline{91})$ is true, with $91 = 7 \cdot 13$, and $\gamma(\overline{13})$ is false, since $13$ is prime.
:::

::: solution exr:ginc-two-plus-two
$\bar{2} + \bar{2} = \bar{2} + S(\bar{1}) = S(\bar{2} + \bar{1})$ by Q5, $= S(S(\bar{2} + 0))$ by Q5, $= S(S(\bar{2}))$ by Q4. The last term is the numeral $\bar{4}$.
:::

::: solution exr:ginc-search
$\pi(x, y) = T(x + y) + y$, so the codes $0$ to $5$ are the pairs with $x + y \leq 2$, and $6$ is $(3, 0)$, with the product $0$. The code $7$ is $(2, 1)$, which works. So `Search` finds $(2, 1)$ at $z = 7$, as the test `TestSearch` checks. The other solution $(1, 2)$ has the code $8$.
:::

::: solution exr:ginc-factorial
Let $\mathrm{Fact}(x, y)$ be
$$ \exists c \, \exists d \, \bigl( B(c, d, 0, \bar{1}) \wedge \forall i < x \, \exists u < S(c) \, \exists v < S(c) \, (B(c, d, i, u) \wedge B(c, d, S(i), v) \wedge v = u \cdot S(i)) \wedge B(c, d, x, y) \bigr) . $$
It says that $c$ and $d$ code a sequence that starts with $1$, multiplies by $i + 1$ at each step and ends with $y$ at the place $x$; such a sequence is $0!, 1!, \dots, x!$. By @thm:inc-beta the sequence has a code. The bounds $S(c)$ are correct because $\beta(c, d, i) \leq c$.
:::

::: solution exr:ginc-q-theorems-ce
$\mathsf{Q}$ has eight axioms, so its theorems are c.e. by @thm:cenum-theories. They are not decidable by part 1 of @thm:ginc-undecidable, since $\mathfrak{N} \models \mathsf{Q}$. The refuted sentences form the preimage of the theorems under $\sigma \mapsto \neg \sigma$, so they are c.e. They are not decidable, since $\mathsf{Q} \vdash \sigma$ exactly when $\mathsf{Q}$ refutes $\neg \sigma$.
:::

::: solution exr:ginc-pi-one
Let $S(a) = a$ and $S(b) = b$. For $y \in \mathbb{N}$ let $a + y = a$ and $b + y = b$, and for every $x$ let $x + a = b$ and $x + b = a$. Let $x \cdot 0 = 0$, $a \cdot y = b$ and $b \cdot y = a$ for $y \neq 0$, $0 \cdot a = 0 \cdot b = 0$, and $n \cdot a = a$, $n \cdot b = b$ for $n \geq 1$. Define $<$ by Q8. On $\mathbb{N}$ the operations are the usual ones.

Q1 to Q3 hold since $a$ and $b$ are fixed by $S$. For Q5 with $y = a$, both sides are $b$, since $S(b) = b$; with $y = b$ both are $a$. For Q7 with $y = a$: if $x = n \geq 1$, then $n \cdot a + n = a + n = a$; if $x = a$, then $a \cdot a + a = b + a = b = a \cdot a$; if $x = b$, then $b \cdot a + b = a + b = a = b \cdot a$. The cases $y = b$ and $y \in \mathbb{N}$ are alike. So this is a model of $\mathsf{Q}$, and in it $\bar{0} + a = b \neq a$.
:::

::: solution exr:ginc-presburger-fails
It fails at @prop:ginc-graph. Without multiplication there is no $\beta$ function, so no formula of addition speaks of a whole run. Then @thm:ginc-ce-sigma-one and @prop:ginc-rosser have nothing to start from. In fact every set definable in $(\mathbb{N}, +)$ is eventually periodic (@prop:dfn-presburger-periodic). So $K$, the sets $A$ and $B$, and the squares are not definable there.
:::

::: solution exr:ginc-self-inconsistent
If $T$ were inconsistent, then $\mathsf{PA} \vdash \mathrm{Con}_{\mathsf{PA}}$, against @thm:inc-second, since $\mathfrak{N} \models \mathsf{PA}$. Each derivation from $\mathsf{PA}$ is one from $T$, and $\mathsf{PA}$ proves this about the codes, so $\mathsf{PA} \vdash \neg \mathrm{Con}_{\mathsf{PA}} \to \neg \mathrm{Con}_T$. Hence $T \vdash \neg \mathrm{Con}_T$. Finally $\mathrm{Con}_{\mathsf{PA}}$ is true, so $\mathfrak{N} \not\models T$.
:::

::: solution exr:ginc-lob-cases
For $\bar{0} = \bar{0}$, yes, since $T$ proves it. For $\bot$, $\Box \bot \to \bot$ is $\mathrm{Con}_T$, and @thm:ginc-lob would give $T \vdash \bot$. For $\mathrm{Con}_T$, the theorem would give $T \vdash \mathrm{Con}_T$, against @thm:inc-second. So only the first.
:::

::: solution exr:ginc-graph-sigma-one
If $f$ is computed by $P$, then $\mathrm{Graph}_P$ defines its graph (@prop:ginc-graph). Conversely, a $\Sigma_1$ graph is c.e. by @thm:ginc-ce-sigma-one. Then $f$ is computable: on $x$, list the graph and output the first $y$ with $(x, y)$ listed. For a total computable $f$, the graph is decidable: compute $f(x)$ and compare it with $y$. A decidable graph is c.e., so $f$ is computable.
:::

::: solution exr:ginc-represented-computable
Let $\psi$ represent $f$. On the input $n$, list the theorems of $\mathsf{Q}$ (@thm:cenum-theories) until a sentence $\psi(\bar{n}, \bar{m})$ appears, and output $m$. It appears for $m = f(n)$. If it appeared for some $m \neq f(n)$, then $\mathsf{Q} \vdash \bar{m} = \overline{f(n)}$, while $\mathsf{Q} \vdash \bar{m} \neq \overline{f(n)}$ by @prop:pa-numerals. This is impossible, since $\mathfrak{N} \models \mathsf{Q}$.
:::

::: solution exr:ginc-productive
The set is c.e. by @thm:cenum-theories, so it has an index $i$. $T$ proves $\kappa(\bar{e})$ for each $e \in K$ and proves only true sentences, so $W_i \subseteq \overline{K}$. If $i \in W_i$, then $\varphi_i(i)$ is defined, so $i \in K$, a contradiction. So $i \notin W_i$, and hence $i \notin K$. Thus $\neg \kappa(\bar{i})$ is true, and $T$ does not prove it.
:::

::: solution exr:ginc-lob-from-second
Let $T' = T + \neg \varphi$. It is consistent, since $T \nvdash \varphi$, and it has decidable axioms. From the hypothesis, $T' \vdash \neg \Box \varphi$, since $T' \vdash \neg \varphi$. By the deduction theorem made formal, $T' \vdash \mathrm{Con}_{T'}$. This contradicts @thm:inc-second for $T'$.
:::

::: solution exr:ginc-godel1931
Take $\mathrm{Prf}_T$ as in @prop:ginc-derivability, and let $\theta(x, y, w)$ be the bounded formula that the proof of @thm:ginc-representability builds for it, with the output $\bar{1}$. Then $\Box G$ implies the $\Sigma_1$ sentence $\sigma = \exists x \, \exists w \, \theta(x, \overline{\ulcorner G \urcorner}, w)$, the first conjunct of $\psi$. If $\sigma$ is true, some $x$ codes a derivation of $G$. Now let $T \vdash \neg G$. Then $T \vdash \Box G$, so $T \vdash \sigma$, and $\sigma$ is true by the hypothesis. So $T \vdash G$, and $T$ is inconsistent, so it proves the false $\Sigma_1$ sentence $\bar{0} = \bar{1}$.

The hypothesis is weaker, for the sentences that this proof uses. Let $T$ be $\omega$-consistent, and let $T$ prove a false sentence $\exists x \, \exists w \, \theta(x, w)$ with $\theta$ bounded. Write $x \sqsubseteq v$ for $\exists u \, (x + u = v)$, and let $\varphi(v) = \exists x \, \exists w \, (x \sqsubseteq v \wedge w \preceq v \wedge \theta(x, w))$. Then $T \vdash \exists v \, \varphi(v)$, with $v = x + w$. As in @lem:ginc-order, $\mathsf{Q}$ proves that $x \sqsubseteq \bar{n}$ and $w \preceq \bar{n}$ make $x$ and $w$ numerals $\bar{j}, \bar{k}$ with $j, k \leq n$. Each $\theta(\bar{j}, \bar{k})$ is false and bounded, so $\mathsf{Q} \vdash \neg \varphi(\bar{n})$ for every $n$, and $T$ is not $\omega$-consistent.

For $T = \mathsf{PA} + \neg \mathrm{Con}_{\mathsf{PA}}$, consistent by @exr:ginc-self-inconsistent, let $\theta(w)$ say that $w$ codes a derivation of $\bot$ from $\mathsf{PA}$. Then $T \vdash \exists w \, \theta(w)$. Since $\mathsf{PA}$ is consistent, each $\theta(\bar{n})$ is false, and $T \vdash \neg \theta(\bar{n})$.
:::

::: solution exr:ginc-tennenbaum1959
Let $q_0, q_1, \dots$ list $\mathbb{Q}$ without repetition, computably, and let $\zeta(z)$ be $2z$ for $z \geq 0$ and $-2z - 1$ for $z < 0$. The number $2n$ stands for the standard $n$, and $2 \pi(i, \zeta(z)) + 1$ for the element $z$ of the copy of $\mathbb{Z}$ at $q_i$. Order the even numbers by $n$ and put them below the odd ones. Put $(i, z)$ below $(i', z')$ when $q_i < q_{i'}$, or $i = i'$ and $z < z'$. Each comparison decodes two numbers and compares rationals, so the order is computable. Its type is $\mathbb{N}$ followed by $\mathbb{Q}$ copies of $\mathbb{Z}$.
:::

::: solution exr:ginc-compute
1. The formulas have $76$, $115$ and $78$ atoms $B$, and all three are $\Sigma_1$.
2. On $(2, 1)$ the runs take $t = 11$, $21$ and $8$ steps. The numbers $d$ have $81$, $222$ and $55$ digits, and the numbers $c$ have $4891$, $29518$ and $2505$ digits.
3. All checks pass, as `TestFormula` confirms.
:::

::: solution exr:ginc-lean-beta
```lean
example : Nat.beta (Nat.unbeta [2, 7, 1]) 1 = 7 := by
  have := Nat.beta_unbeta_coe [2, 7, 1] ⟨1, by decide⟩
  simpa using this
```

`Nat.unbeta` carries out step 2 of @alg:ginc-witness: it finds the code of a list. Mathlib packs the pair $(c, d)$ into one number.
:::
