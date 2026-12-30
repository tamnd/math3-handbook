---
title: Solutions
---

## Check yourself

::: answer chk:eftp-opening
The equation $2 + 2 = 4$ is true, so every number realizes it. The equation $2 + 2 = 5$ is false, so no number realizes it. A realizer of $\exists n \, (n + n = 6)$ codes a pair of a number $m$ and a realizer of $m + m = 6$. Only $m = 3$ makes the equation true, so the realizers are the codes of the pairs $\langle 3, e \rangle$, for every number $e$.
:::

::: answer chk:eftp-pca
By rules 1 and 3, $\lambda^* x . \, x \, x = \mathsf{s} \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k}) \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k})$. For the second, rule 2 gives $\lambda^* y . \, x = \mathsf{k} \, x$, and then rules 3, 2 and 1 give $\lambda^* x . \, \mathsf{k} \, x = \mathsf{s} \, (\mathsf{k} \, \mathsf{k}) \, (\mathsf{s} \, \mathsf{k} \, \mathsf{k})$. This is not the term $\mathsf{k}$. But by @prop:eftp-combinatory-completeness it sends $a, b$ to $a$, as $\mathsf{k}$ does. In a partial combinatory algebra the two elements can be different.
:::

::: answer chk:eftp-algebras
The rules of $\Gamma_f$ are $\operatorname{cp}(2^n, f(n))$, and $e_{2^n} = \{ n \}$. So $\Gamma_f \cdot b$ is the set of the $f(n)$ with $\{ n \} \subseteq b$, which is $f[b]$. So $\Gamma_f \cdot \{1, 3\} = \{3, 7\}$ and $\Gamma_f \cdot \varnothing = \varnothing$.
:::

::: answer chk:eftp-assemblies
A map $\nabla \mathbb{N} \to N$ needs $t$ with $t \, a = \overline{f(n)}$ for all $a$ and all $n$. Fix $a$. Then $\overline{f(n)}$ is the same element for all $n$, and the numerals are distinct, so $f$ is constant. A constant $f$ with value $m$ is tracked by $\mathsf{k} \, \overline{m}$. So the maps $\nabla \mathbb{N} \to N$ are the constant functions. Each function is a map $N \to \nabla \mathbb{N}$, tracked by $\mathsf{i}$.
:::

