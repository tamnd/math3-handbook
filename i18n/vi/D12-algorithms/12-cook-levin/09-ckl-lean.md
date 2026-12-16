---
title: "Tính thỏa được và tô màu trong Lean"
source: content/D12-algorithms/12-cook-levin/09-ckl-lean.md
source_hash: "f3e33849"
translator: agent
reviewed_by: ""
---

## Công thức trong Lean {#sec:ckl-lean-link link=F4}

Mục này nối chương với F4, và phần còn lại của sách không phụ thuộc vào nó. Đoạn mã định nghĩa literal, mệnh đề tuyển và công thức CNF dưới dạng danh sách, và tính giá trị của một công thức dưới một phép gán. Một literal có một biến, đánh số từ 0, và một cờ cho phép phủ định. `Satisfiable n f` nói rằng có một phép gán các biến $0, \dots, n - 1$ thỏa mãn $f$. Có $2^n$ phép gán như vậy, nên Lean quyết định mệnh đề bằng cách thử tất cả, như `BruteSAT` làm.

```lean
structure Lit where
  var : ℕ
  neg : Bool
deriving DecidableEq, Repr

abbrev Clause := List Lit
abbrev CNF := List Clause

def Lit.eval (x : ℕ → Bool) (l : Lit) : Bool := x l.var != l.neg

def CNF.eval (x : ℕ → Bool) (f : CNF) : Bool := f.all fun c => c.any (Lit.eval x)

def Satisfiable (n : ℕ) (f : CNF) : Prop :=
  ∃ x : Fin n → Bool, f.eval (fun i => if h : i < n then x ⟨i, h⟩ else false) = true

instance (n : ℕ) (f : CNF) : Decidable (Satisfiable n f) := by
  unfold Satisfiable; infer_instance

def phi : CNF :=
  [[⟨0, false⟩, ⟨1, true⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨1, false⟩, ⟨2, false⟩],
   [⟨0, true⟩, ⟨1, true⟩, ⟨2, true⟩]]

#eval phi.eval fun i => i != 2
-- true
example : Satisfiable 3 phi := by decide
example : ¬ Satisfiable 1 [[⟨0, false⟩], [⟨0, true⟩]] := by decide
```

Công thức `phi` là ví dụ xuyên suốt (@ex:ckl-running), với $x_1, x_2, x_3$ đánh số 0, 1, 2. Phép tính giá trị dùng phép gán chỉ làm $x_3$ sai. Dòng cuối cùng cho thấy $(x_1) \wedge (\neg x_1)$ không thỏa được.

## Đồ thị của một công thức

Đoạn mã tiếp theo dựng đồ thị $G_\varphi$ của @sec:ckl-independent-set. Đỉnh $v$ là literal thứ $v \bmod 3$ của mệnh đề tuyển thứ $\lfloor v / 3 \rfloor$. Hai đỉnh xung đột khi chúng nằm trong cùng một mệnh đề tuyển hoặc mang các literal đối nhau. `SimpleGraph.fromRel` làm cho quan hệ đối xứng và bỏ các khuyên. `IsNIndepSet` của Mathlib nói rằng một tập hữu hạn các đỉnh là độc lập và có kích thước đã cho, và `decide` kiểm tra điều đó trên đồ thị.

```lean
def litAt (f : CNF) (v : ℕ) : Lit := (f.getD (v / 3) []).getD (v % 3) ⟨0, false⟩

def conflict (f : CNF) (u v : ℕ) : Bool :=
  u != v && (u / 3 == v / 3 ||
    ((litAt f u).var == (litAt f v).var && (litAt f u).neg != (litAt f v).neg))

def isGraph (f : CNF) (n : ℕ) : SimpleGraph (Fin n) :=
  SimpleGraph.fromRel fun u v => conflict f u v = true

instance (f : CNF) (n : ℕ) : DecidableRel (isGraph f n).Adj := fun u v =>
  decidable_of_iff _ (SimpleGraph.fromRel_adj _ u v).symm

#eval (List.range 9).flatMap fun u =>
  (List.range 9).filterMap fun v => if u < v && conflict phi u v then some (u, v) else none

example : (isGraph phi 9).IsNIndepSet 3 {0, 4, 8} := by decide
example : ¬ (isGraph phi 9).IsNIndepSet 3 {0, 1, 8} := by decide
```

Danh sách cạnh có 9 cạnh của ba tam giác và 6 cạnh giữa các literal đối nhau. Tập các đỉnh 0, 4 và 8 là tập độc lập của @fig:ckl-independent-set. Tập các đỉnh 0, 1 và 8 không độc lập, vì 0 và 1 nằm trong cùng một mệnh đề tuyển.

## Tô màu trong Mathlib

Mathlib định nghĩa một phép tô màu với các màu trong một kiểu $\alpha$ là `G.Coloring α`, một ánh xạ vào $\alpha$ cho các đỉnh kề nhau các giá trị khác nhau. `G.Colorable k` nói rằng có một phép tô màu với `Fin k`. Đoạn mã tô màu chu trình trên năm đỉnh với ba màu.

```lean
def C5 : SimpleGraph (Fin 5) := SimpleGraph.fromRel fun i j => j.val = (i.val + 1) % 5

instance : DecidableRel C5.Adj := fun u v =>
  decidable_of_iff _ (SimpleGraph.fromRel_adj _ u v).symm

def c5Coloring : C5.Coloring (Fin 3) :=
  SimpleGraph.Coloring.mk (fun v => if v.val = 4 then 2 else ⟨v.val % 2, by omega⟩) (by decide)

theorem C5_three : C5.Colorable 3 := ⟨c5Coloring⟩
```

Một phép tô màu với ba màu cũng là một phép tô màu với bốn màu, theo `Colorable.mono`. Không có phép tô màu nào với hai màu, vì chu trình là lẻ. Chứng minh lấy một phép tô màu `C`, gom năm sự kiện `C.valid` cho năm cạnh, và để `decide` thử cả $2^5$ cách chọn năm giá trị trong `Fin 2`.

```lean
example : C5.Colorable 4 := C5_three.mono (by norm_num)

example : ¬ C5.Colorable 2 := by
  rintro ⟨C⟩
  have h0 := C.valid (show C5.Adj 0 1 by decide)
  have h1 := C.valid (show C5.Adj 1 2 by decide)
  have h2 := C.valid (show C5.Adj 2 3 by decide)
  have h3 := C.valid (show C5.Adj 3 4 by decide)
  have h4 := C.valid (show C5.Adj 4 0 by decide)
  have key : ∀ a b c d e : Fin 2,
      ¬ (a ≠ b ∧ b ≠ c ∧ c ≠ d ∧ d ≠ e ∧ e ≠ a) := by decide
  exact key _ _ _ _ _ ⟨h0, h1, h2, h3, h4⟩
```

Đây là nửa dễ của bài toán tô màu, một đồ thị cố định và một chứng minh theo từng trường hợp. Phép quy dẫn của @sec:ckl-colouring sẽ cần một mô hình hình thức của thời gian đa thức. Mathlib có tính tính được trong thời gian đa thức cho các máy Turing của nó, nhưng không có chứng minh của định lý Cook-Levin.
