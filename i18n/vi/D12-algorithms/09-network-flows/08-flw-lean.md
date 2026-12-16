---
title: "Luồng trong Lean"
source: content/D12-algorithms/09-network-flows/08-flw-lean.md
source_hash: "90f5342f"
translator: agent
reviewed_by: ""
---

## Mạng trên Fin n {#sec:flw-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Tại thời điểm viết sách, Mathlib chưa có luồng trên mạng. Một mạng trên `Fin n` có các khả năng thông qua và luồng là các hàm trên các cặp đỉnh. Đoạn mã dùng các giá trị nguyên, phù hợp với các mạng của @thm:flw-integrality. Các tổng là `Finset.sum`, viết là `∑ u ∈ S, ...`, và `Sᶜ` là phần bù của một tập hữu hạn `S` trong `Fin n`.

```lean
open Finset

structure Network (n : ℕ) where
  cap : Fin n → Fin n → ℤ
  s : Fin n
  t : Fin n

def IsFlow {n : ℕ} (N : Network n) (f : Fin n → Fin n → ℤ) : Prop :=
  (∀ u v, 0 ≤ f u v ∧ f u v ≤ N.cap u v) ∧
    ∀ v, v ≠ N.s → v ≠ N.t → ∑ u, f u v = ∑ w, f v w

def value {n : ℕ} (N : Network n) (f : Fin n → Fin n → ℤ) : ℤ :=
  ∑ v, (f N.s v - f v N.s)

def netFlow {n : ℕ} (f : Fin n → Fin n → ℤ) (S : Finset (Fin n)) : ℤ :=
  ∑ u ∈ S, ∑ v ∈ Sᶜ, (f u v - f v u)

def capacity {n : ℕ} (N : Network n) (S : Finset (Fin n)) : ℤ :=
  ∑ u ∈ S, ∑ v ∈ Sᶜ, N.cap u v
```

`IsFlow` là @def:flw-flow, với điều kiện khả năng thông qua và điều kiện bảo toàn, và `value` là $|f|$. Với một tập `S`, `netFlow f S` là $f(S, T) - f(T, S)$ với $T = S^c$, và `capacity N S` là $c(S, T)$ của @def:flw-cut.

## Luồng ròng qua một lát cắt

Chứng minh của @lem:flw-cut-flow có hai bước. Tổng trên $S \times S$ triệt tiêu, và tổng trên $S \times V$ tách thành phần trên $S$ và phần trên $T$. Đoạn mã chứng minh cả hai bước với mọi hàm `f`.

```lean
theorem inside_zero {n : ℕ} (f : Fin n → Fin n → ℤ) (S : Finset (Fin n)) :
    ∑ u ∈ S, ∑ v ∈ S, (f u v - f v u) = 0 := by
  simp only [Finset.sum_sub_distrib]
  rw [Finset.sum_comm]
  exact sub_self _

theorem out_minus_in {n : ℕ} (f : Fin n → Fin n → ℤ) (S : Finset (Fin n)) :
    ∑ u ∈ S, ∑ v, (f u v - f v u) = netFlow f S := by
  have h : ∀ u, ∑ v, (f u v - f v u) =
      ∑ v ∈ S, (f u v - f v u) + ∑ v ∈ Sᶜ, (f u v - f v u) :=
    fun u => (Finset.sum_add_sum_compl S _).symm
  rw [Finset.sum_congr rfl (fun u _ => h u), Finset.sum_add_distrib, inside_zero, zero_add]
  rfl

def ex : Network 4 :=
  { cap := fun u v => match u.val, v.val with
      | 0, 1 => 3 | 0, 2 => 2 | 1, 2 => 1 | 1, 3 => 2 | 2, 3 => 3 | _, _ => 0
    s := 0, t := 3 }

def exFlow : Fin 4 → Fin 4 → ℤ := fun u v => match u.val, v.val with
  | 0, 1 => 3 | 0, 2 => 2 | 1, 2 => 1 | 1, 3 => 2 | 2, 3 => 3 | _, _ => 0

#eval (value ex exFlow, netFlow exFlow {0}, netFlow exFlow {0, 1}, netFlow exFlow {0, 2},
  capacity ex {0}, capacity ex {0, 1}, capacity ex {0, 2})
-- (5, 5, 5, 5, 5, 5, 6)

example : IsFlow ex exFlow := by
  refine ⟨fun u v => ?_, fun v hs ht => ?_⟩
  · fin_cases u <;> fin_cases v <;> decide
  · fin_cases v <;> simp_all [ex, exFlow, Fin.sum_univ_four]
```

