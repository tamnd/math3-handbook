---
title: Kiểu hàm phụ thuộc
source: content/F4-formal-mathematics/02-terms-and-types/03-typ-dependent.md
source_hash: "a8b60497"
translator: agent
reviewed_by: ""
---

Trong một kiểu hàm $\alpha \to \beta$, mọi giá trị đều có cùng kiểu $\beta$. Một số hàm không vừa với dạng này. Hàm gửi $n$ tới vectơ không của $\mathbb{R}^n$ có giá trị trong một không gian khác nhau với mỗi $n$. Chứng minh gửi $n$ tới một chứng minh của $n + 0 = n$ có giá trị là chứng minh của một mệnh đề khác nhau với mỗi $n$. Lean có một cách dựng kiểu cho cả hai.

## Kiểu của kết quả phụ thuộc vào đối số

Với mỗi số tự nhiên `n`, Lean có kiểu `Fin n`, mà các hạng thức của nó là các số tự nhiên nhỏ hơn `n`, mỗi số kèm một chứng minh rằng nó nhỏ hơn `n`. Vậy `Fin 3` có ba hạng thức `0`, `1` và `2`, còn `Fin 0` không có hạng thức nào. Một vectơ độ dài `n` trong Mathlib là một hàm `Fin n → ℝ`, cho một số thực với mỗi chỉ số.

```lean
#check Fin 3
#check (2 : Fin 3)
#check fun (n : ℕ) => (0 : Fin (n + 1))
#check fun (n : ℕ) => fun (_ : Fin n) => (0 : ℝ)
```

```text
Fin 3 : Type
2 : Fin 3
fun n => 0 : (n : ℕ) → Fin (n + 1)
fun n x => 0 : (n : ℕ) → Fin n → ℝ
```

Dòng thứ ba là một hàm mà giá trị tại `n` có kiểu `Fin (n + 1)`. Kiểu của nó, `(n : ℕ) → Fin (n + 1)`, đặt tên cho đối số `n`, để kiểu của kết quả có thể dùng nó. Dòng thứ tư là vectơ không ở mỗi độ dài: tại `n` nó cho một hạng thức của `Fin n → ℝ`.

::: definition def:typ-dependent-function-type (Kiểu hàm phụ thuộc) {lean="none: the dependent arrow is a primitive of the type theory"}
Cho $\alpha$ là một kiểu, và cho $\beta\,x$ là một kiểu với mỗi $x : \alpha$. **Kiểu hàm phụ thuộc** $(x : \alpha) \to \beta\,x$ là kiểu của các hàm $f$ gửi mỗi $x : \alpha$ tới một hạng thức $f\,x : \beta\,x$. Khi $\beta\,x$ không phụ thuộc vào $x$, đó là kiểu hàm $\alpha \to \beta$.
:::

Một lý thuyết kiểu trong đó kiểu có thể phụ thuộc vào hạng thức, như `Fin n` phụ thuộc vào `n`, là một **lý thuyết kiểu phụ thuộc**. Logic của Lean là một lý thuyết như vậy, và logic của Automath cũng thế. Trong lý thuyết tập hợp, cùng đối tượng đó là một họ tập hợp $(B_x)_{x \in A}$ và một phần tử của tích $\prod_{x \in A} B_x$; vì lý do này nhiều tài liệu viết kiểu hàm phụ thuộc là $\prod_{x : \alpha} \beta\,x$. @fig:typ-dependent vẽ nó như một họ kiểu trên $\alpha$, với một giá trị trong mỗi kiểu.

::: figure fig:typ-dependent {fig=f4-typ-dependent width=1.0}
Một hàm phụ thuộc trên `ℕ`. Phía trên mỗi `n` là kiểu `Fin (n + 1)`, vẽ thành một cột gồm `n + 1` hạng thức của nó. Hàm `fun n => (n : Fin (n + 1))` chọn một hạng thức trong mỗi cột, hạng thức trên cùng. Một hàm thông thường `ℕ → β` sẽ có cùng một cột trên mỗi `n`.
:::

