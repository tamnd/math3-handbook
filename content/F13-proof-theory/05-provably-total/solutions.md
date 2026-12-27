---
title: Solutions
---

## Check yourself

::: answer chk:ptot-opening

1. The sentence "the program for $p$ stops for each input". The program for the tower calls it with the inputs $t(0), t(1), \dots$, and one does not know these numbers in advance.
2. $F_1(3)$ applies $F_0$ four times: $3 \to 4 \to 5 \to 6 \to 7$. $F_2(2)$ applies $F_1$ three times: $2 \to 5 \to 11 \to 23$.
3. Such programs compute only primitive recursive functions, by @thm:prec-loop of F5. The function $a$ is not primitive recursive.
:::

::: answer chk:ptot-definition

1. For program B part 1 fails: it does not stop, so it computes no total function. Part 2 fails too, since all theorems of $\mathsf{PA}$ are true and $\mathrm{Tot}$ is false for B. For program C part 1 holds. Part 2 fails, because $\mathrm{Tot}$ for C would give $\mathrm{Con}_{\mathsf{PA}}$.
2. The run is one finite computation, and $\mathsf{PRA}$ checks it line by line (@thm:hilp-provable-completeness). So there is one proof for each $n$. The proofs are different, and $\mathrm{Tot}(\bar{e})$ needs a single proof for all $n$.
3. For the computable list $e_0, e_1, e_2, \dots$. Without a list the function $d$ need not be computable.
4. $T$ does not prove that this program is total. For this it would have to know that each $e_n$ stops for the input $n$. It has a proof for each $e_n$, but it does not know that a proof is a guarantee. @sec:ptot-reflection is about this kind of trust.
:::

::: answer chk:ptot-fast

1. $F_{\omega + 1}(0) = 1$, and $F_{\omega + 1}(1) = F_\omega(F_\omega(1)) = F_\omega(7) = F_8(7)$.
2. From $n = 3$ on, because $N(\omega + 1) = 3$.
3. At the second inequality of @eq:ptot-limit-step. For $n = 1$ one needs $\lambda[2] \to_2 \lambda[1]$. Here $\lambda[2] = \omega$ and $\lambda[1] = 4$. The walk from $\omega$ with the number 2 goes to 3 and misses 4.
4. Parts 1 and 2. At 0 each $F_m$ has the value 1, and $f(0)$ can be any number. In part 2, $A(0, 0) = 1 = F_\omega(0)$, so the strict inequality fails.
:::

::: answer chk:ptot-hardy

1. The walk begins in row 2 of the table and ends in row 9. It has seven steps, and six of them are successor steps. This fits the value: $7 = 1 + 6$.
2. $H_{\omega^2 + \omega}(1) = H_{\omega^2}(H_\omega(1)) = F_2(3) = 63$.
3. The equation $(\gamma + \xi)[n] = \gamma + \xi[n]$. The left side is $\omega[n] = n + 1$, and the right side is $1 + (n + 1) = n + 2$.
:::

::: answer chk:ptot-lower

1. One would need transfinite induction for $D$ up to $\varepsilon_0$ in one proof. @thm:gent-lower gives one proof for each code, and these proofs use more and more jumps.
2. For the formula $D$ of @eq:ptot-ends. The proof uses $\mathrm{TI}(\omega^{\omega^2} + 1, D)$, because $F_{\omega^2}$ is $H_{\omega^{\omega^2}}$.
3. The sentence $D(\hat{\omega}^a)$, which @thm:ptot-fast-total proves for each single code $a$.
:::

::: answer chk:ptot-controlled

1. The first member may have the norm 6, so the longest sequence is $6, 5, \dots, 0$ with the length 7. For $n = 0$ the budget is always 0. Only the code 0 is allowed, and the length is 1.
2. For $n \le 4$ the first member has a norm of at most 5. The code $\omega^2 \cdot 2$ has the norm 6. The largest code below $\omega^3$ with a norm of at most 5 is $\omega^2 + \omega$, which is below $\omega^2 \cdot 2$ too. So the first member is the same for both starts.
3. $\hat{\eta} = \omega^5 + \omega^3 \cdot 2$. The norm of $\eta$ is 5. The norm of $\hat{\eta} + \omega^3$ is $6 + 3 \cdot 4 = 18$, and the bound is $4 \cdot 6 = 24$.
4. That it is controlled gives the bound for the norm of $\hat{\eta} + \omega^k$ by $M_i$, with fact (b). That it is smaller gives fact (a).
:::

