---
title: Lời giải
source: content/F4-formal-mathematics/08-sets-functions-quotients/solutions.md
source_hash: "b2c92f49"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sfq-sets
1. Kiểu của nó là `Set ℕ`. Theo định nghĩa, `3 ∈ {x : ℕ | x < 5}` là phát biểu `3 < 5`.
2. Mỗi tập hợp sống trong một kiểu, và mọi phần tử của nó là các hạng thức của kiểu đó. Các hạng thức `1 : ℕ` và `{1} : Set ℕ` có kiểu khác nhau, nên không kiểu nào chứa cả hai.
3. Mục tiêu `x ∈ s ↔ x ∈ t` với một biến mới `x : α`.
:::

::: answer chk:sfq-images
1. Nó đưa vào `y` và một chứng minh của `y ∈ f '' s`, tách chứng minh đó thành `x` và `hx : x ∈ s`, và thay `y` bằng `f x`. Mục tiêu trở thành `f x ∈ t`.
2. Cả hai vế đều mở ra thành vị từ `fun x => f x ∈ t₁ ∧ f x ∈ t₂`, nên sau khi tính toán chúng là cùng một hạng thức. Hai vế của luật cho ảnh có các dạng `∃ a, (a ∈ s₁ ∨ a ∈ s₂) ∧ f a = y` và `(∃ a ∈ s₁, f a = y) ∨ (∃ a ∈ s₂, f a = y)`. Chúng tương đương, nhưng là những hạng thức khác nhau, và phép tương đương cần một chứng minh.
3. Ánh xạ hằng `fun _ : ℕ => 0` với `{0}` và `{1}`, như ở Mục 8.2. Một ví dụ khác là phép bình phương trên `ℝ` với `{-1}` và `{1}`, như ở @ex:fun-image-intersection của F1.
:::

::: answer chk:sfq-functions
1. `2 = 5`. Vì điều này sai trong `ℕ`, một hàm với `f 2 = f 5` không phải là đơn ánh.
2. `F4.ofBij` lấy ánh xạ ngược của nó từ `Classical.choose`, vốn không có mã nào để chạy. `F4.shift` cho ánh xạ ngược của nó bằng công thức `x - 1`.
3. Nó là đơn ánh, vì $2a = 2b$ cho $a = b$. Nó không phải là toàn ánh: giá trị $1$ không có đầu vào nào, vì $2n$ là số chẵn.
:::

::: answer chk:sfq-finite
1. Nó in ra `2`. Tập hữu hạn tường minh `{3, 1, 3}` là `{1, 3}`, vì chèn `3` lần thứ hai không thay đổi gì.
2. Tổng là một phép gấp `+` qua một danh sách các phần tử. Mỗi thứ tự của danh sách cho cùng một kết quả, vì `+` có tính kết hợp và giao hoán, nên tổng không phụ thuộc vào danh sách. Mục 8.6 trình bày điều này như một phép nâng từ danh sách tới đa tập.
3. `Finset ℕ` là một kiểu dữ liệu. `Fintype ℕ` là một lớp, cũng là một kiểu dữ liệu, và nó không có hạng thức nào, vì `ℕ` là vô hạn. `Set.Finite s` là một mệnh đề.
:::

::: answer chk:sfq-subtypes
1. `x.val : ℝ` là con số, và `x.2 : x.val ∈ s` là chứng minh rằng nó thuộc `s`.
2. Một giá trị của `F4.sq` là một hạng thức của kiểu con, nên nó là một cặp gồm một số và một chứng minh rằng số đó không âm. Hàm trên `ℝ` trả về một số thực mà không kèm chứng minh.
3. Phát biểu thứ hai. Phát biểu thứ nhất sai, vì $(-1)^2 = 1^2$.
:::