::: answer chk:eftp-tripos
If $\phi(x) = \varnothing$, then each $c$ sends all elements of $\phi(x)$ into $\varnothing$, so $\neg \phi(x) = \mathbb{A}$. If $a \in \phi(x)$, then no $c$ has $c \, a \in \varnothing$, so $\neg \phi(x) = \varnothing$. The element $\lambda^* a \, c . \, c \, a$ realizes $\phi \vdash \neg \neg \phi$: for $a \in \phi(x)$ the set $\neg \phi(x)$ is empty, so $\lambda^* c . \, c \, a$ lies in $\neg \neg \phi(x)$. The converse fails. A realizer $d$ of $\neg \neg \phi \vdash \phi$ must give $d \, a \in \phi(x)$ for each $a$ whenever $\phi(x) \ne \varnothing$. For $\phi(x) = \{ \mathsf{k} \}$ and $\phi(x') = \{ \mathsf{s} \}$ it gives $d \, \mathsf{k} = \mathsf{k}$ and $d \, \mathsf{k} = \mathsf{s}$, against nontriviality.
:::

::: answer chk:eftp-objects
Let $\sigma$ realize symmetry and $\tau$ transitivity. For $a \in \delta(x, x')$, $\tau \, (\mathsf{p} \, a \, (\sigma a)) \in \delta(x, x) = E(x)$ and $\tau \, (\mathsf{p} \, (\sigma a) \, a) \in E(x')$. So $\lambda^* a . \, \mathsf{p} \, (\tau \, (\mathsf{p} \, a \, (\sigma a))) \, (\tau \, (\mathsf{p} \, (\sigma a) \, a))$ realizes $\delta(x, x') \vdash E(x) \wedge E(x')$. The predicate $E$ is strict, with realizer $\mathsf{i}$. It is extensional: if $g$ is the realizer above, then $\lambda^* u . \, \mathsf{p}_1 (g \, (\mathsf{p}_1 u))$ realizes $E(x) \wedge \delta(x, x') \vdash E(x')$. Each strict $\phi$ has $\phi \vdash E$, so $m_\phi \le m_E$ by part 2 of @lem:eftp-subobjects.
:::

::: answer chk:eftp-topos
The set $p \Rightarrow q$ is nonempty exactly when $p = \varnothing$ or $q \ne \varnothing$: if $p = \varnothing$ each element lies in it, and if $b \in q$ then $\mathsf{k} \, b$ lies in it. So $\delta_\Omega(p, q) \ne \varnothing$ exactly when both sets are empty or both are nonempty. The map $\neg\neg$ is not the identity. Equality of the two maps would need a realizer of $\neg \neg p \Rightarrow p$ for all $p$ at once. As in @chk:eftp-tripos, the cases $p = \{ \mathsf{k} \}$ and $p = \{ \mathsf{s} \}$ make this impossible. After $q$ the two maps agree, since $q \Omega$ has two elements.
:::

::: answer chk:eftp-sets-inside
In $N$, $U$ and $\nabla Y$ each element exists, and two elements are equal only when they are the same. So $q N = \mathbb{N}$, $q U = \mathbb{A}$ and $q \nabla Y = Y$. In $\Omega$, $E(p) = \delta_\Omega(p, p)$ contains $\mathsf{p} \, \mathsf{i} \, \mathsf{i}$, so each $p$ exists, and by @chk:eftp-topos $q \Omega$ has two classes: the empty set, and the nonempty sets. The map $N \to \nabla \mathbb{N}$ goes to the identity of $\mathbb{N}$ under $q$. The tracker that it lacks plays no part in $q$.
:::

::: answer chk:eftp-arithmetic
The element $\lambda^* x . \, \mathsf{p} \, (\operatorname{succ} x) \, \mathsf{k}$ sends $\overline{n}$ to a pair of $\overline{n + 1}$ and a realizer of the true equation $n + 1 = n + 1$. For the second sentence take $\lambda^* x . \, \mathsf{p}_0 \, x \, (\mathsf{p} \, \mathsf{tt} \, \mathsf{k}) \, (\mathsf{p} \, \mathsf{ff} \, (\mathsf{p} \, (\mathsf{p}_1 x) \, \mathsf{k}))$. On $\overline{0}$ it gives $\mathsf{p} \, \mathsf{tt} \, \mathsf{k}$. On $\overline{m + 1}$ it gives $\mathsf{p} \, \mathsf{ff} \, (\mathsf{p} \, \overline{m} \, \mathsf{k})$, by part 3 of @prop:eftp-programs.
:::

## Exercises

::: solution exr:eftp-skk
By the axiom, $\mathsf{s} \, \mathsf{k} \, c \, a \simeq \mathsf{k} \, a \, (c \, a)$. If $c \, a \downarrow$, this is $a$. For $c = \mathsf{s}$, the element $\mathsf{s} \, a$ has a value, since $\mathsf{s} \, a \, b$ has one. For $c = \mathsf{k} \, \mathsf{k}$, $\mathsf{k} \, \mathsf{k} \, a = \mathsf{k}$. In $\mathcal{K}_1$, let $c$ be a code of the function with empty domain. Then $c \, a$ has no value, so $\mathsf{k} \, a \, (c \, a)$ has none.
:::

::: solution exr:eftp-and-swap
The element $\lambda^* u . \, \mathsf{p} \, (\mathsf{p}_1 u) \, (\mathsf{p}_0 u)$ sends $\mathsf{p} \, a \, b$ to $\mathsf{p} \, b \, a$, so it realizes the first sequent. The element $\lambda^* u . \, \operatorname{case}(\mathsf{p}_0 u, \ \mathsf{p} \, \mathsf{ff} \, (\mathsf{p}_1 u), \ \mathsf{p} \, \mathsf{tt} \, (\mathsf{p}_1 u))$ sends $\mathsf{p} \, \mathsf{tt} \, a$ to $\mathsf{p} \, \mathsf{ff} \, a$ and $\mathsf{p} \, \mathsf{ff} \, b$ to $\mathsf{p} \, \mathsf{tt} \, b$, by @prop:eftp-programs. Neither term names $\phi$ or $\psi$.
:::

::: solution exr:eftp-nabla-two
A tracker $t$ of $f \colon \nabla \{0, 1\} \to 2$ has $t \, a \in E_2(f(y))$ for all $a$ and $y$. If $f(0) \ne f(1)$, then $t \, \mathsf{k}$ is both $\mathsf{tt}$ and $\mathsf{ff}$, which is false. The two constant functions are tracked by $\mathsf{k} \, \mathsf{tt}$ and $\mathsf{k} \, \mathsf{ff}$. So there are two maps $\nabla \{0, 1\} \to 2$. All four functions are maps $2 \to \nabla \{0, 1\}$, tracked by $\mathsf{i}$. An iso is a bijection on the sets, and no bijection is constant, so the two assemblies are not isomorphic.
:::

::: solution exr:eftp-per-mod3
Congruence is symmetric and transitive, and its domain is $\mathbb{N}$. The modest set has the classes $[0], [1], [2]$, with $E([j])$ the numbers $n \equiv j$. The function $[j] \mapsto j$ is tracked by a code of $n \mapsto n \bmod 3$, which is computable. Its inverse $j \mapsto [j]$ is tracked by $\mathsf{i}$. So the two assemblies are isomorphic.
:::

::: solution exr:eftp-total-commutative
Since $\mathsf{i} \, a = a$, we have $\mathsf{i} \, \mathsf{k} = \mathsf{k}$, and by the hypothesis $\mathsf{k} \, \mathsf{i} = \mathsf{k}$. So $\mathsf{k} \, b = \mathsf{k} \, \mathsf{i} \, b = \mathsf{i}$ for each $b$. Then for all $a$ and $b$, $a = \mathsf{k} \, a \, b = \mathsf{i} \, b = b$. So $\mathbb{A}$ has one element.
:::

::: solution exr:eftp-numerals
Let $n < m$ with $\overline{n} = \overline{m}$. By part 3 of @prop:eftp-programs, applying $\mathsf{p}_1$ $n$ times gives $\overline{0}$ from $\overline{n}$ and $\overline{m - n}$ from $\overline{m}$. So $\overline{0} = \overline{m - n}$. Now $\mathsf{p}_0$ gives $\mathsf{tt} = \mathsf{ff}$, against @lem:eftp-nontrivial.
:::

::: solution exr:eftp-halting
By @prop:eftp-arithmetic and Kleene's rules, a realizer $c$ of the sentence has $c \, \overline{n} \in \rho(H(n) \vee \neg H(n))$ for each $n$. By @chk:eftp-tripos, $\mathsf{p}_0 (c \, \overline{n}) = \mathsf{tt}$ if $n \, n \downarrow$ and $= \mathsf{ff}$ if not. A program computes $\overline{n}$ from $n$ and then this value, by fact 2 of @sec:eftp-algebras. So it decides the halting set $\{ n : n \, n \downarrow \}$, which no program decides [@rogers1967]. For one $n$, classical logic in the metatheory says that $n \, n \downarrow$ or not. In the first case $\mathsf{p} \, \mathsf{tt} \, 0$ is a realizer, and in the second case $\mathsf{p} \, \mathsf{ff} \, 0$ is one.
:::

::: solution exr:eftp-mono-epi
The function $j$ is injective and surjective, so it is a mono and an epi in $\mathsf{Asm}(\mathbb{A})$ by @prop:eftp-assemblies. A map is a mono exactly when its kernel pair has equal projections. The functor $I$ keeps finite limits by @prop:eftp-assemblies-embed, so $I j$ is a mono. If $I j$ were an epi, it would be an iso, since a topos is balanced (@prop:etop-balanced). A full and faithful functor reflects isos, so $j$ would be an iso. This contradicts @ex:eftp-nabla-not-iso.
:::

::: solution exr:eftp-induction
Put $\mathrm{add} = \lambda^* u . \, \mathsf{r} \, (\mathsf{p}_0 u) \, (\lambda^* m \, b . \, \operatorname{succ} b) \, (\mathsf{p}_1 u)$. We show $\mathrm{add} \, (\mathsf{p} \, \overline{a} \, \overline{b}) = \overline{a + b}$ by induction on $b$, with part 5 of @prop:eftp-programs. For $b = 0$ the value is $\overline{a}$. For $b + 1$ it is $\operatorname{succ} \overline{a + b} = \overline{a + b + 1}$. Then put $\mathrm{mul} = \lambda^* u . \, \mathsf{r} \, \overline{0} \, (\lambda^* m \, c . \, \mathrm{add} \, (\mathsf{p} \, c \, (\mathsf{p}_0 u))) \, (\mathsf{p}_1 u)$. The same induction gives $\overline{0}$ for $b = 0$ and $\overline{ab + a}$ for $b + 1$.
:::

::: solution exr:eftp-markov
Put
$$
\mu = \mathsf{z} \, (\lambda^* h \, d \, n . \, \operatorname{case}(\mathsf{p}_0 (d \, n), \ \mathsf{p} \, n \, (\mathsf{p}_1 (d \, n)), \ h \, d \, (\operatorname{succ} n))).
$$
By part 4 of @prop:eftp-programs, $\mu \, d \, \overline{n}$ returns $\mathsf{p} \, \overline{n} \, (\mathsf{p}_1 (d \, \overline{n}))$ if $\mathsf{p}_0 (d \, \overline{n}) = \mathsf{tt}$, and goes on with $\mu \, d \, \overline{n + 1}$ if not. The realizer is $\lambda^* u . \, \mu \, (\mathsf{p}_0 u) \, \overline{0}$.

Let $u = \mathsf{p} \, d \, e$ realize the hypothesis. By Kleene's rules, $d \, \overline{n}$ is $\mathsf{p} \, \mathsf{tt} \, a$ with $a \in \rho(R(n))$, or $\mathsf{p} \, \mathsf{ff} \, b$ with $b \in \rho(\neg R(n))$, so with $n \notin R$. If the search stops at $n$, the result realizes $\exists n \, R(n)$. It remains to see that it stops. Since $e$ realizes $\neg\neg \exists n \, R(n)$, the set of realizers of $\exists n \, R(n)$ is not empty, by @chk:eftp-tripos. So some $n_0$ lies in $R$, and the tag at $n_0$ is $\mathsf{tt}$. This step is classical: from "the set is not empty" we conclude that some $n_0$ exists, but we do not know it. The realizer does not use $n_0$; it searches.
:::

::: solution exr:eftp-choice
1. By Kleene's rules, for each $n$ we have $c \, \overline{n} = \mathsf{p} \, \overline{m} \, a$ with $a \in \rho(R(n, m))$. The numerals are distinct (@exr:eftp-numerals), so $m$ is determined; call it $f(n)$. Then $\lambda^* x . \, \mathsf{p}_0 (c \, x)$ tracks $f$, and $\lambda^* x . \, \mathsf{p}_1 (c \, x)$ realizes $\forall n \, R(n, f(n))$.
2. By @cor:intl-internal-choice, the internal axiom of choice would make $\mathsf{RT}(\mathbb{A})$ Boolean. By @prop:eftp-no-decider it is not Boolean. So the axiom of choice fails.
3. Part 1 is choice for the one object $N$ only. It works because each number has one realizer, which a program can read. The proof of @thm:intl-diaconescu applies choice to the epi onto the object of the inhabited subsets of $2$, at two subsets $U_0$ and $U_1$ that depend on $p \colon \Omega$. A realizer of such a subset does not tell a program which subset it is, so part 1 does not apply there.
:::

::: solution exr:eftp-graph-decidable
Let $g(n) = 0$ for $n \in A$ and $g(n) = 1$ if not. By part 2 of @thm:eftp-functions some $t$ has $t \, \overline{n} = \overline{g(n)}$. Put $c = \lambda^* x . \, \mathsf{p} \, (\mathsf{p}_0 (t \, x)) \, \mathsf{k}$. For $n \in A$, $c \, \overline{n} = \mathsf{p} \, \mathsf{tt} \, \mathsf{k}$, and $\mathsf{k} \in \rho(A(n))$. For $n \notin A$, $c \, \overline{n} = \mathsf{p} \, \mathsf{ff} \, \mathsf{k}$, and $\rho(\neg A(n))$ is everything. So $c$ is a realizer, and the sentence is valid by @prop:eftp-arithmetic. In $\mathsf{Eff}$ the halting set has no such $c$, because there the maps $N \to N$ are computable.
:::

::: solution exr:eftp-exponentials
Each map has a tracker, so $Y^X$ is an assembly. Evaluation $(f, x) \mapsto f(x)$ is tracked by $\lambda^* u . \, \mathsf{p}_0 u \, (\mathsf{p}_1 u)$. Let $g \colon Z \times X \to Y$ have the tracker $c$. Its transpose $z \mapsto g(z, -)$ is tracked by $\lambda^* d \, a . \, c \, (\mathsf{p} \, d \, a)$, since $\lambda^* a . \, c \, (\mathsf{p} \, d \, a)$ tracks $g(z, -)$ for $d \in E_Z(z)$. The transpose is the only function that composes with evaluation to give $g$. If $Y$ is modest and $t$ tracks $f$ and $f'$, pick $a \in E_X(x)$. Then $t \, a \in E_Y(f x) \cap E_Y(f' x)$, so $f x = f' x$ for each $x$.
:::

