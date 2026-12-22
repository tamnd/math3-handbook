---
title: Tính đơn trị và Lean
source: content/F7-type-theory/11-identity-types/07-idty-lean.md
source_hash: "e4db8c0b"
translator: agent
reviewed_by: ""
---

Mục 11.6 đã đếm được hai tương đương từ `Bool` tới chính nó. Trong Lean với Mathlib, số đếm này là một định lý. Cho `notEquiv` là tương đương mà cả hai hàm của nó đều là `not`.

::: proposition prop:idty-bool-equivs (Các tương đương của Bool)
Kiểu `Bool ≃ Bool` có đúng hai phần tử, `Equiv.refl Bool` và `notEquiv`, và chúng khác nhau.
:::

::: proof
Hai tương đương bằng nhau khi các hàm của chúng trùng nhau tại mỗi điểm, theo `Equiv.ext`. Một tương đương `e` là đơn ánh, nên `e true` và `e false` khác nhau, và trong bốn trường hợp của hai giá trị này chỉ còn lại hai. Nếu `e true = true` và `e false = false`, thì `e` trùng với hàm đồng nhất tại cả hai điểm. Nếu `e true = false` và `e false = true`, thì `e` trùng với `not`. Hai tương đương này khác nhau, vì chúng khác nhau tại `true`. ∎
:::

::: lean prop:idty-bool-equivs
:::

Lean 4.36.0 cùng Mathlib kiểm tra chứng minh này:

```lean
def notEquiv : Bool ≃ Bool := ⟨not, not, Bool.not_not, Bool.not_not⟩

theorem refl_ne_not : Equiv.refl Bool ≠ notEquiv := fun h =>
  Bool.noConfusion (congrArg (fun e : Bool ≃ Bool => e true) h)

theorem bool_equivs (e : Bool ≃ Bool) : e = Equiv.refl Bool ∨ e = notEquiv := by
  cases ht : e true <;> cases hf : e false
  · exact absurd (e.injective (ht.trans hf.symm)) Bool.noConfusion
  · exact Or.inr (Equiv.ext fun b => by cases b <;> simp [notEquiv, ht, hf])
  · exact Or.inl (Equiv.ext fun b => by cases b <;> simp [ht, hf])
  · exact absurd (e.injective (ht.trans hf.symm)) Bool.noConfusion
```

Mathlib cũng tính được con số này: `Fintype.card (Bool ≃ Bool) = 2` đúng nhờ `rfl`. Với tính đơn trị, hai tương đương này cho hai đường $\mathrm{ua}(\mathrm{id})$ và $\mathrm{ua}(\mathrm{not})$ từ $\mathrm{Bool}$ tới chính nó, và chúng khác nhau, vì $\mathrm{idtoeqv}$ gửi chúng tới các tương đương khác nhau. @fig:idty-bool vẽ chúng.

::: figure fig:idty-bool {fig=f7-idty-bool width=1.0}
Hai tương đương của $\mathrm{Bool}$ và hai vòng mà chúng cho. Bên trái là phép đồng nhất và phép phủ định, vẽ như các mũi tên giữa hai bản sao của $\{\mathrm{false}, \mathrm{true}\}$. Bên phải là vũ trụ gần $\mathrm{Bool}$, với vòng $\mathrm{ua}(\mathrm{id})$, chính là $\mathrm{refl}$, và vòng $\mathrm{ua}(\mathrm{not})$.
:::

Trong Lean, `Bool = Bool` là một mệnh đề, nên nó không thể chứa hai chứng minh khác nhau. Lean có `Equiv.cast : α = β → α ≃ β`, chính là ánh xạ $\mathrm{idtoeqv}$, và `Equiv.cast rfl` là `Equiv.refl` theo định nghĩa. Vậy một nghịch đảo của `Equiv.cast` tại `Bool` mâu thuẫn với Lean.

::: theorem thm:idty-not-lean (Tính đơn trị mâu thuẫn với Lean)
Cho `ua : (Bool ≃ Bool) → Bool = Bool` thỏa mãn `Equiv.cast (ua e) = e` với mọi `e`. Khi đó ta có `False`.
:::

::: proof
Theo tính không phân biệt chứng minh, `ua notEquiv` và `rfl` là cùng một chứng minh của `Bool = Bool` (@prop:idty-lean-uip). Vậy giả thiết tại `notEquiv` nói rằng `Equiv.cast rfl = notEquiv`, tức là `Equiv.refl Bool = notEquiv`, trái với @prop:idty-bool-equivs. Trong Lean:

```lean
theorem not_univalence_bool (ua : (Bool ≃ Bool) → Bool = Bool)
    (h : ∀ e, Equiv.cast (ua e) = e) : False :=
  refl_ne_not ((proof_irrel (ua notEquiv) rfl ▸ h notEquiv : Equiv.cast rfl = notEquiv))
```

∎
:::

::: lean thm:idty-not-lean
:::

Định lý chỉ cần một nửa của tính đơn trị, nửa làm cho $\mathrm{idtoeqv}$ là toàn ánh tại `Bool`. Lệnh `#print axioms not_univalence_bool` liệt kê `propext`, `Classical.choice` và `Quot.sound`, ba tiên đề của Lean mà Chương 12 nghiên cứu. Lập luận của chứng minh không dùng tiên đề nào trong số đó: bước quyết định là tính không phân biệt chứng minh, một quy tắc của nhân kiểm tra. @fig:idty-lean cho thấy `Eq` nằm ở đâu.

::: figure fig:idty-lean {fig=f7-idty-lean width=1.0}
Chỗ của `Eq` trong Lean. Vũ trụ `Prop` chứa `a = b` với mỗi cặp hạng thức, và các hạng thức của nó là các chứng minh không có nội dung, nên `Eq` thỏa mãn UIP và tiên đề K theo định nghĩa. Phía trên nó, các vũ trụ `Type u` chứa `α ≃ β`, một kiểu có nhiều hạng thức. Tính đơn trị sẽ nối `Bool = Bool` trong `Prop` với `Bool ≃ Bool` trong `Type`, mà hai cỡ này khác nhau.
:::

Vậy Lean và lý thuyết kiểu đồng luân rẽ hai ngả ở lựa chọn đầu tiên của Mục 11.4. Lean đặt `Eq` trong `Prop` và nhận được UIP, tính ngoại diên của hàm từ các thương, và một nhân kiểm tra đơn giản hơn. Lý thuyết kiểu đồng luân giữ lại các đường và nhận được tính đơn trị. Mathlib đạt được một phần những gì tính đơn trị mang lại bằng các cách khác. Một khẳng định về một kiểu được chuyển sang một kiểu tương đương bằng tay, với `Equiv` làm dữ liệu. Mathlib có các hàm chuyển một cấu trúc dọc theo một tương đương, chẳng hạn `Equiv.group`, hàm cho `α` một cấu trúc nhóm từ một nhóm trên `β` và `α ≃ β`. Tính đơn trị sẽ cho mọi phép chuyển như vậy bằng phép vận chuyển.

::: check chk:idty-lean
1. Vì sao chứng minh của @thm:idty-not-lean thất bại với một giả thiết về `ua (Equiv.refl Bool)`?
2. `Fintype.card (Bool ≃ Bool) = 2` có phi mâu thuẫn với tính đơn trị không?
:::
