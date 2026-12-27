---
title: "Đơn ánh, toàn ánh và tương đương"
source: content/F4-formal-mathematics/08-sets-functions-quotients/03-sfq-functions.md
source_hash: "ed758ed5"
translator: agent
reviewed_by: ""
---

Một hàm trong Lean là một hạng thức của một kiểu `α → β`, như ở Chương 1. Mục này phát biểu các tính chất của F1, Mục 5.4 trong Lean, rồi gặp cấu trúc `Equiv`, mà F1, Mục 10.9 đã dùng để đưa ra các song ánh dưới dạng dữ liệu. Điểm mới là bước đi từ một hàm song ánh tới một `Equiv`: bước đó cần tiên đề chọn.

## Ba tính chất

Mathlib định nghĩa ba tính chất trong không gian tên `Function`:

```lean
#print Function.Injective
#print Function.Surjective
#print Function.Bijective
```

```text
def Function.Injective.{u_1, u_2} : {α : Sort u_1} → {β : Sort u_2} → (α → β) → Prop :=
fun {α} {β} f => ∀ ⦃a₁ a₂ : α⦄, f a₁ = f a₂ → a₁ = a₂
def Function.Surjective.{u_1, u_2} : {α : Sort u_1} → {β : Sort u_2} → (α → β) → Prop :=
fun {α} {β} f => ∀ (b : β), ∃ a, f a = b
def Function.Bijective.{u₁, u₂} : {α : Sort u₁} → {β : Sort u₂} → (α → β) → Prop :=
fun {α} {β} f => Function.Injective f ∧ Function.Surjective f
```

Chúng là @def:injective, @def:surjective và @def:bijective của F1. Cặp ngoặc `⦃a₁ a₂⦄` biến hai đối số thành đối số ẩn ngặt: Lean chỉ điền chúng khi chứng minh của phương trình `f a₁ = f a₂` theo sau. Vậy với `hf : Function.Injective f` và `h : f x = f y`, hạng thức `hf h` chứng minh `x = y`.

Đây là @prop:comp-injective của F1, rằng hợp của các đơn ánh là đơn ánh:

```lean
example (α β γ : Type) (f : β → γ) (g : α → β)
    (hf : Function.Injective f) (hg : Function.Injective g) :
    Function.Injective (f ∘ g) := by
  intro a₁ a₂ h
  exact hg (hf h)
```

Giả thiết `h : (f ∘ g) a₁ = (f ∘ g) a₂` theo định nghĩa là `f (g a₁) = f (g a₂)`. Khi đó `hf h : g a₁ = g a₂`, và `hg` áp dụng vào đó là `a₁ = a₂`. Mathlib gọi bổ đề này là `Function.Injective.comp`.

Để chứng minh tính đơn ánh của một ánh xạ cụ thể, hãy giả sử có phương trình và giải nó. Để chứng minh tính toàn ánh, hãy nêu tên đầu vào, như F1 đã làm ở @ex:fun-surjective-linear:

```lean
example : Function.Injective (fun x : ℤ => x + 1) := by
  intro a b h
  simpa using h

example : Function.Surjective (fun x : ℤ => x + 1) := by
  intro b
  exact ⟨b - 1, by simp⟩

example : ¬ Function.Surjective (fun n : ℕ => n + 1) := by
  intro h
  obtain ⟨n, hn⟩ := h 0
  simp at hn
```

Trong chứng minh cuối, `h 0` cho một `n` với `n + 1 = 0`, và `simp` biết rằng phương trình này sai trong `ℕ`. Cùng một ánh xạ là toàn ánh trên `ℤ` nhưng không phải trên `ℕ`: kiểu của ánh xạ là một phần của phát biểu, như ở @pit:fun-domain-codomain-matter của F1.

## Các tương đương

Một chứng minh của `Function.Bijective f` nói rằng mỗi `b` có một đầu vào, nhưng nó không cho các đầu vào dưới dạng một hàm. Mathlib giữ một song ánh dưới dạng một cấu trúc chứa cả hai chiều.

