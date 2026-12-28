---
title: Proofs give fast programs
---

We proved that each number has an integer square root, by an induction with one step for each digit. The proof looks like a program: take the root of a shorter number, double it, test, perhaps add one. In this section we show that every proof in $\mathsf{S}^1_2$ of a statement "for each $x$ there is a $y$" hides such a program, and that the program is fast.

::: theorem thm:barm-witnessing (Buss) {lean="none: Mathlib has no theories of bounded arithmetic and no free-cut elimination"}
Let $A(\vec{x}, y)$ be a $\Sigma^b_1$ formula with no other free variables. If $\mathsf{S}^1_2 \vdash \forall \vec{x} \, \exists y \, A(\vec{x}, y)$, then there is a function $f$ in $\mathsf{FP}$ such that $A(\vec{x}, f(\vec{x}))$ is true for all numbers $\vec{x}$.
:::

The theorem speaks of our language, which has a sign for each function in $\mathsf{FP}$. What does this change for the theory that Buss defined with few signs? His $\Sigma^b_1$ formulas can also hold quantifiers with a bound $|t|$. His $\mathsf{S}^1_2$ proves that $\forall u \le |t|$ can move inside past $\exists y \le s$, if one number then codes all the $y$ [@buss1998fragments, Sections 1.3.3 and 1.3.8]. There it stands before an open formula, and the sign of a search function replaces it. So our $\mathsf{S}^1_2$ proves that each of his $\Sigma^b_1$ formulas is equivalent to one of ours. It also proves each of his theorems, and the function $f$ exists for them too.

The converse holds as well, and it is easy here. If $f$ is in $\mathsf{FP}$, then it has a sign, and $\mathsf{BFP}$ proves $\forall \vec{x} \, \exists y \; y = f(\vec{x})$. So $\mathsf{FP}$ is exactly the set of functions whose existence $\mathsf{S}^1_2$ proves in this way.

## What we take from Chapter 8

The plan is that of @sec:frag-parsons. Write the proof as a derivation of sequents, remove the cuts that are not needed, and carry along functions that find witnesses. For $\mathsf{I}\Sigma_1$ the functions were primitive recursive. Now we must keep them in $\mathsf{FP}$.

