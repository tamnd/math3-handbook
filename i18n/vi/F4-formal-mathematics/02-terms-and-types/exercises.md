---
title: Bài tập
source: content/F4-formal-mathematics/02-terms-and-types/exercises.md
source_hash: "3b7180e4"
translator: agent
reviewed_by: ""
---

::: exercise exr:typ-check-ten {level=1 lean=true}
Hãy viết ra kiểu của mỗi hạng thức. Rồi kiểm tra các câu trả lời của bạn bằng `#check`.

```lean
#check 7
#check (7 : ℤ) - 10
#check (1, (2 : ℝ))
#check [true, false]
#check fun (n : ℕ) => n = 0
#check ∃ n : ℕ, n > 3
#check @Nat.succ
#check (Nat.succ, Nat.pred)
#check ℕ × Bool
#check Fin
```
:::

::: exercise exr:typ-five-funs {level=1 lean=true}
Hãy viết mỗi hàm bằng `fun`, và kiểm tra nó bằng `#eval` trên hai giá trị. (a) Hàm $x \mapsto 3x + 1$ trên `ℤ`. (b) Hàm đổi chỗ hai thành phần của một cặp trong `ℕ × Bool`. (c) Hàm nhận `f : ℕ → ℕ` và cho `f 0 + f 1`. (d) Hàm hợp $g \circ f$ với `f g : ℕ → ℕ`, như một hàm của `f` và `g`. (e) Hàm gửi `n` tới danh sách `[n, n, n]`.
:::

::: exercise exr:typ-tautologies {level=1 lean=true}
Hãy chứng minh mỗi mệnh đề bằng một hạng thức, không dùng tactic nào.

```lean
example (p q : Prop) : p → q → p := sorry
example (p q : Prop) : p ∧ q → p ∨ q := sorry
example (p q r : Prop) : (p → q → r) → (p → q) → p → r := sorry
example (p : Prop) : ¬(p ∧ ¬p) := sorry
example (p q : Prop) : (p ∨ q) ∧ ¬p → q := sorry
```
:::

::: exercise exr:typ-universe-of {level=1 lean=true}
Hãy cho kiểu của mỗi hạng thức: `Bool`, `Bool → Prop`, `Prop → Bool`, `Type → Type`, `∀ n : ℕ, n = n`, `List Prop`, `List Type`. Với những hạng thức nào thì kiểu là `Prop`, và vì sao?
:::

::: exercise exr:typ-curry {level=2 lean=true}
Hãy chứng minh bằng một hạng thức rằng `(p ∧ q → r) ↔ (p → q → r)`. Rồi giải thích phép tương đương này khớp với dạng curry của một hàm hai đối số trong @sec:typ-functions như thế nào.
:::

::: exercise exr:typ-de-morgan {level=2 lean=true}
Hãy chứng minh ba luật De Morgan dưới đây dưới dạng hạng thức. Luật thứ ba cần luật bài trung: hãy bắt đầu bằng `(Classical.em p).elim`.

```lean
example (p q : Prop) : ¬(p ∨ q) ↔ ¬p ∧ ¬q := sorry
example (p q : Prop) : ¬p ∨ ¬q → ¬(p ∧ q) := sorry
example (p q : Prop) : ¬(p ∧ q) → ¬p ∨ ¬q := sorry
```
:::

::: exercise exr:typ-exists {level=2 lean=true}
Hãy chứng minh bằng hạng thức. Rồi nói vì sao chiều ngược lại của mệnh đề thứ nhất sai, với một ví dụ về `P` và `Q`.

```lean
example (P Q : ℕ → Prop) : (∃ x, P x ∧ Q x) → (∃ x, P x) ∧ (∃ x, Q x) := sorry
example (P : ℕ → Prop) : (¬∃ x, P x) ↔ ∀ x, ¬P x := sorry
```
:::

::: exercise exr:typ-compose {level=2 lean=true}
Hãy định nghĩa `compose {α β γ : Type} (g : β → γ) (f : α → β) : α → γ`. Tìm kiểu của `@compose`, và nói những đối số nào là đối số ẩn và vì sao Lean tìm được chúng.
:::

::: exercise exr:typ-tree-size {level=2 lean=true}
Với kiểu `BTree` của @sec:typ-inductive, hãy định nghĩa `BTree.size`, số các nút `node`. Chứng minh rằng `t.mirror.size = t.size` với mọi cây `t`, bằng quy nạp theo `t`.
:::

::: exercise exr:typ-append {level=2 lean=true}
Với kiểu `MyList` của @sec:typ-inductive, hãy định nghĩa `append : MyList α → MyList α → MyList α` bằng đệ quy theo danh sách thứ nhất. Chứng minh rằng `append nil l = l` và `append l nil = l`. Chứng minh nào trong hai chứng minh là `rfl`, và vì sao?
:::

