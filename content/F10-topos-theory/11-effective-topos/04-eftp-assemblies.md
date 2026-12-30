---
title: Assemblies and modest sets
---

In this section $\mathbb{A}$ is a nontrivial partial combinatory algebra. An assembly is a set whose elements come with evidence: elements of $\mathbb{A}$ that a program can read. A map of assemblies is a function that a program follows on the evidence. Assemblies are the $\neg\neg$-separated objects of the topos that @sec:eftp-topos builds, and they give a first view of it.

::: definition def:eftp-assembly (Assembly) {lean="none: this chapter has no Lean ties"}
An **assembly** $X$ over $\mathbb{A}$ is a set $|X|$ with a function $E_X$ from $|X|$ to the subsets of $\mathbb{A}$ such that $E_X(x) \ne \varnothing$ for each $x$. The elements of $E_X(x)$ are the **realizers** of $x$. A *map* $f : X \to Y$ of assemblies is a function $f : |X| \to |Y|$ for which some $t \in \mathbb{A}$ satisfies
$$ t \, a \in E_Y(f(x)) \quad \text{for all } x \in |X| \text{ and all } a \in E_X(x) . $$
Such an element $t$ is a *tracker* of $f$. The assemblies and their maps form the category $\mathsf{Asm}(\mathbb{A})$.
:::

The condition $t \, a \in E_Y(f(x))$ includes the claim that $t \, a$ has a value. A tracker need not be unique, and it is not part of the map: two maps are equal when they are equal as functions. If $t$ tracks $f$ and $t'$ tracks $g : Y \to Z$, then $\lambda^* a . \, t' (t \, a)$ tracks $g f$, and $\mathsf{i}$ tracks each identity. So $\mathsf{Asm}(\mathbb{A})$ is a category, and a functor $|{-}|$ to sets forgets the realizers.

Four assemblies recur.

- For a set $Y$, the assembly $\nabla Y$ has $|\nabla Y| = Y$ and $E(y) = \mathbb{A}$. Each function $|X| \to Y$ is a map $X \to \nabla Y$, tracked by $\mathsf{i}$.
- The assembly $U$ has $|U| = \mathbb{A}$ and $E_U(a) = \{ a \}$.
- The assembly $N$ has $|N| = \mathbb{N}$ and $E_N(n) = \{ \overline{n} \}$.
- The assembly $2$ has $|2| = \{0, 1\}$, $E_2(0) = \{ \mathsf{tt} \}$ and $E_2(1) = \{ \mathsf{ff} \}$.

::: example ex:eftp-parity-map (A tracked map)
The parity function $N \to 2$ is a map. A tracker is $t = \lambda^* n . \, \mathsf{r} \, \mathsf{tt} \, (\lambda^* m \, b . \, b \, \mathsf{ff} \, \mathsf{tt}) \, n$. Indeed, $\mathsf{tt} \, \mathsf{ff} \, \mathsf{tt} = \mathsf{ff}$ and $\mathsf{ff} \, \mathsf{ff} \, \mathsf{tt} = \mathsf{tt}$, so the step function swaps the two truth values. By part 5 of @prop:eftp-programs and induction on $n$, $t \, \overline{0} = \mathsf{tt}$ and $t \, \overline{n+1}$ is the swap of $t \, \overline{n}$. @fig:eftp-assembly draws the two assemblies and the tracker.
:::

::: figure fig:eftp-assembly {fig=f10-eftp-assembly width=0.85}
The assembly $N$, cut off at $5$, the assembly $2$ with its elements named "even" and "odd", and the parity map. The tracker $t$ sends the one realizer $\overline{n}$ of $n$ to the one realizer of the parity of $n$.
:::

::: proposition prop:eftp-assemblies (Limits, monos and epis of assemblies) {lean="none: this chapter has no Lean ties"}
Let $\mathbb{A}$ be a nontrivial partial combinatory algebra.