::: answer chk:ptot-classification

1. The premise number 1. The part $z < 1$ is true for $z = 0$ and false for $z = 1$, and $1 < 3$.
2. The number $n$ enters by an inversion, and an inversion does not change the ordinal of a name. It changes the code of the name, so $n$ enters the bound by the number $m(n)$.
3. This is not decided. By the theorem $\mathsf{PA}$ proves that *some* program for $f$ is total. By @prop:ptot-other-program some programs for $f$ have no proof, and they can have a time bound too.
4. No. If it were, some program for $f$ would have a time bound $F_\alpha(n + 1)$, and $F_{\varepsilon_0}$ dominates this function.
:::

::: answer chk:ptot-reflection

1. Set theory proves that the axioms of $\mathsf{PA}$ are true in $\mathbb{N}$ and that the rules lead from true sentences to true ones. So each theorem is true. If $\exists s \, \mathrm{Run}(e, x, s)$ is a theorem, then there is such a run.
2. There are $e$ and $x$ such that $T$ proves that $e$ stops on $x$, although it does not stop. This is a false theorem. $T$ need not be inconsistent, as @ex:ptot-bad-reflection shows.
3. Five. For $n$ there are $n + 2$ rounds, and each uses one jump.
4. The function $\operatorname{next}$ needs one primitive recursive test for the truth of all small formulas. With one formula $\theta$ the codes $e$ and $x$ are only numbers that stand in it, and $f$ is one function sign for all programs and all proofs.
:::

::: answer chk:ptot-computing

1. Only that the walk has more than 5000 steps. The value is 2 plus the number of the successor steps, and the answer does not say how many of the steps are of this kind. `Fast` finds the exact value, since it uses the formula for $F_2$.
2. A step changes only the last term of the code. So at most one term goes away in each step.
3. It is $\omega \cdot 2 + 1$. A term $\omega$ has the norm 2 and a term 1 has the norm 1, and two terms $\omega$ leave room for one more sign.
4. The loop has no bound that one can read from it in advance. The path has one: its length is bounded by the ordinal of the name and the growth of the codes. This works for every theorem of this form, and not only for the half of a number.
:::

## Exercises

::: solution exr:ptot-f-two-six
$F_1(n) = 2n + 1$, and we apply it seven times: $6 \to 13 \to 27 \to 55 \to 111 \to 223 \to 447 \to 895$. So $F_2(6) = 895$. Next, $F_{\omega + 1}(0) = F_\omega(0) = F_1(0) = 1$, and $F_\omega(1) = F_2(1) = 7$.
:::

::: solution exr:ptot-formulas
$F_1(n) = F_0^{(n + 1)}(n)$ adds 1 for $n + 1$ times, so it is $2n + 1$. The formula for $F_1^{(k)}$ is true for $k = 0$. If it holds for $k$, then
$$ F_1^{(k + 1)}(n) = 2 \bigl( 2^k (n + 1) - 1 \bigr) + 1 = 2^{k + 1}(n + 1) - 1 . $$
For $k = n + 1$ this is $F_2(n) = 2^{n + 1}(n + 1) - 1$.
:::

::: solution exr:ptot-hardy-small
There are two limit steps. The first one goes from $(\omega \cdot 2, 3)$ to $(\omega + 4, 3)$. Four successor steps lead to $(\omega, 7)$. The second limit step goes to $(8, 7)$, and eight successor steps lead to $(0, 15)$. So the value is 15. The walk has 14 steps, and 12 of them are successor steps.
:::

::: solution exr:ptot-self-power
The answer is $\alpha = 3$.

First, $s(n) > F_2(n)$ for all $n \ge 4$. For $n = 4$ we have $256 > 159$. For $n \ge 4$, $s(n + 1) \ge (n + 1) \, n^n \ge 5 s(n)$, and $F_2(n + 1) + 1 = 2 \cdot \frac{n + 2}{n + 1} (F_2(n) + 1) \le 2.4 \, (F_2(n) + 1)$. So $s(n) \ge F_2(n) + 1$ goes on from $n$ to $n + 1$. Hence $F_2$ does not dominate $s$, and $F_0$ and $F_1$ do not do so either. For $n \le 3$ the values of $s$ are 1, 1, 4, 27, and those of $F_2$ are 1, 7, 23, 63. So $s(n) > F_2(n)$ holds exactly for $n \ge 4$.