::: answer chk:sfq-quotients
1. `Quotient.sound` cho `⟦a⟧ = ⟦b⟧` từ `a ≈ b`. `Quotient.exact` đi theo chiều ngược lại và cho `a ≈ b` từ `⟦a⟧ = ⟦b⟧`.
2. Phép nâng cần một chứng minh của `a % 5 = b % 5 → a = b`, và điều này sai với $a = 0$ và $b = 5$. Ánh xạ `fun a => a % 5` nâng được, và `a % 5` thuộc lớp của `a`, vì `(a % 5) % 5 = a % 5`.
3. Không. Các cặp `⟨1, 2, _⟩` và `⟨2, 4, _⟩` có quan hệ với nhau, nhưng mẫu số của chúng khác nhau.
:::

::: answer chk:sfq-extensionality
1. Phép cộng đệ quy theo đối số thứ hai. Vậy `x + 0` tính ra `x`, và hai hạng thức trở thành một. Trong `0 + x`, đối số thứ hai là biến `x`, và phép tính dừng lại.
2. `Quot.sound`, vì `funext` được chứng minh từ nó.
3. Hai tập hợp có cùng các phần tử có các vị từ trùng nhau tại mỗi `x` theo nghĩa `↔`. `propext` biến mỗi `↔` thành `=`, rồi `funext` cho phương trình giữa các vị từ.
:::

## Bài tập

::: solution exr:sfq-membership
Phát biểu thứ nhất là `6 % 3 = 0`, đúng bằng `rfl`. Phát biểu thứ hai là phủ định của `7 % 2 = 0`. Với phát biểu thứ ba, giả thiết `x < 3` cho `x < 5`.

```lean
example : (6 : ℕ) ∈ {x : ℕ | x % 3 = 0} := rfl
example : (6 : ℕ) ∈ {x : ℕ | x % 3 = 0} := by decide
example : (7 : ℕ) ∉ {x : ℕ | x % 2 = 0} := fun h => absurd h (by decide)
example : (7 : ℕ) ∉ {x : ℕ | x % 2 = 0} := by decide
example : {x : ℕ | x < 3} ⊆ {x : ℕ | x < 5} := by
  intro x hx
  have hx' : x < 3 := hx
  show x < 5
  omega
example : {x : ℕ | x < 3} ⊆ {x : ℕ | x < 5} := by
  intro x hx
  simp only [Set.mem_ofPred_eq] at hx ⊢
  omega
```

`decide` không dùng được cho phát biểu thứ ba, vì nó lượng từ hóa trên toàn bộ `ℕ`.
:::

::: solution exr:sfq-set-identities
```lean
example (α : Type) (s t : Set α) : s ∩ (s ∪ t) = s := by
  ext x
  constructor
  · rintro ⟨hs, _⟩
    exact hs
  · intro hs
    exact ⟨hs, Or.inl hs⟩

example (α : Type) (s t : Set α) : (s ∩ t)ᶜ = sᶜ ∪ tᶜ := by
  ext x
  simp only [Set.mem_compl_iff, Set.mem_inter_iff, Set.mem_union]
  tauto

example (α : Type) (s t : Set α) : s \ t = s ∩ tᶜ := rfl
```

Đẳng thức cuối đúng theo định nghĩa: cả hai vế đều là `{x | x ∈ s ∧ x ∉ t}`. Đẳng thức thứ hai cần luật bài trung, và `tauto` dùng nó.
:::

::: solution exr:sfq-finset-eval
```lean
#eval ({5, 1, 5, 2} : Finset ℕ)
#eval ({5, 1, 5, 2} : Finset ℕ).card
#eval (Finset.range 6).filter (fun n => n % 2 = 1)
#eval ∑ i ∈ Finset.range 4, i ^ 2
#eval (Finset.univ : Finset (Fin 3))
```

```text
{1, 5, 2}
3
{1, 3, 5}
14
{0, 1, 2}
```

Thứ tự mà một tập hữu hạn tường minh được in ra là thứ tự của một danh sách bên trong, và nó không mang ý nghĩa gì. Tổng là $0 + 1 + 4 + 9 = 14$.
:::

