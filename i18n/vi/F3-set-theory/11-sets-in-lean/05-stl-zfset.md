---
title: "ZFSet, một mô hình của ZFC trong Lean"
source: content/F3-set-theory/11-sets-in-lean/05-stl-zfset.md
source_hash: "45286f64"
translator: agent
reviewed_by: ""
---

Các kiểu của Lean không phải là các tập của ZFC. Nhưng Lean có thể dựng các tập của ZFC như các đối tượng, và Mathlib làm như vậy. Kết quả là một kiểu `ZFSet`, và các phần tử của nó thỏa mãn các tiên đề của ZFC. Đó là kiểu mà các mục Lean của Chương 1, 2 và 10 đã dùng.

## Các tiền tập hợp

Một tập của ZFC được xác định bởi các phần tử của nó, mà chúng lại là các tập. Một cây mô tả một tập như vậy: gốc là tập, và các con của một nút là các phần tử của nó. Mathlib lấy điều này làm định nghĩa.

::: definition def:stl-pre-set (Tiền tập hợp)
Một **tiền tập hợp** trong vũ trụ `u` là `PSet.mk α A`, trong đó `α` là một kiểu trong `Type u` và `A : α → PSet` cho một tiền tập hợp với mỗi chỉ số. Các tiền tập hợp `A a` là các phần tử. Hai tiền tập hợp `PSet.mk α A` và `PSet.mk β B` là bằng nhau theo nghĩa ngoại diên, viết là $\approx$, khi mỗi `A a` bằng theo nghĩa ngoại diên với một `B b` nào đó, và mỗi `B b` với một `A a` nào đó.
:::

::: lean def:stl-pre-set
:::

Định nghĩa của $\approx$ là một phép đệ quy trên các cây, phép đệ quy này bị chặn dưới tốt vì các cây không có nhánh vô hạn nào đi xuống. @fig:stl-pset-tree cho thấy hai tiền tập hợp khác nhau như các cây nhưng bằng nhau theo nghĩa ngoại diên.

::: figure fig:stl-pset-tree {fig=f3-stl-pset-tree width=0.7}
Các tiền tập hợp như các cây có các con được đánh chỉ số bởi một kiểu. Bên trái, kiểu chỉ số là `Bool`, và cả hai con đều là tiền tập hợp rỗng. Bên phải, kiểu chỉ số là `Unit`, với một con. Hai cây bằng nhau theo nghĩa ngoại diên, nên chúng cho cùng một `ZFSet`, $\{\emptyset\}$.
:::

```lean
example : PSet.{0} := PSet.mk PEmpty (fun e => e.elim)
example (α : Type) (A : α → PSet.{0}) : PSet.{0} := PSet.mk α A
example (x : PSet) : PSet.mk x.Type x.Func = x := PSet.eta x
example : PSet.{0} := PSet.omega
```

Ví dụ đầu là tiền tập hợp rỗng: kiểu chỉ số `PEmpty` của nó không có phần tử nào, nên nó không có con. Ví dụ thứ ba nói rằng mỗi tiền tập hợp là `PSet.mk` của kiểu chỉ số `x.Type` và họ `x.Func` của nó. `PSet.omega` là tiền tập hợp của $\omega$, được đánh chỉ số bởi các số tự nhiên.

## Thương

Một tiền tập hợp chưa phải là một tập của ZFC, vì hai tiền tập hợp có cùng các phần tử có thể khác nhau, như trong @fig:stl-pset-tree. Kiểu `ZFSet` là thương của các tiền tập hợp theo $\approx$.

```lean
example (α β : Type) (A : α → PSet.{0}) (B : β → PSet.{0}) :
    PSet.Equiv (PSet.mk α A) (PSet.mk β B) ↔
      (∀ a, ∃ b, PSet.Equiv (A a) (B b)) ∧ (∀ b, ∃ a, PSet.Equiv (A a) (B b)) := Iff.rfl
example : Type 1 := ZFSet.{0}
example (x y : PSet) : ZFSet.mk x = ZFSet.mk y ↔ PSet.Equiv x y := ZFSet.eq

example : ZFSet.mk (PSet.mk Bool (fun _ => ∅)) = ZFSet.mk (PSet.mk Unit (fun _ => ∅)) :=
  ZFSet.sound ⟨fun _ => ⟨(), PSet.Equiv.rfl⟩, fun _ => ⟨true, PSet.Equiv.rfl⟩⟩
```

`PSet.Equiv` là quan hệ $\approx$, và ví dụ đầu là định nghĩa của nó. `ZFSet.mk` đưa một tiền tập hợp tới lớp của nó. Ví dụ cuối là @fig:stl-pset-tree trong Lean. Chứng minh cho, với mỗi con ở một bên, một con ở bên kia có cùng giá trị.

## Các tiên đề như các định lý

::: theorem thm:stl-zfset-axioms (ZFSet là một mô hình của ZFC)
Với quan hệ thuộc mà các tiền tập hợp cho, kiểu `ZFSet.{u}` thỏa mãn mỗi tiên đề của ZFC (@def:zfc-zfc). Mathlib chứng minh mỗi tiên đề như một định lý về `ZFSet`.
:::

