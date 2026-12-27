---
title: How fast each level grows
---

The provably total functions of $\mathsf{I}\Sigma_1$ are the primitive recursive functions, and each of them is below some $F_k$ with a number $k$. For $\mathsf{PA}$ the bounds are the $F_\alpha$ with $\alpha < \varepsilon_0$ (@thm:ptot-classification). What is the answer for the levels between? Each new level of induction puts one more $\omega$ into the tower. In this section we prove this, and we do not lose a single exponent.

## The theorem

Let $e_0 = \omega$ and $e_{k + 1} = \omega^{e_k}$. So $e_1 = \omega^\omega$ and $e_2 = \omega^{\omega^\omega}$, and $\varepsilon_0$ is the supremum of the $e_k$.

::: theorem thm:frag-classification (Provably total functions of $\mathsf{I}\Sigma_n$) {lean="none: Mathlib has no fragments of arithmetic"}
Let $n \ge 1$. For a function $f \colon \mathbb{N} \to \mathbb{N}$ the following are equivalent.

1. $f$ is provably total in $\mathsf{I}\Sigma_n$.
2. There are a program that computes $f$ and a code $\alpha < e_{n - 1}$ such that for each $x$ the running time on the input $x$ is at most $F_\alpha(x + 1)$.

If $\mathsf{I}\Sigma_n \vdash \mathrm{Tot}(\bar{e})$, then the program $e$ itself has such an $\alpha$. For a code $\alpha$ below $\varepsilon_0$ the function $F_\alpha$ is provably total in $\mathsf{I}\Sigma_n$ if and only if $\alpha < e_{n - 1}$.
:::

For $n = 1$ the codes below $e_0 = \omega$ are the numbers, and we get the primitive recursive functions again. All levels together give @thm:ptot-classification, since each code below $\varepsilon_0$ is below some $e_{n - 1}$.

::: example ex:frag-levels (Four functions and their levels)

- $F_3$ is primitive recursive, so $\mathsf{I}\Sigma_1$ proves that it is total.
- $F_\omega$ grows like the function of Ackermann. Since $e_0 = \omega \le \omega < \omega^\omega = e_1$, it is provably total in $\mathsf{I}\Sigma_2$ and not in $\mathsf{I}\Sigma_1$.
- $F_{\omega^2}$ is much larger, but $\omega^2 < \omega^\omega$. So $\mathsf{I}\Sigma_2$ is enough. All $F_{\omega^k}$ with a number $k$ are in $\mathsf{I}\Sigma_2$.
- $F_{\omega^\omega}$ is not provably total in $\mathsf{I}\Sigma_2$, since $\omega^\omega = e_1$. It is in $\mathsf{I}\Sigma_3$, since $\omega^\omega < e_2$.
:::

@fig:frag-functions shows the whole picture.

::: figure fig:frag-functions {fig=f13-frag-functions width=1.0}
The fast-growing hierarchy, cut at the towers. Each box holds the functions that the theory beside it proves total and the theory below it does not. The function whose index is the tower at the border belongs to the next box.
:::

## Induction with a better height

The upper bound is the plan of @sec:ptot-classification: a name for the proof, elimination of cuts, the false path. But the names of @sec:gent-names are too large for a sharp answer. There each axiom of induction is a cut formula of its own, and the cut rank counts all signs. For a proof in $\mathsf{I}\Sigma_2$ this can give a tower of any height. We save exponents in three places.

1. *Before we go to the infinite calculus we remove the free cuts.* Then all cut formulas have at most $n$ quantifiers.
2. *We write formulas without quantifiers as equations.* Then only quantifiers count for the rank.
3. *We stop one step before the end.* Cuts on literals can stay, because on a false path we can decide them.

