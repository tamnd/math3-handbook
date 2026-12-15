---
title: Vũ trụ
source: content/F4-formal-mathematics/02-terms-and-types/04-typ-universes.md
source_hash: "615eed08"
translator: agent
reviewed_by: ""
---

Mỗi hạng thức có một kiểu, và một kiểu là một hạng thức. Vậy một kiểu cũng có kiểu. Mục này nói kiểu của các kiểu là gì, và vì sao không có một kiểu của mọi kiểu.

## Kiểu của các kiểu

Câu trả lời cho `#check ℕ` ở @sec:typ-terms là `ℕ : Type`. Kiểu `Type` chứa các kiểu của các đối tượng thường ngày: `ℕ`, `ℝ`, `Bool`, `List ℕ`, `ℕ → ℝ`. Nhưng `Type` cũng là một hạng thức.

```lean
#check Type
#check Type 1
#check Prop
#check Type → Type
#check List
```

```text
Type : Type 1
Type 1 : Type 2
Prop : Type
Type → Type : Type 1
List.{u} (α : Type u) : Type u
```

::: definition def:typ-universe (Vũ trụ) {lean="none: the universes Sort u are primitives of the type theory"}
Một **vũ trụ kiểu** là một kiểu mà các hạng thức của nó là các kiểu. Lean có các vũ trụ `Sort u`, mỗi vũ trụ cho một tầng $u = 0, 1, 2, \dots$, với `Sort u : Sort (u + 1)`. Vũ trụ `Sort 0` được viết là `Prop`, và `Sort (u + 1)` được viết là `Type u`, nên `Type` là `Type 0`, tức là `Sort 1`.
:::

@fig:typ-universe-ladder vẽ các vũ trụ thành một chồng. Mỗi vũ trụ là một hạng thức của vũ trụ ở trên nó. Kiểu hàm `Type → Type` nằm cao hơn `Type` một tầng, vì nó là kiểu của các hàm nhận các kiểu. Định nghĩa của `List` nhận một kiểu `α` trong một vũ trụ `Type u` bất kỳ, và cho một kiểu trong cùng vũ trụ đó; tên `u` là một *biến vũ trụ*, và `List.{u}` cho thấy nó.

::: figure fig:typ-universe-ladder {fig=f4-typ-universe-ladder width=1.0}
Các vũ trụ của Lean thành một chồng các dải. Mỗi dải là một vũ trụ, với tên của nó ở bên trái: `Prop` là `Sort 0`, `Type` là `Sort 1`, và cứ thế. Dải `Prop` chứa các mệnh đề `2 + 2 = 4` và `∀ n : ℕ, n + 0 = n`, với chứng minh của chúng ở dưới. Dải `Type` chứa `ℕ`, `ℝ` và `ℕ → ℝ`, với các hạng thức `3` và `2.5` ở dưới. Một đường đứt nét nối tên của mỗi dải với dải ở trên, dải chứa tên đó như một hạng thức.
:::

## Prop

Vũ trụ dưới cùng, `Prop`, là **kiểu của các mệnh đề**. Các hạng thức của nó là các mệnh đề, như `2 + 2 = 4`, `∀ n : ℕ, n + 0 = n` và `False`. Một mệnh đề là một kiểu, và các hạng thức của nó là các chứng minh của nó. Vậy có ba tầng: một chứng minh `h`, mệnh đề `p` mà nó chứng minh, và `Prop`.

```lean
example : Prop := 2 + 2 = 4
example : 2 + 2 = 4 := rfl
#check (rfl : 2 + 2 = 4)
```

```text
rfl : 2 + 2 = 2 + 2
```

Dòng đầu cho một hạng thức của `Prop`, tức mệnh đề. Dòng thứ hai cho một hạng thức của mệnh đề, tức một chứng minh. Dòng thứ ba in kiểu của `rfl` là `2 + 2 = 2 + 2`, vì `rfl` chứng minh `a = a`; Lean chấp nhận nó cho `2 + 2 = 4` vì `4` và `2 + 2` tính ra cùng một giá trị (@sec:typ-defeq). Mục tiếp theo đọc mỗi phép nối của logic theo cách này. `Prop` khác `Type` ở hai quy tắc. Một kiểu hàm có giá trị trong `Prop` lại nằm trong `Prop`, bất kể đối số của nó đến từ đâu: `∀ α : Type, α = α` là một mệnh đề, dù nó lượng hóa trên mọi kiểu. Và hai chứng minh của một mệnh đề thì bằng nhau (@prop:typ-proof-irrelevance).

## Không có kiểu của mọi kiểu

Tại sao không dùng một vũ trụ `Type` duy nhất với `Type : Type`? Khi đó mọi kiểu đều nằm trong nó, và chồng chỉ có một tầng. Lý thuyết kiểu đầu tiên của Martin-Löf năm 1971 có quy tắc này. Năm 1972 Girard chỉ ra rằng khi đó lý thuyết là mâu thuẫn: có một hạng thức kiểu `False`. Lập luận đi theo nghịch lý Burali-Forti về tập hợp mọi thứ tự tốt, một người họ hàng của nghịch lý Russell về tập hợp mọi tập không là phần tử của chính nó.

::: proposition prop:typ-no-type-in-type (Không có kiểu của mọi kiểu) {lean="none: a fact about type theories, not a statement inside Lean"}
Một lý thuyết kiểu có kiểu hàm phụ thuộc và một vũ trụ `U` với `U : U` là mâu thuẫn: nó có một hạng thức đóng của kiểu rỗng.
:::

::: proof
F7 đưa ra chứng minh. Ý tưởng, theo Girard và ở dạng ngắn của Hurkens [@hurkens1995], như sau. Với `U : U`, ta có thể lập kiểu của mọi thứ tự bộ phận có cơ sở, sắp thứ tự nó bằng quan hệ “là một đoạn đầu của”, và chỉ ra rằng thứ tự này tự nó có cơ sở. Khi đó nó là một đoạn đầu thực sự của chính nó, điều không thể xảy ra trong một thứ tự có cơ sở. Mỗi bước là một hạng thức, và bước cuối là một hạng thức của `False`.
:::

Lean giữ chồng các tầng, và Lean không có hạng thức `Type : Type`. Hãy thử `example : Type := Type`, và bạn nhận được lỗi không khớp kiểu: `Type` có kiểu `Type 1`, không phải `Type`. Russell gặp cùng vấn đề này năm 1908, và câu trả lời của ông cũng là một thứ bậc các kiểu [@russell1908].

Trong thực tế các tầng tốn rất ít công. Phần lớn các định nghĩa của Mathlib nhận kiểu của chúng trong `Type u` với một biến vũ trụ `u`, như `List.{u}`, để chúng dùng được ở mọi tầng. Bạn hiếm khi phải tự viết một tầng.

::: check chk:typ-universes
1. Kiểu của `ℕ → Prop`, của `Prop → Prop` và của `Type → Prop` là gì?
2. `∀ α : Type, α → α` là một hạng thức của `Prop` hay của `Type 1`? Còn `(α : Type) → α → α` thì sao?
3. Vì sao Lean từ chối `example : Type := Type`?
:::