::: definition def:sfq-equiv (Song ánh đóng gói) {lean="none: the structure Equiv of Mathlib, printed below"}
Với các kiểu `α` và `β`, một **song ánh đóng gói** `e : α ≃ β` là một hạng thức của cấu trúc `Equiv α β`. Nó giữ một ánh xạ `e.toFun : α → β`, một ánh xạ `e.invFun : β → α`, và các chứng minh `left_inv` và `right_inv` rằng mỗi ánh xạ hoàn tác ánh xạ kia.
:::

```lean
#print Equiv
```

```text
structure Equiv.{u_1, u_2} (α : Sort u_1) (β : Sort u_2) : Sort (max (max 1 u_1) u_2)
number of parameters: 2
fields:
  Equiv.toFun : α → β
  Equiv.invFun : β → α
  Equiv.left_inv : Function.LeftInverse self.invFun self.toFun := by
    intro;
      first
      | rfl
      | ext <;> rfl
  Equiv.right_inv : Function.RightInverse self.invFun self.toFun := by
    intro;
      first
      | rfl
      | ext <;> rfl
constructor:
  Equiv.mk.{u_1, u_2} {α : Sort u_1} {β : Sort u_2} (toFun : α → β) (invFun : β → α)
    (left_inv : Function.LeftInverse invFun toFun := by intro;
      first
      | rfl
      | ext <;> rfl)
    (right_inv : Function.RightInverse invFun toFun := by intro;
      first
      | rfl
      | ext <;> rfl) :
    α ≃ β
```

Các trường đứng sau `:=` có chứng minh mặc định: khi bạn bỏ chúng đi, Lean thử `rfl`. Đây là phép dịch các số nguyên đi một, cùng với phép ngược của nó:

```lean
def F4.shift : ℤ ≃ ℤ where
  toFun x := x + 1
  invFun x := x - 1
  left_inv x := by simp
  right_inv x := by simp

#eval F4.shift 5
#eval F4.shift.symm 5
#eval (F4.shift.trans F4.shift) 5
```

```text
6
4
7
```

Một `Equiv` được ép kiểu thành một hàm, nên `F4.shift 5` áp dụng `toFun`. Phép ngược là `F4.shift.symm`, và `F4.shift.trans F4.shift` là hợp. @fig:sfq-equiv vẽ hai ánh xạ và hai chứng minh.

::: figure fig:sfq-equiv {fig=f4-sfq-equiv width=1.0}
Tương đương `F4.shift : ℤ ≃ ℤ`. Các mũi tên liền là `toFun`, cộng thêm 1, và các mũi tên nét đứt là `invFun`, trừ đi 1. Trường `left_inv` nói rằng đi sang phải rồi quay lại thì trở về chỗ xuất phát, và `right_inv` nói điều tương tự cho việc đi lùi lại rồi sang phải.
:::

Một `Equiv` là dữ liệu chứ không phải một mệnh đề. Hai hạng thức của `α ≃ β` có thể khác nhau: `ℤ ≃ ℤ` chứa phép đồng nhất, phép dịch và phép lấy đối, và chúng đều là các tương đương khác nhau. Bổ đề `Equiv.ext` nói rằng hai tương đương bằng nhau khi các ánh xạ `toFun` của chúng bằng nhau tại mỗi điểm.

## Từ một song ánh tới một tương đương

F1 đã chứng minh @thm:bijective-iff-inverse: một hàm là song ánh khi và chỉ khi nó có hàm ngược. Trong Lean, chiều từ một hàm ngược tới một song ánh là một chứng minh về các ánh xạ đã cho. Chiều kia phải xây dựng ánh xạ ngược.

::: theorem thm:sfq-bijective-equiv (Một song ánh cho một tương đương)
Cho `f : α → β` là song ánh. Khi đó có một `e : α ≃ β` với `e a = f a` với mọi `a`.
:::

