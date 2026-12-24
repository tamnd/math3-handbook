---
title: "Tính không phân biệt chứng minh và phép khử đơn tử"
source: content/F7-type-theory/10-universes/06-univ-irrelevance.md
source_hash: "dff75969"
translator: agent
reviewed_by: ""
---

Lean giữ tính không phân biệt chứng minh, và nó đưa tính chất này vào ngay trong phép chuyển đổi. Mục này phát biểu quy tắc đó, tìm các mệnh đề vẫn có thể khử vào mọi loại, và cho thấy rằng `∃` che giấu nhân chứng của nó.

## Tính không phân biệt trong phép chuyển đổi

Phép kiểm tra chuyển đổi của Lean có một quy tắc nhìn vào các kiểu: nếu `p : Prop` và `h₁ h₂ : p` thì `h₁ ≡ h₂`. Quy tắc này là **tính không phân biệt chứng minh theo định nghĩa**. F4 đã phát biểu tính không phân biệt chứng minh như một định lý (@prop:typ-proof-irrelevance); trong Lean nó đúng nhờ `rfl`.

::: proposition prop:univ-irrelevance (Tính không phân biệt chứng minh trong Lean)
1. Nếu `p : Prop` và `h₁ h₂ : p` thì `rfl : h₁ = h₂`. Định lý `proof_irrel : ∀ {a : Prop} (h₁ h₂ : a), h₁ = h₂` phát biểu điều này.
2. Với mỗi kiểu `α` thuộc lớp `Subsingleton α`, ta có `Subsingleton.elim : ∀ (a b : α), a = b`, và mỗi mệnh đề đều thuộc lớp này.
:::

::: proof
Với phần 1, `rfl : h₁ = h₁`, và kiểu `h₁ = h₁` bằng `h₁ = h₂` theo định nghĩa nhờ quy tắc trên, nên quy tắc chuyển đổi cho `rfl : h₁ = h₂`. Với phần 2, lớp `Subsingleton α` chứa một trường, là một chứng minh rằng hai hạng thức bất kỳ của `α` bằng nhau, và `Subsingleton.elim` trả về trường đó. Với một mệnh đề `p`, phần 1 cho trường này.
:::

::: lean prop:univ-irrelevance
:::

Với `Eq`, quy tắc này làm cho mỗi chứng minh của `a = a` bằng `rfl`, và phép vận chuyển dọc theo nó không làm gì cả (@exr:univ-subsingleton-proof). Chương 11 quay lại quy tắc này, mà lý thuyết kiểu gọi là K.

## Những mệnh đề nào khử vào Type

::: definition def:univ-subsingleton-elim (Phép khử đơn tử)
Một khai báo quy nạp trong `Prop` (@def:indt-declaration), không thuộc một khối tương hỗ, cho phép **phép khử đơn tử** nếu nó không có hàm tạo nào, hoặc nếu nó có một hàm tạo mà mọi đối số của hàm tạo đó đều là chứng minh hoặc chỉ số. Ở đây một chứng minh là một đối số có kiểu là một mệnh đề, và một chỉ số là một trong các chỉ số của kiểu kết quả của hàm tạo. Lean cho một mệnh đề như vậy một hàm đệ quy nguyên thủy với động cơ vào `Sort u` cho mỗi cấp `u`. Mọi mệnh đề quy nạp khác nhận một hàm đệ quy nguyên thủy với động cơ chỉ vào `Prop`.
:::

::: lean def:univ-subsingleton-elim
:::

Vậy `False` (không có hàm tạo), `True`, `And` (hai chứng minh), `Eq` (không có đối số) và `Acc` cho phép phép khử lớn. Với `Acc.intro (x : α) (h : ∀ y, r y x → Acc r y) : Acc r x`, đối số `x` là chỉ số của kết quả và `h` là một chứng minh. Đây là phép khử lớn mà @prop:indt-acc đã dùng để định nghĩa các hàm bằng đệ quy có cơ sở. `Or` có hai hàm tạo. Trong `Exists.intro (w : α) (h : p w)`, nhân chứng `w` là dữ liệu, và nó không phải là chỉ số, vì `Exists p` không có chỉ số. @fig:univ-elimination cho bảng tổng hợp.

