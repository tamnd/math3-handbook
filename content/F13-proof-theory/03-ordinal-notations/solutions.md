---
title: Solutions
---

## Check yourself

::: answer chk:onot-opening

1. $M_2(2) = 1 + 2 \cdot (1 + 2 \cdot 1) = 7$.
2. Yes. The first move puts 99 boxes of level 0. Then 99 more moves follow.
3. No. The player can take a box of level 1 and put a box of level 1, again and again. In the example the number $c_i$ need not go down any more, since the move can put boxes of level $i$ back.
:::

::: answer chk:onot-codes

1. $\omega^{\omega^{\omega^0} + \omega^0} + \omega^0 + \omega^0$.
2. Only the second one. In $\omega + \omega^2$ the exponents go up. In $\omega^{\omega + \omega^2}$ the exponent is no code.
3. $\omega^{\omega + 1}$ is larger. The algorithm decides at the first place, since $\omega < \omega + 1$. The factor 7 and the rest play no part.
4. It needs $a_j \le a_i$ for $j \ge i$. Without this a later term of $a$ could be larger than $\omega^{o(b_i)}$. For $a = 1 + \omega^2$ and $b = \omega$ the first exponents are $0 < 1$, so $a < b$ by the definition, but the value of $a$ is $\omega^2$.
:::

::: answer chk:onot-natural-sum

1. The natural sum is $\omega^3 \cdot 2 + \omega + 2$. The ordinary sums are $(\omega^3 + \omega) + (\omega^3 + 2) = \omega^3 \cdot 2 + 2$ and $(\omega^3 + 2) + (\omega^3 + \omega) = \omega^3 \cdot 2 + \omega$.
2. Yes, by part 2 of @prop:onot-natural-sum. Its proof adds the count $m_\alpha(\xi)$ to both sides, and it does not matter how large $\alpha$ is.
3. There are such codes. Take $\alpha = \beta = \omega + 1$. Then $\alpha + \beta = \beta + \alpha = \omega \cdot 2 + 1$, since the 1 of the first summand is swallowed. The natural sum is $\omega \cdot 2 + 2$.
:::

::: answer chk:onot-norm

1. $N(\omega \cdot 2) = 4$, so each of the three first terms has the norm 5. Together $15 + 2 + 4 = 21$.
2. The number $3$ is a root with three branches. $\omega + 1$ is a root with a path of length 2 and one more branch. $\omega^2$ is a root with one branch, which splits into two. $\omega^\omega$ is a path of length 3.
3. No. $1 + \omega = \omega$ has the norm 2, and $N(1) + N(\omega) = 3$.
:::

::: answer chk:onot-fundamental

1. $\omega^{\omega^2} + \omega^4$ and $\omega^{\omega^2 + \omega \cdot 2}$.
2. They are $0, 1, 2, 3, \omega$ and $\omega + 1$. The walk goes from $\omega^2$ to $\omega \cdot 4$ and later comes to $\omega + 4$. From there on it is $\omega + 3, \omega + 2, \omega + 1, \omega, 4, 3, 2, 1, 0$. All six codes are on it.
3. It is used twice. The walk is finite because it goes down in a well-order. And the walk ends at $0$, which is not above $\beta$. So there is a first code of the walk that is not above $\beta$, and part 2 shows that it is $\beta$.
:::

::: answer chk:onot-arithmetic

1. The first entry is 3, the number of the code $2$. The rest is 1, the number of the code $1$. So the expression is $\omega^2 + 1$.
2. It has $\forall x$, $\forall y$ and $\forall z$ with the bound $k$. A formula with bounded quantifiers is equivalent in $\mathsf{PRA}$ to an equation with a function sign (@lem:hilp-indicator and the text after it), and $\mathsf{PRA}$ has induction for equations.
3. No. It has the quantifiers $\forall i$ and $\exists j$ without a bound. In the lemma no induction of $\mathsf{PRA}$ is used for $D$. The theory $T$ gets the axiom $\mathrm{TI}(\varepsilon_0, D)$.
4. For each $\alpha$ there is another proof, and the proofs become longer. A proof of $\mathrm{TI}(\varepsilon_0, A)$ would be one finite proof for all codes at once.
:::

::: answer chk:onot-pathological

