---
title: Bộ lọc và tập club trong Lean
source: content/F3-set-theory/09-filters-clubs/08-club-lean.md
source_hash: "100f8346"
translator: agent
reviewed_by: ""
---

Mathlib có bộ lọc, siêu lọc, tập club và tập dừng, và nó chứng minh bổ đề Fodor. Các định nghĩa của nó khác với của ta ở hai điểm mà bạn cần biết. Mục này trình bày các phát biểu của chương trong Mathlib. Mọi đoạn mã đã được kiểm tra bằng Lean 4 và Mathlib.

## Bộ lọc

Một hạng thức `F : Filter α` là một họ các tập của kiểu `α` chứa `Set.univ` và đóng với phép lấy tập chứa nó và phép giao. Mathlib không đòi hỏi `∅ ∉ F`. Họ mọi tập là một bộ lọc, phần tử nhỏ nhất `⊥` của thứ tự trên các bộ lọc. Lớp `F.NeBot` nói rằng `F ≠ ⊥`, tức là tính chất 2 của @def:club-filter. Thứ tự ngược với thứ tự của ta: `F ≤ G` nghĩa là mỗi phần tử của `G` là một phần tử của `F`, nên một bộ lọc nhỏ hơn có nhiều phần tử hơn.

```lean
example (S : Set ℕ) : S ∈ Filter.principal S := Filter.mem_principal_self S

example (A : Set ℕ) : A ∈ (Filter.cofinite : Filter ℕ) ↔ Aᶜ.Finite :=
  Filter.mem_cofinite

example (F : Filter ℕ) (A B : Set ℕ) (hA : A ∈ F) (hB : B ∈ F) : A ∩ B ∈ F :=
  Filter.inter_mem hA hB

example (F : Filter ℕ) (A B : Set ℕ) (hA : A ∈ F) (h : A ⊆ B) : B ∈ F :=
  Filter.mem_of_superset hA h
```

`Filter.principal S` là bộ lọc chính $\langle S \rangle$ của @def:club-principal, và ví dụ đầu tiên nói rằng nó chứa $S$. `Filter.cofinite` là bộ lọc Fréchet của @def:club-frechet, và `Aᶜ` là phần bù của `A`. Hai ví dụ cuối là tính chất 4 và 3 của @def:club-filter.

## Siêu lọc

```lean
example (U : Ultrafilter ℕ) (A : Set ℕ) : A ∈ U ∨ Aᶜ ∈ U :=
  Ultrafilter.mem_or_compl_mem U A

example (U : Ultrafilter (Fin 5)) : ∃ a, U = pure a :=
  Ultrafilter.eq_pure_of_finite U

example (F : Filter ℕ) [F.NeBot] : ∃ U : Ultrafilter ℕ, ↑U ≤ F :=
  Ultrafilter.exists_le F

example (F : Filter ℕ) [F.NeBot] : ↑(Ultrafilter.of F) ≤ F :=
  Ultrafilter.of_le F

example (A : Set ℕ) (h : A.Finite) : A ∉ Filter.hyperfilter ℕ :=
  Filter.notMem_hyperfilter_of_finite h
```

Một `Ultrafilter α` là một bộ lọc có `NeBot` và tối tiểu theo thứ tự của Mathlib, tức là tối đại theo thứ tự của ta. Ví dụ đầu tiên là @def:club-ultrafilter. Ví dụ thứ hai là @prop:club-finite-principal trên tập `Fin 5` gồm năm điểm: `pure a` là siêu lọc chính tại `a`. Ví dụ thứ ba là @thm:club-ultrafilter-exists. Vì thứ tự bị đảo ngược, `↑U ≤ F` nói rằng `U` chứa mỗi phần tử của `F`. `Ultrafilter.of F` đặt tên cho một siêu lọc như thế, được chọn bằng `Classical.choice`. `Filter.hyperfilter ℕ` là `Ultrafilter.of` của bộ lọc các tập có phần bù hữu hạn: một siêu lọc không chính trên `ℕ`, không chứa tập hữu hạn nào.

## Tập club và tập dừng

Mathlib phát biểu tập club cho một kiểu sắp thứ tự tuyến tính `α` trong đó mỗi tập khác rỗng có một phần tử nhỏ nhất, tức là lớp `WellFoundedLT α`. Bản số $\kappa$ của ta là kiểu các số thứ tự nhỏ hơn $\kappa$. `IsClub s` đòi hỏi `s` đồng cuối, tức là không bị chặn, và đóng: mỗi tập con có hướng của `s` có cận trên nhỏ nhất trong `α` thì có cận trên nhỏ nhất đó trong `s`. Giả thiết `Order.cof α ≠ ℵ₀` thay cho $\operatorname{cf} \kappa > \omega$. `IsStationary s` nói rằng `s` giao với mỗi tập club.

```lean
example {α : Type} [LinearOrder α] [WellFoundedLT α] (s t : Set α)
    (h : Order.cof α ≠ Cardinal.aleph0) (hs : IsClub s) (ht : IsClub t) :
    IsClub (s ∩ t) :=
  IsClub.inter h hs ht

example {α : Type} [LinearOrder α] [WellFoundedLT α] (f : α → α)
    (hf : Order.IsNormal f) : IsClub (Set.range f) :=
  hf.isClub_range

example {α : Type} [LinearOrder α] [WellFoundedLT α] (f : α → α)
    (h : Order.cof α ≠ Cardinal.aleph0) (hf : Order.IsNormal f) :
    IsClub (Function.fixedPoints f) :=
  Order.IsNormal.isClub_fixedPoints h hf

example {α : Type} [LinearOrder α] [WellFoundedLT α] [Nonempty α] (s : Set α)
    (h : Order.cof α ≠ Cardinal.aleph0) (hs : IsClub s) : IsStationary s :=
  hs.isStationary h
```

Ví dụ đầu tiên là trường hợp hai tập club trong @thm:club-club-filter. Mathlib cũng có `IsClub.sInter` cho ít hơn `Order.cof α` tập club. Ví dụ thứ hai và thứ ba là @prop:club-fixed-points: `Order.IsNormal f` nói rằng `f` là hàm chuẩn tắc, và `Function.fixedPoints f` là tập các điểm bất động của nó. Ví dụ cuối nói rằng mỗi tập club là tập dừng.

## Bổ đề Fodor

```lean
example {α : Type} [LinearOrder α] [WellFoundedLT α] [IsRegularCardinalOrder α]
    (s : Set α) (f : α → α) (hcof : Order.cof α ≠ Cardinal.aleph0)
    (hs : IsStationary s) (hf : ∀ x ∈ s, f x < x) :
    ∃ a, IsStationary (s ∩ f ⁻¹' {a}) :=
  exists_isStationary_preimage_singleton hcof hs hf
```

Đây là @thm:club-fodor. Lớp `IsRegularCardinalOrder α` nói rằng kiểu thứ tự của `α` là một bản số chính quy, và `hcof` nói rằng nó không phải là $\aleph_0$. Giả thiết `hf` nói rằng `f` là hàm lùi trên `s`, và `s ∩ f ⁻¹' {a}` là tập các điểm của `s` mà `f` gửi tới `a`. Mathlib đòi hỏi `f x < x` với mỗi `x ∈ s`. Khi đó `s` không thể chứa điểm nhỏ nhất của `α`, nên điều kiện $\alpha > 0$ của ta là không cần. Ta không biết phát biểu nào của @thm:club-ulam trong Mathlib.
