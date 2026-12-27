---
title: What PA can prove
---

$\mathsf{PA}$ proves transfinite induction up to $\omega$ for each formula, since this is ordinary induction (@ex:onot-ti-omega). How far can it go? Two nested inductions give $\omega^2$, three give $\omega^3$. Gentzen found a trick that goes much further. One induction for a more complicated formula replaces a long induction for a simple one, and each use of the trick raises $\alpha$ to $\omega^\alpha$.

## The laws of the codes

In this section we work in $\mathsf{PA}(X)$. The formulas $A$ are formulas of $\mathcal{L}_A(X)$ and may have more free variables than we write. Greek letters are variables for codes, and the quantifiers for them run over codes, as in @def:onot-ti-schema. The operations on codes stand for the translations of their function signs in $\mathsf{PRA}$. By @prop:onot-arithmetization $\mathsf{PRA}$ proves the laws of the order and of the operations, so $\mathsf{PA}(X)$ proves their translations. We use this without further comment. Three more facts of this kind are needed. Let $\omega^\xi \cdot n$ be the code with $n$ terms $\omega^\xi$.

::: lemma lem:gent-blocks (Sums and blocks) {lean="none: Mathlib has no theory PRA"}
$\mathsf{PRA}$ proves for all codes:

1. if $\eta \preceq \zeta$, then $\zeta = \eta + \delta$ for some code $\delta$;
2. if $\zeta \prec \eta + \gamma$, then $\zeta \prec \eta$, or $\zeta = \eta + \delta$ for some $\delta \prec \gamma$;
3. if $\delta \prec \omega^\xi$ and $\delta \ne 0$, then there are $\xi' \prec \xi$ and a number $n$ with $\delta \prec \omega^{\xi'} \cdot n$.
:::

::: proof
*Part 1.* We use induction on a bound for the numbers of $\eta$ and $\zeta$. For $\eta = 0$ take $\delta = \zeta$. Let $\omega^a$ be the first term of $\eta$ and $\eta_0$ the rest, and let $\omega^b$ be the first term of $\zeta$ and $\zeta_0$ the rest. Then $a \preceq b$. If $a \prec b$, then all exponents of $\eta$ are below $b$. By @eq:onot-ordinary-sum $\zeta$ swallows $\eta$, so $\eta + \zeta = \zeta$, and we take $\delta = \zeta$. If $a = b$, then $\eta_0 \preceq \zeta_0$, and the hypothesis gives $\zeta_0 = \eta_0 + \delta$. No exponent of $\zeta_0$ is above $a$. So $\delta$ does not swallow the term $\omega^a$, and $\eta + \delta = \omega^a + (\eta_0 + \delta) = \zeta$. In each case $\delta$ is a final part of $\zeta$. So its number is at most the number of $\zeta$, and all quantifiers in the induction are bounded.

*Part 2.* If $\zeta \prec \eta$ fails, take $\delta$ from part 1. If $\gamma \preceq \delta$, then $\eta + \gamma \preceq \eta + \delta = \zeta$, and this is false. So $\delta \prec \gamma$.

*Part 3.* Let $\xi'$ be the first exponent of $\delta$, and let $n$ be one more than the number of its terms. From $\delta \prec \omega^\xi$ we get $\xi' \prec \xi$. No exponent of $\delta$ is above $\xi'$. Compare $\delta$ with $\omega^{\xi'} \cdot n$ from the left. At the first difference $\delta$ has a smaller exponent, or $\delta$ has ended.
:::

## The jump

The usual way to prove that $A$ holds below $\eta + \omega^\xi$ is to go there step by step from $\eta$. The idea is to look at the step itself. For which $\xi$ can we always go a distance of $\omega^\xi$ further?

For a formula $A(x)$ let
$$ A'(\xi) \; = \; \forall \eta \, \bigl( \forall \zeta \prec \eta \; A(\zeta) \rightarrow \forall \zeta \prec \eta + \omega^\xi \; A(\zeta) \bigr) . $$ {#eq:gent-jump}
We call $A'$ the **Gentzen jump** of $A$. It says: from any place $\eta$, if $A$ holds below $\eta$, then it holds below $\eta + \omega^\xi$ (@fig:gent-jump).

::: figure fig:gent-jump {fig=f13-gent-jump width=1.0}
The formula $A'(\xi)$ allows a jump from any $\eta$ to $\eta + \omega^\xi$. The proof of $A'(\xi)$ takes a target $\zeta$ below $\eta + \omega^\xi$. A smaller $\xi'$ and a number $n$ exist such that $n$ jumps of the length $\omega^{\xi'}$ pass the target.
:::