Second, $F_3(n) > s(n)$ for all $n \ge 1$. We have $F_3(n) \ge F_2(F_2(n)) > 2^{F_2(n)}$ and $F_2(n) \ge n^2$, so $F_3(n) > 2^{n^2} \ge n^n$, because $2^n \ge n$. For $n = 0$ both functions have the value 1.
:::

::: solution exr:ptot-tower

1. For $n = 0$ both sides are 1, and this is the exception. Let $n \ge 1$. We show $F_2^{(j)}(n) \ge t(j)$ for $j \ge 1$ by induction on $j$. For $j = 1$ it says $F_2(n) \ge 2$. For the step we use $F_2(y) \ge 2^{y + 1} - 1 \ge 2^y$:
$$ F_2^{(j + 1)}(n) \ge 2^{F_2^{(j)}(n)} \ge 2^{t(j)} = t(j + 1) . $$

   With $j = n + 1$ we get $F_3(n) \ge t(n + 1) > t(n)$.

2. For $n = 4$ we have $t(4) = 65536 > 159 = F_2(4)$. Suppose $t(n) \ge F_2(n) + 1 = 2^{n + 1}(n + 1)$ with $n \ge 4$. This number is at least $2n + 4$. So
$$ t(n + 1) = 2^{t(n)} \ge 2^{2n + 4} = 2^{n + 2} \cdot 2^{n + 2} \ge 2^{n + 2} (n + 2) = F_2(n + 1) + 1 . $$
:::

::: solution exr:ptot-composition

1. Let $e_g$ and $e_f$ be provably total programs for $g$ and $f$. Let $R(x, s)$ say that $s$ is the code of a pair $(s_1, s_2)$ with $\mathrm{Run}(\bar{e}_g, x, s_1)$ and $\mathrm{Run}(\bar{e}_f, U(s_1), s_2)$, and let $u(x, s) = U(s_2)$. $T$ proves that $s_1$ exists for each $x$, and then that $s_2$ exists for the input $U(s_1)$. So $T \vdash \forall x \, \exists s \, R(x, s)$, and the program of @lem:ptot-search is provably total. It computes $f(g(x))$.
2. Let $e$ be a provably total program for $f$. Let $R(n, s)$ say that $s$ codes a sequence $s_0, \dots, s_{n - 1}$ in which $s_0$ is a run of $e$ on the input 1 and each $s_{i + 1}$ is a run of $e$ on the input $U(s_i)$. $\mathsf{PA}$ proves $\exists s \, R(n, s)$ by induction on $n$: the empty sequence is good for $n = 0$, and $\mathrm{Tot}(\bar{e})$ gives one more run. The induction is for the $\Sigma_1$ formula $\exists s \, R(n, s)$. The program searches for $s$ and prints $U(s_{n - 1})$, or 1 if $n = 0$.
:::

::: solution exr:ptot-two-programs
Let the program walk from $(\omega^{e_x}, x)$ by the rule @eq:ptot-hardy-step until the code is 0, and then print $x^2$. This is the search program for $R(x, i) \colon \operatorname{cd}(\hat{\omega}^{e_x}, x, i) = 0$ and $u(x, i) = x^2$. Each walk ends, so the program computes $q$. Suppose that $\mathsf{PA}$ proves it total. By @lem:ptot-search it then proves $\forall x \, \exists i \, R(x, i)$. With this $R$ and with $u = \operatorname{nb}$ the lemma gives a provably total program for $F_{\varepsilon_0}$. This contradicts @cor:ptot-epsilon.
:::

::: solution exr:ptot-n-iterations

1. $G_1(n) = 2n$ and $G_2(n) = 2^n n$. $G_3(0) = 0$, $G_3(1) = G_2(1) = 2$ and $G_3(2) = G_2(G_2(2)) = G_2(8) = 2048$. $G_0$ and $F_0$ are the same function. $G_1$ has the values 0, 2, 4 and $F_1$ has 1, 3, 5. $G_2$ has 0, 2, 8 and $F_2$ has 1, 7, 23. So for $k = 1$ and $k = 2$ they differ at all $n \le 2$.
2. Let $S(n) = n + 1$. The claim is $G_k \circ S = S \circ F_k$, and it is clear for $k = 0$. If it holds for $k$, then $G_k^{(r)} \circ S = S \circ F_k^{(r)}$ for each $r$: move $S$ from the right to the left through one $G_k$ after another. With $r = n + 1$,
$$ G_{k + 1}(n + 1) = G_k^{(n + 1)}(n + 1) = F_k^{(n + 1)}(n) + 1 = F_{k + 1}(n) + 1 . $$

   So $F_3(1) = G_3(2) - 1 = 2047$.