Here are the details. By @prop:frag-signs we may write a formula in $\Sigma_n$ or $\Pi_n$ with at most $n$ quantifiers in turn, one variable for each, before an equation or its negation. Let $\Phi$ be the set of these formulas. It fits @def:frag-free-cut. So suppose that $\mathsf{I}\Sigma_n$ proves $\mathrm{Tot}(\bar{e})$. By @thm:frag-free-cut there is a derivation $d$ of
$$ \exists s \, R(v, s) $$ {#eq:frag-run-equation}
with all formulas in $\Phi$, where $v$ is a free variable and $R(v, s)$ is an equation that is equivalent to $\mathrm{Run}(\bar{e}, v, s)$. The rules for $\wedge$ and $\vee$ do not occur in $d$. Only finitely many function signs occur in $d$. So the value of a closed term with these signs is a primitive recursive function of its code. This is why we can work with one derivation at a time and all signs that it needs.

The infinite calculus has closed formulas of $\Phi$, with numerals in the place of closed terms. An axiom is a sequent with a true literal. The rules are the ω-rule for $\forall$, the rule for $\exists$ with a number, the cut and the repetition. We write $\operatorname{rk}(A)$ for the number of quantifiers of $A$.

::: lemma lem:frag-names (Names for derivations with the induction rule) {lean="none: planned in math3-lean for a calculus as an inductive type"}
Let $d$ be as above, with height $k \ge 1$. Put $t_0 = \omega \cdot k$ and $t_{i + 1} = 2^{t_i}$ (@exr:onot-two-power). For each number $x$ there is a name $h(x)$, primitive recursive in $x$, with the last sequent $\exists s \, R(x, s)$ and the ordinal $t_n$. Last rules, last sequents, ordinals and parts of names are primitive recursive, @thm:gent-names holds for them, and each cut above $h(x)$ is a cut on a literal.
:::

::: proof
We use the names of @def:gent-names with some changes. The names $\mathsf{T}(A)$, $\mathsf{Comb}(A)$, $\mathsf{Ind}(B)$ and $\mathsf{And}$ are not needed. $\mathsf{Id}(A)$ is as before: for a literal it is an axiom, since $A$ or $\neg A$ is true, and $o(\mathsf{Id}(A)) = 2 \operatorname{rk}(A)$.

*Finite derivations.* Let $d_1$ be a part of $d$ of height $k_1$, and let $\sigma$ give numbers to the free variables. The name $\mathsf{F}(d_1, \sigma)$ has the ordinal $\omega \cdot k_1$. If the last rule of $d_1$ is one for a quantifier, a cut or an axiom, the last rule and the parts are as in @lem:gent-finite. Let it now be an induction rule with the premise $d_2$ of height $k_2 < k_1$, the side formulas $\Gamma$, the formula $A(y)$ and the term $t$. Let $m$ be the value of $t$. Then the last rule of $\mathsf{F}(d_1, \sigma)$ is a repetition with the part $\mathsf{J}(m)$. Here $\mathsf{J}(j)$ is a new name with the last sequent $\Gamma\sigma, \neg A(0), A(j)$ for each number $j$. We define:

- the last rule, the parts and the ordinal of $\mathsf{J}(0)$ are those of $\mathsf{Id}(A(0))$;
- the last rule of $\mathsf{J}(j + 1)$ is a cut on $A(j)$ with the parts $\mathsf{J}(j)$ and $\mathsf{F}(d_2, \sigma[y := j])$.

The second part has the last sequent $\Gamma\sigma, \neg A(j), A(j + 1)$, so the cut is right. For $j \ge 1$ put
$$ o(\mathsf{J}(j)) = \omega \cdot k_2 + 2 n + j . $$ {#eq:frag-ladder-height}
This is more than $o(\mathsf{J}(j - 1))$ and more than $\omega \cdot k_2$. And it is less than $\omega \cdot (k_2 + 1)$, and so less than $\omega \cdot k_1$. So ordinals fall from each name to its parts.

*Operations.* Inversion and reduction are those of @def:gent-names. In the reduction, $C$ begins with $\forall$ or is a true literal. Case (c) does not occur: if $\operatorname{End}(h_1)$ has a true literal, this is not $\neg C$, so case (a) applies. For the elimination we take a smaller ordinal. For $\alpha = \lambda + m$ with a limit $\lambda$ or $\lambda = 0$ let $4^\alpha = 2^{\lambda + 2 m}$, and put $o(\mathsf{E} h) = 4^{o(h)}$. At a cut the parts of $h$ have ordinals at most $\gamma$ for some $\gamma < o(h)$. We need $4^\gamma \oplus 4^\gamma < 4^{o(h)}$. If $\gamma = \lambda + m$, then by @exr:onot-two-power
$$ 4^\gamma \oplus 4^\gamma = 2^{\lambda + 2 m + 1} < 2^{\lambda + 2 (m + 1)} = 4^{\gamma + 1} \le 4^{o(h)} . $$ {#eq:frag-four-power}
All other parts of the proof of @thm:gent-names stay as they are.

*The name.* The formulas in $\Phi$ have at most $n$ quantifiers. So $c(\mathsf{F}(d, \sigma)) = n + 1$ is a good bound for the ranks of cuts. Let $h(x)$ be $\mathsf{F}(d, [v := x])$ with $n$ signs $\mathsf{E}$ in front. Each sign lowers $c$ by 1. So $c(h(x)) = 1$, and all cut formulas above $h(x)$ have rank 0. The ordinal of $\mathsf{F}(d, [v := x])$ is $t_0$. It is a limit, and so are the powers $t_i$. For limits $4^{t_i} = 2^{t_i}$. So $o(h(x)) = t_n$.
:::

How large is $t_n$? For $n = 1$ we get $t_1 = 2^{\omega \cdot k} = \omega^k$. In general $2^\alpha \le \omega^\alpha$. So $t_i < e_i$ implies $t_{i + 1} < e_{i + 1}$, and $t_1 = \omega^k < \omega^\omega = e_1$. For $n \ge 1$ we have $t_n = \omega^\delta$ for some $\delta$, and $t_n < e_n = \omega^{e_{n - 1}}$ gives $\delta < e_{n - 1}$.

::: example ex:frag-height-two (A proof in $\mathsf{I}\Sigma_2$)
Let $d$ have height 5 and $n = 2$. Then $t_0 = \omega \cdot 5$, $t_1 = \omega^5$ and $t_2 = 2^{\omega^5} = \omega^{\omega^4}$. So $\delta = \omega^4$, and the running time will be bounded with $F_{\omega^4 + c}$ for some number $c$. A longer proof changes only the numbers 4 and $c$. The tower does not grow.
:::

::: proof {of=thm:frag-classification}
*From a proof to a bound.* Let $\mathsf{I}\Sigma_n \vdash \mathrm{Tot}(\bar{e})$, and take $h(x)$ from @lem:frag-names. As in @lem:ptot-false-path we go up from $h(x)$ along names whose last sequents have no true literal and, apart from false literals, only the formula $\exists s \, R(x, s)$. Look at the last rule.

- An axiom is impossible, and so is an ω-rule, since no formula of the sequent begins with $\forall$.
- At a repetition go to the only part.
- At a cut on a literal $L$ go to the part with the false one of $L$ and $\neg L$. Truth of literals is decidable, so we do not have to remove these cuts.
- At a step for $\exists$ with the number $s$ look at $R(x, s)$. If it is true, stop. We have found the code $s$ of the run. If it is false, go to the only part.

The ordinals fall, so the path ends, and it can only end with a run. By the argument of part 3 of @lem:ptot-false-path there is a primitive recursive $g$ such that the ordinals on the path are a controlled descending sequence for $g$. It starts at $t_n = \omega^\delta$, and its budget is the code of $h(x)$, which is primitive recursive in $x$. By @eq:ptot-length the length of the path is less than
$$ H_{\omega^{\delta + r}}(q(x)) = F_{\delta + r}(q(x)) $$ {#eq:frag-path-length}
for a number $r$ and a primitive recursive function $q$. The code $s$ and the running time are bounded by primitive recursive functions of $x$ and of this length, as in the proof of @thm:ptot-classification. So the running time is bounded by a composition of primitive recursive functions, which have bounds with finite codes, and one $F_{\delta + r}$. The proof of @lem:ptot-bounds puts such bounds together and only adds a number to the largest code. $\delta$ is below $e_{n - 1}$, and $e_{n - 1}$ is a limit. So we get a bound $F_\alpha(x + 1)$ with $\alpha < e_{n - 1}$.

*From a bound to a proof, $n = 1$.* Now $\alpha$ is a number, and $F_\alpha$ is primitive recursive. So $f(x)$, the output of the program after $F_\alpha(x + 1)$ steps, is a primitive recursive function of $x$. By @cor:frag-primitive-recursive it is provably total in $\mathsf{I}\Sigma_1$.

*From a bound to a proof, $n \ge 2$.* We show in @lem:frag-ti below that $\mathsf{I}\Sigma_n$ proves that $F_\alpha$ is total for each $\alpha < e_{n - 1}$. More exactly, it proves that for each $x$ the walk of Hardy from $\hat{\omega}^{\bar\alpha}$ with the number $x$ ends. This is all that the program with a clock in the proof of @thm:ptot-classification needs. That program computes $f$, and it is provably total in $\mathsf{I}\Sigma_n$.

*The functions $F_\alpha$.* If $\alpha < e_{n - 1}$, then $F_\alpha$ is provably total, by @prop:ptot-primitive-recursive for $n = 1$ and by @lem:frag-ti for $n \ge 2$. Now let $F_\alpha$ be provably total. Then a program for it has a running time of at most $F_\beta(x + 1)$ with $\beta < e_{n - 1}$. In one step a register grows by at most 1. So the output is at most the input plus the time. For all large $x$, @eq:ptot-shift and @thm:ptot-domination give
$$ F_\alpha(x) \le x + F_\beta(x + 1) \le x + F_{\beta + 1}(x) \le F_{\beta + 1}(F_{\beta + 1}(x)) \le F_{\beta + 2}(x) . $$
If $\alpha \ge e_{n - 1}$, then $\beta + 2 < \alpha$, and $F_\alpha$ dominates $F_{\beta + 2}$ by @thm:ptot-domination. This is a contradiction. So $\alpha < e_{n - 1}$.
:::

## Climbing with one quantifier less

It remains to show how much transfinite induction there is in $\mathsf{I}\Sigma_n$. In Chapter 4 the jump turned $\mathrm{TI}(\alpha, A')$ into $\mathrm{TI}(\omega^\alpha, A)$. Each jump costs a quantifier, and now we have only $n$ of them. So we count.

::: lemma lem:frag-ti (Transfinite induction in the fragments) {lean="none: Mathlib has no fragments of arithmetic"}

1. Let $m \ge 1$ and let $A(x)$ be in $\Pi_m$. For each number $k$, $\mathsf{I}\Sigma_m$ proves $\mathrm{TI}(\omega^k, A)$.
2. Let $m \ge 1$ and let $A(x)$ be in $\Pi_m$. The jump $A'$ is $\Pi_{m + 1}$ in every fragment, and $\mathsf{I}\Sigma_m$ proves $\mathrm{TI}(\alpha, A') \rightarrow \mathrm{TI}(\omega^\alpha, A)$ for all codes $\alpha$.
3. Let $n \ge 2$ and $\alpha < e_{n - 1}$. Then $\mathsf{I}\Sigma_n$ proves that the walk of Hardy from $\hat{\omega}^{\bar\alpha}$ ends for each start number. So $F_\alpha$ is provably total in $\mathsf{I}\Sigma_n$.
:::

::: proof

1. Suppose $\mathrm{Prog}(A)$. We show $A'(k)$, that is, for each $\eta$: if $A$ holds below $\eta$, then it holds below $\eta + \omega^k$. This is an induction on $k$ outside of the theory. For $k = 0$ it is $\mathrm{Prog}(A)$. Suppose that $A'(k)$ is proved, and let $A$ hold below $\eta$. Let $B(j)$ be
$$ \forall \zeta \; \bigl( \zeta \prec \eta + \omega^k \cdot j \rightarrow A(\zeta) \bigr) . $$ {#eq:frag-block-induction}
   $B(0)$ holds, and by $A'(k)$ for the place $\eta + \omega^k \cdot j$ the formula $B(j)$ implies $B(j + 1)$. $B$ is $\Pi_m$, because its new quantifier joins the first block of $A$. So $\mathsf{I}\Sigma_m$ has induction for it, by @thm:frag-induction-least. Each code below $\eta + \omega^{k + 1}$ is below some $\eta + \omega^k \cdot j$. This is $A'(k + 1)$. For $\eta = 0$ we get $\mathrm{TI}(\omega^k, A)$. In @ex:gent-omega-square these are the steps for $k = 2$.
2. In @eq:gent-jump the jump $A'(\xi)$ is $\forall \eta$ before an implication between two $\Pi_m$ formulas. The negation of the first one is $\Sigma_m$. A disjunction of a $\Pi_m$ and a $\Sigma_m$ formula is $\Pi_{m + 1}$. To see this, move the quantifiers to the front. First take the block $\forall$ of the $\Pi_m$ formula. Then take its block $\exists$ together with the first block of the $\Sigma_m$ formula, and so on. The proof of @lem:gent-jump uses ordinary induction once, for a formula like @eq:frag-block-induction with $\omega^{\xi'}$ in the place of $\omega^k$. It is $\Pi_m$. The other facts on codes are theorems of $\mathsf{PRA}$.
3. Let $W(a)$ say that for each $x$ the walk of Hardy from $\hat{\omega}^a$ with the number $x$ ends, that is, $\forall x \, \exists i \; \operatorname{cd}(\hat{\omega}^a, x, i) = 0$. This is a $\Pi_2$ formula.

   *$W$ is progressive.* We argue in $\mathsf{I}\Sigma_1$ and use @lem:ptot-graph. $W(0)$ holds, since $F_0(x) = x + 1$. If $a$ is a limit, then $W(a[x])$ for the number $x$ gives $W(a)$ for $x$. If $a = b + 1$, we need $x + 1$ values of $F_b$, one after another. By $\Sigma_1$ induction on $j$ the code of a list of the first $j$ values and times exists. This uses $W(b)$ in each step. So $W(b + 1)$ holds.

   *Jumps.* Let $W_0 = W$, and let $W_{j + 1}$ be the jump of $W_j$. By part 2, $W_j$ is $\Pi_{2 + j}$, so $W_{n - 2}$ is $\Pi_n$. By part 1, $\mathsf{I}\Sigma_n$ proves $\mathrm{TI}(\omega^k, W_{n - 2})$ for each $k$. Now go down with part 2, $n - 2$ times. Each step puts an $\omega$ under the ordinal. At the end we have $\mathrm{TI}(\beta, W)$ for the towers $\beta$ of $n - 2$ signs $\omega$ with $\omega^k$ on top. For $n = 2$ these are the $\omega^k$ themselves. Since $\alpha + 1 < e_{n - 1}$, one of these towers is above $\alpha + 1$. As $W$ is progressive, $W(\bar\alpha)$ follows.
:::

::: example ex:frag-omega-two ($F_{\omega^2}$ in $\mathsf{I}\Sigma_2$)
Take $W$ from the proof above. For $n = 2$ there is no jump. The formula $W$ itself is $\Pi_2$, and $\mathsf{I}\Sigma_2$ has induction for $\Pi_2$ formulas. Let $W$ hold for all codes below $\eta$. Then $W(\eta)$, $W(\eta + 1)$ and so on. By one induction $W$ holds below $\eta + \omega$. By a second induction it holds below $\eta + \omega \cdot j$ for all $j$, so below $\eta + \omega^2$. By a third one it holds below $\eta + \omega^3$. For $\eta = 0$ this contains $W(\omega^2)$. So $F_{\omega^2}$ is total, and three nested inductions of the same class are enough.

For $\omega^\omega$ we would need the statement "for all $k$, $W$ can jump over $\omega^k$" and an induction on $k$. This statement is $W'(k)$ for all $k$, and $W'$ is $\Pi_3$. This is where $\mathsf{I}\Sigma_2$ stops and $\mathsf{I}\Sigma_3$ goes on. By the theorem this is not a weakness of the proof.
:::

So a quantifier in the induction and a power of $\omega$ in the growth are the same thing. The upper bound pays one exponential for each quantifier in a cut formula. The lower bound wins one for each quantifier that the class has and the formula $W$ does not need. The two sides meet at $e_{n - 1}$.

::: check chk:frag-functions

1. Which is the first $\mathsf{I}\Sigma_n$ that proves that $F_{\omega^{\omega + 1}}$ is total?
2. Compute $t_0, t_1, t_2, t_3$ for a derivation of height 3.
3. Why do we use $4^{o(h)}$ and not $2^{o(h)}$ in the elimination?
4. Suppose that $d$ still has a free cut on a formula with $n + 1$ quantifiers. Which bound does the proof give then?
:::
