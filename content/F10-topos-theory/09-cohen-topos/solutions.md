---
title: Solutions
---

## Check yourself

::: answer chk:cotp-opening
The condition $\{2 \mapsto 1, 5 \mapsto 0\}$ forces the statement, and each of its extensions still says $2 \in X$ and $5 \notin X$. The condition $\{2 \mapsto 1\}$ forces neither the statement nor its negation. The extension $\{2 \mapsto 1, 5 \mapsto 0\}$ forces the statement, and the extension $\{2 \mapsto 1, 5 \mapsto 1\}$ has no extension that forces it. The condition $\{5 \mapsto 1\}$ forces the negation, since no extension of it says $5 \notin X$. The extension $\{5 \mapsto 1, 2 \mapsto 1\}$ forces "$2 \in X$ or $5 \notin X$", since it forces "$2 \in X$".
:::

::: answer chk:cotp-statement
Let $X = \{u_0, \dots, u_{k-1}\}$. The partial function $i \mapsto u_i$ for $i < k$ maps a subset of $\mathbb{N}$ onto $X$. Its graph $R$ is single-valued, and $u \in X$ exactly when $(i, u) \in R$ for some $i$. So $\mathrm{C}(X)$ holds. For $X = \mathcal{P}(\mathbb{N})$, let $S$ be the graph of the projection $(u, n) \mapsto u$. It is single-valued and defined on all of $X \times \mathbb{N}$. Each $v$ is the value at $(v, 0)$. So $\mathrm{D}(X)$ holds, and the proof uses no hypothesis on $2^{\aleph_0}$.
:::

::: answer chk:cotp-topos
The union $\{(b, 1) \mapsto 0, (b, 2) \mapsto 1\}$ is a common extension. The other two conditions give different values at $(b, 1)$, so no function contains both, and they have no common extension. The sentence $\forall m \, \exists n \; m < n$ has constant types and is true in $\mathsf{Set}$. By part 4 of @cor:cotp-constants, each condition forces it.
:::