::: solution exr:sfq-image-laws
```lean
example (α β : Type) (f : α → β) (s₁ s₂ : Set α) :
    f '' (s₁ ∩ s₂) ⊆ f '' s₁ ∩ f '' s₂ := by
  rintro y ⟨x, ⟨h1, h2⟩, rfl⟩
  exact ⟨⟨x, h1, rfl⟩, ⟨x, h2, rfl⟩⟩

example (α β : Type) (f : α → β) (s : Set α) (t : Set β) :
    f '' s ⊆ t ↔ s ⊆ f ⁻¹' t := by
  constructor
  · intro h x hx
    exact h ⟨x, hx, rfl⟩
  · rintro h y ⟨x, hx, rfl⟩
    exact h hx

example (α β : Type) (f : α → β) (s : Set α) (t : Set β) :
    f '' s ⊆ t ↔ s ⊆ f ⁻¹' t := Set.image_subset_iff
```

Tên `Set.image_subset_iff` đọc vế trái: ảnh của một tập hợp là một tập con.
:::

::: solution exr:sfq-interval-images
```lean
example : (fun x : ℝ => x + 1) '' Set.Icc 0 1 = Set.Icc 1 2 := by
  ext y
  simp only [Set.mem_image, Set.mem_Icc]
  constructor
  · rintro ⟨x, ⟨h0, h1⟩, rfl⟩
    constructor <;> linarith
  · rintro ⟨h0, h1⟩
    exact ⟨y - 1, ⟨by linarith, by linarith⟩, by ring⟩

example : (fun x : ℝ => x ^ 2) '' Set.Icc (-1) 1 = Set.Icc 0 1 := by
  ext y
  simp only [Set.mem_image, Set.mem_Icc]
  constructor
  · rintro ⟨x, ⟨h0, h1⟩, rfl⟩
    constructor <;> nlinarith
  · rintro ⟨h0, h1⟩
    refine ⟨Real.sqrt y, ⟨?_, ?_⟩, Real.sq_sqrt h0⟩
    · linarith [Real.sqrt_nonneg y]
    · rw [Real.sqrt_le_one]
      exact h1
```

Trong chứng minh thứ hai, `nlinarith` chứng minh $x^2 \le 1$ từ $-1 \le x \le 1$ nhờ tích $(1 - x)(1 + x) \ge 0$.
:::

::: solution exr:sfq-comp-injective
```lean
example (α β γ : Type) (f : β → γ) (g : α → β)
    (hf : Function.Surjective f) (hg : Function.Surjective g) :
    Function.Surjective (f ∘ g) := by
  intro c
  obtain ⟨b, rfl⟩ := hf c
  obtain ⟨a, rfl⟩ := hg b
  exact ⟨a, rfl⟩

example (α β γ : Type) (f : α → β) (g : β → γ)
    (h : Function.Injective (g ∘ f)) : Function.Injective f := by
  intro a₁ a₂ hf
  apply h
  show g (f a₁) = g (f a₂)
  rw [hf]
```

Về ví dụ, cho `f` gửi phần tử duy nhất của một kiểu có một hạng thức tới `0 : ℕ`, và cho `g : ℕ → ℕ` là hằng. Khi đó `g ∘ f` có tập xác định chỉ có một phần tử, nên nó là đơn ánh, còn `g` thì không.
:::

::: solution exr:sfq-bool-equiv
```lean
def F4.boolFin : Bool ≃ Fin 2 where
  toFun b := if b then 1 else 0
  invFun k := decide (k = 1)
  left_inv b := by cases b <;> rfl
  right_inv k := by fin_cases k <;> rfl

#eval F4.boolFin true
#eval F4.boolFin.symm 0
```

```text
1
false
```

Mỗi trường hợp là một phép tính với các hạng thức đóng, nên `rfl` chứng minh được nó.
:::

