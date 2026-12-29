---
title: Winding numbers
---

The map $\mathrm{encode}(\mathrm{base}, -)$ counts how often a loop goes around the circle. This section gives it a name and its rules. With them we compute the winding number of a word in $\mathrm{loop}$ and $\mathrm{loop}^{-1}$ one letter at a time, as on the stair of @sec:scir-opening.

::: definition def:scir-winding (Winding number) {lean="none: Lean has no higher inductive types; Mathlib has a winding number for loops in the topological circle, used in the Lean exercise"}
The **winding number of a loop** $p : \mathrm{base} = \mathrm{base}$ is
$$ \mathrm{wind}(p) := \mathrm{encode}(\mathrm{base}, p) \equiv \mathrm{transport}^{\mathrm{code}}(p, \mathrm{zero}) : \mathbb{Z} . $$
:::

::: proposition prop:scir-winding (Rules for the winding number) {lean="none: Lean has no higher inductive types and no univalence, so this map has no counterpart there"}
Let $p, q : \mathrm{base} = \mathrm{base}$ and $z : \mathbb{Z}$.

1. $\mathrm{wind}(\mathrm{loop}^z) = z$ and $p = \mathrm{loop}^{\mathrm{wind}(p)}$, so $\mathrm{wind}$ is an equivalence with the inverse $z \mapsto \mathrm{loop}^z$.
2. $\mathrm{transport}^{\mathrm{code}}(q, z) = z + \mathrm{wind}(q)$.
3. $\mathrm{wind}(\mathrm{refl}) \equiv \mathrm{zero}$ and $\mathrm{wind}(p \bullet q) = \mathrm{wind}(p) + \mathrm{wind}(q)$.
4. Let $\varepsilon_1, \dots, \varepsilon_m$ be signs in $\{1, -1\}$, let $s_i := \mathrm{succ}$ if $\varepsilon_i = 1$ and $s_i := \mathrm{pred}$ if $\varepsilon_i = -1$. Then
$$ \mathrm{wind}\bigl(\mathrm{loop}^{\varepsilon_1} \bullet \cdots \bullet \mathrm{loop}^{\varepsilon_m}\bigr) = s_m\bigl(\cdots s_1(\mathrm{zero}) \cdots\bigr) , $$
where the concatenation is grouped from the left, $\mathrm{loop}^{1} := \mathrm{loop}$ and $\mathrm{loop}^{-1}$ is the inverse.

The proof uses the univalence axiom for $\mathcal{U}_0$ and function extensionality.
:::

::: proof
Part 1. By @thm:scir-loops, $\mathrm{wind} \equiv \mathrm{encode}(\mathrm{base}, -)$ is an equivalence with the inverse $z \mapsto \mathrm{loop}^z$. The two paths are the two homotopies of this inverse.

Part 2. By part 1, $q = \mathrm{loop}^{\mathrm{wind}(q)}$. Apply $r \mapsto \mathrm{transport}^{\mathrm{code}}(r, z)$ to this path, and then use @lem:scir-transport-powers with $w := \mathrm{wind}(q)$.

Part 3. The first claim is the computation rule of transport at $\mathrm{refl}$. For the second, part 1 of @prop:pths-transport-laws and part 2 give
$$ \mathrm{wind}(p \bullet q) = \mathrm{transport}^{\mathrm{code}}\bigl(q, \mathrm{transport}^{\mathrm{code}}(p, \mathrm{zero})\bigr) = \mathrm{wind}(p) + \mathrm{wind}(q) . $$

Part 4. We use induction on $m$. For $m = 0$ the word is $\mathrm{refl}$, and both sides are $\mathrm{zero}$. Let $r$ be the word of the first $m$ letters. The word with $m + 1$ letters is $r \bullet \mathrm{loop}^{\varepsilon_{m+1}}$. For $m = 0$ this holds up to the unit law. By part 1 of @prop:pths-transport-laws, $\mathrm{wind}(r \bullet \mathrm{loop}^{\varepsilon_{m+1}}) = \mathrm{transport}^{\mathrm{code}}(\mathrm{loop}^{\varepsilon_{m+1}}, \mathrm{wind}(r))$. The path $\tau$ or $\tau'$ of @eq:scir-tau turns this into $s_{m+1}(\mathrm{wind}(r))$, and the hypothesis on $r$ finishes the step.
:::

