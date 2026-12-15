---
title: The algebraic hierarchy
---

A1 defined a vector space and a field, each as a set with operations and axioms. Groups and rings have such definitions too. Mathlib defines each of these structures as a class, and builds the larger classes from the smaller ones with `extends`. This section reads a few of these classes, and shows how to make an instance of one.

## Reading a class

The command `#print` shows a class: its parents, its fields, and its constructor. A semigroup is a type with an associative multiplication:

```lean
#print Semigroup
```

```text
class Semigroup.{u_2} (G : Type u_2) : Type u_2
number of parameters: 1
parents:
  Semigroup.toMul : Mul G
fields:
  Mul.mul : G → G → G
  Semigroup.mul_assoc : ∀ (a b c : G), a * b * c = a * (b * c)
constructor:
  Semigroup.mk.{u_2} {G : Type u_2} [toMul : Mul G] (mul_assoc : ∀ (a b c : G), a * b * c = a * (b * c)) : Semigroup G
field notation resolution order:
  Semigroup, Mul
```

The parent `Mul G` holds the operation, and `Semigroup` adds one axiom. The projection `Semigroup.toMul` is an instance, so each semigroup gives a multiplication by instance search. A monoid has the parents `One`, `Mul`, `Semigroup`, `MulOneClass` and `NPow`, and eight fields. A group extends a monoid with an inverse:

```lean
#check @Group.mk
```

```text
@Group.mk : {G : Type u_1} → [toDivInvMonoid : DivInvMonoid G] → (∀ (a : G), a⁻¹ * a = 1) → Group G
```

To make a group, you give a `DivInvMonoid`, which is a monoid with an inverse and a division, and one axiom: the inverse is a left inverse. The class `Field` has 54 fields, from `Zero.zero` to the axioms of the cast from the rational numbers. Nobody gives 54 fields by hand. The larger classes are made from smaller instances, and most fields have a value by default.

::: definition def:cls-algebraic-hierarchy (Algebraic hierarchy) {lean="none: a family of classes of Mathlib, not one declaration"}
The **algebraic hierarchy** of Mathlib is the family of classes of algebra, such as `Monoid`, `Group`, `Ring`, `Field` and `Module`. Each class extends others, and each projection to a parent is an instance. Thus an instance of a class gives instances of each class above it.
:::

The hierarchy is a graph, not a tree. A ring extends a semiring and an additive group, and a field extends a commutative ring and a division ring. @fig:cls-opening showed a part of it, and the diamonds of Section 4.4 come from the places where two paths meet.

## Making a group

The constructor of `Group` asks for more than the axioms of A1, since it asks for a division and powers. Mathlib has functions that make an instance from a short list of axioms. `Group.ofLeftAxioms` takes a multiplication, an inverse and a one, with three axioms:

```lean
#check @Group.ofLeftAxioms
```

```text
@Group.ofLeftAxioms : {G : Type u_1} →
  [inst : Mul G] →
    [inst_1 : Inv G] →
      [inst_2 : One G] →
        (∀ (a b c : G), a * b * c = a * (b * c)) → (∀ (a : G), 1 * a = a) → (∀ (a : G), a⁻¹ * a = 1) → Group G
```

These axioms put the one and the inverse on the left only. The laws $a \cdot 1 = a$ and $a \cdot a^{-1} = 1$ follow from them, and `Group.ofLeftAxioms` contains that proof. With it, a monoid becomes a group when each element has a left inverse.

::: proposition prop:cls-group-from-monoid (A monoid with left inverses is a group) {lean="none: a definition of the text, F4.groupOfMonoid"}
Let $G$ be a monoid, and let $i : G \to G$ be a function with $i(a) \cdot a = 1$ for each $a$. Then $G$ with the inverse $i$ is a group.
:::

::: proof
```lean
namespace F4
@[instance_reducible]
def groupOfMonoid {G : Type} [Monoid G] (inv : G → G) (h : ∀ a : G, inv a * a = 1) : Group G :=
  letI : Inv G := ⟨inv⟩
  Group.ofLeftAxioms mul_assoc one_mul h
end F4
```