3. We want $G_\omega(n + 1) = F_\omega(n) + 1 = F_{n + 1}(n) + 1 = G_{n + 1}(n + 1)$. So for the functions $G$ one takes $\omega[n] = n$.
:::

::: solution exr:ptot-other-omega

1. By part 2 of @thm:ptot-domination, $F_{h(n)}(n) < F_{h(n)}(n + 1)$. By @eq:ptot-succ-step $F_k(m) \le F_{k + 1}(m)$ for all $k$, and so $F_{h(n)}(n + 1) \le F_{h(n + 1)}(n + 1)$.
2. For $n \ge 1$ the numbers $F_0(n) < F_1(n) < F_2(n) < \dots$ increase strictly, so they pass $f(n)$. Let $h(0) = 0$, and let $h(n)$ be the least number above $h(n - 1)$ with $F_{h(n)}(n) > f(n)$. At $n = 0$ the value of $F^h$ is 1, whatever $h$ is.
3. $F_{\varepsilon_0}$ is computable, so the search for $h(n)$ is a program, and it stops. But $h$ is not provably total in $\mathsf{PA}$, since otherwise $n \mapsto F_{h(n)}(n)$ would be provably total too. But for $n \ge 1$ it is larger than $F_{\varepsilon_0}(n)$, and by parts 1 and 2 of @cor:ptot-epsilon no provably total function is. So with a computable fundamental sequence $F_\omega$ can be larger than $F_{\varepsilon_0}$ with ours. Such a sentence has a meaning only if one names the fundamental sequences.
:::

::: solution exr:ptot-hardy-increasing

1. Let $\alpha$ be a limit, and let parts 1 and 2 hold for all smaller codes and all $n$. By part 1 for $\alpha[n]$, $H_\alpha(n) = H_{\alpha[n]}(n) \ge n$. Next,
$$ H_\alpha(n) = H_{\alpha[n]}(n) < H_{\alpha[n]}(n + 1) \le H_{\alpha[n + 1]}(n + 1) = H_\alpha(n + 1) . $$

   The first inequality is part 1 for $\alpha[n]$. The second one is part 2 for $\alpha[n + 1]$ and the number $n + 1$, with part 2 of @lem:ptot-walks. If $\alpha \to_n \beta$ and $\beta \ne \alpha$, then $\alpha[n] \to_n \beta$, and part 2 for $\alpha[n]$ gives $H_\beta(n) \le H_{\alpha[n]}(n) = H_\alpha(n)$.

2. $H_5(n) = n + 5$ and $H_\omega(n) = 2n + 1$. So $H_5(n) \le H_\omega(n)$ holds exactly for $n \ge 4$, and the strict inequality exactly for $n \ge 5$. The norm of 5 is 5, so the lemma gives the inequality from $n = 5$ on. It misses the case $n = 4$, where both values are 9.
:::

::: solution exr:ptot-walk-omega-two
We always take the largest code that the budget allows.

1. The first member has a norm of at most $n + 1$, so it is $\omega + (n - 1)$. The members from there down to $\omega$ are $n$ codes. Member number $n + 1$ may have the norm $2n + 1$, so it is the number $2n + 1$. From there down to 0 there are $2n + 2$ members. Together this is $3n + 2$.
2. The first member is $\omega \cdot 2 + (n - 3)$, and the members from there down to $\omega \cdot 2$ are $n - 2$ codes. The budget now stands at $n' = 2n - 2$. By part 1 there are $3 n' + 2 = 6n - 4$ more members. Together this is $7n - 6$.
3. The first member has a norm of at most 6, so it is $\omega \cdot 3$. The budget now stands at 6, and part 2 gives $7 \cdot 6 - 6 = 36$ more members. So the length is 37, as in the table of @sec:ptot-controlled.
:::

::: solution exr:ptot-slow-function

