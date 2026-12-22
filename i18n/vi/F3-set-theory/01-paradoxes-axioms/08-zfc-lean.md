---
title: Các tiên đề trong Lean
source: content/F3-set-theory/01-paradoxes-axioms/08-zfc-lean.md
source_hash: "91a46f93"
translator: agent
reviewed_by: ""
---

Mathlib có một kiểu `ZFSet` mà các phần tử của nó hành xử như các tập của ZFC. Mục này trình bày các tiên đề của chương như các sự kiện về `ZFSet`. Như trong F1, Mục 10.9, bạn có thể đọc nó mà không chạy Lean, và phần văn giải thích từng dòng. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

## Kiểu ZFSet

Trong Lean mỗi đối tượng có một kiểu, và một tập theo nghĩa `Set α` là một tập các đối tượng của một kiểu `α`. Một tập như vậy không thể chứa chính nó, vì các phần tử của nó và bản thân tập có kiểu khác nhau. Đây là lối thoát của Russell ở Mục 1.1. Để nghiên cứu các tập của Zermelo, Mathlib dựng một kiểu `ZFSet` mà các đối tượng của nó là các tập gồm các đối tượng cùng kiểu, với một quan hệ thuộc `x ∈ y` giữa chúng. Chương 11 chỉ ra cách `ZFSet` được dựng từ cây. Ở đây ta chỉ dùng các tiên đề của nó, mà Mathlib chứng minh như các định lý.

```lean
example (x y : ZFSet) (h : ∀ z : ZFSet, z ∈ x ↔ z ∈ y) : x = y :=
  ZFSet.ext h

example (x : ZFSet) : x ∉ (∅ : ZFSet) :=
  ZFSet.notMem_empty x
```

Đoạn mã đầu là tiên đề ngoại diên: từ giả thiết `h`, nói rằng `x` và `y` có cùng các phần tử, định lý `ZFSet.ext` cho `x = y`. Đoạn thứ hai nói rằng tập rỗng `∅` của `ZFSet` không có phần tử nào. Từ `example` phát biểu một sự kiện và chứng minh nó mà không đặt tên, và hạng thức sau `:=` là chứng minh.

## Các tiên đề tạo ra tập

```lean
example (a b z : ZFSet) : z ∈ ({a, b} : ZFSet) ↔ z = a ∨ z = b :=
  ZFSet.mem_pair

example (A y : ZFSet) : y ∈ A.sUnion ↔ ∃ z ∈ A, y ∈ z :=
  ZFSet.mem_sUnion

example (A y : ZFSet) : y ∈ A.powerset ↔ y ⊆ A :=
  ZFSet.mem_powerset

example (A y : ZFSet) (p : ZFSet → Prop) : y ∈ ZFSet.sep p A ↔ y ∈ A ∧ p y :=
  ZFSet.mem_sep
```

Mỗi dòng có dạng “$y$ thuộc tập mới khi và chỉ khi một điều kiện đúng”, đó là dạng mạnh của một tiên đề của Mục 1.3 và 1.4. Cặp `{a, b}` có các phần tử `a` và `b`. Hợp `A.sUnion`, viết là $\bigcup A$ trong văn bản, có các phần tử của các phần tử của `A`. Tập lũy thừa `A.powerset` có các tập con của `A`. Tập `ZFSet.sep p A` là $\{y \in A : p(y)\}$. Ở đây `p` là một tính chất bất kỳ của tập, có kiểu `ZFSet → Prop`, chứ không chỉ là một công thức của Mục 1.2. Lean có thể lượng từ hóa trên các tính chất, nên một định lý `ZFSet.mem_sep` thay cho cả sơ đồ tách.

Tiên đề thay thế có cùng dạng. Với một hàm `f` từ tập tới tập, `ZFSet.image f A` là tập $f[A]$, và `ZFSet.mem_image` nói rằng `y ∈ ZFSet.image f A` khi và chỉ khi `f z = y` với một `z ∈ A` nào đó. Mathlib đòi hỏi `f` khả định nghĩa, theo nghĩa của một thể hiện lớp `ZFSet.Definable₁ f`. Với các hàm của cuốn sách này Lean tự tìm ra thể hiện này, như trong `ZFSet.image (fun x => ({x} : ZFSet)) A`.