The line `letI` makes `inv` the instance of `Inv G` for the rest of the term, so that `a⁻¹` in the type of the third axiom means `inv a`. The axioms are `mul_assoc` and `one_mul` of the monoid, and the hypothesis `h`.
:::

The attribute `@[instance_reducible]` tells Lean that it may unfold the definition during instance search, as it unfolds an instance. Without it, Lean warns that a definition of class type is semireducible. A definition such as `groupOfMonoid` is not an instance itself, so you use it with `letI` or in an `instance` declaration. @exr:cls-zmod5 makes a group of five elements in this way, with each axiom proved by `decide`.

## Vector spaces

A1 defined a vector space as a set $V$ with an addition, a scalar multiplication and eight axioms (@def:vector-space), and then let the scalars come from any field (@def:field). Mathlib has no class `VectorSpace`. It has `Module R M`, for a semiring `R` and a commutative additive monoid `M`:

```lean
#print Module
```

```text
class Module.{u, v} (R : Type u) (M : Type v) [Semiring R] [AddCommMonoid M] : Type (max u v)
number of parameters: 4
parents:
  Module.toDistribMulAction : DistribMulAction R M
fields:
  SMul.smul : R → M → M
  SemigroupAction.mul_smul : ∀ (x y : R) (b : M), (x * y) • b = x • y • b
  MulAction.one_smul : ∀ (b : M), 1 • b = b
  DistribMulAction.smul_zero : ∀ (a : R), a • 0 = 0
  DistribMulAction.smul_add : ∀ (a : R) (x y : M), a • (x + y) = a • x + a • y
  Module.add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x
  Module.zero_smul : ∀ (x : M), 0 • x = 0
constructor:
  Module.mk.{u, v} {R : Type u} {M : Type v} [Semiring R] [AddCommMonoid M] [toDistribMulAction : DistribMulAction R M]
    (add_smul : ∀ (r s : R) (x : M), (r + s) • x = r • x + s • x) (zero_smul : ∀ (x : M), 0 • x = 0) : Module R M
field notation resolution order:
  Module, DistribMulAction, MulAction, SemigroupAction, SMul
```

The class does not ask for a field or for a group. The same class gives modules over a ring, such as abelian groups as modules over `ℤ`, and vector spaces. A vector space over a field `K` is written `[Field K] [AddCommGroup V] [Module K V]`: three instance arguments in place of one definition.

::: proposition prop:cls-module-is-vector-space (A module over a field is a vector space) {lean="none: eight lemmas of Mathlib, not one declaration"}
Let $K$ be a field, $V$ an additive commutative group, and `Module K V` an instance. Then $V$ with the scalar multiplication `•` satisfies the eight axioms of @def:vector-space, with scalars in $K$ as in @sec:other-fields.
:::

::: proof
Each axiom is a lemma of Mathlib, which instance search applies to `V`:

```lean
section
variable {K V : Type} [Field K] [AddCommGroup V] [Module K V]
example (u v : V) : u + v = v + u := add_comm u v
example (u v w : V) : u + v + w = u + (v + w) := add_assoc u v w
example (v : V) : v + 0 = v := add_zero v
example (v : V) : v + -v = 0 := add_neg_cancel v
example (v : V) : (1 : K) • v = v := one_smul K v
example (a b : K) (v : V) : (a * b) • v = a • b • v := mul_smul a b v
example (a : K) (u v : V) : a • (u + v) = a • u + a • v := smul_add a u v
example (a b : K) (v : V) : (a + b) • v = a • v + b • v := add_smul a b v
end
```

The first four come from `AddCommGroup V`, and the last four from `Module K V`.
:::

The lemma `add_comm` is stated for each additive commutative magma, and `smul_add` for each type with a distributive scalar action. Instance search finds the path from `AddCommGroup V` up to these small classes. A lemma proved once for the smallest class that it needs applies to each class below it. This is the reason for the many small classes of the hierarchy.

::: check chk:cls-hierarchy
1. Which fields must you give to `Group.mk`?
2. Why does Mathlib have `Module` and no class for vector spaces?
3. The lemma `add_comm` needs an `AddCommMagma`. How does Lean find one for a vector space `V`?
:::