::: example ex:gent-jump-two (The jump for small exponents)
$A'(0)$ says: if $A$ holds for all codes below $\eta$, then it holds for $\eta$ too, since $\omega^0 = 1$. This is $\mathrm{Prog}(A)$ in other words. $A'(1)$ says: if $A$ holds below $\eta$, then it holds below $\eta + \omega$, that is, for $\eta, \eta + 1, \eta + 2, \dots$ also. $A'(2)$ says: if $A$ holds below $\eta$, then it holds below $\eta + \omega^2$, that is, for infinitely many further blocks of the length $\omega$. The code $\eta$ is arbitrary. So one can use $A'(1)$ again at the place $\eta + \omega$, and this is how $A'(1)$ leads to $A'(2)$.
:::

::: lemma lem:gent-jump (Gentzen's jump) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For each formula $A(x)$ of $\mathcal{L}_A(X)$ the theory $\mathsf{PA}(X)$ proves:

1. $\mathrm{Prog}(A) \rightarrow \mathrm{Prog}(A')$;
2. $\mathrm{TI}(\alpha, A') \rightarrow \mathrm{TI}(\omega^\alpha, A)$ for all codes $\alpha$.

If $A$ has no $X$, then $\mathsf{PA}$ proves both.
:::

::: proof
*Part 1.* Suppose $\mathrm{Prog}(A)$, and suppose that $A'(\xi')$ holds for all $\xi' \prec \xi$. We have to show $A'(\xi)$. Let $\eta$ be a code such that $A(\zeta)$ holds for all $\zeta \prec \eta$. Since $A$ is progressive, $A(\eta)$ holds too. Now let $\zeta \prec \eta + \omega^\xi$. If $\zeta \prec \eta$, there is nothing to do. In the other case $\zeta = \eta + \delta$ with $\delta \prec \omega^\xi$, by @lem:gent-blocks. If $\delta = 0$, then $\zeta = \eta$. For $\xi = 0$ this is the only possibility, because $\omega^0 = 1$.

Let $\delta \ne 0$. By the lemma there are $\xi' \prec \xi$ and $n$ with $\delta \prec \omega^{\xi'} \cdot n$. Let $B(k)$ be the formula
$$ \forall \zeta \prec \eta + \omega^{\xi'} \cdot k \;\; A(\zeta) . $$
$B(0)$ holds by the choice of $\eta$. If $B(k)$ holds, use $A'(\xi')$ for the place $\eta + \omega^{\xi'} \cdot k$. It gives $B(k + 1)$, because $(\eta + \omega^{\xi'} \cdot k) + \omega^{\xi'} = \eta + \omega^{\xi'} \cdot (k + 1)$. By ordinary induction $B(n)$ holds. Since $\eta + \delta \prec \eta + \omega^{\xi'} \cdot n$, we get $A(\eta + \delta)$.

*Part 2.* Suppose $\mathrm{TI}(\alpha, A')$ and $\mathrm{Prog}(A)$. By part 1 $A'$ is progressive, so $A'(\xi)$ holds for all $\xi \prec \alpha$. As $A'$ is progressive, $A'(\alpha)$ holds as well. Take $\eta = 0$. No code is below 0, so $A'(\alpha)$ gives $A(\zeta)$ for all $\zeta \prec 0 + \omega^\alpha = \omega^\alpha$.
:::

The exponent $\xi$ can be 0, a successor or a limit, and one argument covers the last two cases. For $\xi = \xi_0 + 1$ the largest possible $\xi'$ is $\xi_0$, and the jump of the length $\omega^{\xi_0 + 1}$ is a sequence of jumps of the length $\omega^{\xi_0}$. For a limit $\xi$ the exponent $\xi'$ depends on the target.

## Up to each code

::: theorem thm:gent-lower ($\mathsf{PA}$ proves transfinite induction below $\varepsilon_0$) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
For each code $\alpha$ and each formula $A(x)$ of $\mathcal{L}_A(X)$, $\mathsf{PA}(X) \vdash \mathrm{TI}(\alpha, A)$. If $A$ has no $X$, then $\mathsf{PA} \vdash \mathrm{TI}(\alpha, A)$.
:::

::: proof
Let $e_0 = \omega$ and $e_{k + 1} = \omega^{e_k}$. We show by induction on $k$ that $\mathrm{TI}(e_k, A)$ is a theorem for every formula $A$. For $k = 0$ this is @ex:onot-ti-omega. If the claim holds for $k$, then it holds for the formula $A'$. So $\mathrm{TI}(e_k, A')$ is a theorem, and by @lem:gent-jump $\mathrm{TI}(e_{k + 1}, A)$ is a theorem.

Each code $\alpha$ is below some $e_k$, since $\varepsilon_0$ is the supremum of the $e_k$ (@prop:oar-epsilon-zero). The theory proves the true closed formula $\alpha \prec e_k$ by @lem:hilp-computes. By transitivity of the order $\mathrm{TI}(e_k, A)$ implies $\mathrm{TI}(\alpha, A)$.
:::

The induction on $k$ in this proof is ours, and it is not inside $\mathsf{PA}$. For each $k$ there is a proof in $\mathsf{PA}$ of $\mathrm{TI}(e_k, A)$, and it uses the ordinary induction for a formula that is made by $k$ jumps. These proofs have no common form that $\mathsf{PA}$ could state for all $k$ in one sentence, because the formulas $A, A', A'', \dots$ become more and more complicated. If $A$ is a $\Pi_n$ formula with $n \ge 1$, then $A'$ is equivalent to a $\Pi_{n + 1}$ formula (@exr:gent-jump-quantifiers).

::: example ex:gent-omega-square ($\mathrm{TI}(\omega^2, A)$ step by step)
By the jump, transfinite induction up to $\omega^2$ for $A$ follows from the one up to 2 for $A'$. We only need $A'(0)$, $A'(1)$ and $A'(2)$. Let us write the proof in $\mathsf{PA}(X)$ without the general lemma.

1. Suppose $\mathrm{Prog}(A)$.
2. *$A'(0)$.* If $A$ holds below $\eta$, then $A(\eta)$ by step 1. So $A$ holds below $\eta + 1$.
3. *$A'(1)$.* Let $A$ hold below $\eta$. By ordinary induction on $k$ and step 2, $A$ holds below $\eta + k$ for each number $k$. Each code below $\eta + \omega$ is below some $\eta + k$.
4. *$A'(2)$.* Let $A$ hold below $\eta$. By ordinary induction on $k$ and step 3, $A$ holds below $\eta + \omega \cdot k$ for each $k$. Each code below $\eta + \omega^2$ is below some $\eta + \omega \cdot k$.
5. Take $\eta = 0$ in step 4. Then $A$ holds below $\omega^2$.

Two inductions are used, in steps 3 and 4. For $\omega^3$ one more step of the same form is enough. For $\omega^\omega$ this does not work, because one would need infinitely many steps. There the general lemma helps: $\mathrm{TI}(\omega, A')$ is one induction over all these steps, and its formula $A'$ has one more quantifier.
:::

::: corollary cor:gent-ordinal-of-pa (The ordinal of Peano arithmetic) {lean="none: Mathlib has no Peano arithmetic with its proofs"}
The proof-theoretic ordinal of $\mathsf{PA}(X)$ is $\varepsilon_0$. The supremum in the definition is not attained.
:::

::: proof
By @thm:gent-ordinal each order in the definition has a type below $\varepsilon_0$. So the ordinal is at most $\varepsilon_0$, and if it is $\varepsilon_0$, it is not attained. Now let $\alpha$ be a code with $\alpha \ne 0$. The relation $\prec_\alpha$ is primitive recursive. It is a well-order of the codes below $\alpha$, and its type is $\alpha$ by @thm:onot-order-type. $\mathsf{PA}(X)$ proves $\mathrm{TI}(\alpha, B)$ for the formula $B(x) = (x \prec \alpha \rightarrow X(x))$, by @thm:gent-lower. By @lem:gent-two-forms it proves $\mathrm{TI}_{\prec_\alpha}(X)$. So each ordinal $\alpha$ with $0 < \alpha < \varepsilon_0$ is one of the types.
:::

The two halves fit together without a gap. The upper bound came from the elimination of cuts, where each cut rank costs one exponential. The lower bound came from the jump, where each exponential costs one more quantifier in the formula of the induction. The two costs are the same thing. By @thm:gent-cut-elimination and @thm:gent-boundedness, a proof of $\mathrm{TI}(e_k, X)$ needs cuts whose rank grows with $k$. The proof above has them: they are cuts on the formulas that arise from $X$ by $1, 2, \dots, k$ jumps.

::: check chk:gent-jump

1. Write $A'(1)$ and $\mathrm{TI}(1, A')$ in words. Which case of transfinite induction for $A$ follows?
2. Let $A(x)$ be the formula $x = x$. Which of the formulas $A'(\xi)$ are true?
3. How many jumps does the proof of @thm:gent-lower use for $\alpha = \omega^{\omega^\omega} + 1$?
4. Where does part 1 of @lem:gent-jump use ordinary induction, and for which formula?
:::
