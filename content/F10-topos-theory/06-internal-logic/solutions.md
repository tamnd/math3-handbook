---
title: Solutions
---

## Check yourself

::: answer chk:intl-opening
1. The formula holds where $f$ is zero near the point or not zero. Here $\operatorname{int} Z(f) = (-\infty, 0)$ and $\{ f \neq 0 \} = (0, \infty)$, so the largest open set is $\mathbb{R} \setminus \{ 0 \}$.
2. By rule 4, $\neg (x = 0)$ holds at $W$ when $W$ meets no nonempty open set on which $f = 0$, that is, when $W \cap \operatorname{int} Z(f) = \varnothing$. So $\neg \neg (x = 0)$ holds at $U$ when $\operatorname{int} Z(f)$ meets each nonempty open $W \subseteq U$, that is, when it is dense in $U$. As $Z(f)$ is closed, this gives $Z(f) \supseteq U$, so $f = 0$ on $U$. The converse is clear.
3. For the $f$ whose zero set has empty interior.
:::

::: answer chk:intl-language
1. $\exists_\pi R$ is the set of the $a$ with some $b \geq a$, which is $\{ 1, 2, 3 \}$. $\forall_\pi R$ is the set of the $a$ with $a \leq b$ for all $b$, which is $\{ 1 \}$.
2. The formula means the equalizer of $\pi_1$ with itself, and that is all of $[\![ \vec{x} ]\!]$.
3. $\forall_f$ is a right adjoint of $f^{-1}$, and right adjoints keep meets (@thm:adj-preserves-limits). The left adjoint $\exists_f$ keeps joins.
:::

::: answer chk:intl-kripke-joyal
1. The sentence is valid when $1 \Vdash \exists x \, \top$. By part 7 this means an epi $e \colon V \twoheadrightarrow 1$ and an arrow $b \colon V \to X$. If $X \to 1$ is an epi, take $V = X$ and $b = 1_X$. Conversely, $e = {!_X} \, b$, and a composite that is an epi has an epi as its second factor, so $X \to 1$ is an epi.
2. At $u$ only. At $u$, $P$ holds, so $\neg \neg P$ holds. At $v$ and at $r$, the stage $v$ sees no stage at which $P$ holds, so $\neg P$ holds at $v$, and $\neg \neg P$ fails at $v$ and at $r$.
3. By parts 1 and 3 of @cor:intl-site-forcing, $\neg \phi$ holds at an open $W$ exactly when each open $W' \subseteq W$ with $W' \subseteq A$ is empty, that is, when $W \cap A = \varnothing$. The largest such $W$ is $\operatorname{int}(X \setminus A)$.
:::

::: answer chk:intl-sequents
1. Rule 6 gives $\forall y \, \phi \vdash_y \phi$ and $\phi \vdash_y \exists y \, \phi$, so $\forall y \, \phi \vdash_y \exists y \, \phi$. By rules 3 and 5, $\top \vdash_y \forall y \, \phi \Rightarrow \exists y \, \phi$. The right side has no free $y$, so rule 6 gives $\exists y \, \top \vdash \forall y \, \phi \Rightarrow \exists y \, \phi$, and rule 5 gives the claim.
2. From $\psi \wedge \phi \vdash_{\vec{x}, y} \exists y \, (\phi \wedge \psi)$, rule 5 gives $\psi \vdash_{\vec{x}, y} \phi \Rightarrow \exists y \, (\phi \wedge \psi)$. Here $y$ is not free on the right, so rule 6 gives $\exists y \, \psi \vdash_{\vec{x}} \phi \Rightarrow \exists y \, (\phi \wedge \psi)$, and rule 5 ends the proof.
3. Rule 6 gives $y = x \vdash_{x, y} \exists y \, (y = x)$. Substitute the term $x$ for $y$: $x = x \vdash_x \exists y \, (y = x)$. Cut with $\top \vdash_x x = x$. The witness is the variable $x$ of the context, so no element of $B$ is needed.
:::