::: proof
Ta mô tả các phép dựng; các đoạn mã bên dưới cho tên của các định lý. Tiên đề ngoại diên đúng vì `ZFSet` là một thương theo đẳng thức ngoại diên. Tập rỗng là tiền tập hợp rỗng. Cặp của $x$ và $y$ được đánh chỉ số bởi một kiểu có hai phần tử, và hợp của `PSet.mk α A` được đánh chỉ số bởi các cặp gồm một chỉ số của `A` và một chỉ số của phần tử tương ứng của nó. Tập lũy thừa của `PSet.mk α A` được đánh chỉ số bởi `Set α`: mỗi tập con của tập các chỉ số cho một tiền tập hợp. Tiên đề tách giữ lại các chỉ số mà phần tử tương ứng có tính chất. Tiên đề vô hạn đúng với `ZFSet.omega`. Với tiên đề thay thế, ảnh của một tập qua một hàm $f$ được đánh chỉ số bởi các chỉ số của tập đó. Mathlib phát biểu nó cho mỗi hàm $f$ mà nó có thể chuyển sang các tiền tập hợp, và với tiên đề chọn thì đó là mọi hàm. Tiên đề chính quy suy ra từ quy nạp trên các cây. Tiên đề chọn suy ra từ `Classical.choice`.
:::

::: lean thm:stl-zfset-axioms
:::

```lean
example (x y : ZFSet) (h : ∀ z : ZFSet, z ∈ x ↔ z ∈ y) : x = y := ZFSet.ext h
example (x : ZFSet) : x ∉ (∅ : ZFSet) := ZFSet.notMem_empty x
example (a b z : ZFSet) : z ∈ ({a, b} : ZFSet) ↔ z = a ∨ z = b := ZFSet.mem_pair
example (A y : ZFSet) : y ∈ A.sUnion ↔ ∃ z ∈ A, y ∈ z := ZFSet.mem_sUnion
example (A y : ZFSet) : y ∈ A.powerset ↔ y ⊆ A := ZFSet.mem_powerset
example (A y : ZFSet) (p : ZFSet → Prop) : y ∈ ZFSet.sep p A ↔ y ∈ A ∧ p y := ZFSet.mem_sep
```

Đây là tiên đề ngoại diên, tập rỗng, tiên đề cặp, tiên đề hợp, tiên đề tập lũy thừa và tiên đề tách, theo thứ tự của Chương 1. Chúng chính là các đoạn mã của Mục 1.8.

```lean
example : ∅ ∈ ZFSet.omega := ZFSet.omega_zero
example (n : ZFSet) (h : n ∈ ZFSet.omega) : insert n n ∈ ZFSet.omega := ZFSet.omega_succ h
example (f : ZFSet → ZFSet) [ZFSet.Definable₁ f] (x y : ZFSet) :
    y ∈ ZFSet.image f x ↔ ∃ z ∈ x, f z = y := ZFSet.mem_image
example (x : ZFSet) (h : x ≠ ∅) : ∃ y ∈ x, x ∩ y = ∅ := ZFSet.regularity x h
example (x : ZFSet) (h : ∅ ∉ x) : ZFSet.IsFunc x x.sUnion (ZFSet.choice x) :=
  ZFSet.choice_isFunc x h
```

Hai ví dụ đầu nói rằng `ZFSet.omega` là tập quy nạp (@def:zfc-inductive), đó là tiên đề vô hạn. Ví dụ thứ ba là tiên đề thay thế; thể hiện `Definable₁ f` nói rằng `f` đến từ một hàm trên các tiền tập hợp. Ví dụ thứ tư là tiên đề chính quy, và ví dụ thứ năm là tiên đề chọn: nếu không phần tử nào của $x$ rỗng, thì `ZFSet.choice x` là một hàm từ $x$ tới $\bigcup x$ chọn một phần tử của mỗi phần tử.

## Các lớp và các số thứ tự

```lean
example : ZFClass.{0} = Set ZFSet.{0} := rfl
open ZFClass in
example : (Set.univ : ZFClass.{0}) ᶜ∉ Set.univ := ZFClass.univ_notCMem_univ
example (o : Ordinal) : o.toZFSet.IsOrdinal := ZFSet.isOrdinal_toZFSet o
example (a b : Ordinal) : a.toZFSet ∈ b.toZFSet ↔ a < b := Ordinal.toZFSet_mem_toZFSet_iff
```

Một lớp của ZFC là một tập hợp các tập được cho bởi một công thức (@def:zfc-class). Mathlib lấy tất cả chúng: `ZFClass` là `Set ZFSet`. Một lớp là một phần tử của một lớp, viết là `A ᶜ∈ B`, khi `A` là lớp các phần tử của một tập thuộc `B`. Ví dụ thứ hai nói rằng lớp của mọi tập không phải là phần tử của chính nó. Ánh xạ `Ordinal.toZFSet` đưa mỗi số thứ tự của Mục 11.3 tới tập von Neumann của nó trong `ZFSet`. Hai ví dụ cuối nói rằng kết quả là một số thứ tự theo nghĩa của Chương 3, và rằng ánh xạ biến thứ tự của các số thứ tự thành quan hệ thuộc. Vậy hai định nghĩa của số thứ tự là khớp nhau.

::: check chk:stl-zfset
1. Vẽ hai tiền tập hợp, dưới dạng cây, cho `ZFSet` $\{\emptyset, \{\emptyset\}\}$.
2. Vì sao `ZFSet` là một thương mà không phải chính kiểu các tiền tập hợp?
3. `ZFSet.regularity` cho tiên đề nào của ZFC?
:::