1. $F_{\varepsilon_0}(0) = 1$, so $f(0) = 0$ and $f(1) = 1$. We have $f(x) = 1$ for $1 \le x < F_{\varepsilon_0}(1)$, so for $F_{\omega^\omega}(1) - 1$ numbers. Let $x$ be the largest of $F_{\varepsilon_0}(0), \dots, F_{\varepsilon_0}(y)$. Then $f(x)$ is larger than $y$, so $f$ is not bounded.
2. Suppose that $\mathsf{PA}$ proves the program total. We argue in $\mathsf{PA}$ and show by induction on $m$ that the values $F_{\varepsilon_0}(j)$ exist for all $j < m$. This is a $\Sigma_1$ formula, and for $m = 0$ there is nothing to show. For the step let $x$ be the largest of these values, or 0 if $m = 0$. The program stops on $x$. It has computed values completely until one of them was larger than $x$. The first $m$ values are at most $x$, so the run contains the value $F_{\varepsilon_0}(m)$. So $\mathsf{PA}$ proves that $F_{\varepsilon_0}(m)$ exists for all $m$, and this contradicts @cor:ptot-epsilon.
:::

::: solution exr:ptot-controlled-code
There are 37 codes with a norm of at most 5. The test of `examples/F13/fastgrowing` computes the following lengths. A line such as "$\omega + 2$ to $\omega^2$" means all codes of this norm between the two, with both ends.

| $n$ | Start | Length |
| --- | --- | --- |
| 0 | $0$; $1$; all others | 0; 1; 2 |
| 1 | $k$ with $k \le 2$; $3$ to $\omega$; all others | $k$; 3; 5 |
| 2 | $k$ with $k \le 3$; $4$ to $\omega$; $\omega + 1$ | $k$; 4; 6 |
| 2 | $\omega + 2$ to $\omega^2$; $\omega^2 + 1$ to $\omega^\omega$; all others | 8; 16; 184 |
| 3 | $k$ with $k \le 4$; $5$ to $\omega$; $\omega + 1$; $\omega + 2$ | $k$; 5; 7; 9 |
| 3 | $\omega + 3$ and $\omega \cdot 2$; $\omega \cdot 2 + 1$ and $\omega^2$; $\omega^2 + 1$ | 11; 15; 23 |
| 3 | $\omega^2 + 2$ to $\omega^3$; $\omega^3 + 1$ to $\omega^\omega$; all others | 39; 183; above 5000 |

So there are 3, 5, 9 and 13 different lengths, and for $n = 3$ also the answer "above 5000". For $n = 0$ the first member has a norm of at most 1. From a code above 1 the best first member is therefore 1, and then only 0 is left. So the length is 2 for each start above 1.
:::

::: solution exr:ptot-lean-values
The file below was checked with Lean 4 and Mathlib. It has no `sorry` and uses only the standard axioms of Lean. The proof of `G_succ` is the argument with the function $S$ in the solution of @exr:ptot-n-iterations.

```lean
import Mathlib.Logic.Function.Iterate
import Mathlib.Tactic.Linarith

/-- `F k n`: the fast-growing functions with a finite index and `n + 1` repetitions. -/
def F : ℕ → ℕ → ℕ
  | 0, n => n + 1
  | k + 1, n => (F k)^[n + 1] n

/-- The same with `n` repetitions. -/
def G : ℕ → ℕ → ℕ
  | 0, n => n + 1
  | k + 1, n => (G k)^[n] n

theorem F_zero_iterate (k n : ℕ) : (F 0)^[k] n = n + k := by
  induction k with
  | zero => rfl
  | succ k ih => rw [Function.iterate_succ_apply', ih]; rfl

theorem F_one (n : ℕ) : F 1 n = 2 * n + 1 := by
  change (F 0)^[n + 1] n = _
  rw [F_zero_iterate]; omega

theorem F_one_iterate (k n : ℕ) : (F 1)^[k] n + 1 = 2 ^ k * (n + 1) := by
  induction k with
  | zero => simp
  | succ k ih => rw [Function.iterate_succ_apply', F_one, pow_succ]; linarith

theorem F_two (n : ℕ) : F 2 n + 1 = 2 ^ (n + 1) * (n + 1) := F_one_iterate (n + 1) n

example : F 2 5 = 383 := by decide +kernel
example : F 3 1 = 2047 := by decide +kernel

theorem G_succ (k n : ℕ) : G k (n + 1) = F k n + 1 := by
  induction k generalizing n with
  | zero => rfl
  | succ k ih =>
    have h : Function.Semiconj (· + 1) (F k) (G k) := fun n => (ih n).symm
    exact ((h.iterate_right (n + 1)).eq n).symm
```
:::

