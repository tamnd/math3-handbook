---
title: "Mỗi kiểu của Lean là một tập hợp"
source: content/F11-homotopy-type-theory/12-type-theory-and-lean/02-hlea-sets.md
source_hash: "e556ba88"
translator: agent
reviewed_by: ""
---

Lean có hai loại vũ trụ. Các vũ trụ `Type u` chứa dữ liệu, và vũ trụ `Prop` chứa các mệnh đề. Nhân kiểm tra có một quy tắc cho `Prop` mà nó không có cho `Type u`: nếu `P : Prop` và `p q : P`, thì `p` và `q` bằng nhau theo định nghĩa. Đây là [[definitional-proof-irrelevance|tính không phân biệt chứng minh theo định nghĩa]] của F7 (@prop:lkern-proof-irrelevance). Nó là một quy tắc chứ không phải một tiên đề, nên `#print axioms` không bao giờ hiện nó.

## Một quy tắc

Đẳng thức của Lean có kiểu `Eq : α → α → Prop`. Vậy `a = b` là một mệnh đề, và quy tắc áp dụng cho các chứng minh của nó.

::: proposition prop:hlea-sets (Mỗi kiểu của Lean là một tập hợp) {lean="none: compiled in the text as eq_unique; no tie in math3-lean yet"}
Trong Lean cho `α : Sort u`, cho `a b : α`, và cho `p q : a = b`. Khi đó `p` và `q` bằng nhau theo định nghĩa, và `p = q` có chứng minh `rfl`. Vậy với đẳng thức `Eq`, mỗi kiểu của Lean là một tập hợp.
:::

::: proof
Kiểu `a = b` của `p` và `q` nằm trong `Prop`, nên tính không phân biệt chứng minh cho $p \equiv q$. Hạng thức `rfl` có kiểu `p = p`. Theo định nghĩa, kiểu này là `p = q`, nên `rfl` chứng minh `p = q`. Một kiểu là một tập hợp khi mỗi kiểu đồng nhất của nó có nhiều nhất một phần tử sai khác một đẳng thức. Ta đã chứng minh điều này với mọi kiểu `α` và mọi `a` và `b`.
:::

```lean
theorem eq_unique {α : Sort u} {a b : α} (p q : a = b) : p = q := rfl
```

Tính đơn trị cần hai chứng minh khác nhau của `Bool = Bool`, một cho phép đồng nhất và một cho phép đổi chỗ. Vậy nó sai trong Lean, như F7 đã chứng minh ở @thm:idty-not-lean. Định lý đó nêu chính xác phát biểu của nó: không có hàm `ua : (Bool ≃ Bool) → Bool = Bool` nào thỏa mãn `Equiv.cast (ua e) = e` với mọi `e`.

## Một kiểu đồng nhất của riêng bạn

Vũ trụ `Prop` có phải là thủ phạm duy nhất không? Ta có thể định nghĩa một kiểu đồng nhất thứ hai nằm trong `Type u`, nơi quy tắc đó không áp dụng.

```lean
inductive Ident {α : Type u} (a : α) : α → Type u
  | refl : Ident a a
```

Việc này không giúp được gì. Kiểu mới có nhiều nhất một phần tử với mỗi `a` và `b`, theo một lập luận không dùng tính không phân biệt chứng minh nào cho chính `Ident`.

::: proposition prop:hlea-own-identity (Một kiểu đồng nhất trong Type) {lean="none: compiled in the text as Ident.unique; no tie in math3-lean yet"}
Trong Lean cho `α : Type u`, cho `a b : α`, và cho `p q : Ident a b`. Khi đó `p = q`.
:::

::: proof
Định nghĩa $t : \mathrm{Ident}\,a\,b \to (a = b)$ bởi $t(\mathrm{refl}) := \mathrm{rfl}$, bằng nguyên lý quy nạp của `Ident`. Định nghĩa $o : (a = b) \to \mathrm{Ident}\,a\,b$ bởi $o(\mathrm{rfl}) := \mathrm{refl}$, bằng nguyên lý quy nạp của `Eq`. Khi đó $o(t(p)) = p$ với mỗi $p$, vì với $p := \mathrm{refl}$ cả hai vế đều tính ra $\mathrm{refl}$. Bây giờ $t(p)$ và $t(q)$ là các chứng minh của mệnh đề $a = b$, nên $t(p) \equiv t(q)$. Do đó $p = o(t(p)) \equiv o(t(q)) = q$.
:::

```lean
theorem Ident.toEq {α : Type u} {a b : α} : Ident a b → a = b
  | .refl => rfl

def Ident.ofEq {α : Type u} {a b : α} : a = b → Ident a b
  | rfl => .refl

theorem Ident.of_to {α : Type u} {a b : α} :
    (p : Ident a b) → Ident.ofEq p.toEq = p
  | .refl => rfl

theorem Ident.unique {α : Type u} {a b : α} (p q : Ident a b) : p = q :=
  (Ident.of_to p).symm.trans (Ident.of_to q)
```

