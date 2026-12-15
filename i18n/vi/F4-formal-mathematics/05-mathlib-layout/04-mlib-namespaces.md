---
title: Không gian tên và ký hiệu dấu chấm
source: content/F4-formal-mathematics/05-mathlib-layout/04-mlib-namespaces.md
source_hash: "e25876b1"
translator: agent
reviewed_by: ""
---

Tên đầy đủ trong Mathlib thì dài: `LinearMap.finrank_range_add_finrank_ker`, `Nat.Prime.two_le`. Các phần đầu của một tên như thế nói khai báo nói về cái gì, và Lean có ba công cụ cho phép bạn lược chúng đi: không gian tên, lệnh `open`, và ký hiệu dấu chấm.

## Không gian tên

::: definition def:mlib-namespace (Không gian tên) {lean="none: a part of the names of Lean, not a declaration"}
Một **không gian tên** là một tiền tố của các tên. Giữa `namespace N` và `end N`, một khai báo `x` nhận tên đầy đủ `N.x`, và các tên có dạng `N.y` có thể được viết là `y`.
:::

Các không gian tên có thể lồng nhau: `Nat.Prime.two_le` là khai báo `two_le` trong không gian tên `Nat.Prime`, không gian tên này nằm trong không gian tên `Nat`. Một tên có dấu chấm cũng có thể được khai báo bên ngoài không gian tên của nó: `theorem Nat.foo` khai báo `foo` trong `Nat`. Cuốn sách này đặt các khai báo của riêng nó trong không gian tên `F4`, để chúng không xung đột với các tên của Mathlib.

```lean
namespace F4

/-- Twice a natural number. -/
def double (n : ℕ) : ℕ := 2 * n

theorem double_add (m n : ℕ) : double (m + n) = double m + double n := by
  unfold double
  ring

#check double_add

end F4

#check F4.double_add
```

```text
F4.double_add (m n : ℕ) : double (m + n) = double m + double n
F4.double_add (m n : ℕ) : F4.double (m + n) = F4.double m + F4.double n
```

Bên trong không gian tên, Lean in ra `double` và chấp nhận `double_add`. Bên ngoài, cần các tên đầy đủ. Một tên bên trong một không gian tên có thể che một tên bên ngoài nó. Mathlib có `lt_irrefl` cho mỗi tiền thứ tự, và một `lt_irrefl` khai báo trong `F4` che nó bên trong `F4`. Tiền tố `_root_` gọi tên cái ở bên ngoài:

```lean
namespace F4

theorem lt_irrefl (n : ℕ) : ¬ n < n := Nat.lt_irrefl n

#check lt_irrefl
#check _root_.lt_irrefl

end F4
```

```text
F4.lt_irrefl (n : ℕ) : ¬n < n
_root_.lt_irrefl.{u_1} {α : Type u_1} [Preorder α] (a : α) : ¬a < a
```

## Mở một không gian tên

Lệnh `open N` cho phép bạn viết các tên của `N` mà không có tiền tố, cho tới hết section hoặc hết tệp. Dạng `open N in` chỉ tác động lên lệnh kế tiếp, và `open N (x y)` chỉ mở các tên `x` và `y`. Một không gian tên cũng có thể chứa ký hiệu và thể hiện chỉ có tác dụng khi nó được mở. Chúng được gọi là *có phạm vi* (scoped). Ký hiệu `π` cho `Real.pi` là ký hiệu có phạm vi trong `Real`, và `open scoped Real` bật ký hiệu đó mà không mở các tên.

```lean
open F4 in
#check double_add

open Nat (succ_le_iff) in
#check succ_le_iff

open scoped Real in
#check π
```

```text
F4.double_add (m n : ℕ) : double (m + n) = double m + double n
Nat.succ_le_iff {m n : ℕ} : m.succ ≤ n ↔ m < n
π : ℝ
```

Nhiều tệp Mathlib có một lệnh `open` gần đầu tệp, như `open Cardinal Submodule Module Function` trong tệp của định lý hạng và số khuyết. Hãy mở ít không gian tên trong các tệp của riêng bạn. Hai không gian tên được mở có thể chứa cùng một tên ngắn, và khi đó tên ngắn bị nhập nhằng.

## Section và biến

Một `section` cùng với `end` giới hạn tác dụng của các lệnh bên trong nó: `open`, `variable` và các tùy chọn có tác dụng tới `end`. Lệnh `variable` khai báo các đối số một lần cho mọi định lý của section. Một định lý nhận các biến mà phát biểu hoặc chứng minh của nó dùng tới, làm đối số theo cùng thứ tự và với cùng loại ngoặc.

```lean
section

variable {α : Type*} [LinearOrder α] (a b : α)

theorem F4.max_comm' : max a b = max b a := max_comm a b

end

#check F4.max_comm'
```

```text
F4.max_comm'.{u_1} {α : Type u_1} [LinearOrder α] (a b : α) : max a b = max b a
```

Mathlib dùng `variable` trong hầu hết mọi tệp, nên dòng mã nguồn của một định lý che mất một phần phát biểu của nó. Hãy dùng `#check` để xem toàn bộ.

## Ký hiệu dấu chấm

