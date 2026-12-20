---
title: Solutions
---

## Check yourself

::: answer chk:univ-why
1. $* \to *$ has the type $\square$, by the rule $(\square, \square)$. $\Pi A{:}*.\,A$ has the type $*$, by the rule $(\square, *)$. $\square \to *$ has no type, since $\square$ has no type in the calculus of constructions.
2. `Type : Type 1`, so `Type → Type` lives in `Sort (imax 2 2)`, which is `Type 1`.
:::

::: answer chk:univ-hierarchy
1. `Bool : Type`, so `ULift.{3} Bool : Type (max 0 3)`, which is `Type 3`.
2. A type in `Type`: `PLift : Sort u → Type u`, and with `u = 0` the result is `Type 0`. Lean prints `PLift (1 = 1) : Type`.
:::

::: answer chk:univ-levels
1. $\mathrm{imax}\,3\,0 = 0$, $\mathrm{imax}\,0\,3 = 3$, and $\mathrm{imax}\,u\,(v + 1) \equiv \max\,u\,(v + 1)$, since $v + 1 \ge 1$ for every value of $v$.
2. Both hold. $\max\,u\,u = u$ for each value. For $\mathrm{imax}\,u\,u$, the value is 0 when $u = 0$ and $\max\,u\,u = u$ when $u \ge 1$. `univ -leq` confirms both directions in each case.
:::

::: answer chk:univ-prop
1. In `Prop`. `Nonempty α : Prop`, so the Π-type lives in `Sort (imax 5 0)`, which is `Prop`, though `Type 3 : Type 4`. Lean prints `∀ (α : Type 3), Nonempty α : Prop`.
2. `def PExists {α : Sort u} (p : α → Prop) : Prop := ∀ c : Prop, (∀ x, p x → c) → c`.
:::

::: answer chk:univ-girard-paradox
1. $* : *$ and the rule $(*, *)$ give $\Pi q{:}*.\,q : *$. A term $t$ of this type gives $t\,A : A$ for each $A : *$, by the application rule.
2. The rule $(\triangle, \square)$. The type $U = \Pi X{:}\square.\,\dots$ quantifies over all kinds, and so needs it.
:::

::: answer chk:univ-irrelevance
1. No. Its constructor `Nonempty.intro (val : α)` has the argument `val`, which is data and not an index, so `Nonempty.rec` has a motive into `Prop`. No term of Lean reads a term of `α` out of a proof of `Nonempty α`, and `Classical.choice` must be an axiom.
2. They are definitionally equal: `⟨4, h₄⟩` and `⟨5, h₅⟩` are two proofs of one proposition, so `f ⟨4, h₄⟩ ≡ f ⟨5, h₅⟩`, and `rfl` proves the equation.
:::

::: answer chk:univ-sizes
1. One. The type is a proposition, and it has a proof `fun _ h => h`, so its set is $\{\emptyset\}$.
2. `Type 0` holds `ℕ`, whose set $\omega$ is infinite. Each member of $V_\omega$ is finite, so $\omega \notin V_\omega$.
:::

## Solutions

::: solution exr:univ-nat-prop
`ℕ : Sort 1` and `Prop : Sort 1`, so `ℕ → Prop` lives in `Sort (imax 1 1) = Sort 1`, which is `Type`. Then `ℕ → ℕ → Prop` is `ℕ → (ℕ → Prop)`, with both parts in `Sort 1`, so it is in `Type` too. Lean prints `ℕ → Prop : Type`. A predicate on `ℕ` is data, not a proposition, since the codomain `Prop` is a type and not a proposition.
:::