1. $7 \sqsubset 6 \sqsubset 5 \sqsubset 4 \sqsubset 0 \sqsubset 1 \sqsubset 2 \sqsubset 3$.
2. The proof makes cases inside $\mathsf{PRA}$: the numbers in question are good or bad. Each case gives the claim. $\mathsf{PRA}$ needs only that one of the cases holds, and not which one.
3. It implies $\mathrm{Con}_{\mathsf{ZFC}}$. If $\mathsf{ZFC}$ is consistent, the type is $\omega$. If it is not, the order is no well-order.
:::

::: answer chk:onot-multisets

1. The box $6$ can be replaced by $\{2, 3\}$, $\{2, 2\}$ or $\{3, 3\}$. A box $2$ or $3$ can be replaced by $\{1, 1\}$, and a box $1$ by nothing. So $2$ and $3$ cause at most $1 + 2 = 3$ moves each, and $6$ causes at most $1 + 3 + 3 = 7$ moves. One such game is $\{6\}$, $\{2, 3\}$, $\{1, 1, 3\}$, $\{1, 3\}$, $\{3\}$, $\{1, 1\}$, $\{1\}$, $\emptyset$.
2. The integers are not well-founded. The game $\{0\}, \{-1\}, \{-2\}, \dots$ does not end.
3. In the second case of step 1. The new elements are added one at a time, and after finitely many steps all of them are there. With infinitely many new elements the theorem is false: replace $1$ by infinitely many copies of $0$.
:::

::: answer chk:onot-computing

1. There are five calls. The first call asks for the comparison of the first exponents, $2$ and $2$. This second call compares $0$ with $0$ two times. Then the first call compares the second exponents $0$ and $1$. This last call decides by the lengths, and the result is $-1$.
2. The two sums need it, and also the product, which uses the ordinary sum. The norm and the step do not need it.
3. The exponents of $\omega + 2$ are $1, 0, 0$. The first one gives $\omega^{1 + 1} = \omega^2$, and each of the others adds $\omega + 1$. So the result is $\omega^2 + (\omega + 1) + (\omega + 1) = \omega^2 + \omega \cdot 2 + 1$.
:::

## Exercises

::: solution exr:onot-level-three
By @eq:onot-moves the numbers for the levels $0, 1, 2, 3$ are $1, 3, 7$ and $15$. So there are 15 moves. The first states are
$$ \begin{gathered} \omega^3, \quad \omega^2 \cdot 2, \quad \omega^2 + \omega \cdot 2, \quad \omega^2 + \omega + 2, \quad \omega^2 + \omega + 1, \\ \omega^2 + \omega, \quad \omega^2 + 2, \quad \omega^2 + 1, \quad \omega^2, \quad \omega \cdot 2 . \end{gathered} $$
:::

::: solution exr:onot-sort
$\omega^5 \cdot 9 + \omega^4 < \omega^\omega < \omega^\omega + \omega^5 < \omega^\omega \cdot 2 < \omega^{\omega + 3} \cdot 2 < \omega^{\omega \cdot 2}$. The first exponents are $5$, $\omega$ (three times), $\omega + 3$ and $\omega \cdot 2$. For the three codes with the first exponent $\omega$ the rest decides: $0 < \omega^5 < \omega^\omega$.
:::

::: solution exr:onot-add
$\alpha \oplus \beta = \omega^{\omega + 1} \cdot 3 + \omega^3 + \omega^2 \cdot 2 + \omega + 3$. For $\alpha + \beta$ the terms of $\alpha$ below $\omega^{\omega + 1}$ are swallowed, so $\alpha + \beta = \omega^{\omega + 1} \cdot 3 + \omega^3 + \omega$. In the same way $\beta + \alpha = \omega^{\omega + 1} \cdot 3 + \omega^2 \cdot 2 + 3$.
:::

::: solution exr:onot-tower-norm
$N(\omega^{\omega^\omega}) = 4$ and $N(\omega^2) = 3$, so the norm is 7. The tree has a root with two branches. The first one is a path with four vertices. The second one is a vertex with two leaves above it. The largest code of norm 7 is the tower of seven signs $\omega$, written without short forms, and the smallest is the number $7$.

Here is the reason for the general claim, by induction on $n$. A code of norm $n$ has exponents of norm at most $n - 1$. By the hypothesis the first one is at most the tower of $n - 1$ signs, since smaller towers are smaller. If it is equal to this tower, there is no other term. The number $n$ is the smallest code, since the only number of norm $n$ is $n$, and each other code of norm $n$ is infinite.
:::

