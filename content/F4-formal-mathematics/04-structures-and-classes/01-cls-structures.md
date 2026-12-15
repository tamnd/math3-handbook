---
title: Structures
---

A point of the plane is two real numbers. A fraction is an integer, a natural number, and a proof that the natural number is not zero. In Lean, each of these is a structure: an inductive type with one constructor, whose arguments have names.

## Fields, constructor and projections

```lean
namespace F4
structure Point where
  x : ℝ
  y : ℝ
#check Point.mk
#check Point.x
end F4
```

```text
F4.Point.mk (x y : ℝ) : Point
F4.Point.x (self : Point) : ℝ
```

::: definition def:cls-structure (Structure) {lean="none: a command of Lean that declares an inductive type"}
A **structure** is an inductive type with one constructor. The arguments of the constructor are the fields of the structure, and each field has a name and a type. For each field, Lean defines a projection: a function from the structure to the type of the field.
:::

Lean makes the constructor `F4.Point.mk` and one projection for each field, `F4.Point.x` and `F4.Point.y`. There are three ways to write a point: with the constructor, with angle brackets, or with the names of the fields. With dot notation, `p.x` is `Point.x p`.

```lean
namespace F4
def p₀ : Point := Point.mk 1 2
def p₁ : Point := ⟨3, -1⟩
def p₂ : Point := { x := 0, y := 5 }
example : p₀.x = 1 := rfl
example (p : Point) : p = ⟨p.x, p.y⟩ := rfl
end F4
```

The last line holds by `rfl`. A point is the same as the point that its projections give back: this is the eta rule of structures, and the kernel uses it as a definitional equality. With the attribute `@[ext]`, Lean also proves that two structures with equal fields are equal, and the tactic `ext` uses this lemma.

```lean
namespace F4
@[ext] structure Vec2 where
  x : ℝ
  y : ℝ
#check Vec2.ext
end F4
```

```text
F4.Vec2.ext {x y : Vec2} : x.x = y.x → x.y = y.y → x = y
```

## Proofs in fields

A field can have a type in `Prop`. Then each value of the structure carries a proof, and you cannot build a value without one.

```lean
namespace F4
structure Frac where
  num : ℤ
  den : ℕ
  den_pos : 0 < den
#print Frac
def half : Frac := ⟨1, 2, by norm_num⟩
end F4
```

```text
structure F4.Frac : Type
number of parameters: 0
fields:
  F4.Frac.num : ℤ
  F4.Frac.den : ℕ
  F4.Frac.den_pos : 0 < self.den
constructor:
  F4.Frac.mk (num : ℤ) (den : ℕ) (den_pos : 0 < den) : Frac
```

The type of the third field depends on the second: `self.den` is the field `den` of the value itself. So a structure is a dependent pair with names, as in Chapter 2. @fig:cls-structure-box draws `F4.Frac` beside the rational numbers of Lean, whose `#print Rat` shows two fields of data and two proofs:

```text
structure Rat : Type
number of parameters: 0
fields:
  Rat.num : ℤ
  Rat.den : ℕ :=
    1
  Rat.den_nz : self.den ≠ 0 := by
    decide
  Rat.reduced : self.num.natAbs.Coprime self.den := by
    decide
constructor:
  Rat.mk' (num : ℤ) (den : ℕ) (den_nz : den ≠ 0 := by decide) (reduced : num.natAbs.Coprime den := by decide) : ℚ
```

::: figure fig:cls-structure-box {fig=f4-cls-structure-box width=0.85}
Two structures as boxes of fields. The data is above the line, and the proofs are below it. In `Rat`, the field `den` has the default value `1`, and the two proofs have the default `by decide`, which Lean runs when you leave them out.
:::

A value of `Rat` is a fraction in lowest terms, so two equal rational numbers have equal fields. This is why Mathlib puts the proof `reduced` in the structure: equality of rational numbers is then equality of the fields, which a program can test. The proofs take no room at run time, since Lean erases the terms of propositions when it compiles.

## Extending a structure

A structure can extend another. It gets the fields of the parent, and Lean adds a projection to the parent.

```lean
namespace F4
structure Point3 extends Point where
  z : ℝ
def q : Point3 := { x := 1, y := 2, z := 3 }
#check q.x
#check q.toPoint
end F4
```

```text
q.x : ℝ
q.toPoint : Point
```

A structure can extend two parents that share a field. Then the field appears once. @fig:cls-extends shows the case that Mathlib meets first: a monoid is a semigroup, with an associative multiplication, and it has a unit for the same multiplication.

```lean
namespace F4
structure Semigroup' (α : Type) where
  mul : α → α → α
  mul_assoc : ∀ a b c, mul (mul a b) c = mul a (mul b c)
structure Unital' (α : Type) where
  mul : α → α → α
  one : α
  one_mul : ∀ a, mul one a = a
  mul_one : ∀ a, mul a one = a
structure Monoid' (α : Type) extends Semigroup' α, Unital' α
#print Monoid'
end F4
```

```text
structure F4.Monoid' (α : Type) : Type
number of parameters: 1
parents:
  F4.Monoid'.toSemigroup' : Semigroup' α
  F4.Monoid'.toUnital' : Unital' α
fields:
  F4.Semigroup'.mul : α → α → α
  F4.Semigroup'.mul_assoc : ∀ (a b c : α), self.mul (self.mul a b) c = self.mul a (self.mul b c)
  F4.Unital'.one : α
  F4.Unital'.one_mul : ∀ (a : α), self.mul self.one a = a
  F4.Unital'.mul_one : ∀ (a : α), self.mul a self.one = a
constructor:
  F4.Monoid'.mk {α : Type} (toSemigroup' : Semigroup' α) (one : α) (one_mul : ∀ (a : α), toSemigroup'.mul one a = a)
    (mul_one : ∀ (a : α), toSemigroup'.mul a one = a) : Monoid' α
field notation resolution order:
  F4.Monoid', F4.Semigroup', F4.Unital'
```

::: figure fig:cls-extends {fig=f4-cls-extends width=0.9}
`Monoid'` extends `Semigroup'` and `Unital'`. The field `mul` is in both parents, and it appears once in `Monoid'`. The constructor takes a whole `Semigroup'`, and the fields of `Unital'` that are not in it.
:::

The two parents are not treated in the same way. The first parent is a field of the constructor, so `toSemigroup'` is a projection. The second parent overlaps the first, so Lean stores its other fields, and it defines `toUnital'` as a function that builds a `Unital'` from them. The proofs `one_mul` and `mul_one` speak about the `mul` of the first parent. This matters in Section 4.4, where two paths to one structure must give the same value.

::: check chk:cls-structures
1. Write the point $(2, 3)$ of `F4.Point` in the three ways of this section.
2. Why does `example : (⟨1, 2⟩ : F4.Point).y = 2 := rfl` hold?
3. Can you build a value of `F4.Frac` with `den := 0`? What stops you?
:::