::: solution exr:univ-poly-id
In the context `α : Type`, the type `α → α` lives in `Sort (imax 1 1) = Sort 1`. The domain `Type` lives in `Sort 2`, so `∀ α : Type, α → α` lives in `Sort (imax 2 1) = Sort 2`, which is `Type 1`. With `α : Sort u`, the type `α → α` lives in `Sort (imax u u)`, and the domain `Sort u` in `Sort (u + 1)`. So the whole type lives in $\mathrm{imax}\,(u + 1)\,(\mathrm{imax}\,u\,u)$. By @prop:univ-imax-prop, $\mathrm{imax}\,u\,u \equiv u$, so the level is $\mathrm{imax}\,(u + 1)\,u$, and Lean prints `Sort (imax (u + 1) u)`. It is 0 when $u = 0$ and $u + 1$ otherwise.
:::

::: solution exr:univ-imax-1-0
$\mathrm{imax}\,1\,0 = 0$, since the second argument is 0. The type `∀ n : ℕ, n = n` has its domain in `Sort 1` and its codomain in `Prop`, so it lives in `Prop`. $\mathrm{imax}\,0\,1 = \max\,0\,1 = 1$. The type `1 = 1 → ℕ`, the functions from proofs of `1 = 1` to numbers, lives in `Type`, and Lean prints `1 = 1 → ℕ : Type`. Lean also proves `Sort (imax 1 0) = Prop` and `Sort (imax 0 1) = Type` by `rfl`.
:::

::: solution exr:univ-constraint-fails
1. It fails. In the case $u \ge 1$ the right side is $u + 1 \ge 2$, but in the case $u = 0$ it is 1. `univ` prints `u≥1: 2 ≤ u+1 yes` and `u=0: 2 ≤ 1 no`.
2. It holds. The second argument $v + 1$ is at least 1 for every value, so the right side is $\max\,u\,(v + 1)$ in each case, and `univ` answers `true`.
3. It fails. In the case $u \ge 1$, $v = 0$, $w \ge 1$, the left side is $\mathrm{imax}\,u\,w = \max\,u\,w$, and the right side is $\mathrm{imax}\,0\,w = w$. `univ` prints `u≥1 v=0 w≥1: max(u, w) ≤ w no`. At $u = 2$, $v = 0$, $w = 1$ the values are 2 and 1.
:::

::: solution exr:univ-ulift
`Bool : Type`, so `ULift.{2} Bool : Type (max 0 2)`, which is `Type 2`. `Type 1 : Type 2`, so `ULift.{0} (Type 1) : Type (max 2 0)`, which is `Type 2`. `2 + 2 = 4 : Prop`, so `PLift (2 + 2 = 4) : Type`. Lean prints these three universes. The maps are `toU b := ULift.up b` and `ofU x := x.down`. Then `ofU (toU b) ≡ b` by the ι-rule of the projection, and `toU (ofU x) ≡ x` by the η-rule of structures, as in @prop:univ-ulift. Lean accepts both by `rfl`.
:::

::: solution exr:univ-or-large
The proof of @thm:univ-no-large-or uses two proofs of one proposition built by different constructors, `Or.inl trivial` and `Or.inr trivial` of `True ∨ True`. Irrelevance makes them equal, and the ι-rules send them to different values. A proof of `Ev 4` built by constructors has no such choice. The constructor `zero` gives only `Ev 0`, so a proof of `Ev 4` is `add_two 2 h`. Then `h : Ev 2` is `add_two 0 h'`, and `h' : Ev 0` is `zero`. So `Ev 4` has one proof built by constructors, `add_two 2 (add_two 0 zero)`, and the argument does not apply. Lean still gives `Ev.rec` the motive `(a : ℕ) → Ev a → Prop`, since @def:univ-subsingleton-elim counts the constructors, and `Ev` has two.
:::

::: solution exr:univ-subsingleton-test
1. Prop only. The argument `p` has the type `Prop`, which is a type and not a proposition, so `p` is data, and `Box` has no index. With large elimination, a proof of `Box` would give back a proposition.
2. Every sort. The argument `h : a` is a proof.
3. Every sort. The argument `x` is the index of the result `Pt α x`.
4. Prop only. The argument `y` is data, and the only index of the result is `x`.