Trong `inside_zero`, bổ đề `Finset.sum_sub_distrib` tách tổng các hiệu thành hiệu của hai tổng kép. Bổ đề `Finset.sum_comm` đổi thứ tự lấy tổng trong tổng thứ nhất, và khi đó hai tổng bằng nhau. Trong `out_minus_in`, `Finset.sum_add_sum_compl` tách mỗi tổng bên trong trên `Fin n` thành phần trên `S` và phần trên `Sᶜ`, và `Finset.sum_add_distrib` gom các phần lại. Cùng với điều kiện bảo toàn, vế trái của `out_minus_in` là $|f|$, và điều này cho @lem:flw-cut-flow.

Mạng `ex` có các đỉnh $0, 1, 2, 3$, đỉnh phát 0 và đỉnh thu 3, và năm cung. Luồng `exFlow` làm đầy mỗi cung và có giá trị 5. Lệnh `#eval` cho thấy luồng ròng 5 qua ba lát cắt, như bổ đề nói. Các khả năng thông qua là 5, 5 và 6, nên hai lát cắt đầu là lát cắt cực tiểu và luồng là cực đại theo @prop:flw-weak-duality. `example` cuối cùng chứng minh rằng `exFlow` là một luồng, bằng `fin_cases` trên mọi cặp và `decide`. Các định nghĩa và hai định lý là mới. @thm:flw-max-flow-min-cut và @thm:flw-integrality chưa có trong Mathlib tại thời điểm viết sách, và ta không chứng minh chúng ở đây.

## Định lý Hall trong Mathlib

Mathlib chứng minh định lý Hall ở hai dạng. Dạng thứ nhất dành cho một họ các tập hữu hạn `t : ι → Finset α`. Điều kiện `#s ≤ #(s.biUnion t)` nói rằng mỗi họ con `s` phủ ít nhất `#s` phần tử, và một hàm đơn ánh `f` với `f x ∈ t x` là một hệ đại diện phân biệt. Dạng thứ hai dành cho một `SimpleGraph` hai phía và cho một cặp ghép hoàn hảo.

```lean
example {ι α : Type*} [DecidableEq α] (t : ι → Finset α) :
    (∀ s : Finset ι, #s ≤ #(s.biUnion t)) ↔
      ∃ f : ι → α, Function.Injective f ∧ ∀ x, f x ∈ t x :=
  Finset.all_card_le_biUnion_card_iff_exists_injective t

example {V : Type*} {G : SimpleGraph V} [G.LocallyFinite] {p₁ p₂ : Set V}
    (h₁ : G.IsBipartiteWith p₁ p₂) (h₂ : ∀ s : Set V, s.ncard ≤ (⋃ x ∈ s, G.neighborSet x).ncard) :
    ∃ M : G.Subgraph, M.IsPerfectMatching :=
  SimpleGraph.exists_isPerfectMatching_of_forall_ncard_le h₁ h₂
```

Ví dụ thứ nhất là @prop:flw-hall với $U = \iota$, $W = \alpha$ và $N(\{x\}) =$ `t x`. Mathlib chứng minh nó bằng quy nạp theo kích thước của họ, không bằng luồng. Trong ví dụ thứ hai, điều kiện đòi hỏi $|N(X)| \ge |X|$ với mọi tập đỉnh $X$, ở cả hai phía, và kết luận là một cặp ghép hoàn hảo.