::: solution exr:sfq-odd-sum
```lean
theorem F4.odd_sum (n : ℕ) : ∑ i ∈ Finset.range n, (2 * i + 1) = n ^ 2 := by
  induction n with
  | zero => simp
  | succ k ih =>
    rw [Finset.sum_range_succ, ih]
    ring
```

Sau phép viết lại, mục tiêu là `k ^ 2 + (2 * k + 1) = (k + 1) ^ 2`, một đẳng thức của vành giao hoán.
:::

::: solution exr:sfq-finite-set
```lean
example : {n : ℕ | n ^ 2 < 50}.Finite := by
  apply (Set.finite_lt_nat 8).subset
  intro n hn
  have hn' : n ^ 2 < 50 := hn
  show n < 8
  by_contra h
  have h8 : 8 ≤ n := not_lt.mp h
  nlinarith
```

Nếu $n \ge 8$, thì $n^2 \ge 64$, và `nlinarith` tìm ra tích này của `h8` với chính nó.
:::

::: solution exr:sfq-subtype-injon
```lean
example : Set.InjOn (fun x : ℝ => x ^ 2) {x | x ≤ 0} := by
  intro x hx y hy h
  have hx' : x ≤ 0 := hx
  have hy' : y ≤ 0 := hy
  simp only at h
  nlinarith [sq_nonneg (x - y), sq_nonneg (x + y)]

example : Set.MapsTo (fun x : ℝ => x ^ 2) {x | x ≤ 0} {x | 0 ≤ x} := by
  intro x _
  show (0 : ℝ) ≤ x ^ 2
  positivity
```

Ví dụ của Mục 8.5 nói về tập `{x | 0 ≤ x}`, và `Set.InjOn` trên một tập không nói gì về một tập khác. Cả hai chứng minh dùng cùng một ý tưởng: $x^2 = y^2$ cho $(x - y)(x + y) = 0$, và $x + y$ bằng không chỉ khi $x = y = 0$.
:::

::: solution exr:sfq-propext
```lean
theorem F4.or_false' (p : Prop) : (p ∨ False) = p :=
  propext ⟨fun h => h.elim id False.elim, fun h => Or.inl h⟩

theorem F4.or_false'' (p : Prop) : (p ∨ False) = p := by simp

#print axioms F4.or_false'
#print axioms F4.or_false''
```

```text
'F4.or_false'' depends on axioms: [propext]
'F4.or_false''' depends on axioms: [propext]
```

Cả hai chứng minh đều dùng `propext`: chứng minh thứ nhất gọi tên nó, chứng minh thứ hai dùng nó bên trong bổ đề `or_false` của tập simp, vốn là một phương trình giữa các mệnh đề.
:::

::: solution exr:sfq-mod-add
Các định nghĩa của Mục 8.6 đứng trước.

```lean
def F4.modRel (n : ℤ) : Setoid ℤ where
  r a b := a % n = b % n
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h1 h2 => h1.trans h2⟩

def F4.Mod (n : ℤ) : Type := Quotient (F4.modRel n)

def F4.Mod.mk (n : ℤ) (a : ℤ) : F4.Mod n := Quotient.mk (F4.modRel n) a

def F4.Mod.add {n : ℤ} : F4.Mod n → F4.Mod n → F4.Mod n :=
  Quotient.lift₂ (fun a b => F4.Mod.mk n (a + b)) (by
    intro a₁ b₁ a₂ b₂ ha hb
    apply Quotient.sound
    exact Int.ModEq.add ha hb)

def F4.Mod.mul {n : ℤ} : F4.Mod n → F4.Mod n → F4.Mod n :=
  Quotient.lift₂ (fun a b => F4.Mod.mk n (a * b)) (by
    intro a₁ b₁ a₂ b₂ ha hb
    apply Quotient.sound
    exact Int.ModEq.mul ha hb)

example : F4.Mod.add (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2 :=
  Quotient.sound rfl
example : F4.Mod.mul (F4.Mod.mk 5 3) (F4.Mod.mk 5 4) = F4.Mod.mk 5 2 :=
  Quotient.sound rfl
```