1. $1 = (\{ \ast \}, \ast \mapsto \mathbb{A})$ is a terminal object of $\mathsf{Asm}(\mathbb{A})$.
2. The product of $X$ and $Y$ is $|X| \times |Y|$ with $E(x, y) = \{ \mathsf{p} \, a \, b : a \in E_X(x), \ b \in E_Y(y) \}$.
3. The equalizer of $f, g : X \to Y$ is the set $\{ x : f(x) = g(x) \}$ with $E_X$ restricted to it.
4. A map is a mono exactly when it is injective, and an epi exactly when it is surjective.

So $\mathsf{Asm}(\mathbb{A})$ has finite limits, and $|{-}|$ keeps them.
:::

::: proof
*1.* Each function $|X| \to \{ \ast \}$ is tracked by $\mathsf{i}$, and there is only one such function.

*2.* The projections are tracked by $\mathsf{p}_0$ and $\mathsf{p}_1$, by @prop:eftp-programs. If $t$ tracks $f : Z \to X$ and $t'$ tracks $g : Z \to Y$, then $\lambda^* c . \, \mathsf{p} \, (t \, c) \, (t' \, c)$ tracks $z \mapsto (f(z), g(z))$. This is the only function that agrees with $f$ and $g$ after the projections.

*3.* The inclusion is tracked by $\mathsf{i}$. If $h : Z \to X$ has $f h = g h$, then $h$ takes values in the subset, and each tracker of $h$ tracks the new map.

