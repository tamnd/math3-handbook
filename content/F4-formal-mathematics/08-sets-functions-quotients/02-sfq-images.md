---
title: Images and preimages
---

F1, Section 5.2 defined the image $f(S)$ and the preimage $f^{-1}(T)$ of sets under a function, and proved their laws. This section gives the Lean forms, proves the laws again, and shows the one pattern of proof that most of them need.

## The two definitions

For `f : α → β`, `s : Set α` and `t : Set β`, Mathlib writes `f '' s` for the image and `f ⁻¹' t` for the preimage. The marks `''` and `⁻¹'` tell them apart from the value `f x` and from an inverse function. Here are the definitions at the pin:

```lean
#print Set.image
#print Set.preimage
```

```text
def Set.image.{u, v} : {α : Type u} → {β : Type v} → (α → β) → Set α → Set β :=
fun {α} {β} f s => {x | ∃ a ∈ s, f a = x}
@[implicit_reducible] def Set.preimage.{u, v} : {α : Type u} → {β : Type v} → (α → β) → Set β → Set α :=
fun {α} {β} f s => {x | f x ∈ s}
```

They are @def:fun-image and @def:preimage of F1. The image of `s` is the set of the `x` with an `a ∈ s` such that `f a = x`. The preimage of `t` is the set of the `x` with `f x ∈ t`. @fig:sfq-image-preimage shows both for a map between two small sets.

::: figure fig:sfq-image-preimage {fig=f4-sfq-image-preimage width=1.0}
The image and the preimage under the same map `f`. Left: the set `s = {1, 3}` and its image `f '' s = {a, b}`. Right: the set `t = {a, d}` and its preimage `f ⁻¹' t = {1, 2}`. No element maps to `d`, so the image of the preimage is `{a}`, smaller than `t`.
:::

The range of `f` is `Set.range f`, the set of all its values. It is the image of the whole type: `Set.image_univ` says `f '' Set.univ = Set.range f`.

## One pattern of proof

To prove `y ∈ f '' s`, give an element of `s` and the equation. To use `hy : y ∈ f '' s`, take it apart into an `x`, a proof `hx : x ∈ s`, and a proof of `f x = y`. The pattern `rfl` in `rintro` does more: it replaces `y` by `f x` everywhere. Here is the first inclusion of @prop:fun-image-preimage of F1:

```lean
example (α β : Type) (f : α → β) (t : Set β) : f '' (f ⁻¹' t) ⊆ t := by
  rintro y ⟨x, hx, rfl⟩
  exact hx
```

After `rintro`, the goal is `f x ∈ t`, and `hx : x ∈ f ⁻¹' t` is the same statement by the definition of the preimage. The second inclusion builds a membership in an image:

```lean
example (α β : Type) (f : α → β) (s : Set α) : s ⊆ f ⁻¹' (f '' s) := by
  intro x hx
  exact ⟨x, hx, rfl⟩
```

The goal `x ∈ f ⁻¹' (f '' s)` means `f x ∈ f '' s`, and the triple `⟨x, hx, rfl⟩` gives the element `x`, the proof that it is in `s`, and the proof of `f x = f x`.

## The laws

::: theorem thm:sfq-image-preimage (Laws of images and preimages)
Let `f : α → β`, let `s s₁ s₂ : Set α`, and let `t t₁ t₂ : Set β`. Then:

1. `f '' (f ⁻¹' t) ⊆ t` and `s ⊆ f ⁻¹' (f '' s)`;
2. `f ⁻¹' (t₁ ∪ t₂) = f ⁻¹' t₁ ∪ f ⁻¹' t₂` and `f ⁻¹' (t₁ ∩ t₂) = f ⁻¹' t₁ ∩ f ⁻¹' t₂`;
3. `f ⁻¹' tᶜ = (f ⁻¹' t)ᶜ`;
4. `f '' (s₁ ∪ s₂) = f '' s₁ ∪ f '' s₂`;
5. `f '' (s₁ ∩ s₂) ⊆ f '' s₁ ∩ f '' s₂`.
:::

::: proof
Part 1 is proved above. Parts 2 and 3 hold by definition, as F1 explains: membership in a preimage is membership of `f x`, so each `∨`, `∧` and `¬` passes through. Lean accepts `rfl` as the proof:

