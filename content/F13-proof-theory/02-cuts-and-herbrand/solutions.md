---
title: Solutions
---

## Check yourself

::: answer chk:focl-opening
1. The cases are $c = \sqrt 2^{\sqrt 2}$ rational and $c$ irrational. The formula is $Q(p(s, s))$.
2. The list $c, f(c)$ is enough: if $P(c) \to P(f(c))$ is false, then $P(f(c))$ is false, and $P(f(c)) \to P(f(f(c)))$ is true. One term $t$ is not enough, since $P$ can hold for $t$ and fail for $f(t)$.
3. Take a structure with two elements, let $c$ and all values of $f$ be the first one, and let $P$ hold for the second one only. Each closed term has the first element as value.
:::

::: answer chk:focl-calculus
1. $\forall x \, \exists y \, (\neg R(x, y) \wedge P(y))$, of rank 3.
2. The first is an axiom: from $c \neq d$ we get $c \sim d$, and then $P(c)$ and $\neg P(d)$ are a pair as in point 3 of @lem:focl-axioms. The second is not: take a structure in which $P$ fails for $c$ and holds for $d$.
3. The premise must hold for each value of $y$ while the other formulas do not change. Without the condition the axiom $\neg P(y), P(y)$ would give $\neg P(y), \forall x \, P(x)$, which is false if $P$ holds for the value of $y$ only.
4. The sequent $A \vee B$ says that one of the parts is true, and not which one. For example $P \vee \neg P$ is derivable, but neither $P$ nor $\neg P$ is.
:::

::: answer chk:focl-elimination
1. The cut rank is 3, so the bound is $2_3(3)$. This is $2$ to the power $2^{2^3} = 256$, so $2^{256}$.
2. Its cut formula has a rank less than $\rho$, and the statement allows such cuts.
3. On that side a step for the cut formula names a part or a term, and the other side can give the matching premise by inversion. On the other side the step would name a part or an eigenvariable, but the side of $\exists$ has no inversion.
4. It has a cut. By @cor:focl-subformula a derivation without cuts of a sequent without quantifiers has no quantifiers, and $Q$ would not occur in it.
:::

::: answer chk:focl-herbrand
1. $(P(c) \to P(c) \wedge P(d)) \vee (P(d) \to P(c) \wedge P(d))$. If both members were false, then $P(c)$ and $P(d)$ would be true, and so would $P(c) \wedge P(d)$. It needs two members: for the term $c$ only, let $P$ hold for $c$ and fail for $d$. For $d$ only, exchange the two.
2. @lem:focl-instances is false with cuts. The formula $A(\vec t\,)$ can be proved from a lemma with quantifiers, and then the minor formulas are not enough.
3. It puts a constant for the free variables, and it adds one instance of $A$ if there is none.
4. The term $f(c)$, with the instance $R(c, f(c))$ of the axiom.
:::

::: answer chk:focl-skolem
1. $\exists y \, \exists w \, R(a, y, f(y), w)$ with a new constant $a$ and a new symbol $f$.
2. The step for $a$ would come first, while $a$ is free in $D(a) \to D(b)$. The condition on the eigenvariable fails.
3. The Skolem axiom is an implication, and its left side is then false.
4. It has one for theories with prenex axioms and for prenex sentences $\psi$, both without $=$, where the Skolem forms of the axioms replace the axioms.
:::

::: answer chk:focl-midsequent
1. $D(c) \to D(a), \ D(a) \to D(b)$.
2. The formula $F_i$ becomes the minor formula of a later step, so it must be there before that step. The condition for the eigenvariable of $S_i$ needs that no later step stands above $S_i$.
3. Yes, each formula of $\Gamma$ without quantifiers.
:::

