---
title: Đẳng thức như một kiểu
source: content/F7-type-theory/11-identity-types/01-idty-why.md
source_hash: "5948d34f"
translator: agent
reviewed_by: ""
---

Lý thuyết kiểu có hai loại đẳng thức. Loại thứ nhất là đẳng thức định nghĩa, quan hệ $\equiv$ của @def:dept-conversion. Nó đúng khi hai hạng thức tính ra một dạng chung, nhân kiểm tra quyết định nó, và người dùng không bao giờ viết chứng minh cho nó. Trong Lean, $2 + 2 \equiv 4$ và $(\lambda x{:}\mathrm{Nat}.\,x + 0)\,n \equiv n$, vì một bước δ, một bước β và các bước ι đưa mỗi vế về cùng một dạng chuẩn tắc. Loại thứ hai là đẳng thức mệnh đề: một kiểu $a = b$ mà các hạng thức của nó là các chứng minh. Nó là một phát biểu có thể cần chứng minh bằng quy nạp, như $0 + n = n$ với một biến $n$ (@prop:cic-nat-add). Nhân kiểm tra của Chương 9 chấp nhận $\mathrm{Eq.refl}\,\mathrm{Nat}\,n$ như một chứng minh của $n + 0 = n$ và từ chối nó cho $0 + n = n$, và sự khác biệt này chính là sự khác biệt giữa hai loại đẳng thức.

Trong Lean, loại thứ hai là họ quy nạp

```lean
inductive Eq {α : Sort u} (a : α) : α → Prop
  | refl : Eq a a
```

với tham số $a$ và một chỉ số. Nó là một họ theo nghĩa của @def:indt-family. Hàm tạo `Eq.refl a` dựng một chứng minh của `a = a` và không gì khác, nên một chứng minh của `a = b` chỉ có thể tồn tại với một biến `b` nhờ một giả thiết. Hàm đệ quy nguyên thủy `Eq.rec` theo công thức của @def:indt-recursor. Khi bật tùy chọn `pp.proofs`, Lean 4.36.0 in ra

```text
@Eq.rec : {α : Sort u_2} → {a : α} → {motive : (a_1 : α) → a = a_1 → Sort u_1} →
  motive a (Eq.refl a) → {a_1 : α} → (t : a = a_1) → motive a_1 t
```

Động cơ phụ thuộc vào đầu mút $a_1$ và vào chứng minh $t$, và tiền đề phụ duy nhất là trường hợp của `refl`. Vậy để chứng minh một tính chất của mỗi $b$ và mỗi chứng minh của $a = b$, chỉ cần chứng minh nó khi $b$ được đặt bằng $a$ và chứng minh được đặt bằng `refl`. Đây là nguyên lý quy nạp của đẳng thức.

Mọi cách dùng một phương trình trong Lean đều quy về hàm đệ quy nguyên thủy này. Một phép viết lại `rw [h]` với `h : a = b` dựng hạng thức `Eq.mpr (congrArg P h) ?new` (@prop:tac-rw-is-eq-rec), và `Eq.mpr` là một phép áp dụng của `Eq.rec`. Tính đối xứng, tính bắc cầu và tính tương đẳng là các định nghĩa bằng `Eq.rec`. Hạng thức `h ▸ e`, hạng thức chuyển `e : P a` sang `P b`, là `Eq.rec` với động cơ `fun x _ => P x`.

Hàm đệ quy nguyên thủy trả lời câu hỏi dùng một chứng minh của $a = b$ như thế nào. Nó để ngỏ câu hỏi một chứng minh như vậy là gì, và câu hỏi này có một dạng chính xác. Cho $p$ và $q$ là hai chứng minh của $a = b$. Có một chứng minh của $p = q$ không? Trong Lean câu trả lời là có, theo định nghĩa: `Eq` sống trong `Prop`, và hai chứng minh của cùng một mệnh đề thì bằng nhau theo định nghĩa. Vì vậy `example (p q : a = b) : p = q := rfl` được chấp nhận. Nhưng câu trả lời này đến từ quy tắc về tính không phân biệt chứng minh của Lean, chứ không đến từ khai báo quy nạp. Nếu ta khai báo cùng họ đó trong `Type`, như Martin-Löf đã làm, thì các quy tắc không cho chứng minh nào của $p = q$, như Mục 11.4 chỉ ra.

Lý thuyết kiểu của Martin-Löf [@martinlof1975; @martinlof1984] không có `Prop`. Kiểu đồng nhất của nó sống trong một vũ trụ các kiểu, và hàm đệ quy nguyên thủy của nó khử vào mọi kiểu. Phần còn lại của chương nghiên cứu kiểu đồng nhất này.

::: check chk:idty-why
1. Trong nhân kiểm tra của Chương 9, phương trình nào trong hai phương trình $n + 0 = n$ và $0 + n = n$ có chứng minh $\mathrm{Eq.refl}\,\mathrm{Nat}\,n$, và vì sao?
2. Hãy viết động cơ của `Eq.rec` mà `h ▸ e` dùng khi `e : P a` và `h : a = b`.
:::
