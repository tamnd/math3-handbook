---
title: Số học số thứ tự trong Lean
source: content/F3-set-theory/05-ordinal-arithmetic/08-oar-lean.md
source_hash: "5e3a6693"
translator: agent
reviewed_by: ""
---

Mục này cho thấy Mathlib phát biểu số học của chương này như thế nào. Như trong F1, bạn có thể đọc nó mà không chạy Lean, và văn bản giải thích từng dòng. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

Các số thứ tự của Mathlib là các thứ tự tốt sai khác một đẳng cấu, như trong @sec:wo-lean. Mathlib định nghĩa tổng và tích là kiểu của các thứ tự ở @def:oar-ordered-sum và @def:oar-ordered-product, và nó chứng minh các phương trình đệ quy của @def:oar-addition và @def:oar-multiplication như các định lý. Vậy nó đi từ các hình ảnh thứ tự tới phép đệ quy, ngược với thứ tự của ta. Mathlib viết $\omega$ là `ω`, một ký hiệu cho `Ordinal.omega0`, được dòng `open Ordinal in` làm cho dùng được.

## Phép cộng

```lean
open Ordinal in
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    type (Sum.Lex r s) = type r + type s :=
  type_sum_lex r s

open Ordinal in
example : (1 : Ordinal) + ω = ω := one_add_omega0

open Ordinal in
example : (1 : Ordinal) + ω ≠ ω + 1 := by
  rw [one_add_omega0]
  exact (Order.lt_add_one_iff.mpr le_rfl).ne

example (a b c : Ordinal) (h : a + b = a + c) : b = c :=
  add_left_cancel h
```

Kiểu `α ⊕ β` chứa một bản sao của `α` và một bản sao của `β`. Thứ tự `Sum.Lex r s` dùng `r` trên bản sao thứ nhất và `s` trên bản sao thứ hai, và đặt mỗi phần tử của bản sao thứ nhất dưới mỗi phần tử của bản sao thứ hai. Vậy ví dụ thứ nhất là @prop:oar-add-type. Ví dụ thứ hai và thứ ba là $1 + \omega = \omega \ne \omega + 1$. Trong ví dụ thứ ba, `rw` biến $1 + \omega$ thành $\omega$, và mục tiêu trở thành $\omega \ne \omega + 1$. Bổ đề `Order.lt_add_one_iff` nói rằng $a < b + 1$ đúng khi $a \le b$. Với `le_rfl`, chứng minh của $\omega \le \omega$, nó cho $\omega < \omega + 1$, và `.ne` biến một bất đẳng thức ngặt thành $\ne$. Ví dụ cuối là luật giản ước bên trái, phần 4 của @prop:oar-add-laws. Mathlib chứng minh nó một lần cho mọi cấu trúc có thứ tự thuộc loại này, đó là lý do tên không có `Ordinal.` ở phía trước.

## Phép nhân

```lean
open Ordinal in
example {α β : Type} (r : α → α → Prop) (s : β → β → Prop)
    [IsWellOrder α r] [IsWellOrder β s] :
    type (Prod.Lex s r) = type r * type s :=
  type_prod_lex r s

open Ordinal in
example : (2 : Ordinal) * ω = ω :=
  mul_omega0 (by norm_num) (ofNat_lt_omega0 2)

open Ordinal in
example : ω * 2 = ω + ω := Ordinal.mul_two ω

example (a b c : Ordinal) : a * (b + c) = a * b + a * c := mul_add a b c
```

Thứ tự `Prod.Lex s r` trên các cặp trong `β × α` so sánh tọa độ thứ nhất bằng `s`, rồi tọa độ thứ hai bằng `r`. Kiểu của nó là $\operatorname{type}(r) \cdot \operatorname{type}(s)$, với các thừa số theo thứ tự ngược với các tọa độ. Đây là @prop:oar-mul-type, nơi $A \otimes B$ cũng so sánh tọa độ trong $B$ trước. Bổ đề `mul_omega0` nói rằng $a \cdot \omega = \omega$ với $0 < a < \omega$, và hai giả thiết của nó cho $a = 2$ đến từ `norm_num` và `ofNat_lt_omega0`. Ví dụ thứ ba là $\omega \cdot 2 = \omega + \omega$, vốn không phải $\omega$. Ví dụ cuối là luật phân phối bên trái, phần 3 của @prop:oar-mul-laws. Mathlib không có luật phân phối bên phải cho số thứ tự, vì nó sai.

## Phép lũy thừa