Bước quan trọng là `Ident.ofEq`. Nó nhận một chứng minh, vốn không mang dữ liệu, và trả về dữ liệu. Lean cho phép việc này với `Eq` nhờ quy tắc [[subsingleton-elimination|phép khử đơn tử]] (@def:univ-subsingleton-elim). Một mệnh đề không có hàm tạo nào có thể được khử vào `Type`. Một mệnh đề có một hàm tạo cũng được khử như vậy, nếu mọi đối số của hàm tạo đó đều là chứng minh hoặc là chỉ số của kiểu kết quả. Cùng lập luận đó đúng với mỗi họ có một hàm tạo và một nguyên lý quy nạp giống như của `Ident`. Vậy một thư viện cho lý thuyết kiểu đồng luân bên trong Lean 3 hoặc Lean 4 cần một kiểu đồng nhất thứ hai, và cũng cần một phép kiểm tra rằng không chứng minh nào dùng phép khử này. @sec:hlea-known nêu tên hai thư viện thuộc loại này.

## Sai, tầm thường hay hữu ích

Các định lý của cuốn sách này trở thành gì khi ta đọc chúng trong Lean? Ta cố định cách đọc. Kiểu đồng nhất trở thành `Eq`, và một sự tồn tại thuần túy trở thành `∃`. Một phép $n$-chặt cụt với $n \ge 0$ trở thành chính kiểu đó, vì mỗi kiểu đã là một tập hợp. Một phép treo trở thành thương của @sec:hlea-collapse. @fig:hlea-status phân loại mười phát biểu.

::: figure fig:hlea-status {fig=f11-hlea-status width=0.95}
Mười phát biểu của cuốn sách này, được đọc trong Lean. Năm phát biểu đầu sai ở đó. Ba phát biểu tiếp theo đúng vì một lý do tầm thường. Hai phát biểu cuối đúng và hữu ích. Cột đầu tiên cho biết chương.
:::

Đây là các lý do, theo thứ tự của hình.

1. Tính đơn trị sai theo @thm:idty-not-lean.
2. Kiểu $\mathbf{2} = \mathbf{2}$ có một phần tử theo @prop:hlea-sets, chứ không có hai phần tử khác nhau.
3. Không có kiểu nào của Lean với một điểm và một vòng có vòng khác $\mathrm{refl}$, cũng theo @prop:hlea-sets.
4. Vì cùng lý do đó, các vòng tại một điểm của bất kỳ kiểu nào tạo thành một kiểu có một phần tử. Tập $\mathbb{Z}$ có nhiều phần tử hơn, nên $\Omega(S^1) \simeq \mathbb{Z}$ sai với mọi ứng viên $S^1$.
5. Lấy $G := G' := \mathbb{Z}/3$. Có một chứng minh của $G = G'$, và có hai tự đẳng cấu, $x \mapsto x$ và $x \mapsto -x$. Vậy $(G = G') \simeq (G \cong G')$ sai.
6. Cả hai vế của đẳng thức Eckmann-Hilton đều là chứng minh của cùng một mệnh đề, nên chúng bằng nhau theo quy tắc đó.
7. Trong định lý Hedberg, kết luận đúng với mọi kiểu, dù kiểu đó có đẳng thức quyết định được hay không.
8. Một kiểu $n$-liên thông $X$ với $n \ge 0$ có một phép $n$-chặt cụt co rút được. Trong Lean phép chặt cụt này chính là $X$, nên $X$ có đúng một phần tử. Theo @prop:hlea-suspension-collapse, phép treo cũng có một phần tử. Vậy ánh xạ $\sigma$ của Freudenthal là một ánh xạ giữa các kiểu có một phần tử.
9. Tính ngoại diên của hàm là định lý `funext`. Chứng minh của nó dùng các thương và tiên đề `Quot.sound` (@thm:lkern-funext), và không dùng tính đơn trị.
10. Một thớ co rút được trên $b$ là một $x$ với $f(x) = b$, cùng với một chứng minh rằng mỗi $x$ khác như vậy bằng nó. Vậy định lý của Chương 3 nói rằng $f$ có các dữ liệu này với mỗi $b$ khi và chỉ khi nó có một nghịch đảo hai phía. Điều này hữu ích: các dữ liệu đó cho hàm ngược mà không cần tiên đề nào. Từ mệnh đề `Function.Bijective f`, Lean chỉ lấy được hàm ngược nhờ `Classical.choice`.

::: pitfall pit:hlea-inconsistent (Phát biểu nào bị bác bỏ)
Đừng nói rằng Lean bác bỏ lý thuyết kiểu đồng luân. Lean bác bỏ tính đơn trị cho đẳng thức `Eq`, và cả cho `Ident`. Nó không nói gì chống lại một lý thuyết kiểu mà Lean nghiên cứu từ bên ngoài, với các kiểu của lý thuyết đó là các đối tượng của một mô hình. @sec:hlea-groupoids đi một bước theo hướng này.
:::

::: check chk:hlea-sets

1. Với `α : Type u`, `a = b` nằm trong vũ trụ nào, và `Ident a b` nằm trong vũ trụ nào?
2. Chứng minh của @prop:hlea-own-identity có cần tiên đề `Quot.sound` không?
3. Hãy đọc trong Lean phát biểu “mỗi kiểu con cho bởi một họ mệnh đề có các đường của kiểu đó”. Phát biểu đó sai, tầm thường hay hữu ích?
:::