Lean gives `Box.rec` and `Sq.rec` motives into `Prop`, and `Wrap.rec` and `Pt.rec` motives into `Sort u_1`. `LargeElim` gives the same answers.
:::

::: solution exr:univ-pand
`def POr (a b : Prop) : Prop := ∀ c : Prop, (a → c) → (b → c) → c`. It is a proposition by @prop:univ-prop-impredicative. From `h : POr a b`, the term `h (a ∨ b) Or.inl Or.inr` proves `a ∨ b`. Conversely, from `h : a ∨ b`, the term `fun c f g => h.elim f g` proves `POr a b`. Lean accepts both. No proof of `POr a b` computes a `Bool`. The quantifier ranges over `c : Prop`, and `Bool` is not a proposition. Also, `POr a b` is a proposition, so each function from it to `Bool` is constant by @prop:univ-exists-truncated, whose proof applies to each proposition.
:::

::: solution exr:univ-compute-levels
For `Arr`, the body `α → β` lives in `Sort (imax (w + 1) (z + 1))`, and the declared type is `Sort (max w z + 1)`, which is $\max\,(w + 1)\,(z + 1)$. `univ -leq "imax (w+1) (z+1)" -than "max (w+1) (z+1)"` succeeds in all four cases, and so does the other direction. For `Fam`, the body `Type w → Type w` lives in `Sort (imax (w + 2) (w + 2))`, and the declared type is `Sort (w + 2)`; both directions succeed. For `Pred`, the body `α → Prop` lives in `Sort (imax w 1)`, and the declared type `Type` is `Sort 1`. The direction $1 \le \mathrm{imax}\,w\,1$ holds, but `univ -leq "imax w 1" -than "1"` prints `w≥1: w ≤ 1 no`, and at $w = 2$ the value is 2. Lean accepts `Arr` and `Fam`, and rejects `Pred` with the message that `α → Prop` has the type `Sort (max 1 w)` where `Type` is expected. The declaration with the result `Sort (max 1 w)` is accepted.
:::

::: solution exr:univ-compute-hurkens
The term has 2553 nodes at the start. Every 1000 steps the sizes are 19175, 26083, 31383, 36695, 40151, 43847, 47311, 50503, 52583, 58331, 57883, 61883, 66203, 67035, 68507, 71415, 73371, 76763, 75715 and 79239, and the run ends with `no normal form within 20000 steps`. The size does not increase at each report: it falls from 58331 to 57883 and from 76763 to 75715. In λC the program reports that `Π(X : *). (((X → *) → *) → X) → (X → *) → *` does not fit `*`. This is $U$, a kind of λC, and in $\sigma = \lambda s{:}U.\,s\,U\,\tau$ the term $s$ takes a type of `*` as its first argument, so it cannot take $U$.
:::

::: solution exr:univ-lean-prop
Lean accepts the example by `rfl`, since both sides are the same term. Here `Eq` takes its two sides in the type `Prop : Type`, so the equation is between two propositions, which are terms of `Prop`. The type `∀ α : Type, α → α` quantifies over `Type`, and `Type : Type 1`, so it lives in `Sort (imax 2 1)`, which is `Type 1`. Lean prints `(α : Type) → α → α : Type 1`. If it were in `Type`, then `Type` would hold a type that quantifies over all of `Type`, which the rule of @def:univ-imax forbids for every universe other than `Prop`.
:::

::: solution exr:univ-lean-lift
`example (α : Type) : Type 1 := ULift.{1} α` is accepted, since `ULift.{1} α : Type (max 0 1)`. The two proofs are `fun _ h₁ h₂ => proof_irrel h₁ h₂` and `fun _ _ _ => rfl`. The second uses definitional proof irrelevance, as in @prop:univ-irrelevance. Lean accepts all three.
:::