::: definition def:mlib-dot-notation (Ký hiệu dấu chấm) {lean="none: a rule of the elaborator, not a declaration"}
Cho `e` là một hạng thức mà kiểu của nó, sau khi mở ra, có dạng `C a₁ a₂ ... aₖ` với một hằng `C`. Khi đó `e.f` thay cho `C.f`, với `e` được đưa vào làm đối số tường minh đầu tiên của `C.f` có kiểu với đầu là `C`. Đây là *ký hiệu dấu chấm*.
:::

Một chứng minh `h` của `a < b` có kiểu `LT.lt a b`, nên `h.le` là `LT.lt.le h`, và `h.trans h'` là `LT.lt.trans h h'`. Một ánh xạ tuyến tính `f : V →ₗ[ℝ] W` có kiểu `LinearMap (RingHom.id ℝ) V W`, nên `f.ker` là `LinearMap.ker f`. @fig:mlib-dot-notation cho thấy hai bước.

::: figure fig:mlib-dot-notation {fig=f4-mlib-dot-notation width=0.9}
Cách Lean đọc ký hiệu dấu chấm. Nó lấy đầu của kiểu của hạng thức đứng trước dấu chấm, thêm tên đứng sau dấu chấm, và đặt hạng thức vào làm một đối số. Các ví dụ kết thúc bằng `rfl` dưới đây kiểm tra cả hai kết quả.
:::

```lean
section

variable (a b c : ℕ) (h : a < b) (h' : b < c)

#check h.le
#check h.trans h'
example : h.trans h' = LT.lt.trans h h' := rfl

end

section

variable {V W : Type} [AddCommGroup V] [Module ℝ V] [AddCommGroup W] [Module ℝ W]
variable (f : V →ₗ[ℝ] W)

#check f.ker
example : f.ker = LinearMap.ker f := rfl

end
```

```text
LT.lt.le h : a ≤ b
LT.lt.trans h h' : a < c
f.ker : Submodule ℝ V
```

Lean in `h.le` thành `LT.lt.le h`, dạng đã được elaborate của nó, nhưng in `f.ker` trở lại với dấu chấm. Bộ in dùng ký hiệu dấu chấm cho một số hạng thức và không dùng cho các hạng thức khác; hai dạng có cùng nghĩa. Các chứng minh `rfl` đúng theo nghĩa của ký hiệu: hai vế là cùng một hạng thức. Trong Mathlib, `LT.lt.le` là một bí danh (alias) của `le_of_lt`, được khai báo trong `Mathlib/Order/Basic.lean` bởi dòng

```text
@[to_dual self] alias LT.lt.le := le_of_lt
```

nên `h.le` và `le_of_lt h` là cùng một chứng minh.

::: proposition prop:mlib-dot-notation (`h.le` là `le_of_lt h`)
Cho `a b` là các phần tử của một tiền thứ tự và `h : a < b`. Khi đó `h.le` là hạng thức `le_of_lt h`.
:::

::: proof
Theo @def:mlib-dot-notation, kiểu của `h` là `LT.lt a b`, với đầu là `LT.lt`, nên `h.le` là `LT.lt.le h`. Một bí danh là một tên thứ hai cho cùng một khai báo: `LT.lt.le` mở ra thành `le_of_lt`. Vậy `h.le` mở ra thành `le_of_lt h`.
:::

```lean
example {α : Type*} [Preorder α] {a b : α} (h : a < b) : h.le = le_of_lt h := rfl
```

Ở đây `rfl` cũng sẽ đúng với hai chứng minh bất kỳ của `a ≤ b`, theo tính không phân biệt chứng minh (@prop:typ-proof-irrelevance), nên ví dụ này kiểm tra ít hơn điều mệnh đề nói; đầu ra `LT.lt.le h` ở trên cho thấy bước đầu tiên. Các bí danh dạng này làm cho ký hiệu dấu chấm hoạt động với các bổ đề tổng quát về thứ tự. Một chứng minh `h : a ≤ b` có kiểu `LE.le a b`, nên `h.trans_lt h'` là `LE.le.trans_lt h h'`, một bí danh của `lt_of_le_of_lt`. Tên cho bạn biết kiểu của `h`, và một dấu chấm sau `h` giúp bạn khỏi phải tìm tên tổng quát.

```lean
example (a b c : ℝ) (h : a ≤ b) (h' : b < c) : a < c := h.trans_lt h'
example (a b c : ℝ) (h : a ≤ b) (h' : b < c) : a < c := lt_of_le_of_lt h h'
example (p : ℕ) (hp : p.Prime) : 2 ≤ p := hp.two_le
example (n : ℕ) : n.succ ≤ n + 1 := le_refl n.succ
```

Hai dòng cuối cho thấy ký hiệu dấu chấm trên các hạng thức không phải là chứng minh. `p.Prime` là `Nat.Prime p`, vì `p` có kiểu `ℕ`, tức là `Nat`. Và `hp.two_le` là `Nat.Prime.two_le hp`, vì `hp` có kiểu `Nat.Prime p`.

::: check chk:mlib-namespaces
1. Trong không gian tên `F4`, tên `double` có nghĩa là gì, và bạn viết cùng tên đó bên ngoài nó như thế nào?
2. Cho `hf : Function.Injective f`. `hf.comp hg` thay cho cái gì?
3. Vì sao `h.trans h'` không cần tên `lt_trans`?
:::