::: solution exr:eftp-modest-products
1. Let $a \in E_P(x) \cap E_P(x')$. For each $j$ pick $b \in E_J(j)$. Then $a \, b \in E_{X_j}(x_j) \cap E_{X_j}(x'_j)$, so $x_j = x'_j$, since $X_j$ is modest. So $x = x'$.
2. If $c$ tracks $g \colon Z \to P$, then $c \, d \in E_P(g z)$ for $d \in E_Z(z)$, so $c$ is a common tracker of the functions $g_j(z) = (g z)_j$. Conversely, let $c$ be a common tracker, and put $c' = \lambda^* d \, b . \, c \, d \, b$. Then $c' \, d \downarrow$ and $c' \, d \, b \simeq c \, d \, b \in E_{X_j}(g_j z)$. So $c' \, d \in E_P((g_j z)_j)$. Thus the family lies in $|P|$, and $z \mapsto (g_j z)_j$ is a map with tracker $c'$. The two passages are inverse to each other. We use $c'$ in place of $c$ because $c \, d$ can have no value when $|J|$ is empty.
3. Let $x \in |P|$ with $a \in E_P(x)$. Since $\mathsf{k} \in E_J(j)$ for all $j$, $a \, \mathsf{k} \in E_Y(x_j)$ for all $j$. By modesty $x$ is constant. Conversely, if $e \in E_Y(y)$, then $\mathsf{k} \, e \in E_P$ of the constant family $y$. So $y \mapsto (y)_j$ is a bijection $|Y| \to |P|$, tracked by $\mathsf{k}$. For a fixed $j_0 \in J_0$, its inverse $x \mapsto x_{j_0}$ is tracked by $\lambda^* a . \, a \, \mathsf{k}$. So $P \cong Y$.
4. Each $x \colon \{0, 1\} \to \{0, 1\}$ has $\mathsf{k} \, \mathsf{k} \in E_P(x)$, since $\mathsf{k} \, \mathsf{k} \, b \downarrow$ for all $b$. So $|P|$ has four elements and $|Y|$ has two. An iso is a bijection, so $P \not\cong Y$. The proof of part 3 used modesty to make $x$ constant.