Giả thiết của `Quotient.lift₂` nhận hai cặp phần tử có quan hệ, `a₁ ≈ a₂` và `b₁ ≈ b₂`. Trong các ví dụ, `Quotient.sound` cần `7 % 5 = 2 % 5` và `12 % 5 = 2 % 5`, và `rfl` tính được cả hai.
:::

::: solution exr:sfq-frac-add
```lean
structure F4.Frac where
  num : ℤ
  den : ℤ
  den_ne : den ≠ 0

def F4.fracRel : Setoid F4.Frac where
  r p q := p.num * q.den = q.num * p.den
  iseqv := by
    refine ⟨fun p => rfl, fun h => h.symm, ?_⟩
    intro p q r h1 h2
    have hq := q.den_ne
    have : (p.num * r.den) * q.den = (r.num * p.den) * q.den := by
      linear_combination r.den * h1 + p.den * h2
    exact mul_right_cancel₀ hq this

def F4.Q : Type := Quotient F4.fracRel

def F4.Q.add : F4.Q → F4.Q → F4.Q :=
  Quotient.lift₂
    (fun p q => Quotient.mk F4.fracRel
      ⟨p.num * q.den + q.num * p.den, p.den * q.den, mul_ne_zero p.den_ne q.den_ne⟩)
    (by
      intro p₁ q₁ p₂ q₂ hp hq
      apply Quotient.sound
      change (p₁.num * q₁.den + q₁.num * p₁.den) * (p₂.den * q₂.den)
        = (p₂.num * q₂.den + q₂.num * p₂.den) * (p₁.den * q₁.den)
      have hp' : p₁.num * p₂.den = p₂.num * p₁.den := hp
      have hq' : q₁.num * q₂.den = q₂.num * q₁.den := hq
      linear_combination (q₁.den * q₂.den) * hp' + (p₁.den * p₂.den) * hq')
```

F1 thay đổi từng cặp một, còn `Quotient.lift₂` đòi cả hai thay đổi cùng lúc. Dòng `change` phát biểu mục tiêu dưới dạng một phương trình giữa các số nguyên. Hai giả thiết, nhân với các tích mẫu số thích hợp, cộng lại thành phương trình đó, và `linear_combination` kiểm tra điều này bằng `ring`.
:::

::: solution exr:sfq-pigeonhole
```lean
open Finset in
example (s : Finset ℕ) (hs : s.card = 6) :
    ∃ x ∈ s, ∃ y ∈ s, x ≠ y ∧ (5 : ℤ) ∣ (x : ℤ) - y := by
  have hc : (range 5).card < s.card := by simp [hs]
  have hmap : ∀ a ∈ s, a % 5 ∈ range 5 := by
    intro a _
    exact mem_range.2 (Nat.mod_lt a (by norm_num))
  obtain ⟨x, hx, y, hy, hne, hxy⟩ := exists_ne_map_eq_of_card_lt_of_maps_to hc hmap
  have h' : x % 5 = y % 5 := hxy
  exact ⟨x, hx, y, hy, hne, by omega⟩

example : ¬ ∃ x ∈ Finset.range 5, ∃ y ∈ Finset.range 5, x ≠ y ∧ x % 5 = y % 5 := by
  decide
```

Các chuồng là năm số dư. `omega` biến phương trình giữa các số dư thành quan hệ chia hết, vì nó hiểu `%` và `∣` với một số cụ thể. Ở câu (b), mỗi số nhỏ hơn 5 là số dư của chính nó, và `decide` kiểm tra 25 cặp.
:::

::: solution exr:sfq-parity-equiv
Lời giải này dùng các định nghĩa từ lời giải của @exr:sfq-mod-add.