::: solution exr:ptot-inverse

1. A successor step takes 1 away from $a$, and $v(a') = v(a) - 1$. A limit step changes the last term, and we use induction on the code. A term $\omega^{\eta + 1}$ becomes $\omega^\eta \cdot (m + 1)$. The number $c^{v(\eta) + 1}$ becomes $c^{v(\eta)} (m + 1)$, and this is smaller because $m + 1 < c$. A term $\omega^\delta$ with a limit $\delta$ becomes $\omega^{\delta[m]}$. By the induction hypothesis $v(\delta[m]) < v(\delta)$, and so $c^{v(\delta[m])} < c^{v(\delta)}$, since $c \ge 2$.
2. Let $c = x + 2$ and $V = v(\omega^{e_y})$ with this $c$. Go $V$ steps from $(\omega^{e_y}, y)$, and let $m$ be the number at the end. Then $F_{\varepsilon_0}(y) > x$ if and only if $m > x$. If $m > x$, this is clear, since the number never falls. Let $m \le x$. Then all numbers on the way are at most $x$, so part 1 applies to each step. The number $v$ cannot fall more than $V$ times, so the code is 0 after $V$ steps, and $m$ is the value. The function $v$ and the state after $V$ steps are primitive recursive in $x$ and $y$.
3. Since $F_{\varepsilon_0}(x) > x$, $f(x)$ is the least $y \le x$ with $F_{\varepsilon_0}(y) > x$. This is a bounded search with a primitive recursive test. So $f$ is primitive recursive, and it is provably total even in $\mathsf{PRA}$. This does not contradict @exr:ptot-slow-function. There we saw that $\mathsf{PA}$ does not trust one special program for $f$. That program computes numbers that are much larger than necessary.
:::

::: solution exr:ptot-each-value

1. The walk from $(\omega^{e_n}, n)$ to the code 0 is a finite computation, and $\mathsf{PA}$ can check it line by line. By part 3 of @thm:ptot-hardy it has $F_{\varepsilon_0}(n) - n$ successor steps. It also has a limit step at the beginning. So there are more than $F_{\varepsilon_0}(n) - n$ lines.
2. The proof $\pi(n)$ of @eq:ptot-proof-writer is one. It does not follow the walk; it proves transfinite induction up to $e_{n + 2}$ with $n + 2$ jumps. The code of $\pi(n)$ is a primitive recursive function of $n$, and so is its length.
3. $\mathsf{PA}$ proves for all $n$ that $\pi(n)$ is a proof of the sentence for $n$. To conclude that the sentence for $n$ is true one needs the step from "$\mathsf{PA}$ proves it" to "it holds". This is the reflection principle for this program. $\mathsf{PA}$ does not have this step, by @cor:ptot-epsilon.
:::

::: solution exr:ptot-pi-one

1. Each provably total function of $\mathsf{PA}$ is one of $T$. Now let $T \vdash \mathrm{Tot}(\bar{e})$, where $e$ computes $f$. Then $\mathsf{PA}$ proves $\forall z \, C(z) \rightarrow \mathrm{Tot}(\bar{e})$, and so
$$ \mathsf{PA} \vdash \forall x \, \exists s \, \bigl( \mathrm{Run}(\bar{e}, x, s) \vee \neg C(s) \bigr) . $$

   Take the search program for the formula in brackets. It prints $U(s)$ if $s$ is a run of $e$ on $x$, and 0 if not. By @lem:ptot-search it is provably total in $\mathsf{PA}$. Since $B$ is true, $\neg C(s)$ holds for no $s$. So the program computes $f$.

2. No. The sentence $\mathrm{Con}_{\mathsf{PA}}$ is true and has the form of $B$. By part 1 and @cor:ptot-epsilon the function $F_{\varepsilon_0}$ is not provably total there.
3. Program C of @ex:ptot-three-programs.
4. At the end of part 1. If $C(z)$ is false for some $z$, the new program can print 0 where $f$ has another value. @ex:ptot-unsound shows what a false axiom does.
:::

::: solution exr:ptot-one-program

1. If $e$ stops on $x$, then the code of the run is a number $s$, and $\mathsf{PRA}$ proves by a computation that it is one. So $\mathsf{PA}$ proves $A$, and with it each implication that ends in $A$. For the other direction suppose that $\mathsf{PA}$ proves $\Box_{\mathsf{PA}} A \rightarrow A$. By the theorem of Löb $\mathsf{PA}$ proves $A$. (F5 has another formula for provability. But the proof there needs only the diagonal lemma and the three derivability conditions. For $\Box_{\mathsf{PA}}$ we have them from @lem:hilp-diagonal and @cor:hilp-derivability.) The theorems of $\mathsf{PA}$ are true, so $e$ stops on $x$.
2. Take a program that runs for ever and the input 0. By part 1 $\mathsf{PA}$ does not prove the implication for this program. But the implication follows from $\mathrm{Rfn}_{\mathsf{PA}}$. So $\mathsf{PA}$ does not prove $\mathrm{Rfn}_{\mathsf{PA}}$. The theorem of Löb takes the place of the second incompleteness theorem here.
:::

::: solution exr:ptot-totality-consistency

1. Let $\lambda = \gamma + \omega^\delta$. A walk with a fixed number $p$ always ends. $\mathsf{PA}$ knows this from the number $v$ of @exr:ptot-inverse with $c = p + 2$. We use induction on the code. If $\delta = \eta + 1$, then $\lambda[m]$ is $\lambda[k]$ with $m - k$ more terms $\omega^\eta$. The walk takes them away one after another. If $\delta$ is a limit, then $\delta[m] \to_p \delta[k]$ by the induction hypothesis, and part 1 of @lem:ptot-walks gives the claim.
2. The induction is for the sentence with all $a, b, k, m$ in it. For $a = 0$ the claim is clear. Let the walk from $(a, m)$ need at most $i + 1$ steps, with $a \ne 0$.

   - Let $a = c + 1$. The walk from $(c, m + 1)$ ends within $i$ steps. If $b = a$, the first step from $(b, k)$ leads to $(c, k + 1)$, and the induction hypothesis applies with $k + 1 \le m + 1$ and $c \to_{k + 1} c$. If $b \ne a$, then $c \to_k b$, and it applies with $k \le m + 1$.
   - Let $a$ be a limit. The walk from $(a[m], m)$ ends within $i$ steps. By part 1, $a[m] \to_k a[k]$. If $b = a$, the first step from $(b, k)$ leads to $(a[k], k)$, and the induction hypothesis applies to $a[k]$. If $b \ne a$, then $a[k] \to_k b$, so $a[m] \to_k b$, and it applies to $b$.

3. Let $a$ and $m$ be given. Take $n$ with $a \prec \hat{\omega}^{e_n}$, $N(a) \le n$ and $m \le n$. By the axiom of $T$ the walk from $(\hat{\omega}^{e_n}, n)$ ends. By part 3 of @lem:ptot-walks, $\hat{\omega}^{e_n} \to_n a$. So by part 2 the walk from $(a, n)$ ends. We use part 2 once more, with $b = a$, and the walk from $(a, m)$ ends too. This is $D(a)$. The proof has $a$ as a variable.
4. By part 3 all values $H_a(m)$ exist, so $T$ can speak about them. Facts (a) and (b) are statements about codes that $\mathsf{PA}$ proves by induction on codes as numbers. The sum law is part 3 of @lem:ptot-graph, and part 2 of this exercise takes the place of @lem:ptot-hardy-monotone. Then one shows by induction on $i$ that $M_i$ exists and that $H_{\hat{\alpha}_i}(M_i) \le H_{\hat{\alpha}}(q(n))$, as in @eq:ptot-pay. Since $M_i > i$, the length is at most $H_{\hat{\alpha}}(q(n))$.
5. Let $p$ be a proof in $\mathsf{PA}$ that $e$ stops on $x$, and let $h_0$ be the name that belongs to it. By part 3 of @lem:ptot-false-path the ordinals $o(h_1), o(h_2), \dots$ are controlled for one fixed $g$ and the code of $h_0$. By part 4 the path has an end, so there is a true $\theta(e, x, k)$, and $e$ stops on $x$. The ordinal $o(h_0)$ depends on $p$, and it can be any code below $\varepsilon_0$. This is why we need $D(a)$ for all $a$ in one sentence. So $T$ proves $\mathrm{Rfn}_{\mathsf{PA}}$, and by @prop:ptot-beyond-consistency it proves $\mathrm{Con}_{\mathsf{PA}}$.
:::
