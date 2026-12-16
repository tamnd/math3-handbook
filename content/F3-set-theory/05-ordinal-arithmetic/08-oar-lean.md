---
title: Ordinal arithmetic in Lean
---

This section shows how Mathlib states the arithmetic of this chapter. As in F1, you can read it without running Lean, and the text explains each line. All the listings were checked with Lean 4 and Mathlib.

The ordinals of Mathlib are the well-orders up to isomorphism, as in @sec:wo-lean. Mathlib defines the sum and the product as the types of the orders of @def:oar-ordered-sum and @def:oar-ordered-product, and it proves the recursion equations of @def:oar-addition and @def:oar-multiplication as theorems. So it goes from the order pictures to the recursion, the reverse of our order. Mathlib writes $\omega$ as `ω`, a notation for `Ordinal.omega0`, which the line `open Ordinal in` makes available.

## Addition

```lean
open Ordinal in
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    type (Sum.Lex r s) = type r + type s :=
  type_sum_lex r s

open Ordinal in
example : (1 : Ordinal) + ω = ω := one_add_omega0

open Ordinal in
example : (1 : Ordinal) + ω ≠ ω + 1 := by
  rw [one_add_omega0]
  exact (Order.lt_add_one_iff.mpr le_rfl).ne

example (a b c : Ordinal) (h : a + b = a + c) : b = c :=
  add_left_cancel h
```

The type `α ⊕ β` holds a copy of `α` and a copy of `β`. The order `Sum.Lex r s` uses `r` on the first copy and `s` on the second, and puts each element of the first copy below each element of the second. So the first example is @prop:oar-add-type. The second and third examples are $1 + \omega = \omega \ne \omega + 1$. In the third, `rw` turns $1 + \omega$ into $\omega$, and the goal becomes $\omega \ne \omega + 1$. The lemma `Order.lt_add_one_iff` says that $a < b + 1$ exactly when $a \le b$. With `le_rfl`, the proof of $\omega \le \omega$, it gives $\omega < \omega + 1$, and `.ne` turns a strict inequality into $\ne$. The last example is left cancellation, part 4 of @prop:oar-add-laws. Mathlib proves it once for all ordered structures of this kind, which is why the name has no `Ordinal.` in front.

## Multiplication

```lean
open Ordinal in
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    type (Prod.Lex s r) = type r * type s :=
  type_prod_lex r s

open Ordinal in
example : (2 : Ordinal) * ω = ω :=
  mul_omega0 (by norm_num) (ofNat_lt_omega0 2)

open Ordinal in
example : ω * 2 = ω + ω := Ordinal.mul_two ω

example (a b c : Ordinal) : a * (b + c) = a * b + a * c := mul_add a b c
```

The order `Prod.Lex s r` on pairs in `β × α` compares the first coordinates with `s`, and then the second coordinates with `r`. Its type is $\operatorname{type}(r) \cdot \operatorname{type}(s)$, with the factors in the reverse order of the coordinates. This is @prop:oar-mul-type, where $A \otimes B$ also compares the coordinate in $B$ first. The lemma `mul_omega0` says that $a \cdot \omega = \omega$ for $0 < a < \omega$, and its two hypotheses for $a = 2$ come from `norm_num` and `ofNat_lt_omega0`. The third example is $\omega \cdot 2 = \omega + \omega$, which is not $\omega$. The last is the left distributive law, part 3 of @prop:oar-mul-laws. Mathlib has no right distributive law for ordinals, as it is false.

## Exponentiation

```lean
open Ordinal in
example (a : Ordinal) : a ^ (0 : Ordinal) = 1 := opow_zero a

open Ordinal in
example (a b : Ordinal) : a ^ (b + 1) = a ^ b * a := opow_add_one a b

open Ordinal in
example {a b : Ordinal} (ha : a ≠ 0) (hb : Order.IsSuccLimit b) :
    a ^ b = ⨆ x : Set.Iio b, a ^ x.1 :=
  opow_limit ha hb

open Ordinal in
example : (2 : Ordinal) ^ ω = ω := ofNat_opow_omega0 2

open Ordinal in
example (a b c : Ordinal) : a ^ (b + c) = a ^ b * a ^ c := opow_add a b c

open Ordinal in
example (a b c : Ordinal) : a ^ (b * c) = (a ^ b) ^ c := opow_mul a b c
```

The first three examples are the three cases of @def:oar-exponentiation. The successor case is `opow_add_one`. Mathlib also states it as `Ordinal.opow_succ`, with `Order.succ b` in place of `b + 1`, but it now marks that name as deprecated. In the limit case, `Set.Iio b` is the set of ordinals below `b`, and `⨆ x : Set.Iio b, a ^ x.1` is the supremum of $a^x$ over those $x$. The hypothesis $a \ne 0$ is there because $0^\lambda = 0$ is not the supremum of the values $0^x$, which include $0^0 = 1$. The fourth example is $2^\omega = \omega$, and the last two are parts 2 and 3 of @prop:oar-exp-laws.

## Division and the normal form

```lean
open Ordinal in
example (a b : Ordinal) : b * (a / b) + a % b = a := div_add_mod a b

open Ordinal in
example (a b : Ordinal) (hb : b ≠ 0) : a % b < b := mod_lt a hb

open Ordinal in
example (b o : Ordinal) :
    (CNF b o).foldr (fun p r ↦ b ^ p.1 * p.2 + r) 0 = o :=
  CNF.foldr b o

open Ordinal in
example : CNF ω (ω ^ (2 : Ordinal) * 2 + 3) = [(2, 2), (0, 3)] := by
  have h3 : (3 : Ordinal) < ω := ofNat_lt_omega0 3
  rw [CNF.opow_mul_add one_lt_omega0 (by norm_num) (ofNat_lt_omega0 2)
      (h3.trans_le (left_le_opow ω (by norm_num)))]
  rw [CNF.of_lt (by norm_num) h3]
```

The first two examples are @thm:oar-division: `a / b` is the quotient $q$ and `a % b` is the remainder $r$ of $a = b \cdot q + r$. The function `CNF b o` returns the base-$b$ normal form of $o$ as a list of pairs $(\beta_i, c_i)$, the exponents and the coefficients of @def:oar-normal-form. The third example says that the list gives back $o$: `foldr` runs through the list from the right, and adds $b^{\beta_i} \cdot c_i$ in front of the sum so far. This is the existence part of @thm:oar-cantor-normal-form.

The last example computes the normal form of $\omega^2 \cdot 2 + 3$. The lemma `CNF.opow_mul_add` says that the form of $b^e \cdot c + r$, for $0 < c < b$ and $r < b^e$, is the pair $(e, c)$ in front of the form of $r$. Its four hypotheses are $1 < \omega$, $2 \ne 0$, $2 < \omega$ and $3 < \omega^2$. The lemma `CNF.of_lt` then gives the form $[(0, 3)]$ of the number $3 < \omega$. The exponent is written `(2 : Ordinal)`; a plain `2` would be a natural number, and the lemma would not match.

## What is not in Mathlib

Mathlib has the epsilon numbers, as `Ordinal.epsilon` in the file on the Veblen functions, with `ε₀` for $\varepsilon_0$. It also has a type `NONote` of notations for the ordinals below $\varepsilon_0$ in Cantor normal form, with the comparison, sum and product of @sec:oar-computing. It has no hereditary base-$b$ notation and no Goodstein sequences, so @thm:oar-goodstein is not in Mathlib.