::: answer chk:intl-soundness
1. From $\phi \wedge \neg \phi \vdash \bot$ we get $\phi \vdash \neg \neg \phi$. So $\neg \neg \neg \phi \wedge \phi \vdash \neg \neg \neg \phi \wedge \neg \neg \phi \vdash \bot$, and rule 5 gives $\neg \neg \neg \phi \vdash \neg \phi$. By stages: let $U \Vdash \neg \neg \neg \phi(a)$ and $p \colon V \to U$ with $V \Vdash \phi(a p)$. Each $W \to V$ that forces $\neg \phi$ also forces $\phi$, so $W \cong 0$, and $V \Vdash \neg \neg \phi(a p)$. Also $V \Vdash \neg \neg \neg \phi(a p)$, and part 6 with $1_V$ gives $V \cong 0$. So $U \Vdash \neg \phi(a)$.
2. Apply $\neg \neg \chi \vdash \chi$ to $\chi = \phi \vee \neg \phi$. With the valid formula $\neg \neg (\phi \vee \neg \phi)$ of this section, $\phi \vee \neg \phi$ is valid, and @prop:intl-excluded-middle applies.
3. Let $\theta$ be $\forall p \colon \Omega \, (p \vee \neg p)$, with the stages $1$ (first) and $0$ (last). At $0$, $\Omega(0)$ has two elements, and $\theta$ holds. At $1$, take for $p$ the sieve that holds only the arrow $0 \to 1$. Neither $p$ nor $\neg p$ holds at $1$, so $\theta$ fails at $1$. As $\theta$ holds at $0$, $\neg \theta$ fails at $1$. Only maximal sieves cover, so $\theta \vee \neg \theta$ fails at $1$.
:::

::: answer chk:intl-comprehension
1. The function $x \mapsto \{ 0, 1, \dots, x - 1 \}$, with $0 \mapsto \varnothing$.
2. Let $f$ and $g$ be monos. From $g(f(x)) = g(f(x'))$, part 1 of @prop:intl-mono-epi for $g$ gives $f(x) = f(x')$, and then for $f$ it gives $x = x'$.
3. It is an epi, since @ex:intl-square-roots shows that $\forall x \, \exists y \; y y = x$ is valid. It is not a mono: the global elements $1$ and $-1$ have the same square and are different. So it is not an isomorphism.
:::

::: answer chk:intl-reals
1. $\ell_q = \{ \lvert t \rvert > q \}$, which is $\mathbb{R}$ for $q < 0$ and $\mathbb{R} \setminus [-q, q]$ for $q \geq 0$. $u_r = (-r, r)$ for $r > 0$, and $u_r = \varnothing$ for $r \leq 0$.
2. The step "$u$ is the set of $r$ with some $s < r$ outside $\ell$" is intuitionistic. The step that fails is the proof that the pair with this $u$ is located, because it splits into the cases $q \in \ell$ and $q \notin \ell$. Without the upper part, lower parts give lower semicontinuous functions, as the pitfall shows.
3. No. $R_D$ is the constant presheaf $\Delta \mathbb{R}$, and $Q$ is $\Delta \mathbb{Q}$. Both are constant presheaves.
:::

::: answer chk:intl-analysis
1. $[x < y] = \{ t < t^2 \} = (-\infty, 0) \cup (1, \infty)$.
2. For $\beta = -3 < -2$ the only solution of $g(v) = \beta$ is larger than $2$, so $v(-3) > 2 \geq 1$.
3. The proof takes the supremum $c$ of the points where $f$ is negative and then splits into $f(c) < 0$, $f(c) = 0$ and $f(c) > 0$. The split is excluded middle. The existence of the supremum needs it too.
:::

::: answer chk:intl-choice
1. An epi of sets is surjective. Choose for each $y$ one $x$ with $e(x) = y$, by the axiom of choice of set theory. This is a section. External choice gives internal choice.
2. For each $p$, $0 = 0$ gives $0 \in U_0$, and $1 = 1$ gives $1 \in U_1$.
3. No. The theorem says that choice makes a topos Boolean. The example is Boolean without external choice, which is the converse direction, and the theorem does not claim it.
:::

## Exercises

::: solution exr:intl-injective-graphs
The formula is valid when it holds at $V$ and at $E$. By the clauses for presheaves, it holds at a stage $c$ when for each arrow $g \colon d \to c$, each $x, x' \in P(d)$ and each $h \colon e \to d$ with $f(x \cdot h) = f(x' \cdot h)$, also $x \cdot h = x' \cdot h$. If $f$ is injective at $V$ and at $E$, this holds. Conversely, take $g = h = 1_d$ for $d = V$ and $d = E$: then $f(x) = f(x')$ gives $x = x'$, so $f$ is injective on vertices and on edges.
:::