::: answer chk:focl-interpolation
1. $\neg A, B$ is $\exists x \, \neg P(x), \ \exists x \, P(x) \vee R$. From the end up: exists on the left with $a$, or, exists on the right with $a$, axiom $\neg P(a) \mid P(a)$. From the axiom down, $C$ is $P(a)$, then $\exists x \, P(x)$, since $a$ disappears on the right. The interpolant is $\exists x \, P(x)$. In the other order of the two steps for $\exists$ it is $\forall x \, P(x)$.
2. Only formulas without relation symbols, built from $\top$ and $\bot$. Such a formula is equivalent to $\top$ or to $\bot$. In the first case $B$ is derivable, and in the second case $\neg A$ is.
3. The case of $\exists$. The term $f(z')$ can be in $C_0$, although $f$ is not in $\Delta$. A quantifier for $z'$ does not remove $f$.
:::

::: answer chk:focl-lower-bound
1. $z_2 = 2^0 = 1$, $z_1 = 2^1 = 2$ and $z_0 = 2^2 = 4$.
2. Then all instances of $C_k$ with the right numbers would be true, whatever $T$ is, and we would learn nothing about $T$. With the condition the truth of $C_k$ needs all points below $2_k$.
3. The rank is 14, so the cut rank is 15, and the bound is $2_{15}(33)$. The program found height 104.
:::

::: answer chk:focl-computing
1. For example in `Weaken(e.Prem[0], s.Plus(b, nc))`. The premise may contain the main formula `nc` or not, and `b` may be in `s` already. For a set `Plus` gives the right sequent in all these cases.
2. In step 2 there are always new terms $f(f(\dots c))$. The method only looks for a list that is valid, and never for a reason why there is none.
3. @lem:focl-reduction. Its proof is an induction, so `Reduce` ends, and the largest rank goes down with each call of `Lower`.
:::

## Exercises

::: solution exr:focl-normal-forms
1. $\neg P(x) \vee (Q(x) \wedge \neg P(y))$, of rank 2.
2. $\exists x \, \forall y \, (R(x, y) \wedge \neg P(x))$, of rank 3.
3. $\forall x \, \neg P(x) \vee \forall y \, P(y)$, of rank 2.
:::

::: solution exr:focl-excluded-middle
Here $\neg A = \exists x \, (\neg P(x) \vee \neg Q(x))$. From the end up:

| Sequent | Rule that infers it | Height |
| --- | --- | --- |
| $A \vee \neg A$ | or | 6 |
| $A \vee \neg A, \ A$ | or, second part | 5 |
| $A, \ \neg A$ | for all, with $y$ | 4 |
| $P(y) \wedge Q(y), \ \neg A$ | exists, with $y$ | 3 |
| $P(y) \wedge Q(y), \ \neg P(y) \vee \neg Q(y)$ | and | 2 |
| $P(y), \ \neg P(y) \vee \neg Q(y)$ and $Q(y), \ \neg P(y) \vee \neg Q(y)$ | or | 1 |
| $P(y), \neg P(y)$ and $Q(y), \neg Q(y)$ | axiom | 0 |

The formula $A$ has rank 2, so @lem:focl-identity gives $A, \neg A$ with height 4, as here. Two more steps join the parts.
:::

::: solution exr:focl-read-height
The left premise needs an axiom, a step for $\exists$ and a step for $\forall$. Its height is 2, and it has 3 sequents. The right premise has two axioms, two steps for $\exists$ and one for $\wedge$. Its height is 2, and it has 5 sequents. With the cut the height is 3, and there are $3 + 5 + 1 = 9$ sequents. The cut formula has rank 1, so the cut rank is 2. The cut is not needed: the right premise is the set $\exists x \, \neg P(x), P(c) \wedge P(d)$, which is the end already.
:::

::: solution exr:focl-herbrand-form
The first form is $\exists x \, R(x, f(x))$, and the second one is $\exists x \, R(x, a)$ with a new constant $a$. All closed instances are atoms without negation. A set of atoms of this kind has no pair $L, \neg L$, so it is not valid. By @thm:focl-herbrand-general the sentences are not derivable, and by @cor:focl-complete they are not valid.
:::

::: solution exr:focl-invert-forall
We show by induction on $a$, for all $\Gamma$: if $\vdash^{a}_{\rho} \Gamma, \forall x \, A$, then $\vdash^{a}_{\rho} \Gamma, A[t/x]$. If $\forall x \, A$ is in $\Gamma$, weakening is enough. So let it not be in $\Gamma$.

If the sequent is an axiom, its literals are in $\Gamma$, and $\Gamma, A[t/x]$ is an axiom.

Let $\forall x \, A$ be the main formula, with the eigenvariable $y$. The premise lies in $\Gamma, \forall x \, A, A[y/x]$, so $\vdash^{a-1}_{\rho} \Gamma, \forall x \, A, A[y/x]$. Substitute $t$ for $y$. The variable $y$ is not free in $\Gamma, \forall x \, A$, so these formulas do not change, and here the condition is needed. We get $\vdash^{a-1}_{\rho} \Gamma, A[t/x], \forall x \, A$. The induction hypothesis for the context $\Gamma, A[t/x]$ gives $\vdash^{a-1}_{\rho} \Gamma, A[t/x]$. The height does not grow, since the step for $\forall$ is left out, and a substitution does not change the height.

Let another rule be the last one, with a premise in $\Gamma, \forall x \, A, M$. If it is a step for $\forall$, choose its eigenvariable not free in $\Gamma, A[t/x]$, by substitution in the premise. By the induction hypothesis for the context $\Gamma, M$ we have $\vdash^{a-1}_{\rho} \Gamma, M, A[t/x]$. The same rule infers $\Gamma, A[t/x]$ with height at most $a$.
:::

::: solution exr:focl-drinker
Let $S$ be the sentence. From the end up:

| Sequent | Rule that infers it | Height |
| --- | --- | --- |
| $S$ | exists, with $c$ | 6 |
| $S, \ \forall y \, (\neg D(c) \vee D(y))$ | for all, with $a$ | 5 |
| $S, \ \neg D(c) \vee D(a)$ | or, second part | 4 |
| $S, \ D(a)$ | exists, with $a$ | 3 |
| $D(a), \ \forall y \, (\neg D(a) \vee D(y))$ | for all, with $b$ | 2 |
| $D(a), \ \neg D(a) \vee D(b)$ | or, first part | 1 |
| $D(a), \ \neg D(a)$ | axiom | 0 |

The terms are $c$ and the variable $a$, and the height is 6. In words: take any person $c$. If $c$ is not right, then some person $a$ does not drink, and $a$ is right.
:::

::: solution exr:focl-two-needed
Suppose that all steps for $\exists$ use the same term $t$. Their main formula is $S$. Each step for $\forall$ has the main formula $\forall y \, (\neg D(t) \vee D(y))$. Let $y_1, \dots, y_n$ be the eigenvariables. The minor formulas without quantifiers are $\neg D(t) \vee D(y_i)$, and by @lem:focl-instances they are valid together. So the literals $\neg D(t), D(y_1), \dots, D(y_n)$ are valid together, and $y_i = t$ for some $i$ by consequence (c) of @lem:focl-axioms. But $y_i$ is not free in the main formula of its step, and that formula contains $t$. This is a contradiction.
:::

::: solution exr:focl-no-herbrand
Let closed terms $t_1, \dots, t_m$ be given. Take a structure with two elements in which all constants and all values of functions are the first element. Let $D$ hold for the first element only. Each $t_i$ has the first element as value, so $D(t_i)$ is true, and $\forall y \, (D(t_i) \to D(y))$ is false. So the disjunction is false. In @thm:focl-herbrand-general the instances belong to the Herbrand normal form $\exists x \, (D(x) \to D(f(x)))$, for example $D(c) \to D(f(c))$. Such an instance speaks about one answer $f(c)$ of the opponent. The formula $\forall y \, (D(c) \to D(y))$ speaks about all answers at once, and it says more.
:::

::: solution exr:focl-dense-orders
1. The new axiom is $\forall x \, \forall y \, (x < y \to x < b(x, y) \wedge b(x, y) < y)$. It is the Skolem form of the old one. Each model of $T$ becomes a model of the new theory if we choose a value $b(x, y)$ between $x$ and $y$ whenever $x < y$, and any value otherwise. As in the proof of @thm:focl-skolem-conservative it follows that the new theory proves no new sentence without $b$.
2. Take $t_2 = b(c, d)$ and $t_1 = b(c, t_2)$. The instance of the new axiom for $c, d$ and the axiom $c < d$ give $c < t_2$ and $t_2 < d$. The instance for $c, t_2$ gives $c < t_1$ and $t_1 < t_2$. The first two axioms are not needed.
:::

::: solution exr:focl-interpolant
We have $\neg A = \exists x \, (\neg P(x) \vee \neg Q(x))$. The sequents from the end up, with $C$ for each of them:

| Sequent, left part and right part | Rule that infers it | $C$ |
| --- | --- | --- |
| $\neg A \ \mid\ B$ | for all, with $b$ | $\forall z \, P(z)$ |
| $\neg A \ \mid\ P(b) \vee U(b)$ | exists, with $b$ | $\forall z \, P(z)$ |
| $\neg P(b) \vee \neg Q(b) \ \mid\ P(b) \vee U(b)$ | or, on the left | $P(b)$ |
| $\neg P(b) \ \mid\ P(b) \vee U(b)$ | or, on the right | $P(b)$ |
| $\neg P(b) \ \mid\ P(b)$ | axiom | $P(b)$ |

At the step for $\exists$ the variable $b$ is free in $P(b)$ and disappears on the left, so $C$ gets $\forall z$. The interpolant is $\forall z \, P(z)$.
:::

::: solution exr:focl-interpolation-equality
1. Take a structure in which $=$ is read as some relation $E$, and suppose that $E_A$, $A$ and $E_B$ are true. Then $E$ is an equivalence relation, and it respects all relation symbols of $A$ and of $B$. In the structure whose elements are the classes of $E$, with the same relations on classes, $=$ is the true equality. An induction on formulas shows that each formula with these symbols has the same truth value in both structures. So $A$ is true in the second one, $B$ is true there since $A \to B$ is valid with equality, and $B$ is true in the first one.
2. By @thm:focl-interpolation for the language with $=$ as a relation symbol there is a $C$ with $E_A \wedge A \to C$ and $C \to (E_B \to B)$ derivable, and its relation symbols other than $=$ are common to $A$ and $B$. In structures with true equality $E_A$ and $E_B$ are true. So $A \to C$ and $C \to B$ are valid with equality. The sign $=$ can occur in $C$ even if only one of $A$ and $B$ contains it.
:::

::: solution exr:focl-short-three
Assume $A_3(0)$, $A_2(0)$, $A_1(0)$ and $A_0(0)$. From $A_3(0)$ at the point $0$ and $A_2(0)$ we get $z_3$ with $A_2(z_3)$ and $R(0, 0, z_3)$. From $A_2(z_3)$ at $0$ and $A_1(0)$ we get $z_2$ with $A_1(z_2)$ and $R(0, z_3, z_2)$. From $A_1(z_2)$ at $0$ and $A_0(0)$ we get $z_1$ with $A_0(z_1)$ and $R(0, z_2, z_1)$. From $A_0(z_1)$ at $0$ we get $z_0$ with $R(0, z_1, z_0)$. This is $C_3$.

The heights are $p_0 = 12$, $p_1 = 21$, $p_2 = 27$. So $e_0 = 3$, $e_1 = 17$, $e_2 = 26$, $e_3 = 32$. Further $d_0 = 2 \cdot 3 + 3 = 9$, $d_1 = \max(3, 12) + 2 = 14$, $d_2 = \max(17, 17) + 2 = 19$ and $d_3 = \max(26, 22) + 2 = 28$. The cut gives $\max(32, 28) + 1 = 33$.
:::

::: solution exr:focl-fewest
The numbers are 1, 2, 3, 4 and 1.

1. The instance for $a$ is $P(a) \to P(a)$.
2. The terms $a$ and $f(a)$ are enough: if $P(f(a)) \to P(a)$ is false, then $P(f(a))$ is true, and $P(f(f(a))) \to P(f(a))$ is true. One term $t$ is not enough, since $P$ can hold for $f(t)$ and fail for $t$.
3. The terms $a$, $b$ and $d$ are all needed. If the instance for $a$ is missing, let $P$ hold for all elements except $a$. Then the other instances are false.
4. If all instances for $a, f(a), f(f(a)), f(f(f(a)))$ are false, then $P(a)$ is true, and $P$ goes from each of these terms to the next, so $P(f(f(f(f(a)))))$ is true, a contradiction. If one of the four is missing, let $P$ hold up to this term and fail after it.
5. The instance for $a$ is valid. If $f^3(a) = a$ and $f^5(a) = a$, then $a = f^6(a) = f(f^5(a)) = f(a)$. Here $f^n$ means that $f$ is applied $n$ times. The program finds this by @lem:focl-axioms.
:::

::: solution exr:focl-lean-reduction
The file below was checked with Lean 4 and Mathlib, and it has no `sorry`. The predicate `D` has the height as a number that need not be exact. So `D.higher` replaces the words "at most". The theorem `reduceConj` is the case $\rho > 0$ of our proof. For a literal the proof is shorter than in the text, since without equality an axiom is a pair $L, \neg L$. Then one of the two derivations contains the end already.

```lean
import Mathlib.Data.Set.Insert

/-- Formulas: a literal is an atom with a sign, and negation is an operation. -/
inductive Form where
  | lit : Bool → Nat → Form
  | conj : Form → Form → Form
  | disj : Form → Form → Form

namespace Form

def neg : Form → Form
  | lit b n => lit (!b) n
  | conj a b => disj a.neg b.neg
  | disj a b => conj a.neg b.neg

def rk : Form → Nat
  | lit _ _ => 0
  | conj a b => max a.rk b.rk + 1
  | disj a b => max a.rk b.rk + 1

theorem neg_neg (a : Form) : a.neg.neg = a := by
  induction a <;> simp_all [neg]

theorem rk_neg (a : Form) : a.neg.rk = a.rk := by
  induction a <;> simp_all [neg, rk]

/-- `D r h G`: the set `G` has a derivation of height at most `h` whose cut formulas have a rank below `r`. -/
inductive D (r : Nat) : Nat → Set Form → Prop
  | ax {h G n} : lit true n ∈ G → lit false n ∈ G → D r h G
  | conj {h G a b} : conj a b ∈ G → D r h (insert a G) → D r h (insert b G) → D r (h + 1) G
  | inl {h G a b} : disj a b ∈ G → D r h (insert a G) → D r (h + 1) G
  | inr {h G a b} : disj a b ∈ G → D r h (insert b G) → D r (h + 1) G
  | cut {h G c} : c.rk < r → D r h (insert c G) → D r h (insert c.neg G) → D r (h + 1) G

variable {r h p q : Nat} {G H : Set Form} {a b c f x : Form}

theorem D.higher (d : D r h G) (g : h ≤ q) : D r q G := by
  induction d generalizing q with
  | ax m n => exact .ax m n
  | conj m _ _ i j => cases q with
    | zero => omega
    | succ q => exact .conj m (i (by omega)) (j (by omega))
  | inl m _ i => cases q with
    | zero => omega
    | succ q => exact .inl m (i (by omega))
  | inr m _ i => cases q with
    | zero => omega
    | succ q => exact .inr m (i (by omega))
  | cut l _ _ i j => cases q with
    | zero => omega
    | succ q => exact .cut l (i (by omega)) (j (by omega))

theorem D.weaken (d : D r h G) (s : G ⊆ H) : D r h H := by
  induction d generalizing H with
  | ax m n => exact .ax (s m) (s n)
  | conj m _ _ i j => exact .conj (s m) (i (Set.insert_subset_insert s)) (j (Set.insert_subset_insert s))
  | inl m _ i => exact .inl (s m) (i (Set.insert_subset_insert s))
  | inr m _ i => exact .inr (s m) (i (Set.insert_subset_insert s))
  | cut l _ _ i j => exact .cut l (i (Set.insert_subset_insert s)) (j (Set.insert_subset_insert s))

theorem up (s : G ⊆ insert f H) : insert x G ⊆ insert f (insert x H) := by
  rw [Set.insert_comm]
  exact Set.insert_subset_insert s

/-- Inversion: `conj a b` can go if one of its parts is in the set. -/
theorem D.invert (d : D r h G) (s : G ⊆ insert (.conj a b) H) (m : a ∈ H ∨ b ∈ H) : D r h H := by
  induction d generalizing H with
  | ax n k => exact .ax ((s n).resolve_left nofun) ((s k).resolve_left nofun)
  | conj n _ _ i j =>
    rcases s n with e | n
    · cases e
      rcases m with m | m
      · exact (i (Set.insert_subset (.inr m) s) (.inl m)).higher (by omega)
      · exact (j (Set.insert_subset (.inr m) s) (.inr m)).higher (by omega)
    · exact .conj n (i (up s) (m.imp .inr .inr)) (j (up s) (m.imp .inr .inr))
  | inl n _ i => exact .inl ((s n).resolve_left nofun) (i (up s) (m.imp .inr .inr))
  | inr n _ i => exact .inr ((s n).resolve_left nofun) (i (up s) (m.imp .inr .inr))
  | cut l _ _ i j => exact .cut l (i (up s) (m.imp .inr .inr)) (j (up s) (m.imp .inr .inr))

/-- The case of a literal. We go up in the first derivation. -/
theorem reduceLit {t : Bool} {n : Nat} (d : D r p G) (s : G ⊆ insert (lit t n) H)
    (e : D r q (insert (lit (!t) n) H)) : D r (p + q) H := by
  induction d generalizing H with
  | @ax h G k m m' =>
    rcases s m with u | u
    · cases u
      have v := (s m').resolve_left nofun
      exact (e.weaken (Set.insert_subset v subset_rfl)).higher (by omega)
    · rcases s m' with v | v
      · cases v
        exact (e.weaken (Set.insert_subset u subset_rfl)).higher (by omega)
      · exact .ax u v
  | conj m _ _ i j =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.conj ((s m).resolve_left nofun) (i (up s) (w _)) (j (up s) (w _))).higher (by omega)
  | inl m _ i =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.inl ((s m).resolve_left nofun) (i (up s) (w _))).higher (by omega)
  | inr m _ i =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.inr ((s m).resolve_left nofun) (i (up s) (w _))).higher (by omega)
  | cut l _ _ i j =>
    have w := fun x => e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
    exact (D.cut l (i (up s) (w _)) (j (up s) (w _))).higher (by omega)

/-- The case of a conjunction. We go up in the derivation with the disjunction. -/
theorem reduceConj (l : (conj a b).rk ≤ r) (d : D r q G) (s : G ⊆ insert (disj a.neg b.neg) H)
    (e : D r p (insert (conj a b) H)) : D r (p + q) H := by
  have w {H : Set Form} (e : D r p (insert (conj a b) H)) (x : Form) :=
    e.weaken (Set.insert_subset_insert (Set.subset_insert x H))
  simp only [rk] at l
  induction d generalizing H with
  | ax m n => exact .ax ((s m).resolve_left nofun) ((s n).resolve_left nofun)
  | conj m _ _ i j => exact .conj ((s m).resolve_left nofun) (i (up s) (w e _)) (j (up s) (w e _))
  | inl m _ i =>
    rcases s m with u | u
    · cases u
      have k := (w e a).invert subset_rfl (.inl (.inl rfl))
      exact .cut (c := a) (by omega) (k.higher (Nat.le_add_right ..)) (i (up s) (w e _))
    · exact .inl u (i (up s) (w e _))
  | inr m _ i =>
    rcases s m with u | u
    · cases u
      have k := (w e b).invert subset_rfl (.inr (.inl rfl))
      exact .cut (c := b) (by omega) (k.higher (Nat.le_add_right ..)) (i (up s) (w e _))
    · exact .inr u (i (up s) (w e _))
  | cut l' _ _ i j => exact .cut l' (i (up s) (w e _)) (j (up s) (w e _))

/-- The reduction lemma. -/
theorem reduction (l : c.rk = r) (d : D r p (insert c G)) (e : D r q (insert c.neg G)) : D r (p + q) G := by
  cases c with
  | lit t n => exact reduceLit d subset_rfl e
  | conj a b => exact reduceConj l.le e subset_rfl d
  | disj a b =>
    rw [Nat.add_comm]
    refine reduceConj (a := a.neg) (b := b.neg) ?_ d ?_ e
    · simpa [rk, rk_neg] using l.le
    · rw [neg_neg, neg_neg]

end Form
```
:::

::: solution exr:focl-beth
The formula
$$ (A(P) \wedge P(\vec x)) \to (A(P') \to P'(\vec x)) $$
is valid, where $\vec x$ are free variables. The left side does not contain $P'$, and the right side does not contain $P$. By @cor:focl-complete the implication is derivable. @thm:focl-interpolation gives a formula $C$ without $P$ and $P'$, whose free variables are among $\vec x$, such that $A(P) \wedge P(\vec x) \to C$ and $C \to (A(P') \to P'(\vec x))$ are derivable. Write $P$ for $P'$ in the second one. Then $A(P) \wedge C \to P(\vec x)$ is derivable. Together, $A(P) \to (P(\vec x) \leftrightarrow C)$ is valid, and since $\vec x$ is not free in $A(P)$, we may put $\forall \vec x$ in front of the right side.
:::

::: solution exr:focl-complete
1. List all terms, $t_0, t_1, \dots$, over the function symbols of $\Gamma$ and infinitely many variables. The search works in rounds. In round $n$ take each leaf that is not an axiom, and treat the formulas of its sequent one after the other. For $A \vee B$ add $A$ and $B$ by two steps. For $A \wedge B$ make two branches, one with $A$ and one with $B$. For $\forall x \, A$ add $A[y/x]$ with a variable that is not free in the sequent. For $\exists x \, A$ add $A[t_0/x], \dots, A[t_n/x]$. All formulas are kept. If all leaves are axioms after some round, the tree is a derivation without cuts.
2. Suppose that this never happens. If $\Gamma$ has only literals, then no step applies. $\Gamma$ is not an axiom, so it is not valid by the definition of an axiom. Otherwise $\Gamma$ has a formula that is not a literal. All formulas are kept, so each round puts new steps above each leaf that is not an axiom, and the tree is infinite. Each sequent has at most two sequents above it. Name a sequent by a string of digits, one for each step below it: 0 or 1 for the two premises of a step for $\wedge$, and 0 for the premise of each other step. This is an infinite tree of binary strings, and by @thm:psc-konig it has an infinite branch.
3. Let $B$ be the set of all formulas on the branch. No sequent of the branch is an axiom, and since the sequents grow, $B$ contains no $\top$ and no pair $L, \neg L$. Take the terms as universe, let each function symbol act on terms as it is written, and let $P(\vec t\,)$ be true exactly if $\neg P(\vec t\,)$ is in $B$. Each variable has itself as value. We show by induction on the rank that each formula in $B$ is false. For literals this is the choice of $P$. If $A \vee C$ is in $B$, then $A$ and $C$ are, and both are false. If $A \wedge C$ is in $B$, one of $A$ and $C$ is. If $\forall x \, A$ is in $B$, then $A[y/x]$ is for some $y$, and it is false. If $\exists x \, A$ is in $B$, then it is treated in each later round, so $A[t/x]$ is in $B$ for all terms $t$, and all are false. Since $\Gamma \subseteq B$, all formulas of $\Gamma$ are false for this structure and assignment, and $\Gamma$ is not valid.
:::

::: solution exr:focl-permute
1. The three sequents are, from the top, $\Gamma, A[t/x], B[u/y]$, then $\Gamma, \exists x \, A, B[u/y]$, and $\Gamma, \exists x \, A, \exists y \, B$. From the first one infer $\Gamma, A[t/x], \exists y \, B$ with the term $u$, and then $\Gamma, \exists x \, A, \exists y \, B$ with the term $t$. The rule for $\exists$ has no condition. If a main formula was kept, it stays in the context.
2. Take $\forall x \, P(x), \ \exists x \, \neg P(x)$. From the axiom $P(a), \neg P(a)$ the step for $\exists$ gives $P(a), \exists x \, \neg P(x)$, and the step for $\forall$ gives the end. In the other order the step for $\forall$ would infer $\forall x \, P(x), \neg P(a)$ from the axiom, but $a$ is free in $\neg P(a)$.
3. The steps cannot be done in each order that one likes. The proof keeps the order of the given derivation: a step comes before all steps below it.
:::

::: solution exr:focl-monadic
1. We use induction on the formula. Only the quantifiers need work, and since $\forall$ is $\neg \exists \neg$, we treat $\exists x \, N$. By the induction hypothesis $N$ is built by $\wedge$ and $\vee$ from formulas without quantifiers and sentences of the two kinds. Write $N$ as a disjunction of conjunctions of literals and such sentences. Then $\exists x \, N$ is the disjunction of the formulas $\exists x \, K$ for these conjunctions $K$. Parts of $K$ without the variable $x$ go out of the scope of $\exists x$. The rest is a conjunction $M$ of literals $P(x)$ and $\neg P(x)$, and $\exists x \, M$ is a sentence as required. If nothing is left, the quantifier can go.
2. A monadic sentence is equivalent to a combination of sentences $\forall x \, M$ and $\exists x \, M$ by $\wedge$ and $\vee$; the parts without quantifiers have no variables, so they are $\top$ or $\bot$. Give each quantifier a variable of its own. No quantifier stands in the scope of another one. So the quantifiers can go to the front in each order, and we take all $\forall$ first.
3. The variables $y_j$ have no quantifier $\exists$ before them, so the Herbrand functions are constants $a_1, \dots, a_m$. The form is $\exists \vec x \, M(a_1, \dots, a_m, \vec x)$. If $m = 0$, add one constant. There are $\max(m, 1)$ closed terms and no more, since there are no function symbols with arguments.
4. Compute the form. Take all instances of $M$ for the finitely many tuples of closed terms, and test by @lem:focl-quantifier-free whether they are valid together. By @thm:focl-herbrand-general the sentence is valid if and only if they are.
:::