## Với mọi là một hàm phụ thuộc

F1, @sec:quantifiers-in-lean đã cho thấy một chứng minh của `∀ n : ℕ, P n` là một hàm: nó nhận `n` và trả về một chứng minh của `P n`. Kiểu của chứng minh đó là `P n`, và nó phụ thuộc vào `n`. Vậy mệnh đề `∀ n : ℕ, P n` là kiểu hàm phụ thuộc `(n : ℕ) → P n`. Lean dùng một quy tắc cho cả hai: `∀` là cách viết một kiểu hàm phụ thuộc mà các giá trị là chứng minh.

```lean
#check ∀ n : ℕ, n + 0 = n
#check (n : ℕ) → n + 0 = n
theorem F4.add_zero_fun : ∀ n : ℕ, n + 0 = n := fun _ => rfl
#check @F4.add_zero_fun
```

```text
∀ (n : ℕ), n + 0 = n : Prop
∀ (n : ℕ), n + 0 = n : Prop
F4.add_zero_fun : ∀ (n : ℕ), n + 0 = n
```

Hai dòng đầu cho thấy dạng mũi tên và dạng `∀` là cùng một hạng thức: Lean in cả hai bằng `∀`. Lean in một kiểu hàm phụ thuộc bằng `∀` khi các giá trị của nó là chứng minh, và bằng mũi tên trong các trường hợp khác. Chứng minh `fun _ => rfl` là một hàm nhận một số `n` và cho một chứng minh của `n + 0 = n`. Dấu `_` đứng thay cho một biến mà thân hàm không gọi tên. Để dùng một chứng minh `h : ∀ n, P n`, hãy áp dụng nó: `h 5 : P 5`.

## Đối số ẩn

Một hàm có thể nhận một đối số mà các đối số khác đã cố định. Hàm `List.length` dùng được cho danh sách của mọi kiểu `α`, nên nó nhận `α` làm đối số. Nhưng chính danh sách đã cho thấy `α` là gì. Một đối số như vậy được viết trong ngoặc nhọn `{α : Type}`, và nó là *đối số ẩn*: Lean điền nó vào bằng phép hợp nhất, từ kiểu của các đối số khác.

```lean
def twice {α : Type} (f : α → α) (a : α) : α := f (f a)
#check twice
#check @twice
#eval twice (fun n => n + 3) 10
#eval @twice ℕ (fun n => n + 3) 10
#check @List.length
```

```text
twice {α : Type} (f : α → α) (a : α) : α
@twice : {α : Type} → (α → α) → α → α
16
16
@List.length : {α : Type u_1} → List α → ℕ
```

Dấu `@` tắt các đối số ẩn, để bạn tự đưa chúng vào. Kiểu của `@twice` là một kiểu hàm phụ thuộc: đối số thứ nhất của nó là một kiểu, và kiểu của các đối số khác phụ thuộc vào nó.

Mathlib dùng đối số ẩn ở khắp nơi. Bổ đề `add_comm` đúng trong mọi cấu trúc cộng giao hoán, và bạn không bao giờ gọi tên cấu trúc: bạn viết `add_comm a b`, và Lean tìm ra kiểu từ `a`. Một loại đối số thứ ba, trong ngoặc vuông như `[Add α]`, không do bạn điền cũng không do phép hợp nhất điền, mà do một cuộc tìm kiếm *thể hiện* (instance). Chương 4 giải thích điều này.

::: check chk:typ-dependent
1. Hạng thức `Fin.last n` là hạng thức lớn nhất của `Fin (n + 1)`. Kiểu của `fun (n : ℕ) => Fin.last n` là gì? Nó có phải là một kiểu hàm phụ thuộc không?
2. Viết `∀ x : ℝ, 0 ≤ x ^ 2` dưới dạng một kiểu hàm phụ thuộc với một mũi tên.
3. Trong `@twice ℕ (fun n => n + 3) 10`, đối số thứ nhất là gì, và vì sao `twice (fun n => n + 3) 10` không cần nó?
:::
