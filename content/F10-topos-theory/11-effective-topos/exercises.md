---
title: Exercises
---

::: exercise exr:eftp-skk {level=1}
In a partial combinatory algebra, show that $\mathsf{s} \, \mathsf{k} \, c \, a = a$ for all $a$ and $c$ such that $c \, a \downarrow$. Conclude that $\mathsf{s} \, \mathsf{k} \, \mathsf{s}$ and $\mathsf{s} \, \mathsf{k} \, (\mathsf{k} \, \mathsf{k})$ act as identities, as $\mathsf{i}$ does. In $\mathcal{K}_1$, find $c$ such that $\mathsf{s} \, \mathsf{k} \, c \, a$ has no value for each $a$.
:::

::: exercise exr:eftp-and-swap {level=1}
In the realizability tripos, give realizers of $\phi \wedge \psi \vdash \psi \wedge \phi$ and of $\phi \vee \psi \vdash \psi \vee \phi$. Check that each realizer does not depend on $\phi$ and $\psi$.
:::

::: exercise exr:eftp-nabla-two {level=1}
In $\mathsf{Asm}(\mathbb{A})$, with $\mathbb{A}$ nontrivial, find all maps $\nabla \{0, 1\} \to 2$ and all maps $2 \to \nabla \{0, 1\}$. Are $2$ and $\nabla \{0, 1\}$ isomorphic?
:::

::: exercise exr:eftp-per-mod3 {level=1}
In $\mathcal{K}_1$, let $n \sim m$ when $n \equiv m \pmod 3$. Show that $\sim$ is a partial equivalence relation, and that its modest set is isomorphic to the assembly $X$ with $|X| = \{0, 1, 2\}$ and $E_X(j) = \{ j \}$.
:::

::: exercise exr:eftp-total-commutative {level=2}
Let $\mathbb{A}$ be a partial combinatory algebra with $a \, b \simeq b \, a$ for all $a, b$. Show that $\mathbb{A}$ has one element.
:::

::: exercise exr:eftp-numerals {level=2}
Let $\mathbb{A}$ be nontrivial. Show that $\overline{n} \ne \overline{m}$ for $n \ne m$.
:::

::: exercise exr:eftp-halting {level=2}
In $\mathsf{Eff}$, let $H = \{ n : n \, n \downarrow \} \subseteq \mathbb{N}$, read as a relation as in @prop:eftp-arithmetic. Show that $\forall n \, (H(n) \vee \neg H(n))$ has no realizer. Show that $H(n) \vee \neg H(n)$ has a realizer for each single $n$.
:::

::: exercise exr:eftp-mono-epi {level=2}
Let $\mathbb{A}$ be nontrivial, and let $j \colon N \to \nabla \mathbb{N}$ be the map with $j(n) = n$. Show that $j$ is a mono and an epi in $\mathsf{Asm}(\mathbb{A})$. Show that $I j$ is a mono but not an epi in $\mathsf{RT}(\mathbb{A})$.
:::

::: exercise exr:eftp-induction {level=2}
Use $\mathsf{r}$ to give trackers of addition and of multiplication $N \times N \to N$. Prove by induction that they are trackers.
:::

::: exercise exr:eftp-markov {level=2}
Let $R \subseteq \mathbb{N}$, read as a relation as in @prop:eftp-arithmetic. Show that this form of Markov's principle is valid in $\mathsf{RT}(\mathbb{A})$:
$$ \forall n \, (R(n) \vee \neg R(n)) \wedge \neg \neg \exists n \, R(n) \Rightarrow \exists n \, R(n) . $$
Write the realizer with $\mathsf{z}$. Which step of your proof uses classical logic?
:::

::: exercise exr:eftp-choice {level=3}
Let $\mathbb{A}$ be nontrivial, let $R \subseteq \mathbb{N} \times \mathbb{N}$, read as a relation as in @prop:eftp-arithmetic, and let $c$ realize $\forall n \, \exists m \, R(n, m)$.

1. Find a map $f \colon N \to N$ in $\mathsf{Asm}(\mathbb{A})$ and an element that realizes $\forall n \, R(n, f(n))$.
2. Show that $\mathsf{RT}(\mathbb{A})$ does not satisfy the internal axiom of choice.
3. Explain why part 1 does not contradict part 2.
:::

::: exercise exr:eftp-graph-decidable {level=3}
In $\mathsf{RT}(\mathcal{P}(\mathbb{N}))$, let $A \subseteq \mathbb{N}$ be any set, read as a relation as in @prop:eftp-arithmetic. Show that $\forall n \, (A(n) \vee \neg A(n))$ is valid. Compare with @exr:eftp-halting.
:::

::: exercise exr:eftp-exponentials {level=3}
For assemblies $X$ and $Y$, let $|Y^X|$ be the set of maps $X \to Y$, and let $E(f)$ be the set of trackers of $f$. Show that $Y^X$ is an exponential in $\mathsf{Asm}(\mathbb{A})$. Show that $Y^X$ is modest if $Y$ is modest.
:::

::: exercise exr:eftp-modest-products {level=4 source=hyland1988}
Let $J$ be an assembly, and let $X_j$ be a modest set for each $j \in |J|$. Let $|P|$ be the set of families $x = (x_j)_j$ with $x_j \in |X_j|$ for which this set is not empty:
$$ E_P(x) = \{ a : a \, b \in E_{X_j}(x_j) \text{ for all } j \in |J| \text{ and } b \in E_J(j) \} . $$

1. Show that $P$ is a modest set.
2. Let $Z$ be an assembly. Show that the maps $Z \to P$ match the families of functions $g_j \colon |Z| \to |X_j|$ that have one common tracker $c$: $c \, d \, b \in E_{X_j}(g_j z)$ for all $z$, all $d \in E_Z(z)$, all $j$ and all $b \in E_J(j)$.
3. Let $J = \nabla J_0$ with $J_0 \ne \varnothing$, and let $X_j = Y$ for all $j$. Show that $P \cong Y$.
4. Show that part 3 fails for $X_j = \nabla \{0, 1\}$ and $J_0 = \{0, 1\}$. (Here $\nabla \{0, 1\}$ is not modest.)
:::

::: exercise exr:eftp-lean {level=2 lean=true}
In Lean 4 with no imports, write a partial combinatory algebra as a structure with an application `C → C → Option C` and the axioms of @def:eftp-pca. Define expressions in one variable, their evaluation and the abstraction $\lambda^*$ with the three rules of Section 11.2. Prove the case $n = 1$ of @prop:eftp-combinatory-completeness.
:::

## Talk about it

1. *Teach it.* Explain to a friend why a realizer of $\phi \vee \psi$ must say which side holds, and what this has to do with algorithms.
2. In $\mathsf{Eff}$, each map $N \to N$ is computable, but in $\mathsf{RT}(\mathcal{P}(\mathbb{N}))$ each function is a map. Which part of the algebra makes the difference?
3. Why do the assemblies not form a topos, and what does $\mathsf{RT}(\mathbb{A})$ add to repair this?
4. The topos $\mathsf{Eff}$ satisfies Markov's principle but refutes excluded middle. Which one is closer to the practice of a programmer?
