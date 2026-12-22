---
title: Kiểu và tập hợp
source: content/F3-set-theory/11-sets-in-lean/01-stl-types-sets.md
source_hash: "2988c662"
translator: agent
reviewed_by: ""
---

Trong ZFC, mọi thứ đều là tập, và mỗi hai tập $x$ và $y$ cho một phát biểu $x \in y$. Lean làm việc theo cách khác. Mỗi hạng thức có một kiểu, và một phát biểu về một hạng thức phải khớp với kiểu của nó. Số `3 : ℕ` và số thực `π : ℝ` là các hạng thức thuộc các kiểu khác nhau, và `3 ∈ π` hoàn toàn không phải là một phát biểu. Vậy một kiểu không phải là một tập của ZFC. Nó gần với một loại đối tượng hơn, như “số tự nhiên” hay “số thực” trong toán học hằng ngày.

## Tập hợp như các vị từ

Lean vẫn cần các tập số tự nhiên, các tập số thực, v.v. Mathlib định nghĩa `Set α`, với một kiểu `α`, là một cấu trúc có một trường: một vị từ trên `α`, tức là một hàm từ `α` tới `Prop`, kiểu của các phát biểu. Hàm dựng `Set.ofPred` tạo một tập từ một vị từ `p`, và `x ∈ A` là phát biểu mà vị từ của `A` cho tại `x`. @fig:stl-set-as-predicate cho thấy tập các số chẵn như một hàm như vậy.

::: figure fig:stl-set-as-predicate {fig=f3-stl-set-as-predicate width=0.6}
Một tập con của $\mathbb{N}$ như một hàm tới `Prop`. Tập các số chẵn đưa $n$ tới phát biểu `n % 2 = 0`. Các phần tử, tô màu, là các số có phát biểu đúng.
:::

```lean
example (p : ℕ → Prop) (n : ℕ) : n ∈ Set.ofPred p ↔ p n := Iff.rfl

def evens : Set ℕ := {n | n % 2 = 0}

example : 4 ∈ evens := show 4 % 2 = 0 from rfl

example : 3 ∉ evens := by simp [evens]
```

Dòng đầu nói rằng các phần tử của `Set.ofPred p` là các `n` với `p n`; chứng minh `Iff.rfl` yêu cầu Lean khai triển các định nghĩa. Ký hiệu tập hợp `{n | n % 2 = 0}` là `Set.ofPred` của vị từ đưa `n` tới `n % 2 = 0`. Vậy `4 ∈ evens` là phát biểu `4 % 2 = 0`, và `rfl` chứng minh nó bằng tính toán. Với `3 ∉ evens`, tactic `simp` khai triển `evens` và tính `3 % 2`.

## Các phép toán

Các phép toán trên tập hợp là các phép toán trên phát biểu, mỗi lần tại một điểm.

```lean
variable {α : Type} (A B C : Set α) (x : α)

example : x ∈ A ∩ B ↔ x ∈ A ∧ x ∈ B := Iff.rfl
example : x ∈ A ∪ B ↔ x ∈ A ∨ x ∈ B := Iff.rfl
example : x ∈ A \ B ↔ x ∈ A ∧ x ∉ B := Iff.rfl
example : x ∈ Aᶜ ↔ x ∉ A := Iff.rfl
example : A ⊆ B ↔ ∀ y, y ∈ A → y ∈ B := Iff.rfl
```

Mỗi chứng minh là `Iff.rfl`: hai vế bằng nhau theo định nghĩa. Giao là “và”, hợp là “hoặc”, hiệu là “và không”, và phần bù `Aᶜ` là “không”. Phần bù có nghĩa ở đây, khác với trong ZFC, vì một tập có kiểu `Set α` nằm bên trong kiểu cố định `α`.

## Tiên đề ngoại diên và tập lũy thừa

```lean
example (h : ∀ y, y ∈ A ↔ y ∈ B) : A = B := Set.ext h
example : A ∈ 𝒫 B ↔ A ⊆ B := Set.mem_powerset_iff A B
example : A ∩ (B ∪ C) = A ∩ B ∪ A ∩ C := Set.inter_union_distrib_left A B C
```

Ví dụ đầu là tiên đề ngoại diên (@def:zfc-extensionality) cho `Set α`. Trong Lean nó là một định lý, `Set.ext`, suy ra từ hai tiên đề của Lean: các hàm có giá trị bằng nhau thì bằng nhau, và các phát biểu tương đương thì bằng nhau. Tập lũy thừa `𝒫 B` có kiểu `Set (Set α)`. Ví dụ cuối là một luật phân phối, mà Mathlib chứng minh một lần cho mọi kiểu.

## Quan hệ thuộc có kiểu

```lean
example : evens ∈ ({evens, Set.univ} : Set (Set ℕ)) := Or.inl rfl
example (s : Set ℕ) : s ∈ (Set.univ : Set (Set ℕ)) := trivial
```

Một tập các tập số tự nhiên có kiểu `Set (Set ℕ)`, và các phần tử của nó là các tập số tự nhiên. Các kiểu giữ các tầng tách biệt nhau. Một tập có kiểu `Set ℕ` chứa các số, và không bao giờ chứa một tập số, nên một câu hỏi như “có phải $3 \in 3$?” không thể nảy sinh. F1, Chương 12 đã chứng minh các sự kiện về `Set α` bằng `intro`, `exact` và `ext`; mục này giải thích các tập đó là gì. Cái giá phải trả là tập phổ dụng `Set.univ : Set α` tồn tại với mỗi kiểu `α`, trong khi ZFC không có tập của mọi tập (@thm:zfc-no-universal-set). Hai sự kiện này không mâu thuẫn: `Set.univ` chỉ chứa các hạng thức của `α`.

::: check chk:stl-types-sets
1. Kiểu của `{n | n % 3 = 0}` là gì, và theo định nghĩa phát biểu `6 ∈ {n | n % 3 = 0}` là gì?
2. Vì sao Lean có thể tạo phần bù `Aᶜ` của một tập, trong khi ZFC không có phần bù của một tập?
3. Bạn có thể viết `evens ∈ evens` trong Lean không? Hãy giải thích.
:::