So a product of modest sets over an assembly is again modest, even when $|J|$ is large. Over $\nabla J_0$ the product of a constant family is isomorphic to its common member. This is the start of the small complete category of modest sets [@hyland1988].
:::

::: solution exr:eftp-lean
The structure keeps application partial with `Option`. The axiom for $\mathsf{k}$ says that the two steps of $\mathsf{k} \, a \, b$ succeed with value $a$; the axioms for $\mathsf{s}$ say the same for $\mathsf{s} \, a \, b$ and $\mathsf{s} \, a \, b \, c$. The lemma `k_some` takes the value of $\mathsf{k} \, a$ out of the first axiom. The theorem `completeness` is the induction of @prop:eftp-combinatory-completeness, with the same three cases. Its first claim says that the abstraction has the same value for each value of the variable, because the variable does not occur in it. We compiled this file with Lean 4.36.0 and no imports on our test machine.

```lean
structure PCA where
  C : Type
  ap : C → C → Option C
  k : C
  s : C
  k_ax : ∀ a b, (ap k a).bind (fun f => ap f b) = some a
  s_def : ∀ a b, ((ap s a).bind (fun f => ap f b)).isSome
  s_ax : ∀ a b c,
    ((ap s a).bind (fun f => ap f b)).bind (fun g => ap g c)
      = (ap a c).bind (fun x => (ap b c).bind (fun y => ap x y))

namespace PCA

inductive Term (C : Type) where
  | var : Term C
  | const : C → Term C
  | app : Term C → Term C → Term C

variable (A : PCA)

def eval : Term A.C → A.C → Option A.C
  | .var, x => some x
  | .const c, _ => some c
  | .app t u, x => (eval t x).bind fun f => (eval u x).bind fun a => A.ap f a

def abs : Term A.C → Term A.C
  | .var => .app (.app (.const A.s) (.const A.k)) (.const A.k)
  | .const c => .app (.const A.k) (.const c)
  | .app t u => .app (.app (.const A.s) (abs t)) (abs u)

theorem k_some (a : A.C) : ∃ g, A.ap A.k a = some g ∧ ∀ b, A.ap g b = some a := by
  cases h : A.ap A.k a with
  | none =>
    have := A.k_ax a a
    rw [h] at this
    simp at this
  | some g =>
    refine ⟨g, rfl, fun b => ?_⟩
    have := A.k_ax a b
    rw [h] at this
    simpa using this

theorem s_some (a b : A.C) : ∃ f, (A.ap A.s a).bind (fun g => A.ap g b) = some f :=
  Option.isSome_iff_exists.mp (A.s_def a b)

theorem completeness (t : Term A.C) :
    ∃ f, (∀ x, A.eval (A.abs t) x = some f) ∧ ∀ a, A.ap f a = A.eval t a := by
  induction t with
  | var =>
    obtain ⟨f, hf⟩ := A.s_some A.k A.k
    refine ⟨f, fun x => ?_, fun a => ?_⟩
    · simpa [abs, eval] using hf
    · have h := A.s_ax A.k A.k a
      rw [hf] at h
      obtain ⟨g, hg, hg'⟩ := A.k_some a
      simp [hg, hg'] at h
      simpa [eval] using h
  | const c =>
    obtain ⟨g, hg, hg'⟩ := A.k_some c
    refine ⟨g, fun x => ?_, fun a => ?_⟩
    · simp [abs, eval, hg]
    · simp [eval, hg']
  | app t u iht ihu =>
    obtain ⟨f1, hf1, ht⟩ := iht
    obtain ⟨f2, hf2, hu⟩ := ihu
    obtain ⟨f, hf⟩ := A.s_some f1 f2
    refine ⟨f, fun x => ?_, fun a => ?_⟩
    · simpa [abs, eval, hf1, hf2] using hf
    · have h := A.s_ax f1 f2 a
      rw [hf] at h
      simpa [eval, ht, hu] using h

end PCA
```
:::