::: solution exr:onot-sum-below
Compare the counts in $\alpha + \beta$ and $\alpha \oplus \beta$. By @eq:onot-ordinary-sum the sum $\alpha + \beta$ has all terms of $\beta$ and some terms of $\alpha$. So $m_{\alpha + \beta}(\xi) \le m_{\alpha \oplus \beta}(\xi)$ for each $\xi$. If all counts agree, the codes are equal. If not, then at the largest $\xi$ with different counts $\alpha + \beta$ has the smaller one, and $\alpha + \beta < \alpha \oplus \beta$ by @lem:onot-count.

The second claim is clear for $\beta = 0$. Let $\beta \ne 0$, and let $\gamma$ be the part of $\alpha$ that is not swallowed. So the exponents of $\alpha + \beta$ are $\gamma_1, \dots, \gamma_i, \beta_1, \dots, \beta_l$ with $\gamma_j \ge \beta_1$. At each place $j \le l$ this list has an entry that is at least $\beta_j$: it is some $\gamma_j \ge \beta_1 \ge \beta_j$, or it is $\beta_{j - i} \ge \beta_j$. The list is at least as long as the list of $\beta$. So $\beta \le \alpha + \beta$ by @def:onot-code.
:::

::: solution exr:onot-sums-equal
By @eq:onot-ordinary-sum the sum $\alpha + \beta$ has $i + l$ terms, where $i$ is the number of exponents $\alpha_j \ge \beta_1$. The natural sum has $k + l$ terms. If the two are equal, then $i = k$, so $\alpha_k \ge \beta_1$. If $\alpha_k \ge \beta_1$, then no term is swallowed, and the list $\alpha_1, \dots, \alpha_k, \beta_1, \dots, \beta_l$ is sorted already. So the sums are equal.

If $\beta + \alpha$ is equal to the natural sum too, then $\beta_l \ge \alpha_1$. Together $\alpha_1 \ge \alpha_k \ge \beta_1 \ge \beta_l \ge \alpha_1$. So all exponents are equal, $\alpha = \omega^\xi \cdot k$ and $\beta = \omega^\xi \cdot l$. In this case all three are $\omega^\xi \cdot (k + l)$.
:::

::: solution exr:onot-natural-product

