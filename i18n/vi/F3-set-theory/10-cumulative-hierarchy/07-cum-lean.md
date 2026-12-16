---
title: Phân cấp trong Lean
source: content/F3-set-theory/10-cumulative-hierarchy/07-cum-lean.md
source_hash: "5355c322"
translator: agent
reviewed_by: ""
---

Mathlib dựng phân cấp tích lũy bên trong mô hình `ZFSet` của ZFC mà Chương 11 mô tả. Tầng $V_\alpha$ là `ZFSet.vonNeumann α`, với ký hiệu `V_ α`, và hạng của một tập là `ZFSet.rank`. Mọi đoạn mã đều đã được kiểm tra với Lean 4 và Mathlib.

## Các tầng

```lean
example : V_ 0 = ∅ := ZFSet.vonNeumann_zero

example (o : Ordinal) : V_ (o + 1) = ZFSet.powerset (V_ o) := ZFSet.vonNeumann_add_one o

example (o : Ordinal) (h : IsSuccPrelimit o) : V_ o = ⋃ a : Set.Iio o, V_ a.1 :=
  ZFSet.vonNeumann_of_isSuccPrelimit h

example (o : Ordinal) : (V_ o).IsTransitive := ZFSet.isTransitive_vonNeumann o

example (a b : Ordinal) (h : a ≤ b) : V_ a ⊆ V_ b := ZFSet.vonNeumann_subset_of_le h
```

Ba ví dụ đầu là ba trường hợp của @eq:cum-stages. Mathlib phát biểu trường hợp giới hạn cho mỗi `o` với `IsSuccPrelimit o`, và điều này bao gồm cả $0$. Hai ví dụ cuối là phần 1 và phần 2 của @prop:cum-stage-transitive.

## Hạng

```lean
example (x : ZFSet) (o : Ordinal) : x ⊆ V_ o ↔ ZFSet.rank x ≤ o := ZFSet.subset_vonNeumann

example (x : ZFSet) (o : Ordinal) : x ∈ V_ o ↔ ZFSet.rank x < o := ZFSet.mem_vonNeumann

example (x : ZFSet) : ∃ o, x ∈ V_ o := ZFSet.exists_mem_vonNeumann x

example (x : ZFSet) : ZFSet.rank (ZFSet.powerset x) = succ (ZFSet.rank x) := ZFSet.rank_powerset x

example (x y : ZFSet) (h : y ∈ x) : ZFSet.rank y < ZFSet.rank x := ZFSet.rank_lt_of_mem h
```

Mathlib định nghĩa `ZFSet.rank` bằng đệ quy theo $\in$, như @prop:cum-rank-properties, phần 3. Khi đó ví dụ đầu tiên nói rằng @def:cum-rank của ta cho cùng một hạng. Ví dụ thứ hai là phần 1 của @prop:cum-rank-properties, và ví dụ thứ ba là @thm:cum-foundation-hierarchy. Ví dụ thứ tư là @exr:cum-rank-powerset.

## Tiên đề chính quy và quy nạp theo ∈

```lean
example (x : ZFSet) (h : x ≠ ∅) : ∃ y ∈ x, x ∩ y = ∅ := ZFSet.regularity x h

example (p : ZFSet → Prop) (h : ∀ x, (∀ y ∈ x, p y) → p x) (x : ZFSet) : p x :=
  ZFSet.inductionOn x h

example (x : ZFSet) : x ∉ x := fun h => lt_irrefl _ (ZFSet.rank_lt_of_mem h)
```

`ZFSet.regularity` là tiên đề chính quy, một định lý về mô hình `ZFSet`. `ZFSet.inductionOn` là @thm:cum-epsilon-induction cho một vị từ `p`. Ví dụ cuối là @ex:cum-no-cycles, được chứng minh bằng hạng trong một dòng.

## Bản số không đạt tới được

```lean
example (κ : Cardinal) : κ.IsInaccessible ↔ ℵ₀ < κ ∧ κ.IsRegular ∧ κ.IsStrongLimit :=
  Cardinal.isInaccessible_def

example (κ : Cardinal) (h : κ.IsInaccessible) (μ : Cardinal) (hμ : μ < κ) : 2 ^ μ < κ :=
  h.isStrongLimit.isStrongPrelimit hμ

example (κ : Cardinal.{0}) (h : κ.IsInaccessible) : ZFSet.card (V_ κ.ord) = κ := by
  rw [ZFSet.card_vonNeumann, h.preBeth_ord]

example : Cardinal.IsInaccessible Cardinal.univ.{0, 1} := Cardinal.IsInaccessible.univ
```

Ví dụ đầu tiên là @def:cum-inaccessible. Ví dụ thứ ba tính $|V_\kappa| = \kappa$, như trong Mục 10.5; `κ.ord` là số thứ tự đầu của $\kappa$. Ví dụ cuối cho thấy một đặc điểm của Lean. Bản số `Cardinal.univ.{0, 1}` là lực lượng của kiểu mọi bản số của vũ trụ `Type 0`. Nó nằm trong vũ trụ kế tiếp, và ở đó nó không đạt tới được. Vậy các vũ trụ của Lean đóng vai trò của các bản số không đạt tới được của Mục 10.5. Chương 11 quay lại điểm này.

Nguyên lý phản chiếu là một sơ đồ định lý, một định lý cho mỗi công thức, và Mathlib không phát biểu nó. Một phát biểu như thế sẽ cần một kiểu các công thức và một định nghĩa của tính đúng trong `V_ o`, như F2 đưa ra cho logic bậc nhất.
