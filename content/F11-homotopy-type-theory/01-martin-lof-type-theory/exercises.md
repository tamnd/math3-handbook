---
title: Exercises
---

::: exercise exr:mltt-unit-eliminator {level=1}
Write the eliminator of $\mathbf{1}$ with its computation rule. Then prove that every $x : \mathbf{1}$ is equal to $\star$: give an element of $\Pi(x : \mathbf{1})\, (x = \star)$, and name its motive and its case.
:::

::: exercise exr:mltt-double-pred {level=1}
Define $\mathrm{double} : \mathbb{N} \to \mathbb{N}$ with $\mathrm{double}(n) = 2n$, and the predecessor $\mathrm{pred}_{\mathbb{N}} : \mathbb{N} \to \mathbb{N}$ with $\mathrm{pred}_{\mathbb{N}}(0) \equiv 0$, both by the eliminator of $\mathbb{N}$. Compute $\mathrm{double}(3)$ and $\mathrm{pred}_{\mathbb{N}}(3)$ step by step, and name the rule of each step.
:::

::: exercise exr:mltt-sum-maps {level=1}
Let $A$, $B$ and $C$ be types. Define a function $\Phi : (A + B \to C) \to (A \to C) \times (B \to C)$ and a function $\Psi$ in the other direction. Show that $\Phi(\Psi(u)) = u$ for each $u$, and that $\Psi(\Phi(h))(x) = h(x)$ for each $h$ and each $x : A + B$. Which of these hold by a judgement on a pair $u \equiv (f, g)$?
:::

::: exercise exr:mltt-swap-product {level=1}
Define $\mathrm{swap} : A \times B \to B \times A$ with the projections. Compute $\mathrm{swap}(\mathrm{swap}((a, b)))$. For a variable $w : A \times B$, is $\mathrm{swap}(\mathrm{swap}(w)) \equiv w$? If not, give a path.
:::

::: exercise exr:mltt-smallest-universe {level=1}
Show by the rules of @sec:mltt-universes that $\Pi(A : \mathcal{U}_0)\, (A \to A)$ is a type of $\mathcal{U}_1$. Explain why the rules do not make it a type of $\mathcal{U}_0$, and give one element of it.
:::

::: exercise exr:mltt-sum-assoc {level=2}
Define maps in both directions between $(A + B) + C$ and $A + (B + C)$, and prove that both composites are equal to the identity at each point.
:::

::: exercise exr:mltt-two-sum {level=2}
Do the same for $\mathbf{2}$ and $\mathbf{1} + \mathbf{1}$. One of the two composites needs the eliminator of $\mathbf{1}$. Which one, and why?
:::

::: exercise exr:mltt-sigma-swap {level=2}
Let $R(x, y)$ be a type for $x : A$ and $y : B$. Define maps in both directions between $\Sigma(x : A)\, \Sigma(y : B)\, R(x, y)$ and $\Sigma(y : B)\, \Sigma(x : A)\, R(x, y)$, and prove that both composites are equal to the identity at each point.
:::

::: exercise exr:mltt-add-laws {level=2}
Prove that addition on $\mathbb{N}$ is associative and commutative: give elements of $\Pi(l, m, n : \mathbb{N})\, ((l + m) + n = l + (m + n))$ and of $\Pi(m, n : \mathbb{N})\, (m + n = n + m)$. Use @ex:mltt-zero-plus, and prove first that $\mathrm{succ}(m) + n = \mathrm{succ}(m + n)$.
:::

::: exercise exr:mltt-int-add {level=2}
Define the addition $z + w$ on $\mathbb{Z}$ by recursion on $w$: add nothing at $\mathrm{zero}$, apply $\mathrm{succ}$ $n + 1$ times at $\mathrm{pos}(n)$, and apply $\mathrm{pred}$ $n + 1$ times at $\mathrm{neg}(n)$. Write $1 := \mathrm{pos}(0)$. Prove $z + 1 = \mathrm{succ}(z)$ for each $z$. Then prove $1 + z = \mathrm{succ}(z)$ for each $z$, with @prop:mltt-int-successor at one step.
:::

