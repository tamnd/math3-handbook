---
title: "Các kiểu quy nạp"
source: content/F7-type-theory/08-inductive-types/02-indt-declarations.md
source_hash: "82ea7c07"
translator: agent
reviewed_by: ""
---

Hệ T có một kiểu quy nạp, với các quy tắc được cài sẵn. Một trợ lý chứng minh thì nhận một khai báo, kiểm tra nó, và tạo ra các quy tắc từ nó. F4 đọc các khai báo của Lean như các định nghĩa kiểu (@def:typ-inductive-type); mục này đọc chúng như các quy tắc.

::: definition def:indt-declaration (Khai báo quy nạp)
Một khai báo quy nạp cho một tên $T$, các tham số $(p_1 : P_1) \cdots (p_k : P_k)$, một loại $s$, và một danh sách các hàm tạo. Viết $T\,\vec{p}$ thay cho $T\,p_1 \cdots p_k$. Mỗi hàm tạo có một kiểu
$$ c : (a_1 : A_1) \to \cdots \to (a_m : A_m) \to T\,\vec{p}, $$
trong đó mỗi $A_l$ có thể dùng $\vec{p}$ và $a_1, \dots, a_{l-1}$. Một đối số $a_l$ là đệ quy nếu $T$ xuất hiện trong $A_l$. Khi đó $A_l$ phải có dạng $(y_1 : B_1) \to \cdots \to (y_r : B_r) \to T\,\vec{p}$ với $T$ không có trong $B_j$ nào, và cho phép $r = 0$.
:::

::: lean def:indt-declaration
:::

Điều kiện trên một đối số đệ quy là tính dương ngặt, chủ đề của @sec:indt-positivity. Trong Lean khai báo được viết với `inductive`, các tham số đặt sau tên và các hàm tạo đặt sau `|`. Các tham số như nhau trong mọi hàm tạo, nên Lean bỏ chúng khỏi kiểu của các hàm tạo và biến chúng thành các đối số ẩn của các hàm tạo. Mathlib có `Tree` riêng, nên khi mở Mathlib, hãy đặt khối này trong một không gian tên:

```lean
inductive Tree (α : Type) where
  | leaf : Tree α
  | node (l : Tree α) (a : α) (r : Tree α) : Tree α
#check @Tree.node   -- {α : Type} → Tree α → α → Tree α → Tree α
```

Năm khai báo trở đi trở lại trong chương này: `Nat`, `List α`, `Tree α`, `Bool` với các hàm tạo `false` và `true`, và `Empty` không có hàm tạo nào. Trừ `Tree`, tất cả đều nằm trong phần lõi của Lean.

## Bốn quy tắc

Một khai báo cho bốn quy tắc, theo bốn loại quy tắc mà Martin-Löf đưa ra cho mỗi kiểu trong lý thuyết của ông, trong đó loại thứ tư được gọi là quy tắc đẳng thức [@martinlof1984]. Với `Tree α` chúng là các quy tắc sau, với động cơ $C$ là một họ kiểu trên các cây.

1. Hình thành: `Tree α : Type` với mỗi `α : Type`.
2. Đưa vào: `Tree.leaf : Tree α`, và `Tree.node l a r : Tree α` với `l r : Tree α` và `a : α`.
3. Khử: từ `z : C Tree.leaf` và một hàm `s` cho `C (Tree.node l a r)` từ `l`, `a`, `r` và các giá trị của `C l` và `C r`, ta được một giá trị của `C t` với mỗi cây `t`.
4. Tính toán: hàm của quy tắc 3 cho `z` tại `Tree.leaf`, và cho `s l a r` áp dụng cho các giá trị của nó tại `l` và `r` tại `Tree.node l a r`.

Các quy tắc hình thành và đưa vào chính là khai báo. Quy tắc khử là một hằng mới, **hàm khử** của kiểu, mà kiểu của nó phát biểu quy tắc, còn các quy tắc tính toán là các bước của nó trong nhân. Lean gọi hàm khử của $T$ là hàm đệ quy nguyên thủy (recursor) `T.rec`. Tên hàm đệ quy nguyên thủy nhấn mạnh việc dùng nó để định nghĩa hàm, còn tên hàm khử nhấn mạnh vị trí của quy tắc trong logic, bên cạnh các phép khử của Chương 3. Lean tạo ra các hàm khử khác từ nó, như `T.casesOn`, hàm bỏ đi các giả thiết quy nạp.

Hai trường hợp cực biên cho thấy các quy tắc nói gì. `Bool` có hai hàm tạo không có đối số, nên hàm khử của nó nhận một giá trị tại `false` và một giá trị tại `true`: đó là phép điều kiện, với một kiểu có thể phụ thuộc vào giá trị. `Empty` không có hàm tạo nào, nên hàm khử không cần trường hợp nào:

```lean
#check @Empty.rec   -- Empty.rec : (motive : Empty → Sort u_1) → (t : Empty) → motive t
```

Từ một hạng thức của `Empty` nó cho một hạng thức của mọi kiểu. Mệnh đề `False` có cùng khai báo trong `Prop`, và hàm khử của nó là quy tắc của Chương 3 rằng từ $\bot$ suy ra mọi mệnh đề. Động cơ được viết tường minh vì không trường hợp nào xác định nó.

Chương trình của chương đọc một khai báo theo một cú pháp gần với Lean, với mỗi kiểu hàm tạo được viết đầy đủ. `ParseDecl` nhận cây nhị phân dưới dạng

```text
inductive Tree (α : Type) | leaf : Tree α | node : (l : Tree α) → (a : α) → (r : Tree α) → Tree α
```

và `Chapter` chứa các khai báo của chương ở dạng này, trong đó có các khai báo hỏng của @sec:indt-positivity.