*4.* Injective maps are monos and surjective maps are epis, since maps are functions. Let $f : X \to Y$ be a mono, and let $f(x) = f(x')$. Pick $b \in E_X(x)$ and $b' \in E_X(x')$. The function $\ast \mapsto x$ is a map $1 \to X$, tracked by $\mathsf{k} \, b$, since $\mathsf{k} \, b \, a = b$. The same holds for $x'$. The two maps agree after $f$, so $x = x'$. Now let $f$ be an epi. Let $u, v : Y \to \nabla \{0, 1\}$ be the function that is $1$ exactly on $f[|X|]$ and the constant function $1$. Both are maps, and $u f = v f$. So $u = v$, and $f$ is surjective.
:::

::: example ex:eftp-nabla-not-iso (Mono and epi, not iso)
The identity function $\mathbb{N} \to \mathbb{N}$ is a map $N \to \nabla \mathbb{N}$, tracked by $\mathsf{i}$. It is a mono and an epi by part 4. A map back would need $t$ with $t \, \mathsf{k} = \overline{n}$ for each $n$, as $\mathsf{k} \in E_{\nabla \mathbb{N}}(n)$. Then $\overline{0} = \overline{1}$. But $\mathsf{p}_0 \overline{0} = \mathsf{tt}$ and $\mathsf{p}_0 \overline{1} = \mathsf{ff}$, and $\mathsf{tt} \ne \mathsf{ff}$ by @lem:eftp-nontrivial. So the map is not an iso.
:::

In a topos, each mono that is also an epi is an iso. This follows from part 3 of @prop:etop-exactness, since an effective epi that is a mono is an iso. So $\mathsf{Asm}(\mathbb{A})$ is not a topos. The next example shows a second fault, which @sec:eftp-objects repairs.

## An equivalence relation without a quotient

Let $h : \mathbb{A} \to \{0, 1\}$ be given by $h(\mathsf{k}) = 0$, by $h(a) = 1$ if $a \ne \mathsf{k}$ and $a \, a = \mathsf{tt}$, and by $h(a) = 0$ in the other cases. No element $c$ satisfies "$c \, a = \mathsf{tt}$ exactly when $h(a) = h(\mathsf{k})$" for all $a$. Indeed, $\mathsf{k} \, \mathsf{k} \, b = \mathsf{k}$ for each $b$, so $\mathsf{k} \, \mathsf{k} = \mathsf{k}$ would give $\mathsf{k} \, b = \mathsf{k}$ for all $b$. Then $b = \mathsf{k} \, b \, c = \mathsf{k} \, c$ for all $b, c$, and $\mathbb{A}$ would be trivial. So $\mathsf{k} \, \mathsf{k} \ne \mathsf{tt}$, and $c = \mathsf{k}$ fails at $a = \mathsf{k}$. For $c \ne \mathsf{k}$ we have $c \, c = \mathsf{tt}$ exactly when $h(c) = 1 \ne h(\mathsf{k})$, so $c$ fails at $a = c$.

Let $R$ be the assembly with $|R| = \mathbb{A} \times \mathbb{A}$ and $E_R(a, b) = \{ \mathsf{p} \, a \, (\mathsf{p} \, b \, w_{ab}) \}$, where $w_{ab} = \mathsf{tt}$ if $h(a) = h(b)$ and $w_{ab} = \mathsf{ff}$ if not. The function $(a, b) \mapsto (a, b)$ is a mono $R \to U \times U$, tracked by $\lambda^* u . \, \mathsf{p} \, (\mathsf{p}_0 u) \, (\mathsf{p}_0 (\mathsf{p}_1 u))$.

::: example ex:eftp-no-quotient (Not a kernel pair)
$R$ is an internal equivalence relation on $U$ in the sense of @def:gira-equivalence-relation. A pair of maps $g_1, g_2 : T \to U$ factors through $R$ when some element computes $w_{g_1(x) g_2(x)}$ from the realizers of $x$. For $g_1 = g_2$ the value is $\mathsf{tt}$. A swap of the first two parts of a realizer gives symmetry. For transitivity, the value for $(a, c)$ is $\mathsf{xn} \, w_{ab} \, w_{bc}$ with $\mathsf{xn} = \lambda^* u \, v . \, u \, v \, (v \, \mathsf{ff} \, \mathsf{tt})$.

But $R$ is not the kernel pair of any map $q : U \to Q$. That kernel pair is the pullback of $q$ along $q$, by parts 2 and 3 of @prop:eftp-assemblies. It has the realizers $\mathsf{p} \, a \, b$. An iso over $U \times U$ between it and $R$ is the identity function on $\mathbb{A} \times \mathbb{A}$, as monos are injective. Let $t$ track it. Then $c = \lambda^* a . \, \mathsf{p}_1 (\mathsf{p}_1 (t \, (\mathsf{p} \, a \, \mathsf{k})))$ has $c \, a = w_{a \mathsf{k}}$, which we showed impossible. By part 4 of @prop:etop-exactness, $\mathsf{Asm}(\mathbb{A})$ is again not a topos.
:::

## Modest sets

::: definition def:eftp-modest (Modest set, partial equivalence relation) {lean="none: this chapter has no Lean ties"}
An assembly $X$ is a **modest set** if $E_X(x) \cap E_X(x') = \varnothing$ whenever $x \ne x'$. A **partial equivalence relation** on $\mathbb{A}$ is a symmetric and transitive relation $\sim$ on $\mathbb{A}$. Its *domain* is the set of $a$ with $a \sim a$.
:::

In a modest set, a realizer determines the element it realizes. So $N$, $U$ and $2$ are modest, and $\nabla Y$ is modest only if $Y$ has at most one element. A partial equivalence relation $\sim$ gives the modest set whose elements are the classes $[a]$ of the domain, with $E([a]) = [a]$. Each modest set $X$ arises in this way, up to iso. Put $a \sim b$ when $a, b \in E_X(x)$ for one $x$. Then $x \mapsto E_X(x)$ is a bijection from $|X|$ onto the classes, and $\mathsf{i}$ tracks it and its inverse. Modest sets carry the data types of programming: a datum is an element of the set, and a realizer is a code of it.

::: check chk:eftp-assemblies
Which functions $f : \mathbb{N} \to \mathbb{N}$ are maps $\nabla \mathbb{N} \to N$? Which are maps $N \to \nabla \mathbb{N}$? You may use that the numerals are distinct, which is @exr:eftp-numerals.
:::
