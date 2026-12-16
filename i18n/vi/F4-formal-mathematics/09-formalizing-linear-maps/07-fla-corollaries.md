---
title: Các hệ quả và toàn bộ tệp
source: content/F4-formal-mathematics/09-formalizing-linear-maps/07-fla-corollaries.md
source_hash: "775caf79"
translator: agent
reviewed_by: ""
---

Khi đã có định lý hạng và số khuyết, các hệ quả của A1 trở nên ngắn. Mục này chứng minh hai trong số chúng, và định lý rằng các không gian có cùng số chiều thì đẳng cấu. Sau đó nó xem xét toàn bộ tệp: tệp dài bao nhiêu, độ dài nằm ở đâu, và cần gì để gắn tệp với cuốn sách.

Mục này tự biên dịch được, nên nó lặp lại chứng minh năm dòng của định lý hạng và số khuyết từ Mục 9.6. Trong tệp của chương, định lý này đã có sẵn.

```lean
open Module

variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]

namespace F4

theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  have h1 := Submodule.finrank_quotient_add_finrank (LinearMap.ker T)
  have h2 := LinearEquiv.finrank_eq (LinearMap.quotKerEquivRange T)
  omega
```

## Đơn ánh là toàn ánh

::: corollary cor:fla-injective-iff-surjective (Đơn ánh là toàn ánh, dạng hình thức) {lean="none: the theorem injective_iff_surjective of this chapter, below"}
Nếu `V` và `W` có số chiều hữu hạn và `finrank K V = finrank K W`, thì mỗi `T : V →ₗ[K] W` là đơn ánh khi và chỉ khi nó là toàn ánh. Nó hình thức hóa @cor:injective-iff-surjective.
:::

```lean
theorem injective_iff_surjective [FiniteDimensional K V] [FiniteDimensional K W]
    (T : V →ₗ[K] W) (hd : finrank K V = finrank K W) :
    Function.Injective T ↔ Function.Surjective T := by
  have h := rank_nullity T
  rw [← LinearMap.ker_eq_bot, ← LinearMap.range_eq_top]
  constructor
  · intro hk
    rw [hk, finrank_bot] at h
    exact Submodule.eq_top_of_finrank_eq (by omega)
  · intro hr
    rw [hr, finrank_top] at h
    exact Submodule.finrank_eq_zero.mp (by omega)
```

Lệnh `rw` đầu tiên đổi mục tiêu thành `LinearMap.ker T = ⊥ ↔ LinearMap.range T = ⊤`, bằng bổ đề của Mục 9.3 và bổ đề đi cùng nó cho các ánh xạ toàn ánh. Sau đó chứng minh của A1 tiếp diễn. Nếu hạt nhân bằng không, phương trình `h` nói rằng ảnh có số chiều của `V`, cũng là số chiều của `W`. Một không gian con có số chiều đầy đủ là toàn bộ không gian, theo `Submodule.eq_top_of_finrank_eq`. Nếu ảnh là toàn bộ không gian, `h` nói rằng hạt nhân có số chiều bằng không, nên nó là không gian con không, theo `Submodule.finrank_eq_zero`. Trong cả hai trường hợp, `omega` chứng minh phương trình về số chiều mà bổ đề đòi hỏi.

## Các không gian đẳng cấu

A1 gọi một ánh xạ tuyến tính song ánh là một đẳng cấu. Mathlib gói một ánh xạ như vậy cùng với ánh xạ ngược của nó thành một tương đương tuyến tính `V ≃ₗ[K] W`, như `Equiv` gói một song ánh trong Mục 8.3. Phát biểu rằng hai không gian đẳng cấu là `Nonempty (V ≃ₗ[K] W)`: có ít nhất một tương đương tuyến tính.

::: theorem thm:fla-isomorphic-iff-dimension (Các không gian đẳng cấu, dạng hình thức) {lean="none: the theorem isomorphic_iff_dimension of this chapter, below"}
Nếu `V` và `W` có số chiều hữu hạn, thì `Nonempty (V ≃ₗ[K] W) ↔ finrank K V = finrank K W`. Nó hình thức hóa @thm:isomorphic-iff-dimension.
:::

```lean
theorem isomorphic_iff_dimension [FiniteDimensional K V] [FiniteDimensional K W] :
    Nonempty (V ≃ₗ[K] W) ↔ finrank K V = finrank K W := by
  constructor
  · rintro ⟨e⟩
    exact e.finrank_eq
  · intro hd
    let b := Module.finBasis K V
    let c := Module.finBasisOfFinrankEq K W hd.symm
    let T : V →ₗ[K] W := b.constr K c
    have hs : Function.Surjective T := by
      rw [← LinearMap.range_eq_top, eq_top_iff, ← c.span_eq, Submodule.span_le]
      rintro _ ⟨i, rfl⟩
      exact ⟨b i, b.constr_basis K c i⟩
    have hi : Function.Injective T := (injective_iff_surjective T hd).mpr hs
    exact ⟨LinearEquiv.ofBijective T ⟨hi, hs⟩⟩

end F4
```