::: solution exr:univ-imax-prop-proof
The proof is as in the text. If $b = 0$, then $\mathrm{imax}\,a\,b = 0 \le \max\,a\,b$. If $b \ge 1$, then $\mathrm{imax}\,a\,b = \max\,a\,b \ge 1$. So $\mathrm{imax}\,a\,b = 0$ exactly when $b = 0$, and both parts hold. For associativity, take $a = 2$, $b = 0$ and $c = 1$. Then $\mathrm{imax}\,2\,(\mathrm{imax}\,0\,1) = \mathrm{imax}\,2\,1 = 2$, but $\mathrm{imax}\,(\mathrm{imax}\,2\,0)\,1 = \mathrm{imax}\,0\,1 = 1$. For the last identity, if $b = c = 0$, both sides are 0. If $b \ge 1$ and $c \ge 1$, both sides are $\max\,a\,b\,c$. If $b \ge 1$ and $c = 0$, the left side is $\max\,a\,b$, and the right side is $\max\,(\max\,a\,b)\,0 = \max\,a\,b$. The case $b = 0$, $c \ge 1$ is the same.
:::

::: solution exr:univ-level-decidable-proof
Fix a case $Z$ and a valuation $\rho$ of the case, with $\rho(u) = 0$ for $u \in Z$ and $\rho(u) \ge 1$ otherwise. We show by induction on $l$ that the form $F(l)$ of step 2 has the value $[\![l]\!]_\rho$. For $0$ the form is $0$. For a variable of $Z$ it is $0$, which is its value. For a variable $u$ outside $Z$ it is $u + 0$. For $l + 1$, adding 1 to each part and to the constant adds 1 to the maximum. For $\max\,l\,m$, the parts of both forms are kept, the larger offset for each variable and the larger constant, which gives the maximum of the two values. For $\mathrm{imax}\,l\,m$: if $F(m)$ is $0$, then $[\![m]\!]_\rho = 0$ and the value is 0. Otherwise $F(m)$ has a constant $c \ge 1$ or a part $u + k$ with $\rho(u) \ge 1$, so $[\![m]\!]_\rho \ge 1$, and the value is $\max$ of the two values. Dropping $c$ keeps the value when a part $u + k$ has $k + 1 \ge c$, since $\rho(u) + k \ge k + 1 \ge c$.

If step 3 succeeds in a case, each part of $F(l)$ is at most a part of $F(m)$ at each $\rho$ of the case: $u + k \le u + k'$, and $c \le d$ or $c \le k' + 1 \le \rho(v) + k'$. So $[\![l]\!]_\rho \le [\![m]\!]_\rho$. If step 3 fails because of a part $u + k$, let $K$ bound the constant and the offsets of $F(m)$. Put $\rho(u) = N$ with $N > K + 1$, the other variables outside $Z$ at 1, and those of $Z$ at 0. Then $[\![l]\!]_\rho \ge N + k$, but each part of $F(m)$ is at most $K + 1 < N$ or $N + k'$ with $k' < k$. If step 3 fails because of $c$, put every variable outside $Z$ at 1. Then $[\![l]\!]_\rho \ge c$, but $F(m)$ has the value $\max\,(d, k'_1 + 1, \dots) < c$. So $l \le m$ holds exactly when step 3 succeeds in each of the $2^n$ cases, and $l \equiv m$ is two such checks.
:::

::: solution exr:univ-subsingleton-proof
The proof is that of @thm:univ-subsingleton. Write $c : \Pi \vec{x}.\,T\,\vec{p}\,\vec{\imath}(\vec{x})$, and let $c\,\vec{a}$ and $c\,\vec{b}$ have one type. By induction on $k$, $a_j \equiv b_j$ for $j < k$, so the $k$-th arguments have the same type. If it is a proposition, $a_k \equiv b_k$ by irrelevance. Else the $k$-th argument is an index $\imath_j$ of the result, and the two types $T\,\vec{p}\,\vec{\imath}(\vec{a})$ and $T\,\vec{p}\,\vec{\imath}(\vec{b})$ are equal, so $a_k \equiv b_k$. The ι-reducts are built from the same pieces, so they are equal. For the transport, `h ▸ x` is `Eq.rec` with the motive `fun b _ => C b`, the value `x` and the proof `h`. Since `h : a = a` and `Eq.refl a : a = a`, irrelevance gives `h ≡ Eq.refl a`. The ι-rule of `Eq` reduces `Eq.rec x (Eq.refl a)` to `x`. The two rules are definitional proof irrelevance and the ι-rule. Lean accepts `(h ▸ x : C a) = x := rfl`.
:::

