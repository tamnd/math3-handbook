---
title: Tính ngoại diên
source: content/F4-formal-mathematics/08-sets-functions-quotients/07-sfq-extensionality.md
source_hash: "76836b84"
translator: agent
reviewed_by: ""
---

Trong F1, hai hàm có cùng giá trị tại mỗi điểm thì bằng nhau (@prop:fun-equal-functions), và hai phát biểu kéo theo nhau thì tương đương. Trong lý thuyết kiểu, không sự kiện nào trong hai sự kiện đó có sẵn miễn phí: hai hạng thức bằng nhau nhờ tính toán khi chúng rút gọn về cùng một hạng thức, và hai hàm có cùng giá trị có thể là những hạng thức khác nhau. Mục này giới thiệu hai nguyên lý lấp khoảng trống đó, và vì sao Lean có chúng.

## Tính ngoại diên của hàm

Các hạng thức `fun x : ℕ => 0 + x` và `fun x => x` có cùng giá trị tại mỗi số. Chúng không bằng nhau nhờ tính toán. Như @sec:typ-defeq đã cho thấy, phép cộng của `ℕ` đệ quy theo đối số thứ hai, nên `0 + x` không rút gọn được khi `x` là một biến:

```text
example : (fun x : ℕ => 0 + x) = (fun x => x) := rfl
```

```text
error: Type mismatch
  rfl
has type
  ?m.11 = ?m.11
but is expected to have type
  (fun x => 0 + x) = fun x => x
```

::: definition def:sfq-funext (Tính ngoại diên của hàm) {lean="none: the theorem funext of Lean core, printed below"}
**Tính ngoại diên của hàm** là nguyên lý nói rằng hai hàm `f g : (x : α) → β x` bằng nhau khi `f x = g x` với mỗi `x : α`.
:::

Trong Lean, đó là định lý `funext`, và tactic `funext x` áp dụng nó:

```lean
example : (fun x : ℕ => 0 + x) = (fun x => x) := by
  funext x
  simp
```

Sau `funext x`, mục tiêu là `0 + x = x` với một `x`, và `simp` chứng minh nó bằng bổ đề `zero_add`. @fig:sfq-funext cho thấy hai hạng thức và các giá trị của chúng.

::: figure fig:sfq-funext {fig=f4-sfq-funext width=1.0}
Hai hạng thức và một hàm. Các hạng thức `fun x => 0 + x` và `fun x => x` khác nhau, và `rfl` không chứng minh được chúng bằng nhau. Các bảng giá trị của chúng trùng nhau tại mỗi số, và `funext` kết luận rằng các hạng thức bằng nhau.
:::

Trong nhiều lý thuyết kiểu, tính ngoại diên của hàm là một tiên đề. Trong Lean, nó là một định lý, và chứng minh dùng các kiểu thương của Mục 8.6:

```lean
#print funext
```

```text
theorem funext.{u, v} : ∀ {α : Sort u} {β : α → Sort v} {f g : (x : α) → β x}, (∀ (x : α), f x = g x) → f = g :=
fun {α} {β} {f g} h =>
  let eqv := fun f g => ∀ (x : α), f x = g x;
  let extfunApp := fun f x => f.liftOn (fun f => f x) fun x_1 x_2 h => h x;
  congrArg extfunApp (Quot.sound h)
```

::: proposition prop:sfq-funext-from-quot (Tính ngoại diên của hàm từ các thương)
`Quot.sound` và quy tắc tính toán của `Quot.lift` chứng minh được tính ngoại diên của hàm.
:::

::: proof
Cho `f` và `g` trùng nhau tại mỗi điểm. Gọi `r` là quan hệ “trùng nhau tại mỗi điểm” trên kiểu các hàm, và lập thương `Quot r`. Định nghĩa `app : Quot r → (x : α) → β x` bởi `app q x = Quot.lift (fun h => h x) _ q`. Phép nâng này được phép, vì các hàm có quan hệ với nhau có cùng giá trị tại `x`. Theo quy tắc tính toán, `app (Quot.mk r f) = fun x => f x`, và Lean coi hạng thức này và `f` là bằng nhau nhờ tính toán (quy tắc η). Tương tự, `app (Quot.mk r g)` là `g`. Bây giờ `Quot.sound` cho `Quot.mk r f = Quot.mk r g`, vì `f` và `g` có quan hệ với nhau, nên áp dụng `app` vào hai vế cho `f = g`. ∎
:::