::: figure fig:univ-elimination {fig=f7-univ-elimination width=1.0}
Những mệnh đề quy nạp nào khử vào `Type`. Mỗi hàng cho một mệnh đề, số hàm tạo của nó, các đối số của hàm tạo là dữ liệu chứ không phải chỉ số, và kết luận. Năm hàng đầu, màu xanh lam, khử vào mọi loại. Bốn hàng cuối, màu cam, chỉ khử vào `Prop`.
:::

::: theorem thm:univ-subsingleton (Phép khử đơn tử là an toàn) {lean="none: các hạng thức và đẳng thức định nghĩa của các mệnh đề quy nạp không được định nghĩa trong Lean"}
Cho một mệnh đề quy nạp $T$ cho phép phép khử đơn tử, với một hàm tạo $c$. Nếu $c\,\vec{a}$ và $c\,\vec{b}$ có cùng kiểu $T\,\vec{p}\,\vec{\imath}$ thì $a_k \equiv b_k$ với mỗi $k$. Vậy các kết quả rút gọn ι của $T.\mathrm{rec}\,\vec{f}\,(c\,\vec{a})$ và của $T.\mathrm{rec}\,\vec{f}\,(c\,\vec{b})$ bằng nhau theo định nghĩa.
:::

::: proof
Ta chứng minh $a_k \equiv b_k$ bằng quy nạp theo $k$. Nếu $a_k$ là một chứng minh thì kiểu của nó là kiểu của đối số thứ $k$ khi thay $a_1, \dots, a_{k-1}$ vào, và kiểu của $b_k$ là kiểu đó khi thay $b_1, \dots, b_{k-1}$ vào. Hai kiểu này bằng nhau theo giả thiết quy nạp, nên $a_k \equiv b_k$ nhờ tính không phân biệt. Nếu không, $a_k$ là chỉ số thứ $j$ của kết quả, nên chỉ số thứ $j$ của kiểu của $c\,\vec{a}$ là $a_k$, và của $c\,\vec{b}$ là $b_k$. Cả hai kiểu đều là $T\,\vec{p}\,\vec{\imath}$, nên $a_k \equiv \imath_j \equiv b_k$. Ở đây ta dùng việc các đối số của hằng $T$ bằng nhau khi các phép áp dụng bằng nhau, điều đúng với các dạng chuẩn tắc theo định lý Church-Rosser. Kết quả rút gọn ι là $f\,\vec{a}$ theo sau bởi một lời gọi đệ quy cho mỗi đối số đệ quy (@def:indt-recursor). Mỗi phần ứng với $\vec{a}$ bằng phần ứng với $\vec{b}$, nên các kết quả rút gọn bằng nhau.
:::

Tính không phân biệt làm cho $c\,\vec{a} \equiv c\,\vec{b}$, và định lý nói rằng hàm đệ quy nguyên thủy cũng khớp theo. Với `Or`, hai kết quả rút gọn trong @thm:univ-no-large-or là `true` và `false`, và sự khớp này không còn. Điều kiện trên là một phép kiểm tra cú pháp, nên nó bác bỏ một số khai báo an toàn. `Ev n` có nhiều nhất một chứng minh với mỗi `n`, nhưng nó có hai hàm tạo, và Lean không cho nó phép khử lớn. Phép khử lớn của `Acc` cũng có cái giá của nó: cùng với tính không phân biệt chứng minh theo định nghĩa, nó làm cho phép chuyển đổi của Lean không quyết định được [@carneiro2019].

Phép kiểm tra là `LargeElim` trong `examples/F7/univ`, chạy trên các khai báo của `examples/F7/indt`:

::: algorithm alg:univ-subsingleton (Phép kiểm tra đơn tử)
Đầu vào: một khai báo quy nạp. Đầu ra: nó có thể khử vào mọi loại hay không, kèm một lý do.