Part 4 is the walk on the stair. Start on floor $\mathrm{zero}$, go up one floor for each letter $\mathrm{loop}$ and down one floor for each letter $\mathrm{loop}^{-1}$. The floor at the end is the winding number. By part 1, two words have the same winding number exactly when they are equal as paths.

::: example ex:scir-word-walk (A word with five letters)
Let $p := \mathrm{loop}^{-1} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop}$. By part 4 the walk visits the floors
$$ \mathrm{zero}, \ \mathrm{neg}(0), \ \mathrm{neg}(1), \ \mathrm{neg}(0), \ \mathrm{neg}(1), \ \mathrm{neg}(0) . $$
Each step is a computation of $\mathrm{succ}$ or $\mathrm{pred}$ by @eq:mltt-int-succ, for example $\mathrm{succ}(\mathrm{neg}(1)) \equiv \mathrm{neg}(0)$. So $\mathrm{wind}(p) = \mathrm{neg}(0)$, the integer $-1$, and $p = \mathrm{loop}^{-1}$ by part 1. @fig:scir-words draws this walk next to the walk of the opening.
:::

::: figure fig:scir-words {fig=f11-scir-words width=0.9}
Two walks on the floors. The horizontal axis counts the letters of a word, and the vertical axis is the floor. On the left, the word of @ex:scir-word-walk ends on floor $-1$. On the right, the word $\mathrm{loop}^3 \bullet \mathrm{loop}^{-5} \bullet \mathrm{loop}$ of @sec:scir-opening also ends on floor $-1$.
:::

In this theory each step of the walk is a path, not a judgement. The univalence axiom has no computation rule, so the term $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{zero})$ does not reduce to $\mathrm{pos}(0)$. We only have the path $\tau(\mathrm{zero})$. The integers $\mathrm{succ}(\mathrm{zero})$ and $\mathrm{pos}(0)$ themselves agree by a judgement, so the arithmetic of part 4 computes. In cubical type theory the computation rules hold by judgements also for path constructors, and transport along a path of the universe computes [@coquandhubermortberg2018; @vezzosimortbergabel2021]. We state this and do not use it.

::: pitfall pit:scir-wind-classes (A number for each path, not for each class)
Classical topology gives a winding number to each homotopy class of loops, and then proves that it is well defined. Here $\mathrm{wind}$ is defined on paths, and no quotient appears. The reason is @cor:scir-circle-groups: the type $\mathrm{base} = \mathrm{base}$ is already a set, so a path and its class carry the same information. Take a type whose loop type is not a set. A map from its loops to $\mathbb{Z}$ still factors through the set truncation by @prop:trnc-universal, since $\mathbb{Z}$ is a set.
:::

The program in `examples/F11/winding` follows part 4. It reads a word as a list of exponents and walks the floors. For words in several loops it also computes reduced words and the action of a family of permutations, which @sec:scir-bouquet uses. @exr:scir-random-words compares its winding numbers with the total turning of a path drawn in the plane.

::: check chk:scir-winding

1. Compute $\mathrm{wind}(\mathrm{loop} \bullet \mathrm{loop}^{-1} \bullet \mathrm{loop}^{-1})$ with part 4.
2. Why is $\mathrm{wind}(p^{-1})$ the negative of $\mathrm{wind}(p)$? Use part 3 and $p \bullet p^{-1} = \mathrm{refl}$.
3. Does $\mathrm{transport}^{\mathrm{code}}(\mathrm{loop}, \mathrm{zero}) \equiv \mathrm{pos}(0)$ hold by a judgement in this theory?
:::