::: lean prop:sfq-funext-from-quot
:::

Chứng minh dùng `Quot.sound` và không dùng tiên đề nào khác. Vậy `#print axioms` của một định lý dùng `funext` liệt kê `Quot.sound`, như với `F4.lift_unique` ở Mục 8.6. @exr:sfq-funext yêu cầu viết chứng minh này trong Lean.

## Tính ngoại diên của mệnh đề

Nguyên lý thứ hai nói về các mệnh đề.

::: definition def:sfq-propext (Tính ngoại diên của mệnh đề) {lean="none: the axiom propext of Lean core, checked by #check in Section 3.7"}
**Tính ngoại diên của mệnh đề** là nguyên lý nói rằng hai mệnh đề `a b : Prop` với `a ↔ b` thì bằng nhau: `a = b`.
:::

Trong Lean, đó là tiên đề `propext`, tiên đề đầu tiên trong ba tiên đề của Mục 3.7. Với nó, một phép tương đương có thể thay một phát biểu bằng một phát biểu khác trong bất kỳ ngữ cảnh nào:

```lean
theorem F4.and_true' (p : Prop) : (p ∧ True) = p :=
  propext ⟨fun h => h.1, fun h => ⟨h, trivial⟩⟩
```

Tactic `rw` dùng `propext` khi nó viết lại bằng một phép tương đương. Trong ví dụ dưới đây, `not_lt` là phát biểu `¬ a < b ↔ b ≤ a`:

```lean
theorem F4.rw_iff (a b : ℕ) (h : b ≤ a) : ¬ a < b := by
  rw [not_lt]
  exact h

#print axioms F4.rw_iff
```

```text
'F4.rw_iff' depends on axioms: [propext]
```

Chứng minh của `Set.ext` ở Mục 8.1 đã dùng cả hai nguyên lý. Hai tập hợp có cùng các phần tử có các vị từ trùng nhau tại mỗi `x` theo nghĩa `↔`. `propext` biến mỗi `↔` thành `=`, và `funext` biến các phương trình tại mỗi điểm thành một phương trình giữa các vị từ. Vì `Set` là một cấu trúc có một trường, hai tập hợp bằng nhau. Các tiên đề mà `#print axioms Set.ext` liệt kê chính là hai nguyên lý này.

## Vì sao các nguyên lý không có sẵn miễn phí

Trong lý thuyết kiểu của Chương 2 không có tiên đề nào, tính ngoại diên của hàm không chứng minh được. Điều tương tự đúng trong lý thuyết kiểu nội hàm của Martin-Löf [@martinlof1984]. Có những mô hình của lý thuyết đó trong đó hai hàm có cùng giá trị lại không bằng nhau. Vậy mỗi trợ lý chứng minh phải chọn. Lean thêm các kiểu thương cùng `Quot.sound` vào nhân kiểm tra, và tính ngoại diên của hàm suy ra từ đó. Các hệ thống khác thêm tính ngoại diên của hàm như một tiên đề, hoặc chọn một lý thuyết mà trong đó nó là một định lý vì những lý do khác.

Cái giá là mất đi khả năng tính toán. Một chứng minh của một phương trình dùng `Quot.sound` hay `propext` không rút gọn về `rfl`, nên trong những trường hợp hiếm hoi, `decide` và `#reduce` dừng lại ở một chứng minh như vậy. Với toán học, cái giá này nhỏ, và Mathlib dùng cả hai nguyên lý ở khắp nơi. Chẳng hạn, `Equiv.ext` chứng minh hai tương đương bằng nhau từ các giá trị của chúng, bằng `funext` trên các ánh xạ và tính không phân biệt chứng minh cho các chứng minh.

::: check chk:sfq-extensionality
1. Vì sao `rfl` chứng minh được `(fun x : ℕ => x + 0) = (fun x => x)` nhưng không chứng minh được `(fun x : ℕ => 0 + x) = (fun x => x)`?
2. `#print axioms` liệt kê tiên đề nào cho một định lý mà chứng minh của nó dùng `funext` và không dùng tiên đề nào khác?
3. Chứng minh của `Set.ext` dùng `propext` như thế nào?
:::