::: exercise exr:mltt-count-forms {level=2 compute=true}
In this exercise, a closed normal form of $\Pi(x : \mathrm{Fin}(3))\, \mathrm{Fin}(2)$ is a case table: a case analysis on $x$ with a closed normal element of $\mathrm{Fin}(2)$ in each case. A closed normal form of a Σ-type is a pair of closed normal forms. Count the closed normal forms of $\Pi(x : \mathrm{Fin}(3))\, \mathrm{Fin}(2)$ and of $\Sigma(x : \mathrm{Fin}(4))\, \mathrm{Fin}(x)$, first by hand and then with a program. Here $x$ in $\mathrm{Fin}(x)$ stands for its name, a number from 0 to 3. The numbers are 8 and 6.
:::

::: exercise exr:mltt-j-from-based {level=2}
Derive path induction from based path induction. Let $C(x, y, p)$ be a motive of J with values in $\mathcal{U}$, and let $c : \Pi(x : A)\, C(x, x, \mathrm{refl}_x)$. Use only @thm:mltt-based-induction to build $g : \Pi(x, y : A)\, \Pi(p : x = y)\, C(x, y, p)$ with $g(x, x, \mathrm{refl}_x) \equiv c(x)$.
:::

::: exercise exr:mltt-fin-sum {level=2}
Define maps in both directions between $\mathrm{Fin}(m) + \mathrm{Fin}(n)$ and $\mathrm{Fin}(m + n)$, by recursion on $n$, and prove that both composites are equal to the identity at each point. Check that your map sends the element named $i$ of $\mathrm{Fin}(m)$ to $i$ and the element named $j$ of $\mathrm{Fin}(n)$ to $m + j$.
:::

::: exercise exr:mltt-loop-fails {level=3}
Let $x : A$ and $q : x = x$. Find the exact step at which a proof by path induction of $q = \mathrm{refl}_x$ fails. Then let $r := h(x, x, q)$, the path $(x, \mathrm{refl}_x) = (x, q)$ in $\Sigma(z : A)\, (x = z)$ from @eq:mltt-h. Prove that the image of $r$ under $\mathrm{pr}_1$ is equal to $q$, and explain why $r$ does not give a path $q = \mathrm{refl}_x$.
:::

::: exercise exr:mltt-lean-based {level=2 lean=true}
In Lean, state based path induction for `Eq` with a motive in any universe `Sort v`, and prove it with `Eq.rec`. Then check the computation rule of @thm:mltt-based-induction with `rfl`.

```lean
universe u v

def basedInd {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v)
    (c : C a rfl) {x : α} (p : a = x) : C x p :=
  sorry

example {α : Sort u} {a : α} (C : (x : α) → a = x → Sort v) (c : C a rfl) :
    basedInd C c rfl = c := by
  sorry
```
:::

## Talk about it

- Tell a friend the difference between $n + 0 \equiv n$ and $0 + n = n$. Which one does a checker find by itself, and what does the other one need?
- The table of @sec:mltt-axioms puts the η-rule of functions on the left and the η-rule of pairs on the right. Would you make another choice? What would a checker gain, and what would it have to do?
- Why does the "choice" of @thm:mltt-choice-map not need an axiom, when the axiom of choice of set theory is an axiom?
- *Teach it.* Explain at a blackboard why path induction cannot prove that every loop is $\mathrm{refl}$. Write the motive that one would like to use, and point to the term that is not well typed. Then draw @fig:mltt-j and @fig:mltt-based, and say why a loop has no free end.
- Project: Write your own program, in a language of your choice, that lists the closed normal forms of Π-types and Σ-types over $\mathrm{Fin}(n)$ with any family of finite types. Compare it with the Go package of @exr:mltt-count-forms. Check on ten families $B$ that the counts are the product and the sum of the sizes of the types $B(k)$. Then count the closed normal forms of $\Sigma(x : \mathrm{Fin}(3))\, (\mathrm{Fin}(x) \to \mathrm{Fin}(2))$, where a function out of $\mathrm{Fin}(x)$ is again a case table.