```lean
example (α β : Type) (f : α → β) (t₁ t₂ : Set β) :
    f ⁻¹' (t₁ ∩ t₂) = f ⁻¹' t₁ ∩ f ⁻¹' t₂ := rfl
example (α β : Type) (f : α → β) (t₁ t₂ : Set β) :
    f ⁻¹' (t₁ ∪ t₂) = f ⁻¹' t₁ ∪ f ⁻¹' t₂ := rfl
```

Part 4 needs the pattern of proof in both directions:

```lean
example (α β : Type) (f : α → β) (s₁ s₂ : Set α) :
    f '' (s₁ ∪ s₂) = f '' s₁ ∪ f '' s₂ := by
  ext y
  constructor
  · rintro ⟨x, hx | hx, rfl⟩
    · exact Or.inl ⟨x, hx, rfl⟩
    · exact Or.inr ⟨x, hx, rfl⟩
  · rintro (⟨x, hx, rfl⟩ | ⟨x, hx, rfl⟩)
    · exact ⟨x, Or.inl hx, rfl⟩
    · exact ⟨x, Or.inr hx, rfl⟩
```

Part 5 is @exr:sfq-image-laws. ∎
:::

::: lean thm:sfq-image-preimage
:::

In Mathlib the parts are `Set.image_preimage_subset`, `Set.subset_preimage_image`, `Set.preimage_union`, `Set.preimage_inter`, `Set.preimage_compl`, `Set.image_union` and `Set.image_inter_subset`. The names follow the conventions of Section 5.5: the name reads the left side of the statement, and `subset` marks an inclusion.

Part 5 is an inclusion and not an equation. The constant map shows it: the sets `{0}` and `{1}` have an empty intersection, but each has the image `{0}`.

```lean
example : ∃ (s₁ s₂ : Set ℕ),
    (fun _ : ℕ => 0) '' (s₁ ∩ s₂) ≠ (fun _ : ℕ => 0) '' s₁ ∩ (fun _ : ℕ => 0) '' s₂ := by
  refine ⟨{0}, {1}, ?_⟩
  intro h
  have : (0 : ℕ) ∈ (fun _ : ℕ => 0) '' ({0} ∩ {1}) := by
    rw [h]
    exact ⟨⟨0, rfl, rfl⟩, ⟨1, rfl, rfl⟩⟩
  obtain ⟨x, ⟨h0, h1⟩, -⟩ := this
  simp at h0 h1
  omega
```

The proof assumes the equation `h`, shows that `0` is then in the left side, and takes that membership apart. It gives an `x` with `x = 0` and `x = 1`, and `omega` finds the contradiction.

## Images of concrete sets

For a concrete map and a concrete set, the image is a computation. The image of the interval $[0, 1]$ under $x \mapsto 2x$ is $[0, 2]$:

```lean
example : (fun x : ℝ => 2 * x) '' Set.Icc 0 1 = Set.Icc 0 2 := by
  ext y
  simp only [Set.mem_image, Set.mem_Icc]
  constructor
  · rintro ⟨x, ⟨h0, h1⟩, rfl⟩
    constructor <;> linarith
  · rintro ⟨h0, h1⟩
    exact ⟨y / 2, ⟨by linarith, by linarith⟩, by ring⟩
```

The first direction checks that the values lie in $[0, 2]$. The second direction is the real work: for each `y` it names the element `y / 2` that maps to it. This is the same work as a proof of surjectivity onto $[0, 2]$, and @exr:sfq-interval-images asks for more of it.

::: check chk:sfq-images
1. What does `rintro y ⟨x, hx, rfl⟩` do with a goal `f '' s ⊆ t`?
2. Why is `f ⁻¹' (t₁ ∩ t₂) = f ⁻¹' t₁ ∩ f ⁻¹' t₂` proved by `rfl`, but `f '' (s₁ ∪ s₂) = f '' s₁ ∪ f '' s₂` is not?
3. Give a map and two sets for which `f '' (s₁ ∩ s₂)` is smaller than `f '' s₁ ∩ f '' s₂`.
:::