1. Nếu khai báo không nằm trong `Prop`, trả lời có.
2. Nếu nó không có hàm tạo nào, trả lời có. Nếu nó có từ hai hàm tạo trở lên, trả lời không.
3. Với mỗi đối số của hàm tạo duy nhất: nếu kiểu của nó là một mệnh đề, đi tiếp; nếu nó là một trong các chỉ số của kết quả, đi tiếp; nếu không, trả lời không, và nêu tên đối số đó.
4. Trả lời có.
:::

::: lean alg:univ-subsingleton
:::

Bước 3 là vòng lặp của `LargeElim`. Một đối số được tính là một chứng minh khi đầu của kiểu của nó nằm trong `props`: một tham số có kiểu kết thúc bằng `Prop`, chính kiểu đang được khai báo, `True`, `False` hoặc `Eq`.

```go file=examples/F7/univ/subsingleton.go region=univ-subsingleton
args, res := d.Args(d.Ctors[0])
idx := res.Args[len(d.Params):]
for _, a := range args {
    if _, r := indt.Spine(a.Ty); props[r.Head] {
        continue // a proof: its type is a proposition
    }
    if !occursIn(a.Name, idx) {
        return false, fmt.Sprintf("the argument %s : %s is data, not an index", a.Name, a.Ty)
    }
}
return true, "one constructor, every argument a proof or an index"
```

`univ -sub` in ra

```text
True      every sort  one constructor, every argument a proof or an index
False     every sort  no constructor
Eq        every sort  one constructor, every argument a proof or an index
And       every sort  one constructor, every argument a proof or an index
Acc       every sort  one constructor, every argument a proof or an index
Or        Prop only   2 constructors
Exists    Prop only   the argument w : α is data, not an index
Nonempty  Prop only   the argument val : α is data, not an index
Ev        Prop only   2 constructors
```

và Lean đồng ý ở từng dòng: các động cơ của `True.rec`, `False.rec`, `Eq.rec`, `And.rec` và `Acc.rec` rơi vào `Sort u_1`, còn các động cơ của bốn mệnh đề kia rơi vào `Prop`.

## Exists bị cắt cụt

::: proposition prop:univ-exists-truncated (Exists che giấu nhân chứng của nó)
Cho `α : Sort u`, `p : α → Prop` và `β : Sort v`. Mọi `f : (∃ x, p x) → β` đều thỏa `f h₁ ≡ f h₂` với mọi `h₁ h₂ : ∃ x, p x`. Vậy nếu `p a` và `p b` đúng với `a ≠ b` thì không có hàm `w : (∃ x, p x) → α` nào thỏa `w ⟨x, h⟩ = x` với mỗi `x` và `h : p x`.
:::

::: proof
Kiểu `∃ x, p x` là một mệnh đề, nên `h₁ ≡ h₂` nhờ tính không phân biệt, và `f h₁ ≡ f h₂` nhờ tính tương đẳng. Nếu `w` tồn tại thì `a = w ⟨a, h_a⟩`, `w ⟨a, h_a⟩ ≡ w ⟨b, h_b⟩` và `w ⟨b, h_b⟩ = b`, nên `a = b`.
:::

::: lean prop:univ-exists-truncated
:::

Vậy `∃ x, p x` ghi lại rằng có một nhân chứng tồn tại, và không hạng thức nào của Lean đọc ngược lại được nhân chứng đó. Nó là phép cắt cụt (truncation) của kiểu con `{x // p x}` thành một mệnh đề, và `Nonempty α` là phép cắt cụt của `α`. Tiên đề `Classical.choice : Nonempty α → α` của Chương 12 là con đường duy nhất để quay ngược lại.

::: check chk:univ-irrelevance
1. `Nonempty α` có cho phép phép khử đơn tử không? Điều này nói gì về một hàm từ `Nonempty α` tới `α`?
2. Cho `f : (∃ n : ℕ, n > 3) → ℕ`, với `h₄ : 4 > 3` và `h₅ : 5 > 3`. @prop:univ-exists-truncated nói gì về `f ⟨4, h₄⟩` và `f ⟨5, h₅⟩`?
:::
