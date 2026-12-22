---
title: Solutions
---

## Check yourself

::: answer chk:murec-minimization
1. The values are $0$ at $x = 0$, $1$ at $x = 1$, $3$ at $x = 5$ and $3$ at $x = 9$: the least $y$ with $y^2 \ge x$ is $\lceil \sqrt{x} \rceil$.
2. Nowhere. At $x = 0$ the first value $f(0, 0)$ is undefined. For $x \ge 1$ the values $f(x, 0), \dots, f(x, x - 1)$ are $1$, and the search then meets the undefined $f(x, x)$.
3. The search stops at some $y \le x$, since $(x + 1)^2 > x$. So the bounded minimization $\mu y \le x \, [\, (y + 1)^2 > x \,]$ of Chapter 3 gives the same value, and it is primitive recursive.
:::

::: answer chk:murec-partial
1. $\operatorname{proj}^2_1(x, f(x))$ is undefined everywhere, since its second argument is. The recursion $h = \operatorname{Rec}(\operatorname{proj}^1_1, f')$ has $h(x, 0) = x$, and $h(x, 1) \simeq f'(x, 0, x) \simeq f(x)$ is undefined, so $h$ is defined exactly at the points $(x, 0)$.
2. $f(x) = x^2 + 1$ is strictly increasing and primitive recursive. The search $g(50) = \mu x \, [\, x^2 + 1 \ge 50 \,]$ stops at $7$, and $f(7) = 50$. So $50$ is a value.
3. An evaluation that has not ended after $b$ calls may end after more calls or never. A test that told the two apart for every term would decide whether a computation halts, and Chapter 6 proves that no program does.
:::

::: answer chk:murec-compile
1. With $k = 1$, $y = 2$ and $v = 3$: (1) $R_3 \leftarrow P(R_1, R_2)$, where $P$ computes $\operatorname{proj}^2_2$; (2) $\mathrm{dec}(3, 5)$; (3) $\mathrm{inc}(2)$; (4) go to 1; (5) $\mathrm{copy}(2, 0)$; (6) $\mathrm{halt}$. The first value $\operatorname{proj}^2_2(x, 0) = 0$ is already $0$, so it computes the constant $0$, a total function.
2. $R_c = R_{k + 1}$ is beyond the arguments, so it holds $0$ when the run starts. A call runs in fresh registers of its own and clears them first, so the same holds when the program is called.
3. The call sets $R_v$ to the value of $F$, whatever $R_v$ held before.
:::

::: answer chk:murec-from-machines
1. Built from the right, $\operatorname{code}(0) = 1$, $\operatorname{code}(0, 0) = 3$, $\operatorname{code}(0, 0, 0) = 1 + \pi(0, 3) = 10$, $\operatorname{code}(0, 0, 0, 0) = 1 + \pi(0, 10) = 66$, and $\operatorname{code}(2, 0, 0, 0, 0) = 1 + \pi(2, 66) = 1 + 2\,346 + 66 = 2\,413$, the second code of the figure.
2. From $(3; 1, 0, 0, 0)$ to $(1; 1, 0, 0, 0)$: the instruction $3$ of Add, $\mathrm{dec}(3, 1)$, with $R_3 = 0$, so it jumps to $1$. It is the last case of the proof, $a$ even and $v = 0$.
3. The function in the search, $\overline{\operatorname{sg}}(\chi_{T_k}(e, x, s))$, is primitive recursive, so it is defined for every $s$.
:::

::: answer chk:murec-equivalence
1. $\zeta(-3) = 5$ and $\zeta(3) = 6$. The code $8$ is even, so it is the integer $4$.
2. The string $121$ has length $|z| = 3$. $S(z, 1)$ is the code of the last letter, $\operatorname{code}(1) = 2$. $S(z, 2) = \operatorname{code}(2, 1) = 13$, and $S(z, 3) = \operatorname{code}(1, 2, 1) = 119$, the code of the whole string as a sequence of letters.
3. Two arrows. The Ackermann-Péter function is total recursive (@sec:murec-minimization), so it is computable by a register program by @thm:murec-recursive-computable, and Turing computable by @thm:turm-simulates-regm.
:::

::: answer chk:murec-church-turing
1. The direction "computable implies computable by an algorithm": a register program is an algorithm. The other direction compares the definition with the informal notion, and so cannot be proved.
2. The row becomes $0\,0\,1\,1\,0\,0\,0$: the cell left of the $1$ sees $001$ and becomes $1$, and the $1$ sees $010$ and stays $1$. The cell right of it sees $100$ and stays $0$, and every other cell sees $000$.
3. Write the program, or a term, from the description, with the macros, the codings and the searches of Chapters 1 to 4.
:::

::: answer chk:murec-mathlib
1. `Code.id = pair left right` returns `Nat.pair 5 2` itself, which is the number $5^2 + 5 + 2 = 32$ in Mathlib's pairing.
2. The rule `pair`: $g \circ (f_1, f_2)$ is `comp g (pair f1 f2)`, with $g$ reading its two arguments as the halves of a pair.
3. The budget of `evaln` also bounds the inputs of the calls: `evaln (k + 1) c n` is `none` unless `n ≤ k`. Every call of the step has an input above $19$: the first is on `Nat.pair 3 (Nat.pair 0 3)` = $84$, and the last on `Nat.pair 3 (Nat.pair 3 6)` = $1\,524$.
:::

## Exercises

::: solution exr:murec-total
No. For $x \le 3$ the value is $3 - x$. For $x > 3$ every test $x + y = 3$ is defined and false, so the search never stops: the first case of @fig:murec-search. The domain is $\{0, 1, 2, 3\}$.
:::

::: solution exr:murec-sqrt-ten
The tests $y^2 \ge 10$ fail at $y = 0, 1, 2, 3$, with $y^2 = 0, 1, 4, 9$, and pass at $y = 4$. So the value is $4 = \lceil \sqrt{10} \rceil$, while $\lfloor \sqrt{10} \rfloor = 3$. The two functions agree exactly when $x$ is a square.
:::

::: solution exr:murec-half
$f^{-1}(y) = \mu x \, [\, 2x = y \,]$, defined on the even numbers, with the value $y / 2$. The search of part 2 is $g(y) = \mu x \, [\, 2x \ge y \,]$. For $y = 13$ it gives $7$ and $2 \cdot 7 = 14 \ne 13$, so $13$ is not in the range. For $y = 14$ it gives $7$ and $2 \cdot 7 = 14$, so $14$ is.
:::

::: solution exr:murec-isqrt
1. Let $r = \lfloor \sqrt{x} \rfloor$. Then $(r + 1)^2 > x$, and for $y < r$, $(y + 1)^2 \le r^2 \le x$. So $r$ is the least $y$ with $(y + 1)^2 > x$. Since $(x + 1)^2 > x$, the least such $y$ is at most $x$.
2. By part 1, $r(x) = \mu y \le x \, [\, (y + 1)^2 > x \,]$, the bounded minimization of @def:prec-bounded-minimization, of a primitive recursive predicate with the bound $x$. Since the search stops at some $y \le x$, the bounded search finds the same $y$, and $r$ is primitive recursive by part 5 of @thm:prec-closure.
3. $r = \operatorname{Mu}(\operatorname{sq})$ with $\operatorname{sq}(x, y) = (x + 1) \mathbin{\dot -} (y + 1)^2$, which is $0$ exactly when $(y + 1)^2 > x$. At $x = 10$ the values of $\operatorname{sq}$ are $10$, $7$, $2$, $0$ for $y = 0, 1, 2, 3$, so $r(10) = 3$. The evaluator needs $604$ calls (@sec:murec-partial).
:::

::: solution exr:murec-finite-domain
1. For $x \le 2$, $\operatorname{sg}(x \mathbin{\dot -} 2) = 0$, so the test is $0$ at $y = 0$ and $f(x) = 0$. For $x \ge 3$ it is $1 + y \ne 0$ for every $y$, and the search never stops. The function inside the search is primitive recursive, so $f$ is partial recursive.
2. Let the domain be $\{a_1, \dots, a_n\}$, with the values $b_1, \dots, b_n$. The function $g(x) = \sum_{i \le n} b_i \cdot \overline{\operatorname{sg}}(|x - a_i|)$ is primitive recursive and equals $b_i$ at $a_i$. The predicate $D(x)$: "$x$ is one of $a_1, \dots, a_n$" is primitive recursive, and $d(x) = \mu y \, [\, \overline{\operatorname{sg}}(\chi_D(x)) + y = 0 \,]$ is $0$ on $D$ and undefined elsewhere. Then $f(x) \simeq g(x) + d(x)$. For the empty domain take $\mu y \, [\, x + 1 = 0 \,]$.
:::

::: solution exr:murec-composition-domain
$h$ is $x / 2$ on the even numbers and $q$ is $\sqrt{x}$ on the squares. By part 1 of @prop:murec-composition-partial:

- $h \circ q$ is defined where $x$ is a square with an even root, that is $x = 4m^2$, with the value $m$;
- $q \circ h$ is defined where $x$ is even and $x / 2$ is a square, that is $x = 2m^2$, with the value $m$;
- $\operatorname{zero} \circ h$ is $0$ on the even numbers and undefined on the odd ones. So it is not the function $\operatorname{zero}$, which is total.
:::

::: solution exr:murec-config-code
The run is $(1; 0, 0, 1, 0)$, $(4; 0, 0, 1, 0)$, $(5; 0, 0, 0, 0)$, $(6; 1, 0, 0, 0)$, $(4; 1, 0, 0, 0)$, $(7; 1, 0, 0, 0)$, with $5 = 3 \cdot 0 + 3 \cdot 1 + 2$ steps, as @prop:rgm-add says. The first code is $\operatorname{code}(1, 0, 0, 1, 0) = 32\,639$, and the halting one is $\operatorname{code}(7, 1, 0, 0, 0) = 3\,648$. $U$ reads $R_0 = 1$ in the last configuration. The last two configurations, with the codes $3\,399$ and $3\,648$, are also the last two of the run on $1, 0$.
:::

::: solution exr:murec-goldbach
1. $G(n)$ is $n \ge 2 \wedge \neg \exists p \le 2n \, \exists q \le 2n \, [\, p \text{ prime} \wedge q \text{ prime} \wedge p + q = 2n \,]$. The primes are a primitive recursive predicate (@prop:prec-nth-prime), and bounded quantifiers keep the class (@thm:prec-closure).
2. $\gamma'$ is defined by a search $\mu$ over a primitive recursive predicate, so it is partial recursive. $\gamma'(x)$ is defined exactly when some counterexample $n \ge x$ exists. So the domain is empty when there is no counterexample, it is $\{0, 1, \dots, n_{\max}\}$ when the largest counterexample is $n_{\max}$, and it is all of $\mathbb{N}$ when there are infinitely many.
3. Running the search finds a counterexample if there is one, but no finite part of the run shows that none exists: while the search runs, nothing tells whether it will stop. Writing $\gamma'$ as a term turns the question into "is the domain of this function empty?", and Chapter 7 shows, by Rice's theorem, that no program answers this question for every partial recursive function. So the definition gives no method. (The conjecture is one question with a fixed answer, so one of the two programs that print "yes" and "no" is right; the trouble is that nobody knows which.)
:::

::: solution exr:murec-integers
1. $\zeta(-2) = 3$, $\zeta(3) = 6$ and $\zeta(-6) = 11$. The codes $3$ and $6$ are the integers $-2$ and $3$, whose product is $-6$, with the code $11$.
2. Let $a(z) = \operatorname{quot}(z + \operatorname{rem}(z, 2), 2)$ be the absolute value and $n(z) = \operatorname{rem}(z, 2)$ the sign, $1$ for a negative integer. The product of the integers with the codes $z$ and $w$ has the absolute value $p = a(z) \, a(w)$, and it is negative when $n(z) \ne n(w)$ and $p > 0$. So its code is $2p \mathbin{\dot -} 1$ in that case and $2p$ otherwise, a definition by cases from primitive recursive functions.
:::

::: solution exr:murec-rule110
1. Let $n = \operatorname{lh}(z)$ and $w_i = \operatorname{entry}(z, i)$, which is $0$ for $i = 0$ and $i = n + 1$, so the ends are handled. The new value of cell $i$ is $\operatorname{new}(z, i) = \rho(w_{i - 1}, w_i, w_{i + 1})$, where $\rho$ is the table of rule 110, a definition by eight cases. Let $N(z, 0) = 0$ and $N(z, j + 1) = \operatorname{cons}(\operatorname{new}(z, n \mathbin{\dot -} j), N(z, j))$; then $N(z, j)$ codes the last $j$ new cells, and the step is $N(z, \operatorname{lh}(z))$, primitive recursive by @prop:prec-coding.
2. $R(z, 0) = z$ and $R(z, t + 1) = \operatorname{step}(R(z, t))$, a primitive recursion.
3. The function $\operatorname{step}(e, c)$ of part 2 of @thm:murec-step-primitive. Iterating it, as in part 2 here, is what the predicate $T$ checks.
:::

::: solution exr:murec-compile-registers
1. The lines of the program for $\operatorname{Mu}(f)$ write only to $R_{k + 1}$ and $R_{k + 2}$, by the call and by $\mathrm{dec}$ and $\mathrm{inc}$, and to $R_0$ by the final copy. A call changes only its target, and a copy only its target, since it restores its source. The program for $\operatorname{Rec}(f, g)$ writes to $R_{k + 2}$ by the calls, to $R_k$ by $\mathrm{dec}(k, 6)$, to $R_{k + 1}$ by $\mathrm{inc}$, and to $R_0$.
2. With the fresh registers after $R_2$, $z = R_3$ and $t = R_4$, and the third argument $9$ lands in $z$. The copy block of @alg:rgm-expand empties $R_0$ and moves one unit of $R_2$ into $R_0$ and $t$. Its jump back, $\mathrm{dec}(z, \cdot)$, should always jump, but $R_3 = 9$, so it only lowers $R_3$ and falls through. The program halts after $8$ steps with $R_0 = 1$ in place of $7$. With the fresh registers after $R_3$, $z = R_4$ is empty, and the program returns $7$ after $52$ steps. The test `TestExpandK` of the package `mu` runs both.
:::

::: solution exr:murec-step-clear
The number $a$ of an instruction is decoded by cases: $\mathrm{halt}$ for $a = 0$, $\mathrm{inc}(\operatorname{quot}(a \mathbin{\dot -} 1, 3))$ for $\operatorname{rem}(a, 3) = 1$, $\mathrm{zero}(\operatorname{quot}(a \mathbin{\dot -} 2, 3))$ for $\operatorname{rem}(a, 3) = 2$, and $\mathrm{dec}$ with $(r, j) = \pi^{-1}(\operatorname{quot}(a \mathbin{\dot -} 3, 3))$ for $\operatorname{rem}(a, 3) = 0$ and $a \ge 3$. Every number is the number of exactly one instruction, so programs are still numbered by the codes of lists. The register and the target are primitive recursive functions of $a$, and $\operatorname{init}_k$, $\operatorname{Halt}$ and the cases of $\operatorname{step}$ are as in the proof of @thm:murec-step-primitive, with one more case: for $\mathrm{zero}(r)$, $\operatorname{set}(\operatorname{set}(c, r + 2, 0), 1, \ell + 1)$. The proof of @thm:murec-normal-form uses only @thm:murec-step-primitive, so it goes through for the new machine unchanged.
:::

::: solution exr:murec-graph
1. By the definition of $T$, some $s$ satisfies $T(e, x, s)$ exactly when the run of $P_e$ on $x$ halts, that is, when $\varphi_e(x)$ is defined.
2. If $\varphi_e(x) = y$, the code $s$ of the run satisfies $T(e, x, s)$, and $U(s)$ is the content of $R_0$ at the end, which is $y$. If $T(e, x, s)$ and $U(s) = y$, then $s$ codes the halting run, and $\varphi_e(x) = U(s) = y$.
:::

::: solution exr:murec-pair-search
Fix $e$ with $f = \varphi^{(k)}_e$, and let
$$ g(x, z) = \overline{\operatorname{sg}}\bigl(\chi\bigl(T_k(e, x, \pi_2(z)) \wedge U(\pi_2(z)) = \pi_1(z)\bigr)\bigr), $$
a primitive recursive function. If the run halts, with the code $s$, then exactly one $z$ has $g(x, z) = 0$, namely $z = \pi(f(x), s)$, since $s$ is unique and $U(s) = f(x)$. The search finds it, and $\pi_1(z) = f(x)$. If the run does not halt, no $z$ passes, and both sides are undefined.
:::

::: solution exr:murec-kleene1936
1. Kleene proves that every general recursive function can be written as $\psi(\varepsilon y \, [\, R(x, y) \,])$, with $\psi$ primitive recursive and $R$ a primitive recursive relation, where $\varepsilon y$ is his symbol for the least $y$ [@kleene1936]. His relation is built for the given function, from its system of equations. A predicate with the index as an argument, uniform in the function like $T_k$, came in his later work, and its final form is in [@kleene1952]. Our $T_k$ is about runs of register programs, and its index $e$ is the number of a program.
2. A derivation of an equation $f(\bar{x}) = \bar{y}$ from the system of equations, by the rules of substitution and replacement of Herbrand and Gödel [@godel1934], coded by a Gödel number. Checking that a number codes such a derivation is primitive recursive, as checking a run is here, and the value is read off the last equation, as $U$ reads $R_0$.
:::

::: solution exr:murec-gandy1980
1. In outline, a state of the machine is a finite structure built from finitely many labelled parts, and the parts are nested to a bounded depth. A state is determined by its parts of bounded size and how they fit together. The next state of each region of bounded size depends only on a bounded neighborhood of it in the present state [@gandy1980]. A cellular automaton on finite rows has these properties. A state is a finite row of labelled cells, of depth one, and it is fixed by its windows of three cells. The new value of a cell depends only on the three cells around it.
2. It breaks the principle of local causation, and with it the bound on the parts that a step may depend on. Gandy's proof computes the next state from finitely many local updates, each given by a finite table, and so it is a computable map on codes. Without the bound, one step of the machine may depend on all of an unbounded state at once in a way that no finite table describes, and the proof gives nothing. The theorem then does not say whether the machine computes more than a Turing machine.
:::

::: solution exr:murec-compute
1. The test `TestSizes` prints the table of @sec:murec-to-machines, and `TestCompile` checks the compiled programs against `Eval` for small arguments.
2. The calls are $21$, $21$ and $604$ for $\operatorname{mult}$, $\dot -$ and $\lfloor \sqrt{\cdot} \rfloor$. The ratio of steps to calls is about $116$, $76$ and $210$, so it is not fixed. Each call of the compiled program clears and copies registers at every level of the term, and the deeper the nesting, the more each call costs.
3. $1\,490$ calls: with $1\,489$ the evaluator reports "undefined so far". The test `TestSizes` finds this number.
:::

::: solution exr:murec-lean
```lean
example : Computable (fun n : ℕ => n * n + 1) :=
  (Primrec.succ.comp (Primrec.nat_mul.comp Primrec.id Primrec.id)).to_comp
```

`Primrec.nat_mul` is `Primrec₂ (· * ·)`, and its `comp` with `Primrec.id` twice gives `Primrec (fun n => n * n)`. Composing with `Primrec.succ` gives `n * n + 1`, which Lean reads as `Nat.succ (n * n)`, and `Primrec.to_comp` turns a primitive recursive function into a computable one. `Nat.rfind_spec` and `Nat.rfind_min` are the two halves of @def:murec-minimization: the value passes the test, and no smaller number does. `Nat.Partrec.Code.exists_code` says that the partial recursive functions are those given by a code, which matches the statement after @def:murec-partial-recursive that a function is partial recursive exactly when some term denotes it.
:::