::: solution exr:intl-two-vertices
For presheaves, "there is" at a stage asks for a witness at that stage. The only arrow into $V$ is $1_V$, so $\neg (x = x')$ holds at $V$ for vertices exactly when $x \neq x'$. The sentence holds at $V$ exactly when $P$ has two vertices. The arrows into $E$ are $1_E$, $s$ and $t$. So $\neg (x = x')$ holds at $E$ for edges exactly when $x \neq x'$, their sources differ and their targets differ. The sentence holds at $E$ exactly when $P$ has two edges with different sources and different targets.
:::

::: solution exr:intl-chain-sentence
1. A sieve on $n$ is a set of stages $m \geq n$ that is closed upward. So $\Omega(n)$ holds $\varnothing$ and the sets $\{ m : m \geq k \}$ for $k \geq n$. At $n$, take $p = \{ m : m \geq n + 1 \}$. Then $p$ fails at $n$, and $\neg p$ fails at $n$, since $p$ holds at $n + 1$. Only maximal sieves cover, so $p \vee \neg p$ fails at $n$. Thus $\forall p \, (p \vee \neg p)$ fails at each stage, and its negation holds at each stage.
2. The only arrow into the stage $0$ is $1_0$, so $\Omega(0)$ has two elements, and $\forall p \, (p \vee \neg p)$ holds at $0$. Each stage $c$ has the arrow $0 \to c$, so the negation fails at $c$.
:::

::: solution exr:intl-two-quantifiers
In $\mathsf{Sh}(X)$: $U \Vdash \forall x \, \exists y \, \phi$ when for each open $W \subseteq U$ and each $a \in A(W)$ there are an open cover $W = \bigcup_i W_i$ and elements $b_i \in B(W_i)$ with $W_i \Vdash \phi(a|_{W_i}, b_i)$. For presheaves: $c \Vdash \forall x \, \exists y \, \phi$ when for each $f \colon d \to c$ and each $a \in A(d)$ there is $b \in B(d)$ with $d \Vdash \phi(a, b)$.
:::

::: solution exr:intl-double-negation
1. If $\alpha \vdash \beta$, then $\neg \beta \wedge \alpha \vdash \neg \beta \wedge \beta \vdash \bot$, so $\neg \beta \vdash \neg \alpha$. Twice, this gives $\neg \neg \alpha \vdash \neg \neg \beta$, and $\phi \wedge \psi \vdash \phi$ gives $\neg \neg (\phi \wedge \psi) \vdash \neg \neg \phi$, and in the same way $\neg \neg \psi$. For the converse, let $\chi = \neg (\phi \wedge \psi)$. Then $\chi \wedge \phi \wedge \psi \vdash \bot$, so $\chi \wedge \phi \vdash \neg \psi$, so $\chi \wedge \phi \wedge \neg \neg \psi \vdash \bot$. Then $\chi \wedge \neg \neg \psi \vdash \neg \phi$, so $\chi \wedge \neg \neg \psi \wedge \neg \neg \phi \vdash \bot$, and rule 5 gives $\neg \neg \phi \wedge \neg \neg \psi \vdash \neg \chi$.
2. Let $m \geq n$ and $k \in A(m)$. For each $m'' \geq m$ the stage $m' = \max(m'', k + 2)$ has $k + 1 < m'$, so $k \in B(m')$. So $\neg (k \in B)$ fails at each $m'' \geq m$, and $\neg \neg (k \in B)$ holds at $m$. This is true for each $m \geq n$ and each $k$, so $\forall x \, \neg \neg (x \in B)$ holds at $n$. Next, $\forall x \, (x \in B)$ holds at no stage $m$: at the stage $m + 1$ the element $k = m$ of $A(m + 1)$ has $k + 1 = m + 1$, so $k \notin B(m + 1)$. So $\neg \forall x \, (x \in B)$ holds at each stage, and $\neg \neg \forall x \, (x \in B)$ holds at none.
:::

::: solution exr:intl-de-morgan
$\alpha \wedge \beta$ has the truth value $\varnothing$, and $\neg \varnothing = \mathbb{R}$, so $\neg (\alpha \wedge \beta)$ is valid. The value of a negation is the interior of the complement, so $\neg \alpha$ has the value $(-\infty, 0)$ and $\neg \beta$ has the value $(0, \infty)$. So $\neg \alpha \vee \neg \beta$ has the value $\mathbb{R} \setminus \{ 0 \}$, and it is not valid. The law $\neg (\alpha \wedge \beta) \vdash \neg \alpha \vee \neg \beta$ fails. The other law, $\neg (\alpha \vee \beta) \dashv \vdash \neg \alpha \wedge \neg \beta$, is derivable.
:::

::: solution exr:intl-decidable-connected
Let $U$ be the truth value of $\phi$. Then $\neg \phi$ has the value $\operatorname{int}(X \setminus U)$, and validity of $\phi \vee \neg \phi$ gives $U \cup \operatorname{int}(X \setminus U) = X$. So $X \setminus U = \operatorname{int}(X \setminus U)$ is open, and $U$ is open and closed. As $X$ is connected, $U = X$, so $\phi$ is valid, or $U = \varnothing$, and then $\neg \phi$ has the value $X$ and is valid.
:::

::: solution exr:intl-real-equality
Let $f$ be the function $\max(t, 0)$. Equality in $R_D$ at an open set is equality of functions there. So $[x = 0] = \operatorname{int} \{ f = 0 \} = (-\infty, 0)$. Then $[\neg (x = 0)] = \operatorname{int}(\mathbb{R} \setminus (-\infty, 0)) = (0, \infty)$, and $[\neg \neg (x = 0)] = (-\infty, 0)$. The disjunction holds on $(-\infty, 0) \cup (0, \infty) = \mathbb{R} \setminus \{ 0 \}$.
:::

::: solution exr:intl-apart
If $\exists y \, (x y = 1)$ holds at $W$, then $W$ is covered by open sets $W_i$ with continuous $g_i$ and $f g_i = 1$ on $W_i$. So $f$ has no zero in $W$. Conversely, on $\{ f \neq 0 \}$ the function $1 / f$ is continuous. So $[\mathrm{inv}(x)] = \{ f \neq 0 \}$. By the computation of Section 6.8, $[x < 0] = \{ f < 0 \}$ and $[0 < x] = \{ f > 0 \}$, and the disjunction has the union, which is again $\{ f \neq 0 \}$. The two formulas hold on the same open sets for each $V$ and each $x$, so they have the same meaning, and both sequents hold.
:::

::: solution exr:intl-epi-composite
Let $f \colon X \to Y$ and $g \colon Y \to Z$ be epis, so that $\forall y \, \exists x \, f(x) = y$ and $\forall z \, \exists y \, g(y) = z$ are valid. Let $z$ be given. There is $y$ with $g(y) = z$, and for this $y$ there is $x$ with $f(x) = y$. The rule of equality gives $g(f(x)) = z$, so $\exists x \, g(f(x)) = z$. Rule 6 removes $y$ and then the other witness. For the second claim, $\exists x \, g(f(x)) = z$ gives $\exists y \, g(y) = z$ with the witness $f(x)$.
:::

::: solution exr:intl-least-number
Work in the context $p \colon \Omega$, and let $S = \{ n \mid n = 1 \vee p \}$. Then $1 \in S$, so $S$ is inhabited, and there is $m$ with $m \in S$ and $\forall k \, (k \in S \Rightarrow m \leq k)$. By the first given sequent, $m = 0$ or $\neg (m = 0)$. If $m = 0$, then $0 \in S$ gives $0 = 1 \vee p$, and $0 = 1$ gives $\bot$, so $p$. If $\neg (m = 0)$, assume $p$. Then $0 \in S$, so $m \leq 0$, so $m = 0$, which is false. So $\neg p$. In both cases $p \vee \neg p$, in which $m$ is not free. Rule 6 removes $m$, and @prop:intl-excluded-middle gives a Boolean topos.
:::

::: solution exr:intl-units
Let $x$ be the function $f$, which has no zero on $V$. If $f > 0$ on $W$, then $y = \sqrt{f}$ is continuous with $y y = f$. If $y y = f$ on the parts of a cover of $W$, then $f > 0$ on $W$. So $[\exists y \, (y y = x)] = \{ f > 0 \}$, and in the same way $[\exists y \, (y y = - x)] = \{ f < 0 \}$. Their union is $V$, as $f$ has no zero, so the sentence is valid. In @ex:intl-square-roots every unit is a square on a cover. Here only the positive units are squares, but the sign of a unit is locally constant, so the disjunction holds on a cover.
:::

::: solution exr:intl-inhabited
$y \in u \wedge \forall y \, \neg (y \in u) \vdash_{u, y} y \in u \wedge \neg (y \in u) \vdash_{u, y} \bot$, so $y \in u \vdash_{u, y} \neg \forall y \, \neg (y \in u)$ by rule 5, and rule 6 gives the claim. For the converse, $P1 = \Omega$, and an element at $\mathbb{R}$ is an open set. Take $u = \mathbb{R} \setminus \{ 0 \}$. As $1$ has one element at each stage, $\exists y \, (y \in u)$ has the truth value $u$, which is not $\mathbb{R}$. Also $\forall y \, \neg (y \in u)$ has the value $\operatorname{int}(\mathbb{R} \setminus u) = \varnothing$, so its negation holds at $\mathbb{R}$.
:::

::: solution exr:intl-unique-choice-top
1. The open set $\mathbb{R} \times \{ x \}$ of $\mathbb{R} \times \mathbb{R}_d$ meets $R$ in the one point $(x, x)$. So $R$ is discrete. The projection is continuous and sends $(x, x)$ to $x$, so it is a bijection.
2. Monos in $\mathsf{Top}$ are the injective maps and epis are the surjective maps, as the forgetful functor to $\mathsf{Set}$ is faithful and has both adjoints. The projection is not an isomorphism, as $R$ is discrete and $\mathbb{R}$ is not.
3. The only function with the graph $R$ is the identity $\mathbb{R} \to \mathbb{R}_d$, which is not continuous. The proof of @thm:intl-unique-choice shows that the projection is a mono and an epi, and these steps hold here. The step that fails is @prop:etop-balanced: $\mathsf{Top}$ is not balanced.
:::

::: solution exr:intl-tree-functions
1. An element of $2^N(c)$ is a map $\mathsf{y}(c) \times \Delta \mathbb{N} \to \Delta \{ 0, 1 \}$. It gives a value $\alpha_f(n)$ for each $f \colon d \to c$ and $n \in \mathbb{N}$, with $\alpha_{f h}(n) = \alpha_f(n)$, since restriction in a constant presheaf is the identity. So $\alpha_f = \alpha_{1_c}$, and any function $\alpha_{1_c} \colon \mathbb{N} \to \{ 0, 1 \}$ arises. Restriction keeps $\alpha_{1_c}$.
2. Let $\alpha \in \{ 0, 1 \}^{\mathbb{N}}$ at the stage $c$. In $\mathsf{Set}$, either $\alpha(n) = 1$ for some $n$, and then $\exists n \, (\alpha(n) = 1)$ holds at $c$ with the witness $n$, or $\alpha(n) = 0$ for all $n$. In the second case $\forall n \, (\alpha(n) = 0)$ holds at $c$, as each stage $d$ and each $n \in N(d) = \mathbb{N}$ give $\alpha(n) = 0$. Restriction does not change $\alpha$, so the sentence holds at each stage. The excluded middle that we used is the one of $\mathsf{Set}$, outside the topos.
3. The tree is not a groupoid, so the topos is not Boolean (@thm:pshf-boolean).
:::

::: solution exr:intl-countable-choice
At the stage $d$, $(\mathsf{y}(c) \times \Delta \mathbb{N})(d) = \mathcal{C}(d, c) \times \mathbb{N}$, so $\mathsf{y}(c) \times \Delta \mathbb{N}$ is the sum of $\mathbb{N}$ copies of $\mathsf{y}(c)$. Maps out of a sum are families of maps, and maps $\mathsf{y}(c) \to X$ are elements of $X(c)$ by @thm:yon-lemma. So $X^N(c) \cong X(c)^{\mathbb{N}}$, naturally in $c$ and in $X$. By naturality in $X$, $e^N$ at $c$ is $e_c^{\mathbb{N}}$. If $e$ is an epi, each $e_c$ is surjective (@prop:pshf-mono-epi), and countable choice in $\mathsf{Set}$ makes $e_c^{\mathbb{N}}$ surjective. So $e^N$ is an epi. In $\mathsf{Sh}(\mathbb{R})$ the object $N$ is the sheaf of locally constant functions, not $\Delta \mathbb{N}$, and the computation fails.
:::

::: solution exr:intl-lean-diaconescu
The predicates `U` and `V` are the subsets $U_0$ and $U_1$, with `false` for $0$ and `true` for $1$. `Classical.choose` plays the section $s$. The step `same` is the step "$p$ gives $U_0 = U_1$, so $a = b$", with `funext` and `propext` as extensionality. `Bool.noConfusion` gives $\neg (0 = 1)$.

```lean
/-- Excluded middle from the axiom of choice, by the argument of Diaconescu.
The two subsets of `Bool` are `U = {b | b = false ∨ p}` and
`V = {b | b = true ∨ p}`. No use of `Classical.em` or of decidability. -/
theorem em_of_choice (p : Prop) : p ∨ ¬p :=
  let U (b : Bool) : Prop := b = false ∨ p
  let V (b : Bool) : Prop := b = true ∨ p
  have exU : ∃ b, U b := ⟨false, Or.inl rfl⟩
  have exV : ∃ b, V b := ⟨true, Or.inl rfl⟩
  let u : Bool := Classical.choose exU
  let v : Bool := Classical.choose exV
  have hu : U u := Classical.choose_spec exU
  have hv : V v := Classical.choose_spec exV
  -- If p holds, then U = V, so the two choices agree.
  have same : p → u = v := fun hp =>
    have hUV : U = V := funext fun b =>
      propext ⟨fun _ => Or.inr hp, fun _ => Or.inr hp⟩
    have h : ∀ eU eV, @Classical.choose _ U eU = @Classical.choose _ V eV := by
      rw [hUV]; intros; rfl
    h exU exV
  match hu, hv with
  | Or.inr h, _ => Or.inl h
  | _, Or.inr h => Or.inl h
  | Or.inl hf, Or.inl ht =>
    -- Here u = false and v = true, so p fails.
    Or.inr fun hp => by
      have h := same hp
      rw [hf, ht] at h
      exact Bool.noConfusion h

#print axioms em_of_choice
```

The file compiles on our test machine with no imports. The last line reports the axioms `propext`, `Classical.choice` and `Quot.sound`. The last one enters through `funext`.
:::

::: solution exr:intl-group-iac
1. With one object, $\mathsf{y}(*)$ is $G$ acting on itself by right multiplication, so $Y^A$ is the set of maps $\varphi \colon G \times A \to Y$ that commute with the action. Such a map has $\varphi(g, a) = \varphi_0(a \cdot g^{-1}) \cdot g$ with $\varphi_0 = \varphi(1, -)$, and each function $\varphi_0 \colon A \to Y$ defines such a $\varphi$ by this formula. The action $(\varphi \cdot h)(g, a) = \varphi(h g, a)$ becomes $(\varphi_0 \cdot h)(a) = \varphi_0(a \cdot h^{-1}) \cdot h$, which is conjugation.
2. $e^A$ is composition with $e$ on $\varphi$, so on $\varphi_0$ it is $\varphi_0 \mapsto e \varphi_0$. If $e$ is surjective, choose a function $\sigma \colon Y \to X$ with $e \sigma = 1_Y$, which need not commute with the action. Each $\psi_0 \colon A \to Y$ is $e (\sigma \psi_0)$. So $e^A$ is surjective.
3. Epis of presheaves are the maps that are surjective at each stage (@prop:pshf-mono-epi), so $e^A$ is an epi, and the internal axiom holds. The epi $G \to 1$ has no section for $G \neq 1$ (@ex:intl-group-choice), so the external axiom fails.
:::