```lean
def F4.parity : F4.Mod 2 ≃ Bool where
  toFun := Quotient.lift (fun a => decide (a % 2 = 1)) (by
    intro a b h
    have h' : a % 2 = b % 2 := h
    simp only [h'])
  invFun b := F4.Mod.mk 2 (if b then 1 else 0)
  left_inv q := by
    induction q using Quotient.ind with
    | _ a =>
      apply Quotient.sound
      show (if decide (a % 2 = 1) then (1 : ℤ) else 0) % 2 = a % 2
      rcases Int.emod_two_eq_zero_or_one a with h | h <;> simp [h]
  right_inv b := by
    cases b <;> rfl
```

Với `left_inv`, lớp của `a` phải quay trở lại. `Quotient.sound` đưa điều này về một phương trình giữa các số dư, và hai trường hợp của `a % 2` hoàn tất nó. Với `right_inv`, phép nâng tính toán trên các lớp của `0` và `1`.
:::

::: solution exr:sfq-multiset-sum
```lean
def F4.mlen : Multiset ℕ → ℕ :=
  Quotient.lift (fun l : List ℕ => l.length) (by
    intro l₁ l₂ h
    exact List.Perm.length_eq h)

example : F4.mlen ([3, 1, 4] : Multiset ℕ) = 3 := rfl

example : ¬ ∀ l₁ l₂ : List ℕ, l₁.Perm l₂ → l₁.head? = l₂.head? := by
  intro h
  have := h [1, 2] [2, 1] (List.Perm.swap 2 1 [])
  simp at this
```

Các danh sách `[1, 2]` và `[2, 1]` cho cùng một đa tập, và các mục đầu tiên của chúng là `1` và `2`. Vậy không có chứng minh nào cho `Quotient.lift`, và Mathlib không có hàm “phần tử đầu tiên” trên các đa tập.
:::

::: solution exr:sfq-funext
```lean
theorem F4.funext' {α : Type} {β : α → Type} {f g : (x : α) → β x}
    (h : ∀ x, f x = g x) : f = g := by
  let r : ((x : α) → β x) → ((x : α) → β x) → Prop := fun f g => ∀ x, f x = g x
  let app (q : Quot r) (x : α) : β x := Quot.lift (fun f => f x) (fun _ _ h => h x) q
  show app (Quot.mk r f) = app (Quot.mk r g)
  exact congrArg app (Quot.sound h)

#print axioms F4.funext'
```

```text
'F4.funext'' depends on axioms: [Quot.sound]
```

Dòng `show` được chấp nhận vì `app (Quot.mk r f)` tính ra `fun x => f x`, chính là `f`. Chứng minh này là chứng minh của `funext` trong lõi Lean, đã được in ra ở Mục 8.7, và chương về thương của *Theorem Proving in Lean 4* giải thích nó.
:::

::: solution exr:sfq-cantor
```lean
theorem F4.cantor {α : Type} (f : α → Set α) : ¬ Function.Surjective f := by
  intro hf
  obtain ⟨a, ha⟩ := hf {x | x ∉ f x}
  have h1 : a ∈ f a ↔ a ∉ f a := by
    constructor
    · intro h
      rw [ha] at h
      exact h
    · intro h
      rw [ha]
      exact h
  by_cases h : a ∈ f a
  · exact (h1.1 h) h
  · exact h (h1.2 h)

#check @Function.cantor_surjective
```

```text
@Function.cantor_surjective : ∀ {α : Type u_1} (f : α → Set α), ¬Function.Surjective f
```

Tập `{x | x ∉ f x}` là tập $D$ của F1. Nếu `f a` là tập đó, thì `a ∈ f a` tương đương với phủ định của nó, và cả hai trường hợp đều cho một mâu thuẫn. Phát biểu trong Mathlib cũng vậy, cho một kiểu trong vũ trụ bất kỳ.
:::
