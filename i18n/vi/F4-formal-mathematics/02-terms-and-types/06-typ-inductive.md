---
title: Kiểu quy nạp
source: content/F4-formal-mathematics/02-terms-and-types/06-typ-inductive.md
source_hash: "b18a82f8"
translator: agent
reviewed_by: ""
---

Các kiểu từ đầu chương tới giờ đều có sẵn trong Lean: `ℕ`, `Bool`, các kiểu hàm. Mục này tạo ra các kiểu mới. Một dạng định nghĩa, kiểu quy nạp, cho ta các số tự nhiên, danh sách, cây, và cả các phép nối của @sec:typ-propositions.

## Hàm tạo

F1, @sec:numbers-in-lean đã tạo một bản sao của các số tự nhiên bằng hai dòng, một cho `zero` và một cho `succ`. Mỗi dòng nêu tên một cách dựng một hạng thức của kiểu mới. Cùng dạng đó dùng được cho một danh sách hữu hạn bất kỳ các cách dựng.

```lean
namespace F4

inductive Day where
  | mon | tue | wed | thu | fri | sat | sun
  deriving Repr

def Day.next : Day → Day
  | mon => tue | tue => wed | wed => thu | thu => fri
  | fri => sat | sat => sun | sun => mon

#eval Day.next Day.sun

end F4
```

```text
F4.Day.mon
```

::: definition def:typ-inductive-type (Kiểu quy nạp) {lean="none: a form of definition of the type theory, not one declaration"}
Một **kiểu quy nạp** $T$ được cho bởi một danh sách hữu hạn các **hàm tạo**. Mỗi hàm tạo là một hàm có kiểu kết thúc bằng $T$, và các đối số của nó có thể là hạng thức của chính $T$. Các hạng thức của $T$ là các hạng thức dựng được bằng hữu hạn lần áp dụng các hàm tạo. Các hạng thức dựng bằng các hàm tạo khác nhau thì khác nhau, và mỗi hàm tạo là đơn ánh.
:::

Kiểu `Day` có bảy hàm tạo không có đối số. Kiểu `Bool` của Lean cũng như vậy với hai hàm tạo, `false` và `true`. Các số tự nhiên có một hàm tạo với một đối số thuộc chính kiểu đang được định nghĩa: `Nat.succ` nhận một số tự nhiên và cho một số tự nhiên. Lệnh `#print` cho thấy định nghĩa.

```lean
#print Nat
```

```text
inductive Nat : Type
number of parameters: 0
constructors:
Nat.zero : ℕ
Nat.succ : ℕ → ℕ
```

Chữ số `3` đứng thay cho `Nat.succ (Nat.succ (Nat.succ Nat.zero))`, dù nhân kiểm tra của Lean lưu chữ số ở dạng nhị phân để chạy nhanh. @fig:typ-nat-tree vẽ hạng thức đó thành một chuỗi các hàm tạo.

::: figure fig:typ-nat-tree {fig=f4-typ-nat-tree width=1.0}
Hạng thức `3 : ℕ` dưới dạng một cây các hàm tạo: `succ` áp dụng ba lần, với `zero` ở dưới cùng. Một hạng thức của một kiểu quy nạp là một cây hữu hạn mà các nút là các hàm tạo.
:::

Câu cuối của @def:typ-inductive-type là nội dung của các tiên đề Peano: `succ n ≠ zero`, và `succ m = succ n` cho `m = n`. Lean chứng minh cả hai từ định nghĩa của kiểu, không cần tiên đề nào.

```lean
example (n : ℕ) : n + 1 ≠ 0 := Nat.succ_ne_zero n
example (m n : ℕ) (h : m + 1 = n + 1) : m = n := Nat.succ.inj h
```

## Tham số: danh sách và tùy chọn

Một kiểu quy nạp có thể nhận một kiểu làm tham số. Kiểu của các danh sách gồm các hạng thức của `α` có hai hàm tạo: danh sách rỗng, và một hạng thức đặt vào đầu một danh sách.

```lean
namespace F4

inductive MyList (α : Type) where
  | nil : MyList α
  | cons (a : α) (l : MyList α) : MyList α

#check MyList.cons 1 (MyList.cons 2 MyList.nil)

end F4
```

```text
MyList.cons 1 (MyList.cons 2 MyList.nil) : MyList ℕ
```

`List` của Lean có cùng hai hàm tạo, `List.nil` và `List.cons`, viết là `[]` và `a :: l`. Vậy `[1, 2, 3]` là `1 :: 2 :: 3 :: []`, cây của @fig:typ-list-tree.