::: exercise exr:typ-option {level=2 lean=true}
Hãy định nghĩa `head? : List α → Option α`, hàm cho phần tử đầu tiên của một danh sách, hoặc `none` với danh sách rỗng. Rồi chứng minh rằng `head? (a :: l) = some a`, và rằng `head? l = none` đúng khi `l = []`.
:::

::: exercise exr:typ-rfl-or-not {level=2 lean=true}
Với mỗi phương trình có `n : ℕ`, hãy nói `rfl` có chứng minh được nó không, và kiểm tra bằng Lean: (a) `n + 1 = Nat.succ n`; (b) `1 + n = Nat.succ n`; (c) `n * 0 = 0`; (d) `0 * n = 0`; (e) `n * 1 = n`; (f) `2 * 3 = 6`; (g) `[1, 2] ++ [3] = [1, 2, 3]`. Với mỗi phương trình không phải là `rfl`, hãy tìm bổ đề của Mathlib chứng minh nó.
:::

::: exercise exr:typ-add-left {level=3 lean=true source=buzzard2023}
Đây là kiểu `MyNat` của F1, @sec:numbers-in-lean với phép cộng của nó, bằng đệ quy theo đối số thứ hai, và một phép cộng thứ hai `add'` bằng đệ quy theo đối số thứ nhất.

```lean
inductive MyNat where
  | zero : MyNat
  | succ (n : MyNat) : MyNat

namespace MyNat

def add : MyNat → MyNat → MyNat
  | m, zero => m
  | m, succ n => succ (add m n)

def add' : MyNat → MyNat → MyNat
  | zero, n => n
  | succ m, n => succ (add' m n)

theorem add'_eq_add (m n : MyNat) : add' m n = add m n := sorry

end MyNat
```

Hãy chứng minh `add'_eq_add`. Trước hết hãy tìm xem những phương trình nào của mỗi hàm đúng bằng `rfl`.
:::

::: exercise exr:typ-even {level=3 lean=true}
Hãy định nghĩa các số chẵn như một họ quy nạp:

```lean
inductive Ev : ℕ → Prop where
  | zero : Ev 0
  | step (n : ℕ) : Ev n → Ev (n + 2)

theorem ev_iff (n : ℕ) : Ev n ↔ n % 2 = 0 := sorry
```

Hãy chứng minh `ev_iff`. Với chiều từ trái sang phải, hãy dùng quy nạp theo chứng minh của `Ev n`. Với chiều kia, hãy dùng quy nạp mạnh theo `n`, hoặc chứng minh `Ev (2 * k)` với mọi `k` trước.
:::

::: exercise exr:typ-btree-rec {level=3 lean=true}
Hãy viết hàm `BTree.sum` của @sec:typ-inductive bằng hàm đệ quy nguyên thủy `BTree.rec` thay cho các trường hợp, và chứng minh rằng hai định nghĩa cho cùng kết quả trên mọi cây. Hãy dùng `#check @F4.BTree.rec` để xem các đối số của hàm đệ quy nguyên thủy.
:::

::: exercise exr:typ-ackermann {level=4 lean=true source=avigad2024tpil}
Hàm Ackermann được định nghĩa bởi $A(0, n) = n + 1$, $A(m + 1, 0) = A(m, 1)$ và $A(m + 1, n + 1) = A(m, A(m + 1, n))$. Hãy định nghĩa nó trong Lean. Lời gọi cuối không phải trên một đối số thứ hai nhỏ hơn, nên Lean cần một độ đo: hãy đưa ra `termination_by` với cặp gồm hai đối số, sắp thứ tự theo đối số thứ nhất rồi theo đối số thứ hai. Giải thích vì sao thứ tự này trên các cặp không có dãy vô hạn nào đi xuống ở mỗi bước, và kiểm tra rằng mỗi lời gọi trong ba lời gọi đệ quy đều đi xuống theo thứ tự đó.
:::

::: exercise exr:typ-girard {level=4 source=hurkens1995}
Hãy giải thích bằng lời các bước của nghịch lý Girard trong một lý thuyết kiểu có `U : U`, theo Hurkens. Cái gì đóng vai trò của tập hợp mọi thứ tự có cơ sở, và `U : U` xuất hiện ở đâu? Hãy so sánh với nghịch lý Burali-Forti trong lý thuyết tập hợp.
:::

::: exercise exr:typ-go-checker {level=2 compute=true}
Hãy chạy bộ kiểm tra kiểu `examples/F4/stlc` trên mười hạng thức: năm hạng thức chứng minh các hằng đúng do bạn chọn, và năm hạng thức thất bại. Với mỗi lần thất bại, hãy dự đoán thông báo trước khi chạy chương trình. Rồi thêm hạng thức cho `(p → q) → (p × r) → (q × r)` vào các phép thử.
:::