1. The exponents of $\omega + 1$ are $1$ and $0$. The sums of two of them are $2, 1, 1, 0$. So $(\omega + 1) \otimes (\omega + 1) = \omega^2 + \omega \cdot 2 + 1$. The ordinary product is $(\omega + 1) \cdot \omega + (\omega + 1) = \omega^2 + \omega + 1$.
2. $\alpha_i \oplus \beta_j = \beta_j \oplus \alpha_i$, so both products have the same exponents. For the second law, the exponents of $\beta \oplus \gamma$ are those of $\beta$ and those of $\gamma$, counted together. So on both sides the exponents are all $\alpha_i \oplus \beta_j$ and all $\alpha_i \oplus \gamma_j$.
3. Let $\xi$ be the largest exponent whose counts in $\beta$ and $\gamma$ differ. By @lem:onot-count it occurs more often in $\gamma$. Let $\sigma$ be the code of all terms of $\beta$ with exponents at least $\xi$. Then $\beta = \sigma \oplus \beta'$ and $\gamma = \sigma \oplus \omega^\xi \oplus \gamma'$, where all exponents of $\beta'$ are below $\xi$. The exponents of $\alpha \otimes \beta'$ are $\alpha_i \oplus \beta'_j < \alpha_1 \oplus \xi$, by part 2 of @prop:onot-natural-sum. So $\alpha \otimes \beta' < \omega^{\alpha_1 \oplus \xi} \le \alpha \otimes \omega^\xi$. By part 2 of this exercise and @prop:onot-natural-sum
$$ \alpha \otimes \beta = (\alpha \otimes \sigma) \oplus (\alpha \otimes \beta') < (\alpha \otimes \sigma) \oplus (\alpha \otimes \omega^\xi) \le \alpha \otimes \gamma . $$
:::

::: solution exr:onot-number-exponents

1. The code $0$ is below $\omega^\omega$. A code $\alpha \ne 0$ is below $\omega^\omega$ if and only if its first exponent is below $\omega$, as in part 4 of @prop:onot-natural-sum. The codes below $\omega$ are the natural numbers, and the other exponents are not larger than the first one. By @thm:onot-order-type the codes below $\omega^\omega$ have the ordinals below $\omega^\omega$ as values, in the same order. So their type is $\omega^\omega$.
2. For a first exponent $m$ the set has the codes $\omega^m < \omega^m + 1 < \omega^m + \omega < \dots < \omega^m + \omega^m$. They are $m + 2$ codes, and all of them stand before the codes with the first exponent $m + 1$. So each code has only finitely many smaller ones in the set. The set is infinite. Its type is $\omega$.
:::

::: solution exr:onot-finite-splits
A code is given by its counts. By @eq:onot-count-sum the equation $\beta \oplus \gamma = \alpha$ means $m_\beta(\xi) + m_\gamma(\xi) = m_\alpha(\xi)$ for each $\xi$. So $m_\beta(\xi)$ can be any number from $0$ to $m_\alpha(\xi)$, and it determines $m_\gamma(\xi)$. The number of pairs is the product of all $m_\alpha(\xi) + 1$ over the exponents $\xi$ of $\alpha$. For $\omega^2 + \omega \cdot 3 + 1$ it is $2 \cdot 4 \cdot 2 = 16$. For the ordinary sum the claim is false, since $n + \omega = \omega$ for each number $n$.
:::

::: solution exr:onot-other-choice

1. Let $n = 3$ and $\beta = \omega^2$. Then $N(\beta) = 3$, but the member of the sequence at the place 3 is $\omega \cdot 2 < \omega^2$. So part 2 fails. The walk from $\omega^\omega$ with the number 3 goes to $\omega \cdot 2$ in its first step. It has jumped over $\omega^2$ and never meets it. So part 3 fails.
2. Let $\lambda$ be a limit. By part 3 of @prop:onot-trees only finitely many codes $\beta < \lambda$ have $N(\beta) \le n$. Since $\lambda$ is the supremum of the sequence, each of them is below some $\lambda[m]$. The sequence goes up, so one place $m$ is good for all of them. Let $g_\lambda(0)$ be such a place for $n = 0$, and let $g_\lambda(n + 1)$ be such a place for $n + 1$ that is also larger than $g_\lambda(n)$. The new sequences satisfy parts 1 and 2. The proof of part 3 in the text uses only parts 1 and 2 and the well-order, so part 3 holds too.
:::

::: solution exr:onot-norm-sums
The norm is the sum of $1 + N(\xi)$ over all terms $\omega^\xi$, counted as often as they occur. The natural sum keeps all terms of both codes, so the norms add up. The ordinary sum loses the terms of $\alpha$ that are swallowed. Each lost term has a norm of at least 1. So $N(\alpha + \beta) \le N(\alpha) + N(\beta)$, with equality if and only if no term is lost. By @exr:onot-sums-equal this is the case $\alpha + \beta = \alpha \oplus \beta$. For the last question take $\alpha = 3000$ and $\beta = \omega^\omega$. Then $\alpha < \beta$, $N(\alpha) = 3000$ and $N(\beta) = 3$.
:::

::: solution exr:onot-walks

1. It is enough to treat one step. The last term of $\gamma + \xi$ is the last term of $\xi \ne 0$, so the step gives $\gamma + \xi[n]$. Since $\xi[n] < \xi$, its first exponent is not above the first exponent of $\xi$. So the new sum has the same property, and the argument can be used again.
2. Again one step is enough. If $\xi$ is a limit, then $\omega^\xi[n] = \omega^{\xi[n]}$ is one step. Let $\xi = \eta + 1$. The step from $\omega^\xi$ gives $\omega^\eta \cdot (n + 1)$. By part 3 of @lem:onot-norm-step $\omega^\eta \to_n 0$. So by part 1 $\omega^\eta \cdot (j + 1) \to_n \omega^\eta \cdot j$ for $j \ge 1$, and after $n$ such walks we are at $\omega^\eta$.
3. We use induction on $N(\lambda)$. Let $\lambda = \gamma + \omega^\delta$. By part 1 it is enough to show $\omega^\delta[n + 1] \to_{n + 1} \omega^\delta[n]$. If $\delta = \eta + 1$, this says $\omega^\eta \cdot (n + 2) \to_{n + 1} \omega^\eta \cdot (n + 1)$, which we saw in part 2. If $\delta$ is a limit, then $\delta[n + 1] \to_{n + 1} \delta[n]$ by the hypothesis, and part 2 gives the claim.
4. We show it for each step of the walk with $n$. A step from a successor does not depend on the number. For a limit $\lambda$ we have $\lambda \to_{n + 1} \lambda[n + 1] \to_{n + 1} \lambda[n]$ by part 3. So the walk with $n + 1$ meets each code of the walk with $n$, one after another.
:::

::: solution exr:onot-count-codes
The numbers are 719, 1842, 4766 and 12486. The function `Count` of the package uses @eq:onot-trees. It treats the exponents of norm $0$, then those of norm $1$, and so on. For each $m \le n$ it keeps the number of codes of norm $m$ that use only the exponents treated so far. This needs no list. The number of codes of norm 100 has 45 digits. A list of so many codes is out of reach.
:::

::: solution exr:onot-lean-compare
The file below was checked with Lean 4 and Mathlib, and it has no `sorry`. An expression is stored as its first exponent and its rest, as in @eq:onot-order-pra. So one recursion does the work of both steps of @alg:onot-compare. The operation `then` on `Ordering` returns the first answer if it is not `eq`, and the second one if it is.

```lean
import Mathlib.Data.Ordering.Basic
import Mathlib.Tactic.Cases

/-- `zero` is `0`, and `cons a u` is `ω ^ a + u`: an expression as the list of its exponents. -/
inductive Expr
  | zero : Expr
  | cons : Expr → Expr → Expr
  deriving DecidableEq

namespace Expr

/-- The comparison: the first exponents decide, then the rest. -/
def cmp : Expr → Expr → Ordering
  | zero, zero => .eq
  | zero, cons _ _ => .lt
  | cons _ _, zero => .gt
  | cons a u, cons b v => (cmp a b).then (cmp u v)

/-- An expression is a code if the exponents are codes and do not go up. -/
def isCode : Expr → Bool
  | zero => true
  | cons a zero => a.isCode
  | cons a (cons b v) => a.isCode && (cons b v).isCode && cmp b a != .gt

def one : Expr := cons zero zero
def two : Expr := cons zero one
def three : Expr := cons zero two
/-- `ω ^ 2 + 1` -/
def e : Expr := cons two one
/-- `ω ^ (ω ^ 2 + 1) + ω ^ 3` -/
def left : Expr := cons e (cons three zero)
/-- `ω ^ (ω ^ 2 + 1) + ω ^ 2 * 5` -/
def right : Expr :=
  cons e (cons two (cons two (cons two (cons two (cons two zero)))))

example : left.isCode = true ∧ right.isCode = true := by decide
example : cmp right left = .lt := by decide
/-- `1 + ω` is no code. -/
example : (cons zero (cons one zero)).isCode = false := by decide

theorem cmp_eq (a b : Expr) : cmp a b = .eq ↔ a = b := by
  induction a generalizing b with
  | zero => cases b <;> simp [cmp]
  | cons a u iha ihu => cases b <;> simp [cmp, Ordering.then_eq_eq, iha, ihu]

theorem cmp_swap (a b : Expr) : (cmp a b).swap = cmp b a := by
  induction a generalizing b with
  | zero => cases b <;> rfl
  | cons a u iha ihu => cases b <;> simp [cmp, Ordering.swap_then, iha, ihu]

end Expr
```
:::

::: solution exr:onot-two-power

1. $2^{\omega + 5} = \omega^{\omega^0} \cdot 2^5 = \omega \cdot 32$. For $\omega \cdot 32$ there are 32 exponents $1$, and each gives $1^- = 0$, so $\alpha' = 32$ and $2^{\omega \cdot 32} = \omega^{32}$. For $\omega^2 + \omega \cdot 3 + 1$ we get $\alpha' = \omega + 3$, so the power is $\omega^{\omega + 3} \cdot 2$. For $\omega^\omega + \omega \cdot 2$ the exponent $\omega$ stays, so $\alpha' = \omega^\omega + 2$ and the power is $\omega^{\omega^\omega + 2}$.
2. The code $2^\alpha$ has $2^n$ terms, all equal to $\omega^{\alpha'}$. The natural sum of two copies has $2^{n + 1}$ such terms. The code $\alpha + 1$ has the same exponents $\alpha_i$ and the number $n + 1$. So this is $2^{\alpha + 1}$.
3. If $1 \le \xi < \zeta$, then $\xi^- < \zeta^-$. This is clear for two numbers and for two infinite exponents. If $\xi$ is a number and $\zeta$ is not, then $\xi^-$ is a number and $\zeta^- = \zeta$ is infinite. So comparing the lists of all $\xi^-$ gives the same answer as comparing the lists of the exponents $\xi$. Write $\alpha = \alpha^\circ + n$ and $\beta = \beta^\circ + m$, where $\alpha^\circ$ and $\beta^\circ$ have the exponents that are at least 1. Let $\alpha < \beta$. If $\alpha^\circ = \beta^\circ$, then $n < m$. The two powers have the same term $2^n$ and $2^m$ times, and $2^n < 2^m$. If $\alpha^\circ \ne \beta^\circ$, then $\alpha^\circ < \beta^\circ$, since the terms $\omega^0$ stand at the end and are the smallest ones. So $\alpha' < \beta'$. The first exponents decide, and $2^\alpha < 2^\beta$.
4. In this part all signs are operations on ordinals. For $\xi \ge 1$ we have $1 + \xi^- = \xi$. Also $2^\omega$ is the supremum of all $2^n$ with $n < \omega$, so $2^\omega = \omega$. By @prop:oar-exp-laws
$$ 2^{\omega^\xi} = 2^{\omega^{1 + \xi^-}} = 2^{\omega \cdot \omega^{\xi^-}} = (2^\omega)^{\omega^{\xi^-}} = \omega^{\omega^{\xi^-}} . $$
A power with a sum in the exponent is the product of the powers. So $2^{o(\alpha)}$ is the product of $\omega^{\omega^{\alpha_1^-}}, \dots, \omega^{\omega^{\alpha_k^-}}$ and $2^n$. This is $\omega^{\alpha'} \cdot 2^n$.
5. The function that takes the number of $\alpha$ to the number of $2^\alpha$ is primitive recursive, by the recursions of @prop:onot-arithmetization and the function $2^n$ on numbers. $\mathsf{PRA}$ proves parts 2 and 3 for all codes. The proofs above are inductions on lists, with counts and first entries. Part 4 speaks about ordinals. $\mathsf{PRA}$ cannot say it, and Chapter 4 does not need it inside $\mathsf{PRA}$.
:::

::: solution exr:onot-no-next
The even number $2e$ will stand for the program $P_e$. If $P_e$ halts on the input $e$, the next member after $2e$ will be an odd number that holds the number of steps. If not, the next member will be a number that shows no such thing.

Let $\pi$ be the pairing of @eq:rgm-pairing. Each odd number is $2s + 1$ with $s = \pi(e, t)$ for exactly one pair $(e, t)$. Give each number a key, which is a pair of numbers:

- the key of $2e$ is $(e, 0)$;
- the key of $2 \pi(e, t) + 1$ is $(e, 1)$ if $P_e$ halts on the input $e$ after exactly $t$ steps;
- the key of $2s + 1$ is $(s, 2)$ in all other cases.

The keys are computable, since one can run $P_e$ for $t$ steps. Two numbers never have the same key: a program halts after at most one number $t$ of steps. Let $x \sqsubset y$ if the key of $x$ comes before the key of $y$, first by the first entry and then by the second one. This is a computable linear order. For each $e$ there are at least one and at most three keys with the first entry $e$. So the order has infinitely many members, and before each member there are only finitely many. The type is $\omega$.

Suppose that a program finds the next member. Let $e$ be given. The program computes the member $y$ after $2e$, and we compute the key of $y$. If $P_e$ halts on $e$, some number has the key $(e, 1)$, and it is $y$. If not, the key of $y$ is not $(e, 1)$. So we could decide the set $K$, and this contradicts @thm:halt-halting.
:::

::: solution exr:onot-computable-types

1. Let $(D, \sqsubset)$ have the type $\alpha$, and let $\beta < \alpha$. The isomorphism with $\alpha$ sends some $a \in D$ to $\beta$. So the set $D_a = \{x \in D : x \sqsubset a\}$ has the type $\beta$. The set $D_a$ is decidable, because $a$ is one fixed number.
2. Let $D$ be the set of the numbers of codes, with the order $\prec$. Both are primitive recursive by @prop:onot-arithmetization, and the type is $\varepsilon_0$ by @thm:onot-order-type. For a type one larger, move the order: let $D^+ = \{x + 1 : x \in D\} \cup \{0\}$, order the numbers $x + 1$ as the numbers $x$, and let $0$ be the largest element. This is a computable well-order of the type $\varepsilon_0 + 1$.
3. A computable well-order is given by two programs, and there are only countably many pairs of programs. So there are only countably many types. There are uncountably many countable ordinals (@sec:wo-countable). So some countable ordinal is no type. Let $\delta$ be the smallest one. The empty set has the type 0, so $\delta \ne 0$. If $\delta = \eta + 1$, then $\eta$ would be a type, and the construction in part 2 would give the type $\eta + 1$. So $\delta$ is a limit. By part 1 the types are exactly the ordinals below $\delta$.
:::

::: solution exr:onot-descent-back

1. Let $i \ge s$. The lists $M_i$ and $M_{i + 1}$ share the first $p - 1$ entries. If $M_i$ had no more entries, then it would be the beginning of $M_{i + 1}$, so $M_i \le M_{i + 1}$. This is false. So each $M_i$ with $i \ge s$ has an entry $x_i$ at the place $p$. From $M_{i + 1} < M_i$ we get $x_{i + 1} \le x_i$. The entries change again and again, so $x_{i + 1} < x_i$ for infinitely many $i$. Go through the sequence and write down each entry that is smaller than the one before. This sequence goes down in $L$. A program with $(M_i)$ and the order of $L$ as its oracle computes it.
2. We use induction on $p$. By the hypothesis of the induction the first $p - 1$ entries are $c_1, \dots, c_{p - 1}$ from some stage on. As in part 1 the lists have an entry at the place $p$ from then on. If it changed again and again, we would have the case of part 1. So it is a fixed number $c_p$ from some stage on. The sequence is defined by
$$ c_p = x \; \leftrightarrow \; \exists s \, \forall i \ge s \; \bigl( M_i \text{ has at least } p \text{ entries, and the entry at the place } p \text{ is } x \bigr) . $$
This is a formula of arithmetic with the sequence $(M_i)$ as a parameter, so $c$ exists by arithmetical comprehension.
3. Let $M_i$ have $l$ entries. By part 2 there is a $j > i$ such that $M_j$ begins with $c_1, \dots, c_{l + 1}$. We have $M_j < M_i$. If $M_i$ agreed with $c$ at all its $l$ places, it would be the beginning of $M_j$, and $M_i < M_j$. So there is a first place $q_i \le l$ at which $M_i$ and $c$ differ. It is also the first place at which $M_i$ and $M_j$ differ. Since $M_j < M_i$, the entry of $M_i$ is larger. For each $p$ the first $p$ entries of $M_i$ are those of $c$ from some stage on, so $q_i > p$ from then on.
4. The entries of each $M_j$ do not go up, so $c_1 \ge c_2 \ge \dots$ Let $q = q_i \ge 2$. The entry of $M_i$ at the place $q - 1$ is $c_{q - 1}$, and the entry at the place $q$ is larger than $c_q$ and at most $c_{q - 1}$. So $c_{q - 1} > c_q$. By part 3 this holds for infinitely many places $q$. The members of $c$ that are smaller than the one before form a sequence that goes down in $L$.
5. The sequence in part 4 is computed from $c$ and the order of $L$. The entries at the place $p$ converge to $c_p$, so $c$ is limit computable with the oracle $(M_i)$. By the limit lemma (@thm:ahier-limit) with this oracle, $c$ is computable from the jump of $(M_i)$. So one jump is enough. The proof shows by arithmetical comprehension: if $\omega^X$ has a sequence that goes down for ever, then $X$ has one. This is the statement "if $X$ is a well-order, then $\omega^X$ is a well-order", where a well-order is a linear order with no such sequence. Hirst shows that over a weak base theory the statement is equivalent to arithmetical comprehension [@hirst1994]. So the jump cannot be avoided. Chapter 11 has the proof of the other direction.
:::