::: solution exr:univ-hurkens-steps
Unfold $\sigma$ and $\tau$. Then $\sigma\,(\tau\,t) \to \tau\,t\,U\,\tau$, and the three arguments $t$, $U$ and $\tau$ of $\tau$ go in one β-step each, which gives $\lambda p{:}\mathcal{P}U.\,t\,(\lambda x{:}U.\,p\,(\tau\,(x\,U\,\tau)))$. The term $x\,U\,\tau$ is the reduct of $\sigma\,x$, so @eq:univ-sigma-tau holds up to β.

In $\ell_1$, $p : \mathcal{P}U$ and $h_1 : \Pi x{:}U.\,\sigma\,x\,p \to p\,x$. Then $h_1\,\Omega : \sigma\,\Omega\,p \to p\,\Omega$. With $t_0 = \lambda p{:}\mathcal{P}U.\,\Pi x{:}U.\,(\sigma\,x\,p \to p\,x)$, we have $\Omega = \tau\,t_0$, and $\sigma\,\Omega\,p =_\beta t_0\,p' =_\beta \Pi x{:}U.\,\sigma\,x\,p' \to p'\,x$. Next, $h_1\,(\tau\,(\sigma\,x)) : \sigma\,(\tau\,(\sigma\,x))\,p \to p\,(\tau\,(\sigma\,x))$, which is β-equal to $\sigma\,x\,p' \to p'\,x$. So $\lambda x{:}U.\,h_1\,(\tau\,(\sigma\,x))$ has the type $\sigma\,\Omega\,p$ by conversion, and $\ell_1\,p\,h_1 : p\,\Omega$.

The rule $(\triangle, \square)$ types $U$: $X : \square$ with $\square : \triangle$, and the body $(\mathcal{P}\mathcal{P}X \to X) \to \mathcal{P}\mathcal{P}X$ is a kind by the rule $(\square, \square)$. The type $\mathcal{P}\mathcal{P}U \to U$ is a Π-type from a kind to a kind, so the rule $(\square, \square)$ types it.
:::

::: solution exr:univ-girard1972
The thesis follows the paradox of Burali-Forti (@thm:wo-burali-forti). It forms in system U the type of all well-founded orders, ordered by size, and shows that this order is itself well founded, so it is an order of the type and smaller than itself. The rule $(\triangle, *)$ forms propositions that quantify over all kinds. The term of Hurkens has no such proposition. Its only quantifier with the domain $\square$ is in $U = \Pi X{:}\square.\,\dots$, whose body is a kind, so it uses the rule $(\triangle, \square)$. Its propositions quantify over points and classes of $U$, by the rules $(\square, *)$ and $(*, *)$. So λU⁻ is enough.
:::

::: solution exr:univ-hurkens1995
In the notation of sets, the equation is $\sigma(\tau(t)) = \{p \mid \{y \mid \tau(\sigma(y)) \in p\} \in t\}$ for each $t$ in $\mathcal{P}\mathcal{P}U$: a class $p$ lies in $\sigma(\tau(t))$ when the class of points $y$ with $\tau(\sigma(y)) \in p$ lies in $t$. In the terms of @eq:univ-hurkens-defs, membership is application, and the class $\{y \mid \tau(\sigma(y)) \in p\}$ is $p' = \lambda y{:}U.\,p\,(\tau\,(\sigma\,y))$. So the equation says $\sigma\,(\tau\,t)\,p =_\beta t\,p'$, which is @eq:univ-sigma-tau, checked in @exr:univ-hurkens-steps. The point that is proved and refuted to be well founded is $\Omega$.
:::