::: answer chk:cotp-generic
By part 3 of @prop:cotp-truth, $p$ forces the disjunction exactly when the conditions that force one of the two parts are dense below $p$. By part 1 of @thm:cotp-generic, these are the conditions $r$ with $r(b, 3) = 1$ or $r(b', 3) = 1$. If $p(b, 3) = 1$ or $p(b', 3) = 1$, then each $r \le p$ is such a condition. Otherwise put the value $0$ at the places among $(b, 3)$ and $(b', 3)$ where $p$ is not defined. The result has no extension of this kind. So $p$ forces the disjunction exactly when $p(b, 3) = 1$ or $p(b', 3) = 1$. By part 4 of @prop:cotp-truth, $p$ forces the negation exactly when no extension has the value $1$ at either place, that is, when $p(b, 3) = p(b', 3) = 0$. The empty condition forces neither, so the sentence is not valid.
:::

::: answer chk:cotp-cardinals
Two conditions $\{x \mapsto i\}$ and $\{y \mapsto k\}$ are incompatible exactly when $x = y$ and $i \neq k$. So all members of an antichain of such conditions have the same place, with pairwise different values in $\{0, 1\}$. The largest antichain is $\{x \mapsto 0\}$, $\{x \mapsto 1\}$, with two members. This is the bound $2^1$ of part 1 of @lem:cotp-ccc, so the bound is exact for $n = 1$.
:::

::: answer chk:cotp-failure
The case $\mathrm{D}(X)$ uses $\lvert B \rvert > 2^{\aleph_0}$ only in its last step. @thm:cotp-no-epi gives $\lvert B \rvert = \lvert T_{r'} \rvert \le 2^{\aleph_0}$, and this contradicts the choice of $B$. If $B$ is countable, then this inequality is true, and the case $\mathrm{D}(X)$ gives no contradiction. The case $\mathrm{C}(X)$ does not use the size of $B$.
:::

::: answer chk:cotp-collapse
The step "let $r$ be a lower bound of the chain" fails. Take $X = g(\hat{b})$. By part 1 of @thm:cotp-generic, a condition decides $\hat{n} \in X$ only if it is defined at $(b, n)$. So $r_{n+1}$ is defined at $(b, 0), \dots, (b, n)$, and a lower bound of the chain would have an infinite domain. Indeed part 3 of @thm:cotp-generic shows that $j$ is not an epi in the Cohen topos.
:::

::: answer chk:cotp-filterquotient
For $\mathcal{F} = \{1\}$ the only choice is $U = 1$, and $1 \times X \cong X$. Two maps are equal when they agree on $1 \times X$. So $\operatorname{Hom}_{\mathcal{F}}(X, Y) \cong \operatorname{Hom}(X, Y)$, and $\Phi$ is an isomorphism of categories. For $\mathcal{F} = \operatorname{Sub}(1)$ we have $0 \in \mathcal{F}$. In a cartesian closed category $0 \times X \cong 0$, so any two maps agree on $0 \times X$, and $[0, f]$ is a map $X \to Y$. So each set $\operatorname{Hom}_{\mathcal{F}}(X, Y)$ has exactly one element. All objects are isomorphic, and $\mathcal{E}_{\mathcal{F}}$ is the trivial topos, in which $0 \cong 1$.
:::

::: answer chk:cotp-independence
The Tarski reading of a sentence needs a well-pointed topos, and so does @def:etop-etcs. The proof of @thm:cotp-well-pointed uses part 2 of @prop:bool-ultrafilter-char: for each $V$ in $\operatorname{Sub}(1)$, $V$ or $\neg V$ lies in $\mathcal{F}$. For a proper filter that is not an ultrafilter, some $V$ has neither $V$ nor $\neg V$ in $\mathcal{F}$. By part 4 of @thm:cotp-filterquotient, its class is neither $0$ nor $1$ in the quotient, which is then not well-pointed by part 2 of @prop:etop-well-pointed. The Cohen topos itself fails twice. It is not well-pointed, since $\operatorname{Sub}(1)$ contains $U_{b, 0}$, which is neither $0$ nor $1$. So it is not a model of ETCS. Its objects also form a proper class, and @thm:fnd-soundness speaks about structures whose universe is a set.
:::

## Exercises

::: solution exr:cotp-first-three
A conjunction is forced at the condition itself. By part 1 of @thm:cotp-generic, $p$ forces the sentence exactly when $p(b, 0) = p(b, 1) = p(b, 2) = 1$. By part 4 of @prop:cotp-truth, $p$ forces the negation exactly when no extension of $p$ has these three values. If $p(b, i) = 0$ for some $i \le 2$, this holds. Otherwise add the value $1$ at the places among $(b, 0)$, $(b, 1)$, $(b, 2)$ where $p$ is not defined, and the result forces the sentence. So $p$ forces the negation exactly when $p(b, i) = 0$ for some $i \le 2$.
:::

::: solution exr:cotp-common-part
The conditions $\{(b, 0) \mapsto 0, (b, 1) \mapsto 0\}$ and $\{(b, 0) \mapsto 0, (b, 1) \mapsto 1\}$ have the common part $\{(b, 0) \mapsto 0\}$, and they disagree at $(b, 1)$. If $r$ extends $p$ and $q$, then $p \cup q \subseteq r$, so $p \cup q$ is a function. Conversely, let $p \cup q$ be a function. It has a finite domain in $B \times \mathbb{N}$ and values in $\{0, 1\}$. So it is a condition, and it extends $p$ and $q$.
:::

::: solution exr:cotp-two-element
By part 3 of @prop:cotp-constant, $L$ preserves finite limits and all colimits. So $L(1) \cong 1$, and $\hat{2} = L(1 + 1) \cong L(1) + L(1) \cong 1 + 1$. The topos $\mathsf{Sh}_{\neg\neg}(P)$ is Boolean by @thm:lawt-double-negation, since the dense topology is $\neg\neg$ (@ex:lawt-poset-not-not). By part 4 of @thm:etop-boolean-forms, $[\top, \bot] \colon 1 + 1 \to \Omega$ is an isomorphism. So $\hat{2} \cong \Omega$.
:::

::: solution exr:cotp-equality-truth
By part 1 of @cor:cotp-constants, each condition forces $\hat{m} = \hat{n}$ when $m = n$, and none does when $m \neq n$. Now let $x = [D, f]$. By part 2 of @thm:intl-kripke-joyal, $p \Vdash x = \hat{3}$ exactly when $x|_p = \hat{3}$. By part 1 of @prop:cotp-constant, this means that $f = 3$ on a dense sieve on $p$. The conditions $q \le p$ in $D$ with $f(q) = 3$ are those with $q(b, 7) = 1$. As in Section 9.4, they are dense below $p$ exactly when $p(b, 7) = 1$. So $p \Vdash x = \hat{3}$ exactly when $p(b, 7) = 1$.
:::

::: solution exr:cotp-squares
Fix $m$ and $p$. By parts 2 and 3 of @cor:cotp-constants, we must show that some conditions are dense below $p$. These are the $r$ that force $\hat{m} < \hat{n} \wedge \hat{n} \cdot \hat{n} \in \gamma$ for some $n$. Let $q \le p$. Only finitely many places $(b, k)$ lie in the domain of $q$, so there is $n > m$ with $(b, n^2)$ outside it. Let $r = q \cup \{ (b, n^2) \mapsto 1 \}$. By part 1 of @cor:cotp-constants, $r$ forces $\hat{m} < \hat{n}$, and $\hat{n} \cdot \hat{n} = \widehat{n^2}$. By part 1 of @thm:cotp-generic, $r$ forces $\widehat{n^2} \in \gamma$.
:::

::: solution exr:cotp-differs
Write $\theta(n)$ for $n \in \gamma \Leftrightarrow \neg (n \in \hat{A})$. As in @exr:cotp-squares, we must find, below each $q$ and for each $m$, a condition $r$ that forces $\hat{m} < \hat{n} \wedge \theta(\hat{n})$ for some $n$. Take $n > m$ with $(b, n)$ outside the domain of $q$.

If $n \in A$, let $r = q \cup \{ (b, n) \mapsto 0 \}$. By part 6 of @cor:cotp-constants, each condition forces $\hat{n} \in \hat{A}$, so no condition forces $\neg (\hat{n} \in \hat{A})$. No extension of $r$ forces $\hat{n} \in \gamma$, by part 1 of @thm:cotp-generic. By part 4 of @prop:cotp-truth, $r$ forces both implications of $\theta(\hat{n})$, since no extension forces either premise.

If $n \notin A$, let $r = q \cup \{ (b, n) \mapsto 1 \}$. Each extension of $r$ forces $\hat{n} \in \gamma$, and each condition forces $\neg (\hat{n} \in \hat{A})$ by part 6 of @cor:cotp-constants. So each extension forces both sides of $\theta(\hat{n})$, and $r$ forces $\theta(\hat{n})$. In both cases $r$ forces $\hat{m} < \hat{n}$.
:::

::: solution exr:cotp-seventeen
Seventeen conditions with four places each form no antichain, since part 1 of @lem:cotp-ccc allows at most $2^4 = 16$ members. So two of them are compatible. For the second claim, take the $16$ functions from $\{(b, 0), (b, 1), (b, 2), (b, 3)\}$ to $\{0, 1\}$. They have the same domain, so two different ones disagree at a common place, and they are incompatible. So the bound $2^n$ is exact.
:::

::: solution exr:cotp-no-epi-reals
Suppose that $e \colon \hat{\mathbb{N}} \to \hat{\mathbb{R}}$ is an epi. By part 2 of @prop:intl-mono-epi, $\forall y \, \exists x \; e(x) = y$ is valid. Apply @thm:cotp-no-epi with $r = \varnothing$, $S = \mathbb{N}$, $Y = \hat{\mathbb{R}}$, the family $y_t = \hat{t}$ for $t \in T = \mathbb{R}$, and $\psi(x, y) = (e(x) = y)$. By part 1 of @cor:cotp-constants, no condition forces $\hat{t} = \hat{t}'$ for $t \neq t'$. The formula $\psi$ is single-valued, by the rules of equality and @thm:intl-soundness. By part 4 of @prop:cotp-truth, $\varnothing$ forces $\exists x \; e(x) = \hat{t}$ for each $t$. So $T_\varnothing = \mathbb{R}$, and $2^{\aleph_0} = \lvert \mathbb{R} \rvert \le \aleph_0 \cdot \aleph_0 = \aleph_0$. This contradicts Cantor's theorem.
:::

::: solution exr:cotp-no-atom
The members of $\operatorname{Sub}(1)$ are the regular down-sets, ordered by inclusion, and the meet is the intersection. First, ${\downarrow} q$ is regular for each condition $q$. Let ${\downarrow} q$ be dense below $s$, and suppose that $s \not\le q$. If $s$ and $q$ are incompatible, then $s$ itself has no extension in ${\downarrow} q$. Otherwise some place of the domain of $q$ lies outside the domain of $s$. Give it the other value, and the extension of $s$ is incompatible with $q$. Both cases are impossible, so $s \in {\downarrow} q$.

Let $U \neq 0$ be regular, and take $p \in U$. Take a place $(b, n)$ outside the domain of $p$, and let $q_i = p \cup \{ (b, n) \mapsto i \}$. The down-sets ${\downarrow} q_0$ and ${\downarrow} q_1$ are regular, nonempty and disjoint, since $q_0$ and $q_1$ are incompatible. Both lie in $U$, since $U$ is a down-set. So $0 < {\downarrow} q_0 < U$, and $U$ is not an atom.

Let $\mathcal{F}$ be the set of the $V \ge u$, and suppose that it is an ultrafilter. Then $u \neq 0$, since $\mathcal{F}$ is proper. Take $v$ with $0 < v < u$. Then $v \notin \mathcal{F}$. If $\neg v \in \mathcal{F}$, then $u \le \neg v$, and $v = v \wedge u \le v \wedge \neg v = 0$, which is false. This contradicts part 2 of @prop:bool-ultrafilter-char.
:::

::: solution exr:cotp-principal
A subobject of $1$ in $\mathsf{Set}^I$ is a family of subsets of $1$, so $\operatorname{Sub}(1) \cong \mathcal{P}(I)$. The object $U_X$ has the component $X_i$ at $i \in U$ and $\varnothing$ at $i \notin U$. Define $\Psi \colon \mathcal{E}_{\mathcal{F}} \to \mathsf{Set}$ by $\Psi(X) = X_{i_0}$ and $\Psi [U, f] = f_{i_0}$. Here $i_0 \in U$, so the component of $U \times X$ at $i_0$ is $1 \times X_{i_0} \cong X_{i_0}$. If $f$ and $g$ agree on $W \times X$ with $W \in \mathcal{F}$, then $i_0 \in W$ and $f_{i_0} = g_{i_0}$. So $\Psi$ is well defined, and the formula for composites shows that it is a functor.

$\Psi$ is faithful: if $f_{i_0} = g_{i_0}$, then $f$ and $g$ agree on $W \times X$ for $W = \{ i_0 \}$, since the other components of $W \times X$ are empty. $\Psi$ is full: for $h \colon X_{i_0} \to Y_{i_0}$, let $U = \{ i_0 \}$, and let $f \colon U \times X \to Y$ have the component $h$ at $i_0$ and empty maps elsewhere. Then $\Psi [U, f] = h$. Each set $S$ is $\Psi$ of the family that is constant at $S$. So $\Psi$ is an equivalence.
:::

::: solution exr:cotp-keep-omega1
Suppose that $e \colon \hat{\mathbb{N}} \to \hat{\omega}_1$ is an epi. All results of Section 9.3 except part 4 of @prop:cotp-constant hold for the collapse poset. Let $q_0 = \varnothing$. By part 2 of @prop:cotp-constant, there is $q_{n+1} \le q_n$ with $e(\hat{n})|_{q_{n+1}} = \hat{\alpha}_n$ for some $\alpha_n < \omega_1$. The collapse poset is $\sigma$-closed, so the chain has a lower bound $r$. Let $\beta = \sup_n \alpha_n + 1$. It is a countable union of countable sets, so it is countable by @thm:crd-union-bound, and $\beta < \omega_1$.

By part 2 of @prop:intl-mono-epi, $\forall y \, \exists x \; e(x) = y$ is valid, so $r \Vdash \exists x \; e(x) = \hat{\beta}$. By part 3 of @cor:cotp-constants, some $r' \le r$ and $n$ have $r' \Vdash e(\hat{n}) = \hat{\beta}$, so $e(\hat{n})|_{r'} = \hat{\beta}$. Since $r' \le q_{n+1}$, also $e(\hat{n})|_{r'} = \hat{\alpha}_n$. So $\hat{\alpha}_n = \hat{\beta}$ at $r'$, with $\alpha_n < \beta$. This contradicts part 2 of @prop:cotp-constant.
:::

::: solution exr:cotp-collapse-omega1
All results of Section 9.3 except part 4 of @prop:cotp-constant hold for $Q$. For $n \in \mathbb{N}$ and $\alpha < \omega_1$ let $U_{n, \alpha} = \{ p : p(n) = \alpha \}$. It is dense below $q$ exactly when $q(n) = \alpha$. Indeed, if $q(n)$ is undefined, then $q \cup \{ n \mapsto \beta \}$ with $\beta \neq \alpha$ has no extension in $U_{n, \alpha}$. So $U_{n, \alpha}$ is regular. As in Section 9.4, these truth values give a subobject $E \rightarrowtail \hat{\mathbb{N}} \times \hat{\omega}_1$ with $p \Vdash \langle \hat{n}, \hat{\alpha} \rangle \in E$ exactly when $p(n) = \alpha$.

We show that $\forall x \, \exists ! y \; \langle x, y \rangle \in E$ is valid. By part 6 of @prop:cotp-truth and part 2 of @cor:cotp-constants, it is enough to treat $x = \hat{n}$. For existence, the conditions defined at $n$ are dense, and such an $r$ forces $\langle \hat{n}, \widehat{r(n)} \rangle \in E$. By part 3 of @cor:cotp-constants, each condition forces $\exists y \; \langle \hat{n}, y \rangle \in E$. For uniqueness, part 2 of @cor:cotp-constants leaves the pairs $\hat{\alpha}$, $\hat{\beta}$. A condition that forces $\langle \hat{n}, \hat{\alpha} \rangle \in E$ and $\langle \hat{n}, \hat{\beta} \rangle \in E$ has the value $\alpha = \beta$ at $n$, so it forces $\hat{\alpha} = \hat{\beta}$. Part 4 of @prop:cotp-truth gives the implication.

By @thm:intl-unique-choice, $E$ is the graph of a map $e \colon \hat{\mathbb{N}} \to \hat{\omega}_1$. For each $\alpha$ and each $q$, take $n$ outside the finite domain of $q$, and let $r = q \cup \{ n \mapsto \alpha \}$. Then $r$ forces $\langle \hat{n}, \hat{\alpha} \rangle \in E$, so it forces $e(\hat{n}) = \hat{\alpha}$. By parts 2 and 3 of @cor:cotp-constants, $\forall y \, \exists x \; e(x) = y$ is valid, and $e$ is an epi by part 2 of @prop:intl-mono-epi. The proof of @exr:cotp-keep-omega1 fails for $Q$, since a chain of finite conditions need not have a lower bound.
:::

::: solution exr:cotp-not-boolean-quotient
A subobject of the one-point set $1$ is $\varnothing$ or $1$, and both are closed under the endomap. So $\operatorname{Sub}(1) = \{0, 1\}$, and $\{1\}$ is the only proper filter, so it is an ultrafilter. For $\mathcal{F} = \{1\}$ the only choice is $U = 1$, and two maps are equal when they agree on $1 \times X \cong X$. So $\Phi \colon \mathcal{E} \to \mathcal{E}_{\{1\}}$ is an isomorphism of categories. So we look at $\mathcal{E}$.

Let $X = \mathbb{N}$ with the successor $s$. Both $1_X$ and $s$ commute with $s$, so they are maps $X \to X$ of $\mathcal{E}$, and they are different. A map $1 \to X$ is a fixed point of $s$, and $s$ has none. So no global element tells $1_X$ and $s$ apart, and $\mathcal{E}$ is not well-pointed.

The topos $\mathcal{E}$ has a natural numbers object by @prop:etop-nno-grothendieck. The hypothesis that fails is the external axiom of choice. Indeed, by @thm:intl-diaconescu choice would make $\mathcal{E}$ Boolean. But the subobject $A = \{1, 2, \dots\}$ of $X$ has no complement: a complement would be $\{0\}$, and $\{0\}$ is not closed under $s$.
:::

::: solution exr:cotp-lean-antichain
We take the places to be a finite type `α`. This is no loss: in part 1 of @lem:cotp-ccc only the finite union $E$ of the domains matters. A pair `(d, f)` is a condition with domain `d`, and `f` off `d` plays no role. The proof is that of @lem:cotp-ccc. Let $k$ be the number of places. A condition with $n$ places has at least $2^{k - n}$ total extensions, by an injection from the functions on the free places. Incompatible conditions have disjoint sets of extensions. Summing gives $\lvert S \rvert \cdot 2^{k - n} \le 2^k$, and we divide by $2^{k - n}$.

We compiled this file with Mathlib on our test machine.

```lean
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Fintype.Pi
import Mathlib.Algebra.Order.BigOperators.Group.Finset

/-- A condition is a finite domain `d` with values `f` on it; the values of
`f` off `d` play no role. Two conditions are incompatible when they differ
at a common place. -/
def Incompat {α : Type*} (c c' : Finset α × (α → Bool)) : Prop :=
  ∃ x ∈ c.1, x ∈ c'.1 ∧ c.2 x ≠ c'.2 x

theorem antichain_card_le {α : Type*} [Fintype α] [DecidableEq α] (n : ℕ)
    (S : Finset (Finset α × (α → Bool)))
    (hn : ∀ c ∈ S, c.1.card = n)
    (hS : (S : Set (Finset α × (α → Bool))).Pairwise Incompat) :
    S.card ≤ 2 ^ n := by
  classical
  -- the total functions that extend a condition
  let ext : Finset α × (α → Bool) → Finset (α → Bool) := fun c =>
    Finset.univ.filter (fun g => ∀ x ∈ c.1, g x = c.2 x)
  rcases S.eq_empty_or_nonempty with h | ⟨c₀, hc₀⟩
  · simp [h]
  set k := Fintype.card α
  have hnk : n ≤ k := by
    rw [← hn c₀ hc₀]; exact Finset.card_le_univ _
  -- each condition has at least 2^(k-n) extensions
  have hext : ∀ c ∈ S, 2 ^ (k - n) ≤ (ext c).card := by
    intro c hc
    let F : ({x // x ∉ c.1} → Bool) → (α → Bool) := fun h x =>
      if hx : x ∈ c.1 then c.2 x else h ⟨x, hx⟩
    have hF : Function.Injective F := by
      intro h h' e
      funext y
      have := congrFun e y.1
      simpa [F, y.2] using this
    have hcard : Fintype.card ({x // x ∉ c.1} → Bool) = 2 ^ (k - n) := by
      rw [Fintype.card_fun, Fintype.card_bool, Fintype.card_subtype_compl,
        Fintype.card_coe, hn c hc]
    rw [← hcard, ← Finset.card_univ]
    calc (Finset.univ : Finset ({x // x ∉ c.1} → Bool)).card
        = (Finset.univ.image F).card := (Finset.card_image_of_injective _ hF).symm
      _ ≤ (ext c).card := by
          apply Finset.card_le_card
          intro g hg
          obtain ⟨h, -, rfl⟩ := Finset.mem_image.mp hg
          simp only [ext, Finset.mem_filter, Finset.mem_univ, true_and]
          intro x hx
          simp [F, hx]
  -- incompatible conditions have disjoint sets of extensions
  have hdisj : (S : Set (Finset α × (α → Bool))).PairwiseDisjoint ext := by
    intro c hc c' hc' hne
    rw [Function.onFun, Finset.disjoint_left]
    intro g hg hg'
    obtain ⟨x, hx, hx', hne'⟩ := hS hc hc' hne
    simp only [ext, Finset.mem_filter, Finset.mem_univ, true_and] at hg hg'
    exact hne' ((hg x hx).symm.trans (hg' x hx'))
  have hsum : S.card * 2 ^ (k - n) ≤ 2 ^ k := by
    calc S.card * 2 ^ (k - n) = ∑ _c ∈ S, 2 ^ (k - n) :=
          (Finset.sum_const_nat (fun _ _ => rfl)).symm
      _ ≤ ∑ c ∈ S, (ext c).card := Finset.sum_le_sum hext
      _ = (S.biUnion ext).card := (Finset.card_biUnion hdisj).symm
      _ ≤ (Finset.univ : Finset (α → Bool)).card := Finset.card_le_univ _
      _ = 2 ^ k := by simp [k]
  have hk : 2 ^ k = 2 ^ n * 2 ^ (k - n) := by
    rw [← pow_add, Nat.add_sub_cancel' hnk]
  rw [hk] at hsum
  exact Nat.le_of_mul_le_mul_right hsum (Nat.two_pow_pos _)
```
:::

::: solution exr:cotp-symmetry
*1.* The map $\pi$ keeps the domain and changes at most one value, so $\pi p$ is a condition, and $\pi \pi p = p$. If $q \supseteq p$, then $q$ and $p$ change in the same way at $(b_2, m)$ when $p$ is defined there, so $\pi q \supseteq \pi p$. So $\pi$ is an order automorphism with $\pi \pi = 1$.

*2.* For a presheaf $F$, let $(\pi^* F)(p) = F(\pi p)$, with the restrictions of $F$. A sieve $D$ on $p$ is dense below $p$ exactly when $\pi(D)$ is dense below $\pi p$, since $\pi$ keeps the order. A matching family for $\pi^* F$ on $D$ is a matching family for $F$ on $\pi(D)$. So $\pi^*$ sends sheaves to sheaves. As $\pi^* \pi^* = 1$, it is an isomorphism of the category $\mathsf{Sh}_{\neg\neg}(P)$ onto itself. Such an isomorphism carries products, $\Omega$ and power objects with their membership relations to the same structures.

An element $x \in X(p)$ is an element of $\pi^* X$ at $\pi p$, since $(\pi^* X)(\pi p) = X(p)$. We show by induction on $\phi$ that $p \Vdash \phi(x)$ exactly when $\pi p \Vdash \phi^*(x)$. For atomic formulas, $x \in R(p)$ exactly when $x \in (\pi^* R)(\pi p)$, and equality is the same. A conjunction is forced at the condition itself. The clauses for $\vee$ and $\exists$ in @prop:cotp-truth use density below $p$, which $\pi$ keeps. The clauses for $\Rightarrow$, $\neg$ and $\forall$ use the extensions $q \le p$ and the elements of $X(q)$. These are the extensions $\pi q \le \pi p$ and the elements of $(\pi^* X)(\pi q)$.

*3.* We have $\pi^* (\Delta S) = \Delta S$. The map $[D, f] \mapsto [\pi(D), f \pi]$ is an isomorphism $\pi^* \hat{S} \cong \hat{S}$ by part 1 of @prop:cotp-constant. It sends $\hat{s}$ to $\hat{s}$, and it commutes with the maps $L(f)$ and keeps the subobjects $L(R)$. So it carries $\phi^*$ to $\phi$. Power objects are unique up to a unique isomorphism that respects membership, so $\pi^*(P\hat{\mathbb{N}}) \cong P\hat{\mathbb{N}}$. Under this isomorphism the global element $g(\hat{b})$ corresponds to the $u$ with $p \Vdash \hat{n} \in u$ exactly when $\pi p \Vdash \hat{n} \in g(\hat{b})$, that is, when $(\pi p)(b, n) = 1$. For $b \neq b_2$ this is $p(b, n) = 1$. By part 2 of @cor:cotp-constants and extensionality (part 2 of @prop:intl-comprehension), $u = g(\hat{b})$. For $b = b_2$ we get $\gamma'$, with $p \Vdash \hat{m} \in \gamma'$ exactly when $p(b_2, m) = 0$.

*4.* Let $\gamma_i = g(\hat{b}_i)$, and suppose that $q$ forces $\forall u \, ( \phi(u, \gamma_1) \Leftrightarrow u = \gamma_2 )$. Take $m$ with $(b_2, m)$ outside the domain of $q$. Then $\pi q = q$, so by steps 2 and 3, $q$ forces $\forall u \, ( \phi(u, \gamma_1) \Leftrightarrow u = \gamma' )$. With $u = \gamma_2$, the first sentence gives $q \Vdash \phi(\gamma_2, \gamma_1)$, and the second gives $q \Vdash \gamma_2 = \gamma'$. Let $r = q \cup \{ (b_2, m) \mapsto 1 \}$. By part 1 of @thm:cotp-generic, $r \Vdash \hat{m} \in \gamma_2$, so $r \Vdash \hat{m} \in \gamma'$. By step 3 this needs $r(b_2, m) = 0$, which is false.
:::
