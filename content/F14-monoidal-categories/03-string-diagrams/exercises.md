---
title: Exercises
---

::: exercise exr:strd-layers {level=1}
Take the boxes $m \colon a \, a \to a$ and $i \colon () \to a$. Draw the picture of each formula, and write it as a list of layers: $m \circ (m \otimes 1)$, $m \circ (i \otimes m)$ and $(m \otimes 1) \circ (1 \otimes i \otimes 1)$. Which of them has more than one list?
:::

::: exercise exr:strd-formula {level=1}
Let $f \colon a \to b \, b$, $g \colon b \to ()$ and $h \colon b \to a$. For each list, find the words on the borders, draw the picture, and write a formula.

1. $((), f, ())$, $((), g, b)$, $((), h, ())$.
2. $(a, f, ())$, $((), f, b \, b)$, $(b, g, b \, b)$.
3. $((), h, b)$, $(a, g, ())$, $((), f, ())$.
:::

::: exercise exr:strd-orders {level=1}
1. Two columns have 2 and 3 boxes, each box with one strand above and one below. How many layered diagrams belong to this picture? List them as words in the letters L and R for left and right.
2. Three columns have 1, 1 and 2 boxes of the same kind. How many are there now?
:::

::: exercise exr:strd-equal {level=1}
Let $f, g \colon a \to a$ and $e \colon a \to ()$. Which of these six diagrams with the source $a \, a$ are equivalent?

1. $((), f, a)$, $(a, g, ())$.
2. $(a, g, ())$, $((), f, a)$.
3. $((), g, a)$, $(a, f, ())$.
4. $((), f, a)$, $((), g, a)$.
5. $((), e, a)$, $((), f, ())$.
6. $(a, f, ())$, $((), e, a)$.
:::

::: exercise exr:strd-floating {level=2}
Let $s \colon () \to ()$ be a box of $\Sigma$, and let $f \colon p \to q$ be any box.

1. Show that $(s \cdot q) \circ f \sim f \circ (s \cdot p)$, and the same with $s$ on the right.
2. Show that $s \cdot a \not\sim a \cdot s$ for each letter $a$.
3. Let $p = ()$ or $q = ()$. Show that then $(s \cdot q) \circ f \sim (q \cdot s) \circ f$.
:::

::: exercise exr:strd-subsets {level=2}
Let $\Sigma$ have one letter $a$ and one box $i \colon () \to a$. Write $a^n$ for the word with $n$ letters.

1. A layer $(a^j, i, a^k)$ is recorded by the number $j$. Write the interchange move as a rule for two neighbouring numbers.
2. Show that each diagram is equivalent to one with increasing numbers $j_1 < j_2 < \dots$.
3. Show that $\mathcal{D}(\Sigma)$ has exactly $\binom{n}{m}$ morphisms $a^m \to a^n$.
:::

::: exercise exr:strd-discrete {level=2}
1. Let $\Sigma$ have one letter and no boxes. Show that $\mathcal{D}(\Sigma)$ has only identity morphisms. Which monoid is it?
2. Show for each signature that every isomorphism of $\mathcal{D}(\Sigma)$ is an identity.
3. Give a signature $\Sigma$ and rules $R$ such that $\mathcal{D}(\Sigma \mid R)$ has an isomorphism between two different objects.
:::

::: exercise exr:strd-mirror {level=2}
Let $m$ and $i$ satisfy the rules of @ex:strd-monoid.

1. Which of the three rules are their own mirror image? Which ones change places?
2. A box $z \colon a \to a$ satisfies $m \circ (z \otimes 1) = z \circ m$. Prove that $z = m \circ (z i \otimes 1)$. Then write the mirror image of this statement.
3. Turn part 2 upside down. What do you get for a comonoid?
:::

::: exercise exr:strd-functor-image {level=2}
Let $(F, \varphi, \varphi_0) \colon \mathcal{C} \to \mathcal{C}'$ be a strong monoidal functor and $X$ an assignment of $\Sigma$ in $\mathcal{C}$. For a bracketed word $v$ let $\varphi_v \colon v(FX) \to F(v(X))$ be the standard map of @sec:mlch-functors, where $FX$ has the objects $F(X_a)$.