::: proof
Với mỗi `b`, tính toàn ánh cho một chứng minh của `∃ a, f a = b`. Tiên đề chọn, dưới dạng `Classical.choose`, lấy một đầu vào từ chứng minh này. Đặt `invFun b` là đầu vào đó. Khi đó `f (invFun b) = b` theo `Classical.choose_spec`, đó chính là `right_inv`. Với `left_inv`, đầu vào `invFun (f a)` có cùng ảnh với `a`, nên theo tính đơn ánh nó là `a`. ∎
:::

::: lean thm:sfq-bijective-equiv
:::

Trong Lean, chứng minh chính là định nghĩa:

```lean
noncomputable def F4.ofBij {α β : Type} (f : α → β) (hf : Function.Bijective f) :
    α ≃ β where
  toFun := f
  invFun b := Classical.choose (hf.2 b)
  left_inv a := hf.1 (Classical.choose_spec (hf.2 (f a)))
  right_inv b := Classical.choose_spec (hf.2 b)

example {α β : Type} (f : α → β) (hf : Function.Bijective f) (a : α) :
    F4.ofBij f hf a = f a := rfl

#print axioms F4.ofBij
```

```text
'F4.ofBij' depends on axioms: [Classical.choice]
```

Từ `noncomputable` là cần thiết. Không có nó, Lean từ chối định nghĩa:

```text
error(lean.dependsOnNoncomputable): failed to compile definition, consider marking it as 'noncomputable' because it depends on 'Classical.choose', which is 'noncomputable'
```

Phát biểu `∃ a, f a = b` là một mệnh đề, và theo tính không phân biệt chứng minh (Mục 3.7) mọi chứng minh của nó đều bằng nhau. Vậy không chương trình nào đọc được nhân chứng ra khỏi nó, và `Classical.choose` không có mã nào mà `#eval` có thể chạy. Mathlib có phép dựng này dưới tên `Equiv.ofBijective`. Khi bạn viết được ánh xạ ngược thành một công thức, như với `F4.shift`, hãy tự tay viết `Equiv`: khi đó nó tính toán được, và `#eval` chạy được.

Mathlib cũng có ánh xạ ngược của một ánh xạ đơn ánh trên tập giá trị của nó, `Function.invFun`, cũng nhờ tiên đề chọn. Với một `α` khác rỗng và một `f` đơn ánh, bổ đề `Function.leftInverse_invFun` nói rằng `Function.invFun f (f a) = a`.

Cặp kiểu `Fin 2 × Fin 3` và `Fin 6` đều có sáu hạng thức. Một tương đương tường minh viết một cặp `(a, b)` thành số `3a + b`, và một số `k` thành cặp gồm thương và số dư của nó khi chia cho 3:

```lean
def F4.e : Fin 2 × Fin 3 ≃ Fin 6 where
  toFun p := ⟨3 * p.1.val + p.2.val, by omega⟩
  invFun k := (⟨k.val / 3, by omega⟩, ⟨k.val % 3, by omega⟩)
  left_inv p := by
    obtain ⟨⟨a, ha⟩, ⟨b, hb⟩⟩ := p
    ext <;> simp <;> omega
  right_inv k := by
    obtain ⟨k, hk⟩ := k
    ext
    simp
    omega

#eval F4.e (1, 2)
#eval F4.e.symm 4
```

```text
5
(1, 1)
```

Mỗi `by omega` chứng minh một cận, chẳng hạn `3 * a + b < 6` từ `a < 2` và `b < 3`. Mathlib có cùng tương đương đó cho mọi kích thước dưới tên `finProdFinEquiv`.

::: check chk:sfq-functions
1. Với `hf : Function.Injective f` và `h : f 2 = f 5`, `hf h` chứng minh điều gì?
2. Vì sao `F4.ofBij` phải là `noncomputable`, còn `F4.shift` thì không?
3. Ánh xạ `fun n : ℕ => 2 * n` có phải là đơn ánh không? Có phải là toàn ánh không? Hãy đưa ra đầu vào mà một chứng minh tính toàn ánh sẽ cần, hoặc giá trị không có đầu vào nào.
:::