*The calculus.* We take the sequent calculus with the axioms of $\mathsf{BFP}$ and with this rule, for each formula $A$ that is open or of the form $\exists v \le s \, B$ with $B$ open:
$$ \frac{\Gamma, \; \neg A(\lfloor y / 2 \rfloor), \; A(y)}{\Gamma, \; \neg A(0), \; A(t)} \qquad (y \text{ not free in } \Gamma) . $$ {#eq:barm-pind-rule}
The rule derives the axiom @eq:barm-pind from logic, as in the proof of @prop:frag-induction-rule. There one puts $\exists x \, (A(x) \wedge \neg A(S(x)))$ into $\Gamma$. Here one takes $\exists x \, (A(\lfloor x / 2 \rfloor) \wedge \neg A(x))$.

*Free cuts.* Let $\Phi$ be the set of the formulas $B$, $\exists v \, B$ and $\forall u \, B$ with $B$ open, as in @eq:frag-simple-class. It is closed under negation, under parts and under substitution, as @def:frag-free-cut asks. The formula $\exists v \le s \, B$ is $\exists v \, (v \le s \wedge B)$, so it is in $\Phi$. @thm:frag-free-cut says: a derivation can be changed so that no cut formula lies outside $\Phi$. It was stated for another induction rule. But its proof uses one fact about that rule: the main formulas are in $\Phi$, so a cut formula $C$ outside $\Phi$ can only be a side formula. Then the step for $C$ can be done in the premise first, and the same rule follows after it. This is true for @eq:barm-pind-rule too, and also for the axioms of $\mathsf{BFP}$ and of equality, since they are open. So the theorem holds for our calculus, with the same proof.

*The end.* Let $A(\vec{x}, y)$ be $\exists z \le s(\vec{x}, y) \, B(\vec{x}, y, z)$. One number $w$ can hold $y$ and $z$: let $C(\vec{x}, w)$ be the open formula $r(w) \le s(\vec{x}, \ell(w)) \wedge B(\vec{x}, \ell(w), r(w))$. Then $\mathsf{S}^1_2$ proves $\exists w \, C(\vec{x}, w)$, and this formula is in $\Phi$. So it has a derivation in which all formulas are in $\Phi$. If $f$ finds $w$, then $\ell(f(\vec{x}))$ is the $y$ that we want.

## The induction step

As in @eq:frag-witness-sequent, each sequent of the derivation consists of formulas $\forall u \, A_i(u)$, formulas $\exists v \, B_j(v)$ and a set $D$ of open formulas. We write $\vec{z}$ for the free variables and $\vec{u}$ for one number $u_i$ for each formula with $\forall$.

::: lemma lem:barm-witnessing (Witnesses in polynomial time) {lean="none: Mathlib has no theories of bounded arithmetic and no free-cut elimination"}
For each derivation in the calculus of $\mathsf{S}^1_2$ with all formulas in $\Phi$ there are functions $f_1, \dots, f_q$ in $\mathsf{FP}$ with the following property. For all numbers $\vec{z}$ and $\vec{u}$, one of these is true: some $A_i(u_i)$, some $B_j(f_j(\vec{z}, \vec{u}))$, or a formula in $D$.
:::

::: proof
We use induction on the height of the derivation. For all rules except the induction rule we take the functions of the proof of @lem:frag-witnessing: for $\exists$ a term, and for $\forall$, $\wedge$ and $\vee$ the functions of the premises with a test. For a cut on $\exists v \, B$ the first premise computes a number, and the second one takes it in. These functions are made from the earlier ones by composition and by tests of open formulas. By @cor:barm-tools they are in $\mathsf{FP}$.

*Induction rule.* Let the main formula be $\exists v \, E(y, v)$, where $E(y, v)$ is $v \le s(y) \wedge B(y, v)$. The premise is
$$ \Gamma, \;\; \forall v \, \neg E(\lfloor y / 2 \rfloor, v), \;\; \exists v \, E(y, v) . $$
It has functions $g(y, v)$ for the last formula and $g_j(y, v)$ for the formulas $\exists v \, B_j$ in $\Gamma$. Here $v$ is the number that the second formula takes in, and we do not write the other arguments. The conclusion is $\Gamma, \forall v \, \neg E(0, v), \exists v \, E(t, v)$. Define
$$ h(0, v) = v , \qquad h(y, v) = \min \bigl( g(y, h(\lfloor y / 2 \rfloor, v)), \; s(y) \bigr) \quad \text{for } y > 0 . $$ {#eq:barm-witness-recursion}
This is a bounded recursion on notation. The bound is the bound $s$ of the induction formula. So $h$ is in $\mathsf{FP}$, and we take $h(t, v)$ for the formula $\exists v \, E(t, v)$.

For the side formulas let $t_u = \mathrm{top}(t, u)$ be the number that the first $u$ digits of $t$ form. The induction goes through $t_0 = 0, t_1, \dots, t_{|t|} = t$. Let $m$ be the least $u < |t|$ such that some $g_i(t_{u + 1}, h(t_u, v))$ is a witness for its formula $\exists v \, B_i$, and $m = 0$ if there is none. Take $f_j = g_j(t_{m + 1}, h(t_m, v))$. The search for $m$ has at most $|t|$ steps, so by part 3 of @cor:barm-tools the functions $f_j$ are in $\mathsf{FP}$.

Now suppose that for some numbers no formula of the conclusion is true with these functions. Then $\neg E(0, v)$ is false, so $E(0, v)$ is true. And no side formula has a witness at $m$, so by the choice of $m$ there is none at any $u < |t|$. We show by induction that $E(t_u, h(t_u, v))$ is true for all $u \le |t|$. For $u = 0$ we know it. Let it be true for $u < |t|$. The number $t_{u + 1}$ is not $0$, and its half is $t_u$. In the premise with $y = t_{u + 1}$, and with $h(t_u, v)$ for the number $v$, all formulas but the last one are false. So $E(t_{u + 1}, g)$ is true for $g = g(t_{u + 1}, h(t_u, v))$. In particular $g \le s(t_{u + 1})$. Hence the cut-off does nothing, $h(t_{u + 1}, v) = g$, and the claim is true for $u + 1$. For $u = |t|$ we get $E(t, h(t, v))$, a contradiction.

If the main formula is open, leave out $h$ and the numbers $v$.
:::

::: proof {of=thm:barm-witnessing}
Take the derivation of $\exists w \, C(\vec{x}, w)$ with all formulas in $\Phi$. The lemma gives an $f$ in $\mathsf{FP}$ such that $C(\vec{x}, f(\vec{x}))$ is true for all $\vec{x}$. So $A(\vec{x}, \ell(f(\vec{x})))$ is true.
:::

@fig:barm-witness puts the rules, the functions and the time side by side. Compare this with the proof for $\mathsf{I}\Sigma_1$. Two things keep the time small. The induction formula has a *bound*, and this is what the recursion needs. And the induction has only $|t|$ *steps*. With the rule of $\mathsf{T}^1_2$ the function $h$ would need $t$ steps, and the search for $m$ too. For $\mathsf{T}^1_2$ our proof gives no function in $\mathsf{FP}$. The proof of the lemma speaks about the true numbers only: we do not claim that a theory proves that $f$ is right.

::: figure fig:barm-witness {fig=f13-barm-witness width=1.0}
From a proof to a program. On the left are three rules of a derivation, and in the middle what each rule does with the functions. On the right is a bound for the time.
:::

## Two programs from proofs

::: example ex:barm-root-program (Square root)
In @ex:barm-square-root the induction formula says that $x$ and $\lfloor x / 2 \rfloor$ have roots. A witness is a pair $(a, b)$ with $a$ the root of $x$ and $b$ the root of $\lfloor x / 2 \rfloor$. The step from $\lfloor x / 2 \rfloor$ to $x$ gets a pair $(a, b)$, where $b$ is the root of $\lfloor x / 4 \rfloor$, and gives
$$ g(x, (a, b)) = \begin{cases} (2b + 1, \; a) & \text{if } (2b + 1)^2 \le x , \\ (2b, \; a) & \text{if not.} \end{cases} $$
For $x = 99$ the last three pairs are $(4, 3)$, $(7, 4)$ and $(9, 7)$. They belong to 24, 49 and 99. In the last step $b = 4$, and $9^2 \le 99$. This is the usual fast algorithm for the square root in binary, and we did not have to invent it. For $x = 99999$ it takes 17 steps. A search from 0 on would test 317 numbers.
:::

::: example ex:barm-gcd (Greatest common divisor)
We want a proof in $\mathsf{S}^1_2$ that all $a \ge b$ have a greatest common divisor. "Each common divisor divides $g$" has a universal quantifier. So we ask for more witnesses. If
$$ a = p g , \quad b = p' g , \quad \text{and} \quad q' a = q b + g \;\text{ or }\; q b = q' a + g , $$ {#eq:barm-gcd}
then $g$ divides $a$ and $b$, and each common divisor of $a$ and $b$ divides $g$. This is an open formula in $g, p, p', q, q'$.

The algorithm of Euclid goes from a pair $(r, s)$ to $(s, \mathrm{rem}(r, s))$. Let $H(w)$ say: there are numbers $r, s, p, q, p', q' \le a + b + 1$ with
$$ a = p r + q s , \quad b = p' r + q' s , \quad | p q' - q p' | = 1 , \quad r \ge s , \quad r \cdot s \cdot 2^{|w|} \le a \cdot b . $$ {#eq:barm-gcd-invariant}
After joining the six numbers into one, this is a $\Sigma^b_1$ formula. $H(0)$ holds with $r = a$, $s = b$, $p = q' = 1$, $q = p' = 0$. For the step let $s > 0$ and $r = k s + r'$ with $r' = \mathrm{rem}(r, s) < s$. Then $a = (p k + q) s + p r'$, and in the same way for $b$. The difference in the third condition changes only its sign. And $r \ge s + r' > 2 r'$ gives $s \cdot r' \cdot 2 \le r \cdot s$. So $H(\lfloor w / 2 \rfloor)$ implies $H(w)$. If $s = 0$, keep the numbers. The bound $a + b + 1$ holds too: for $r > 0$ we have $p \le a$ and $p' \le b$, and $q$ and $q'$ are earlier values of $p$ and $p'$, or 0 and 1.

Now take $w = a \cdot b$. Since $2^{|w|} > a \cdot b$, we have $r \cdot s = 0$, so $s = 0$. Then @eq:barm-gcd holds with $g = r$. The witness function is the algorithm of Euclid with its coefficients, with at most $|a \cdot b| \le |a| + |b|$ steps. For $a = 252$ and $b = 198$ the pairs are $(252, 198)$, $(198, 54)$, $(54, 36)$, $(36, 18)$, $(18, 0)$. The bound is 16 steps, and 4 are enough. The result is $g = 18$ with $4 \cdot 252 = 5 \cdot 198 + 18$.
:::

The bound for the number of steps in the second example is not an extra argument about the program. It is in the induction formula, since without it the proof would not reach $s = 0$.

::: check chk:barm-witnessing

1. Where does the proof of @lem:barm-witnessing use that the induction formula has a bound $s(y)$?
2. Suppose that $\mathsf{S}^1_2$ proves $\forall x \, \exists y \, (x < y \wedge y \text{ is a prime number})$. What would follow? Here "prime number" is an open formula, by the test that @sec:barm-formulas mentions.
3. Compute the pairs of @ex:barm-root-program for $x = 37$.
:::