Chứng minh của A1 đi theo cùng một đường. Một chiều là bổ đề `LinearEquiv.finrank_eq`: một đẳng cấu giữ nguyên số chiều. Với chiều kia, A1 lấy các cơ sở $\mathbf{v}_1, \dots, \mathbf{v}_n$ của $V$ và $\mathbf{w}_1, \dots, \mathbf{w}_n$ của $W$. Trong Lean, `Module.finBasis K V` là một cơ sở của `V` được đánh chỉ số bởi `Fin (finrank K V)`, và `Module.finBasisOfFinrankEq` cho một cơ sở của `W` với cùng kiểu chỉ số, vì các số chiều bằng nhau. Sau đó A1 lấy ánh xạ tuyến tính với $T\mathbf{v}_i = \mathbf{w}_i$, theo @prop:map-from-basis. Trong Mathlib, ánh xạ này là `b.constr K c`, và `b.constr_basis` nói rằng nó gửi `b i` tới `c i`. Ảnh của nó chứa mỗi `c i`, và các `c i` sinh ra `W`, nên `T` là toàn ánh. Hệ quả của ta ở phần trước làm cho nó là đơn ánh, và `LinearEquiv.ofBijective` gói nó thành một đẳng cấu.

## Toàn bộ tệp

Các phần của Mục 9.2 đến 9.7 tạo thành một tệp. @fig:fla-file-size so sánh độ dài của mỗi phần với độ dài của mục trong A1 mà nó hình thức hóa. Các đoạn mã có 244 dòng Lean, không tính dòng trống, và năm mục của A1, Chương 6 mà chúng hình thức hóa có khoảng 8500 từ. Phần dài nhất so với văn bản của nó là Mục 9.3, với 67 dòng cho khoảng 1300 từ. Nó định nghĩa hạt nhân và ảnh, chứng minh rằng chúng là các không gian con, và dựng chúng lại dưới dạng các không gian con của Mathlib. Mục 9.2 dài vì cùng lý do. Các ma trận của Mục 9.4 và các hệ quả của mục này ngắn so với văn bản của chúng, vì Mathlib làm phần lớn công việc. Mục 9.5 không có mục nào của A1 bên cạnh, vì nó lấy lý thuyết số chiều của A1, Chương 5 từ Mathlib.

::: figure fig:fla-file-size {fig=f4-fla-file-size width=1.0}
Các cột đậm: độ dài của mỗi phần của tệp của chương này, tính bằng dòng Lean. Các cột nhạt: độ dài của mục trong A1, Chương 6 mà phần đó hình thức hóa, tính bằng trăm từ. Mục 9.5 không hình thức hóa mục nào của Chương 6. Các phần có định nghĩa riêng thì dài so với văn bản của chúng trong A1. Các phần dựa vào Mathlib thì ngắn.
:::

Mathlib làm cùng công việc này với ít dòng hơn, cho các vành tổng quát hơn, và trải trên nhiều tệp: `LinearMap.ker` và `LinearMap.range` nằm trong `Mathlib/Algebra/Module/Submodule/Ker.lean` và `Range.lean`, các ma trận trong `Mathlib/LinearAlgebra/Matrix/ToLin.lean`, và định lý hạng và số khuyết trong `Mathlib/LinearAlgebra/FiniteDimensional/Lemmas.lean`. Tệp của ta là sự phát triển riêng của người đọc. Nó cố ý lặp lại Mathlib, để cho thấy các bước mà thư viện che đi. Trong công việc hằng ngày, một công việc hình thức hóa dùng trực tiếp các dạng của thư viện, như tệp math3-lean của A1, Chương 6 làm.

## Gắn tệp với cuốn sách

Một phát biểu hình thức chỉ hữu ích với người đọc cuốn sách nếu người đọc tìm được nó từ phát biểu trên giấy. Tệp của chương này ghi nhãn của A1 trong mỗi khối phát biểu. Thư viện math3-lean đi thêm một bước. Mỗi định nghĩa và định lý phát biểu một điều gì đó của cuốn sách mang thuộc tính `@[book "label"]`, ví dụ `@[book "thm:rank-nullity-maps"]`. Chương trình `lake exe bookexport` thu thập các thuộc tính này vào tệp `book.json`, cùng với phát biểu, các tiên đề của chứng minh, và việc chứng minh đã trọn vẹn hay chưa. Quá trình dựng cuốn sách đọc tệp này và đặt một dấu Lean sau mỗi phát biểu có liên kết. Phép kiểm tra `checkaxioms` của thư viện thất bại khi một chứng minh dùng `sorry` hoặc một tiên đề khác với ba tiên đề của Mục 3.7. Chương 11 cho thấy cách việc này vận hành.

Để gắn tệp của ta với cuốn sách, ta sẽ thêm thuộc tính vào mỗi định lý, đưa tệp vào math3-lean, và để quá trình dựng kiểm tra nó. Vì tệp này cố ý lặp lại Mathlib, các liên kết của A1 vẫn nằm trên các dạng ngắn hơn của tệp math3-lean, vốn dùng tên của Mathlib. Tệp của chương này để học. Tệp của math3-lean dành cho cuốn sách.

::: check chk:fla-corollaries
1. Vì sao phát biểu “`V` và `W` đẳng cấu” được viết là `Nonempty (V ≃ₗ[K] W)` mà không phải `V ≃ₗ[K] W`?
2. Trong `isomorphic_iff_dimension`, vì sao chứng minh cần `Module.finBasisOfFinrankEq` mà không phải `Module.finBasis K W`?
3. Phần nào của tệp dài nhất so với văn bản của nó trong A1, và vì sao?
:::