1. Define $(FX)_f$ for a box $f$, so that $FX$ is an assignment in $\mathcal{C}'$.
2. Show that $\varphi_w \circ d_{v, w}(FX) = F(d_{v, w}(X)) \circ \varphi_v$ for each diagram $d$.
3. Deduce: an equation between two diagrams that holds for $X$ holds for $FX$.
:::

::: exercise exr:strd-composite {level=2}
In @ex:strd-nested write $\eta'' = (R \eta' L) \circ \eta$ and $\varepsilon'' = \varepsilon' \circ (L' \varepsilon R')$. Draw the picture of $(\varepsilon'' L' L) \circ (L' L \eta'')$. Prove by moves and zigzag equations that it is the identity of $L' L$.
:::

::: exercise exr:strd-random {level=2 compute=true}
Write a program for @alg:strd-class. Compute the size of the class for random diagrams with the source $a \, a \, a$. First take 100 lists of 8 boxes of the kinds $a \to a$, $a \, a \to a$ and $a \to a \, a$. Then take 100 lists of 6 boxes of the kinds $a \to a$, $a \, a \to a$, $() \to a$ and $a \to ()$. Compare the largest class with $8!$ and with $6!$.
:::

::: exercise exr:strd-lean {level=2 lean=true}
Prove the rule of four boxes in Lean, for a monoidal category that is not strict. Put the cursor into the proof and look at the pictures of the widget.

```lean
import Mathlib.CategoryTheory.Monoidal.Category
import Mathlib.Tactic.Widget.StringDiagram

open CategoryTheory MonoidalCategory

example {C : Type*} [Category C] [MonoidalCategory C] {A B D A' B' D' : C}
    (f : A ⟶ B) (g : B ⟶ D) (h : A' ⟶ B') (k : B' ⟶ D') :
    (f ▷ A' ≫ B ◁ h) ≫ (g ▷ B' ≫ D ◁ k) = (f ≫ g) ▷ A' ≫ D ◁ (h ≫ k) := by
  sorry
```
:::

::: exercise exr:strd-mates {level=3}
Let $L, L', L'' \colon \mathcal{C} \to \mathcal{D}$ have the right adjoints $R$, $R'$, $R''$, with units $\eta, \eta', \eta''$ and counits $\varepsilon, \varepsilon', \varepsilon''$. The *mate* of $\theta \colon L \Rightarrow L'$ is $\hat\theta = (R \varepsilon') \circ (R \theta R') \circ (\eta R') \colon R' \Rightarrow R$.

1. Draw $\hat\theta$. Show that the mate of $1_L$ is $1_R$.
2. Let $\theta' \colon L' \Rightarrow L''$. Show that the mate of $\theta' \circ \theta$ is $\hat\theta \circ \hat\theta'$.
3. Show that $\theta \mapsto \hat\theta$ is a bijection. Deduce that two left adjoints of one functor are isomorphic.
:::

::: exercise exr:strd-trees {level=3}
Let $\Sigma$ have the letter $a$ and the box $m \colon a \, a \to a$, and let $R$ have only the associative law. Show that $\mathcal{D}(\Sigma \mid R)$ has exactly $\binom{k - 1}{n - 1}$ morphisms $a^k \to a^n$ for $k, n \ge 1$.
:::

::: exercise exr:strd-cancel {level=3}
1. Let $d$ and $e$ be parallel diagrams over $\Sigma$, and let $a$ be a letter with $d \cdot a \sim e \cdot a$. Show that $d \sim e$.
2. Find a monoidal category with morphisms $h \neq k$ and an object $A$ such that $h \otimes 1_A = k \otimes 1_A$.
:::

::: exercise exr:strd-normal-form {level=4 source=delpeuchvicary2022}
1. Let $\Sigma$ be a signature in which no source and no target is empty, and let $d$ be a diagram. Use the interchange move only in the direction from the first pair of @eq:strd-move to the second one. Show that each sequence of such moves ends, and that the last diagram depends only on the class of $d$.
2. Prove the same for a connected diagram over any signature.
:::

## Talk about it

- Teach it: explain to a friend why $s \circ t = t \circ s$ for two scalars, with two coins on a table. Then explain why a coin cannot pass a thread that lies across the table.
- Some books draw pictures from bottom to top. Which theorems and which figures of this chapter change then?
- Project: extend the Go package so that it also replaces layers by the rules of a monoid. Let it search for a proof that two trees with five leaves are equal, and draw each step.
