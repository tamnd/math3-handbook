---
title: "Matroid trong Lean"
source: content/D12-algorithms/07-greedy/07-grd-lean.md
source_hash: "477b1a6e"
translator: agent
reviewed_by: ""
---

## Các tiên đề trong Mathlib {#sec:grd-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Mathlib có một cấu trúc `Matroid α` trên một kiểu `α`. Nó có một tập nền `M.E : Set α` và một vị từ `M.Indep : Set α → Prop`, và `M.IsBase B` cho biết `B` là một cơ sở. Tập nền có thể vô hạn, nên Mathlib phát biểu tiên đề trao đổi bằng `Set.encard`, kích thước của một tập như một số trong $\mathbb{N} \cup \{\infty\}$. Đoạn mã phát biểu các sự kiện của @def:grd-matroid và @def:grd-matroid-base, và mỗi chứng minh là một bổ đề của Mathlib.

```lean
example {α : Type*} (M : Matroid α) : M.Indep ∅ :=
  M.empty_indep

example {α : Type*} (M : Matroid α) {I J : Set α} (hJ : M.Indep J) (hIJ : I ⊆ J) :
    M.Indep I :=
  hJ.subset hIJ

example {α : Type*} (M : Matroid α) {I J : Set α} (hI : M.Indep I) (hJ : M.Indep J)
    (h : I.encard < J.encard) : ∃ e ∈ J \ I, M.Indep (insert e I) :=
  hI.exists_insert_of_encard_lt hJ h

example {α : Type*} (M : Matroid α) {I : Set α} (hI : M.Indep I) :
    ∃ B, M.IsBase B ∧ I ⊆ B :=
  hI.exists_isBase_superset

example {α : Type*} (M : Matroid α) {B₁ B₂ : Set α} (h₁ : M.IsBase B₁) (h₂ : M.IsBase B₂) :
    B₁.encard = B₂.encard :=
  h₁.encard_eq_encard_of_isBase h₂
```

Ba ví dụ đầu là ba tính chất của @def:grd-matroid. Bổ đề `Matroid.Indep.exists_insert_of_encard_lt` là tiên đề trao đổi. Ví dụ thứ tư nói rằng mỗi tập độc lập nằm trong một cơ sở, và ví dụ thứ năm nói rằng mọi cơ sở có cùng kích thước. Mathlib không định nghĩa một matroid bằng ba tính chất này. Với một tập nền vô hạn, chúng không đủ, và `Matroid` còn đòi một tiên đề về các tập độc lập tối đại.

## Một matroid từ các tập độc lập của nó

Với một matroid hữu hạn, ba tính chất là đủ. Hàm `IndepMatroid.ofFinset` dựng một matroid từ một vị từ trên các tập hữu hạn và các chứng minh của ba tính chất, và `.matroid` biến kết quả thành một `Matroid`. Đoạn mã dựng matroid đều $U_{k,n}$ trên `Fin n`.

```lean
def uniform (k n : ℕ) : IndepMatroid (Fin n) :=
  IndepMatroid.ofFinset Set.univ (fun I => I.card ≤ k)
    (by simp)
    (fun _ _ hJ hIJ => (Finset.card_le_card hIJ).trans hJ)
    (fun I J _ hJ hlt => by
      obtain ⟨e, heJ, heI⟩ := Finset.exists_mem_notMem_of_card_lt_card hlt
      exact ⟨e, heJ, heI, by rw [Finset.card_insert_of_notMem heI]; omega⟩)
    (fun _ _ => Set.subset_univ _)

theorem uniform_indep {k n : ℕ} (I : Finset (Fin n)) : (uniform k n).Indep I ↔ I.card ≤ k :=
  IndepMatroid.ofFinset_indep _ _ _ _ _ _

example : (uniform 2 5).Indep (({1, 3} : Finset (Fin 5)) : Set (Fin 5)) :=
  (uniform_indep _).2 (by decide)

example : ¬ (uniform 2 5).Indep (({0, 1, 3} : Finset (Fin 5)) : Set (Fin 5)) := by
  rw [uniform_indep]; decide

#check (uniform 2 5).matroid
-- (uniform 2 5).matroid : Matroid (Fin 5)
```

Chứng minh tiên đề trao đổi là lập luận của @sec:grd-matroids. Nếu $|I| < |J|$, bổ đề `Finset.exists_mem_notMem_of_card_lt_card` cho một phần tử $e \in J \setminus I$. Khi đó $|I \cup \{e\}| = |I| + 1 \le |J| \le k$, và `omega` hoàn tất phép đếm. Tập $\{1, 3\}$ là cơ sở mà thuật toán tham lam tìm được cho $U_{2,5}$ với các trọng số $3, 9, 1, 7, 5$. Định nghĩa `uniform` và định lý `uniform_indep` là mới, vì Mathlib chưa có matroid đều vào thời điểm viết.

## Rừng và một lịch tham lam

Mathlib có cây và đồ thị không chu trình cho một `SimpleGraph`, nhưng vào thời điểm viết chưa có matroid đồ thị. Ví dụ đầu tiên dưới đây là phép đếm số cạnh của một cây từ D1. Hàm `schedule` là @alg:grd-interval-scheduling. Nó sắp xếp các khoảng theo thời điểm kết thúc bằng `List.mergeSort`, và một phép gấp (fold) giữ mỗi khoảng bắt đầu tại hoặc sau thời điểm kết thúc cuối cùng.

```lean
example {V : Type*} [Fintype V] (G : SimpleGraph V) [Fintype G.edgeSet] (h : G.IsTree) :
    G.edgeFinset.card + 1 = Fintype.card V :=
  h.card_edgeFinset

example {V : Type*} : (⊥ : SimpleGraph V).IsAcyclic :=
  SimpleGraph.isAcyclic_bot

def schedule (iv : List (ℕ × ℕ)) : List (ℕ × ℕ) :=
  ((iv.mergeSort (fun a b => a.2 ≤ b.2)).foldl
    (fun acc x => if acc.2 ≤ x.1 then (acc.1 ++ [x], x.2) else acc) ([], 0)).1

#eval schedule [(0, 4), (1, 3), (2, 7), (3, 5), (4, 8), (5, 7), (6, 10), (8, 11), (9, 13),
  (11, 14), (12, 17), (14, 16)]
-- [(1, 3), (3, 5), (5, 7), (8, 11), (11, 14), (14, 16)]
```

`SimpleGraph.IsAcyclic` nói rằng đồ thị không có chu trình, nên tập cạnh của nó độc lập trong matroid đồ thị. Đồ thị rỗng `⊥` không có chu trình, cũng như tập rỗng là độc lập. Trên mười hai khoảng của @fig:grd-opening, `schedule` trả về sáu khoảng của hình. Hàm này là mới, và đây là một phép tính, không phải một chứng minh. Tính tối ưu của tham lam, @thm:grd-interval-scheduling, @thm:grd-huffman và @thm:grd-rado-edmonds không được phát biểu trong Lean ở đây.
