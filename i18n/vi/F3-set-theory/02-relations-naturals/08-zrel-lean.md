---
title: Cặp, hàm và omega trong Lean
source: content/F3-set-theory/02-relations-naturals/08-zrel-lean.md
source_hash: "828c985b"
translator: agent
reviewed_by: ""
---

Mục 1.8 đã trình bày các tiên đề như các định lý về kiểu `ZFSet` của Mathlib. Mục này trình bày ở đó các phép dựng của chương này: cặp Kuratowski, tích, tập các hàm, và các số tự nhiên như các số thứ tự von Neumann. Như trước, bạn có thể đọc mục này mà không chạy Lean. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

## Cặp và tích

```lean
example (a b : ZFSet) : ZFSet.pair a b = {{a}, {a, b}} :=
  rfl

example (a b c d : ZFSet) : ZFSet.pair a b = ZFSet.pair c d ↔ a = c ∧ b = d :=
  ZFSet.pair_inj

example (A B z : ZFSet) : z ∈ ZFSet.prod A B ↔ ∃ a ∈ A, ∃ b ∈ B, z = ZFSet.pair a b :=
  ZFSet.mem_prod

example (A B : ZFSet) :
    ZFSet.prod A B = ZFSet.pairSep (fun _ _ => True) A B :=
  rfl
```

Dòng đầu tiên nói rằng cặp của Mathlib là cặp Kuratowski của @def:zrel-kuratowski-pair. Chứng minh `rfl` nghĩa là hai vế bằng nhau theo định nghĩa, không có gì phải chứng minh. Dòng thứ hai là @thm:zrel-pair, và dòng thứ ba nói rằng các phần tử của `ZFSet.prod A B` là các cặp có tọa độ thứ nhất trong `A` và tọa độ thứ hai trong `B`, như trong @def:zrel-product.

Dòng cuối cho thấy cách Mathlib dựng tích. Tập `ZFSet.pairSep p A B` là $\{(a, b) : a \in A, b \in B, p(a, b)\}$, và Mathlib định nghĩa nó bằng tiên đề tách từ `ZFSet.powerset (ZFSet.powerset (A ∪ B))`, tức là $\mathcal{P}(\mathcal{P}(A \cup B))$. Đây là chứng minh của @prop:zrel-product-set. Tích là trường hợp mà tính chất `p` luôn đúng.

## Hàm

```lean
example (A B f : ZFSet) :
    f ∈ ZFSet.funs A B ↔ f ⊆ ZFSet.prod A B ∧ ∀ z ∈ A, ∃! w, ZFSet.pair z w ∈ f :=
  ZFSet.mem_funs

example (A B : ZFSet) : ZFSet.funs A B = ZFSet.sep (ZFSet.IsFunc A B) (ZFSet.powerset (ZFSet.prod A B)) :=
  rfl

example (B : ZFSet) : (∅ : ZFSet) ∈ ZFSet.funs ∅ B := by
  rw [ZFSet.mem_funs]
  constructor
  · intro z hz
    exact absurd hz (ZFSet.notMem_empty z)
  · intro z hz
    exact absurd hz (ZFSet.notMem_empty z)
```

Tập `ZFSet.funs A B` là $B^A$. Đoạn mã thứ nhất nói rằng các phần tử của nó là các tập con `f` của $A \times B$ trong đó mỗi `z ∈ A` có đúng một `w` với $(z, w) \in f$. Đây là @def:zrel-function, với tập xác định và tập đích được nêu tên. Tính chất này là `ZFSet.IsFunc A B f`, và dòng thứ hai cho thấy `ZFSet.funs A B` được cắt ra từ $\mathcal{P}(A \times B)$ bằng tiên đề tách với tính chất đó, như trong chứng minh của @prop:zrel-functions-set.

Đoạn mã thứ ba là phần 2 của @ex:zrel-small-exponents: tập rỗng là một hàm từ $\emptyset$ vào $B$. Chứng minh là một chứng minh tactic ngắn. Tactic `rw` thay quan hệ thuộc bằng tính chất `IsFunc`, và `constructor` tách nó thành hai phần. Mỗi phần là một mệnh đề về các phần tử `z` của $\emptyset$, và `ZFSet.notMem_empty z` nói rằng không có phần tử nào như vậy.

## Các số tự nhiên

Mathlib có một kiểu `Ordinal` các số thứ tự, mà Chương 3 nghiên cứu, và một ánh xạ `Ordinal.toZFSet` gửi mỗi số thứ tự tới tập von Neumann của nó. Trên các số tự nhiên, nó cho các tập của Mục 2.4.

```lean
example : Ordinal.toZFSet 0 = ∅ :=
  Ordinal.toZFSet_zero

example : Ordinal.toZFSet 1 = {∅} := by
  rw [show (1 : Ordinal) = 0 + 1 by simp, Ordinal.toZFSet_add_one, Ordinal.toZFSet_zero]
  rfl

example (o : Ordinal) : Ordinal.toZFSet (o + 1) = insert o.toZFSet o.toZFSet :=
  Ordinal.toZFSet_add_one o

example (a b : Ordinal) : a.toZFSet ∈ b.toZFSet ↔ a < b :=
  Ordinal.toZFSet_mem_toZFSet_iff

example : ZFSet.IsOrdinal (Ordinal.toZFSet 3) :=
  ZFSet.isOrdinal_toZFSet 3

example : (Ordinal.toZFSet 3).IsTransitive :=
  (ZFSet.isOrdinal_toZFSet 3).isTransitive
```

Ba dòng đầu là định nghĩa của các số tự nhiên: $0 = \emptyset$, $1 = \{\emptyset\}$, và tập của $o + 1$ là `insert o o`, tức là $o \cup \{o\} = S(o)$. Chứng minh cho $1$ viết lại $1$ thành $0 + 1$ rồi dùng hai dòng trước nó. Dòng thứ tư là phần 1 của @prop:zrel-order-membership, cho mọi số thứ tự: $a < b$ khi và chỉ khi tập của $a$ là một phần tử của tập của $b$.

Hai dòng cuối nói rằng tập $3 = \{0, 1, 2\}$ là một số thứ tự theo nghĩa `ZFSet.IsOrdinal` của Mathlib, và vì vậy nó bắc cầu, như @prop:zrel-nat-transitive nói. Chương 3 định nghĩa số thứ tự, và mục Lean của chương đó trình bày đầy đủ `ZFSet.IsOrdinal`. Tập `ZFSet.omega` của Mục 1.8 là $\omega$, tập các số tự nhiên này.

::: check chk:zrel-lean
1. Hãy viết phát biểu Lean rằng $(a, b) \in A \times B$ khi và chỉ khi $a \in A$ và $b \in B$. Mathlib chứng minh nó dưới tên `ZFSet.pair_mem_prod`.
2. Ngoài tiên đề tập lũy thừa, định nghĩa của `ZFSet.funs` dùng tiên đề nào của Chương 1?
3. `Ordinal.toZFSet 2` bằng gì, khi viết bằng `∅` và dấu ngoặc nhọn?
:::