::: figure fig:typ-list-tree {fig=f4-typ-list-tree width=1.0}
Danh sách `[1, 2, 3]` dưới dạng một cây các hàm tạo. Mỗi nút `cons` có hai con: phần đầu, một hạng thức của `ℕ`, và phần đuôi, một hạng thức của `List ℕ`. Phần đuôi cuối cùng là `nil`.
:::

Kiểu `Option α` có các hàm tạo `none` và `some a`. Đó là kiểu của một giá trị có thể bị thiếu, như số liền trước của một số tự nhiên, mà `0` không có.

```lean
def F4.pred? : ℕ → Option ℕ
  | 0 => none
  | n + 1 => some n

#eval (F4.pred? 0, F4.pred? 5)
```

```text
(none, some 4)
```

## Khớp mẫu

Một hàm đi ra từ một kiểu quy nạp được định nghĩa bằng một trường hợp cho mỗi hàm tạo, như `Day.next` và `F4.pred?`. Lean kiểm tra rằng các trường hợp phủ hết mọi hàm tạo, và báo một trường hợp bị thiếu là một lỗi. Một cây nhị phân với một số ở mỗi nút cho thấy dạng có hai đối số đệ quy.

```lean
namespace F4

inductive BTree where
  | leaf : BTree
  | node (l : BTree) (a : ℕ) (r : BTree) : BTree

def BTree.sum : BTree → ℕ
  | leaf => 0
  | node l a r => l.sum + a + r.sum

def BTree.mirror : BTree → BTree
  | leaf => leaf
  | node l a r => node r.mirror a l.mirror

#eval (BTree.node (.node .leaf 1 .leaf) 2 .leaf).sum

end F4
```

```text
3
```

Các hàm `sum` và `mirror` gọi chính chúng, trên các cây con `l` và `r`. Một định nghĩa như vậy là một phép đệ quy, và @sec:typ-recursion nói vì sao Lean chấp nhận nó.

## Logic như các kiểu quy nạp

Các phép nối của @sec:typ-propositions cũng là các kiểu quy nạp, trong `Prop`. Kiểu `Or a b` có hai hàm tạo, còn `False` không có hàm tạo nào.

```lean
#print Or
#print False
```

```text
inductive Or : Prop → Prop → Prop
number of parameters: 2
constructors:
Or.inl : ∀ {a b : Prop}, a → a ∨ b
Or.inr : ∀ {a b : Prop}, b → a ∨ b
inductive False : Prop
number of parameters: 0
constructors:
```

Điều này giải thích các quy tắc. Một chứng minh của `a ∨ b` được dựng bằng một trong hai hàm tạo, nên để dùng nó bạn đưa ra một trường hợp cho mỗi hàm tạo (@fig:typ-or-cases). Một chứng minh của `False` sẽ phải được dựng bằng một hàm tạo, mà không có hàm tạo nào; vì vậy một hàm đi ra từ `False` không cần trường hợp nào, và nó có mọi kiểu. Kiểu `And a b` có một hàm tạo với hai đối số, và `Exists P` có một hàm tạo nhận một nhân chứng `w` và một chứng minh của `P w`. Đẳng thức là một kiểu quy nạp với một hàm tạo duy nhất `Eq.refl`, mà `rfl` dùng đến.

::: figure fig:typ-or-cases {fig=f4-typ-or-cases width=1.0}
Một chứng minh của `a ∨ b` là một trong hai hộp: `Or.inl ha` hoặc `Or.inr hb`. Để chứng minh `c` từ nó, hãy đưa ra một hàm từ mỗi hộp tới `c`. Hai mũi tên gặp nhau tại `c`, và đó là `Or.elim`.
:::

Một kiểu có một hàm tạo là một *cấu trúc* (structure). Các đối số của nó là các trường của nó, và Lean cho mỗi trường một tên và một phép chiếu, như `h.1` và `h.2` cho `And`. Chương 4 dựng các cấu trúc của đại số theo cách này.

Một kiểu quy nạp cũng có thể là một họ kiểu, đánh chỉ số bởi các hạng thức. Thứ tự `m ≤ n` trên `ℕ` là họ `Nat.le m n` với hai hàm tạo: `n ≤ n`, và từ `n ≤ m` tới `n ≤ m + 1`. @exr:typ-even định nghĩa các số chẵn theo cách này.

::: check chk:typ-inductive
1. Một kiểu quy nạp với các hàm tạo `a`, `b` và `c`, không hàm tạo nào có đối số, có bao nhiêu hạng thức?
2. Hãy nêu các hàm tạo của `Option Bool`, và liệt kê mọi hạng thức của nó.
3. Vì sao một hàm đi ra từ `False` có thể được định nghĩa mà không cần trường hợp nào?
:::