```lean
open Ordinal in
example (a : Ordinal) : a ^ (0 : Ordinal) = 1 := opow_zero a

open Ordinal in
example (a b : Ordinal) : a ^ (b + 1) = a ^ b * a := opow_add_one a b

open Ordinal in
example {a b : Ordinal} (ha : a ≠ 0) (hb : Order.IsSuccLimit b) :
    a ^ b = ⨆ x : Set.Iio b, a ^ x.1 :=
  opow_limit ha hb

open Ordinal in
example : (2 : Ordinal) ^ ω = ω := ofNat_opow_omega0 2

open Ordinal in
example (a b c : Ordinal) : a ^ (b + c) = a ^ b * a ^ c := opow_add a b c

open Ordinal in
example (a b c : Ordinal) : a ^ (b * c) = (a ^ b) ^ c := opow_mul a b c
```

Ba ví dụ đầu là ba trường hợp của @def:oar-exponentiation. Trường hợp kế tiếp là `opow_add_one`. Mathlib cũng phát biểu nó là `Ordinal.opow_succ`, với `Order.succ b` thay cho `b + 1`, nhưng giờ nó đánh dấu tên đó là lỗi thời. Trong trường hợp giới hạn, `Set.Iio b` là tập các số thứ tự dưới `b`, và `⨆ x : Set.Iio b, a ^ x.1` là cận trên nhỏ nhất của $a^x$ trên các $x$ đó. Giả thiết $a \ne 0$ có mặt vì $0^\lambda = 0$ không phải cận trên nhỏ nhất của các giá trị $0^x$, vốn gồm cả $0^0 = 1$. Ví dụ thứ tư là $2^\omega = \omega$, và hai ví dụ cuối là các phần 2 và 3 của @prop:oar-exp-laws.

## Phép chia và dạng chuẩn

```lean
open Ordinal in
example (a b : Ordinal) : b * (a / b) + a % b = a := div_add_mod a b

open Ordinal in
example (a b : Ordinal) (hb : b ≠ 0) : a % b < b := mod_lt a hb

open Ordinal in
example (b o : Ordinal) :
    (CNF b o).foldr (fun p r ↦ b ^ p.1 * p.2 + r) 0 = o :=
  CNF.foldr b o

open Ordinal in
example : CNF ω (ω ^ (2 : Ordinal) * 2 + 3) = [(2, 2), (0, 3)] := by
  have h3 : (3 : Ordinal) < ω := ofNat_lt_omega0 3
  rw [CNF.opow_mul_add one_lt_omega0 (by norm_num) (ofNat_lt_omega0 2)
      (h3.trans_le (left_le_opow ω (by norm_num)))]
  rw [CNF.of_lt (by norm_num) h3]
```

Hai ví dụ đầu là @thm:oar-division: `a / b` là thương $q$ và `a % b` là số dư $r$ của $a = b \cdot q + r$. Hàm `CNF b o` trả về dạng chuẩn cơ số $b$ của $o$ dưới dạng một danh sách các cặp $(\beta_i, c_i)$, các số mũ và các hệ số của @def:oar-normal-form. Ví dụ thứ ba nói rằng danh sách cho lại $o$: `foldr` chạy qua danh sách từ bên phải, và thêm $b^{\beta_i} \cdot c_i$ vào phía trước tổng đến lúc đó. Đây là phần tồn tại của @thm:oar-cantor-normal-form.

Ví dụ cuối tính dạng chuẩn của $\omega^2 \cdot 2 + 3$. Bổ đề `CNF.opow_mul_add` nói rằng dạng của $b^e \cdot c + r$, với $0 < c < b$ và $r < b^e$, là cặp $(e, c)$ đứng trước dạng của $r$. Bốn giả thiết của nó là $1 < \omega$, $2 \ne 0$, $2 < \omega$ và $3 < \omega^2$. Bổ đề `CNF.of_lt` khi đó cho dạng $[(0, 3)]$ của số $3 < \omega$. Số mũ được viết là `(2 : Ordinal)`; một `2` trơn sẽ là một số tự nhiên, và bổ đề sẽ không khớp.

## Những gì không có trong Mathlib

Mathlib có các số epsilon, là `Ordinal.epsilon` trong tệp về các hàm Veblen, với `ε₀` cho $\varepsilon_0$. Nó cũng có một kiểu `NONote` gồm các ký hiệu cho các số thứ tự dưới $\varepsilon_0$ ở dạng chuẩn Cantor, cùng phép so sánh, tổng và tích của @sec:oar-computing. Nó không có biểu diễn di truyền cơ số $b$ và không có dãy Goodstein, nên @thm:oar-goodstein không có trong Mathlib.