## Tiên đề vô hạn và tiên đề chính quy

```lean
example : (∅ : ZFSet) ∈ ZFSet.omega :=
  ZFSet.omega_zero

example (n : ZFSet) (h : n ∈ ZFSet.omega) : insert n n ∈ ZFSet.omega :=
  ZFSet.omega_succ h

example (x : ZFSet) (h : x ≠ ∅) : ∃ y ∈ x, x ∩ y = ∅ :=
  ZFSet.regularity x h

example (x : ZFSet) : x ∉ x :=
  ZFSet.mem_irrefl x
```

Tập `ZFSet.omega` là $\omega$. Hai dòng đầu nói rằng nó là tập quy nạp: nó chứa `∅`, và cùng với mỗi `n` nó chứa `insert n n`, tức là $n \cup \{n\} = S(n)$. Dòng thứ ba là tiên đề chính quy dưới dạng của @def:zfc-foundation: mỗi `x` khác rỗng có một phần tử `y` với $x \cap y = \emptyset$. Dòng cuối là phần 1 của @thm:zfc-no-self-member.

## Lập luận của Russell

Chứng minh nghịch lý Russell ở Mục 1.1 chỉ dùng logic của một quan hệ. Vậy ta có thể phát biểu nó cho một quan hệ `mem` bất kỳ trên một kiểu `α` bất kỳ, và chứng minh nó bằng hai trường hợp.

```lean
theorem no_russell_set {α : Type} (mem : α → α → Prop) :
    ¬ ∃ r, ∀ x, mem x r ↔ ¬ mem x x := by
  rintro ⟨r, hr⟩
  by_cases hrr : mem r r
  · exact (hr r).mp hrr hrr
  · exact hrr ((hr r).mpr hrr)

theorem no_universal_set (U : ZFSet) : ∃ x, x ∉ U := by
  let r := ZFSet.sep (fun x => x ∉ x) U
  refine ⟨r, fun hU => ?_⟩
  by_cases h : r ∈ r
  · exact (ZFSet.mem_sep.mp h).2 h
  · exact h (ZFSet.mem_sep.mpr ⟨hU, h⟩)
```

Trong `no_russell_set`, dòng `rintro ⟨r, hr⟩` lấy một `r` và sự kiện `hr`, nói rằng `mem x r` khi và chỉ khi không `mem x x`, với mỗi `x`. Hai trường hợp là hai trường hợp của @fig:zfc-russell. Nếu `mem r r`, thì `(hr r).mp` biến nó thành `¬ mem r r`, và áp dụng cho `hrr` cho một mâu thuẫn. Nếu không, thì `(hr r).mpr` cho `mem r r`.

Định lý `no_universal_set` là @thm:zfc-no-universal-set. Tập `r` là $\{x \in U : x \notin x\}$, và mục tiêu sau `refine` là suy ra một mâu thuẫn từ `hU : r ∈ U`. Nếu `r ∈ r`, thì `ZFSet.mem_sep` nói rằng `r ∉ r`. Nếu `r ∉ r`, thì `r` thuộc `U` và thỏa $x \notin x$, nên `ZFSet.mem_sep` đặt nó vào `r`. Mathlib cũng có các lớp, dưới dạng kiểu `ZFClass`, và nó chứng minh rằng lớp của mọi tập không là phần tử của chính nó trong `ZFClass.univ_notCMem_univ`.

::: check chk:zfc-lean
1. Định lý nào của mục này là sơ đồ tách, và vì sao một định lý là đủ trong Lean?
2. Trong `ZFSet.omega_succ`, `insert n n` đại diện cho gì trong ký hiệu của Mục 1.5?
3. Trong `no_universal_set`, trường hợp thứ hai dùng giả thiết nào để chỉ ra `r ∈ r`?
:::
