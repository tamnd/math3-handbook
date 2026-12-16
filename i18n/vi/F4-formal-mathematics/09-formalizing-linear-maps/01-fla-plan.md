---
title: Kế hoạch
source: content/F4-formal-mathematics/09-formalizing-linear-maps/01-fla-plan.md
source_hash: "ebfd44e2"
translator: agent
reviewed_by: ""
---

Một công việc hình thức hóa bắt đầu trước dòng Lean đầu tiên. Ta phải chọn phần toán học, xếp các phát biểu của nó theo một thứ tự, và quyết định cái gì cần xây dựng và cái gì lấy từ thư viện. Mục này đưa ra các lựa chọn đó cho Chương 6 của A1.

## Hình thức hóa là gì

::: definition def:fla-formalization (Hình thức hóa và phát biểu hình thức) {lean="none: a notion about Lean files, not a Lean object"}
Một **hình thức hóa** của một mẩu toán học là một văn bản trong một ngôn ngữ hình thức chứa các định nghĩa, phát biểu của các kết quả và chứng minh của chúng, và được một trình kiểm tra chứng minh chấp nhận. Một **phát biểu hình thức** là phát biểu của một kết quả trong ngôn ngữ đó: một hạng thức có kiểu `Prop`, mà trình kiểm tra có thể đọc và kiểm tra kiểu trước khi có ai chứng minh nó.
:::

Trong cuốn sách này, ngôn ngữ hình thức là Lean cùng Mathlib. Một hình thức hóa có thể sai ở ba chỗ. Một định nghĩa có thể khác định nghĩa của cuốn sách. Một phát biểu có thể nói một điều khác với điều cuốn sách nói. Một chứng minh có thể thất bại. Trình kiểm tra tìm ra lỗi thứ ba và không bao giờ tìm ra hai lỗi đầu: nó kiểm tra rằng chứng minh chứng minh được phát biểu, chứ không kiểm tra rằng phát biểu là phát biểu ta muốn. Vậy một hình thức hóa cần một người đọc là con người cho các định nghĩa và phát biểu của nó, và cần trình kiểm tra cho các chứng minh của nó. Vì lý do này, chương này đặt mỗi phát biểu hình thức cạnh phát biểu của A1 mà nó hình thức hóa, kèm nhãn của A1.

## Các phát biểu và thứ tự của chúng

A1, Chương 6 có bảy mục. Chương này hình thức hóa phần cốt lõi của bốn mục đầu và của mục thứ sáu: các phát biểu trong bảng dưới đây. Mục 6.5 về phép đổi cơ sở và toàn bộ Mục 6.6 là bài tập (@exr:fla-change-of-basis và @exr:fla-section-six). Mục 6.7 về đồ họa máy tính được bỏ qua.

| Phát biểu của A1 | Nội dung | Ở đây |
| --- | --- | --- |
| @def:linear-map | một ánh xạ giữ nguyên tổng và bội vô hướng | 9.2 |
| @prop:linear-map-rules | $T\mathbf{0} = \mathbf{0}$, $T(-\mathbf{v}) = -T\mathbf{v}$, các tổ hợp | 9.2, @exr:fla-linear-map-rules |
| @prop:composition-linear | hợp của các ánh xạ tuyến tính là tuyến tính | 9.2 |
| @def:kernel, @def:image | các vectơ được gửi tới không, các giá trị | 9.3 |
| @prop:kernel-image-subspaces | hạt nhân và ảnh là các không gian con | 9.3 |
| @prop:kernel-injective | đơn ánh khi và chỉ khi hạt nhân bằng không | 9.3 |
| @thm:matrix-of-map | mỗi ánh xạ tuyến tính từ $K^n$ tới $K^m$ là một ma trận | 9.4 |
| @thm:composition-matrix | ma trận của một hợp là tích | 9.4 |
| @def:rank-of-map, @def:nullity | số chiều của ảnh và của hạt nhân | 9.5 |
| @thm:rank-nullity-maps | $\dim V = \dim \ker T + \dim \operatorname{im} T$ | 9.6 |
| @cor:dimension-bounds | các chặn cho số chiều | @exr:fla-dimension-bounds |
| @cor:injective-iff-surjective | đơn ánh là toàn ánh | 9.7 |
| @thm:isomorphic-iff-dimension | đẳng cấu khi và chỉ khi có cùng số chiều | 9.7 |

Thứ tự đến từ các chứng minh. Một phát biểu chỉ có thể được chứng minh sau các phát biểu mà chứng minh của nó dùng đến, nên ta vẽ một mũi tên từ mỗi phát biểu tới mỗi phát biểu mà chứng minh của nó dùng đến. Các mũi tên tạo thành một đồ thị có hướng không có chu trình, và @fig:fla-opening cho thấy đồ thị đó. Mọi thứ tự đi theo các mũi tên đều có thể là thứ tự của tệp. Chương này theo thứ tự của A1, với một thay đổi: các hệ quả của Mục 6.3 đứng sau các ma trận của Mục 6.4, vì chúng cần định lý hạng và số khuyết và không cần gì khác.

## Cái ta xây dựng và cái ta lấy

Chương này tự xây dựng phần toán học của A1, Chương 6. Đó là các định nghĩa của ánh xạ tuyến tính, của hạt nhân và của ảnh, ma trận của một ánh xạ, và chứng minh của mọi định lý trong bảng. Nó lấy từ Mathlib mọi thứ mà A1, Chương 4 và Chương 5 cung cấp: trường, không gian vectơ, không gian con, cơ sở và số chiều. Một hình thức hóa của A1, Chương 5 là cả một chương riêng, và Mục 9.5 nói thêm về lý do. Một quy tắc tốt là: hãy xây dựng cái bạn muốn hiểu, và lấy cái bạn muốn dùng.

Vậy tệp bắt đầu với các giả thiết của Mathlib cho không gian vectơ. Một không gian vectơ trên một trường `K` là một kiểu `V` với lớp `AddCommGroup V` cho phép cộng và lớp `Module K V` cho phép nhân vô hướng. Chương 4 đã giải thích cách phát biểu giả thiết bằng lớp như vậy.

```lean
variable {K V W : Type*} [Field K] [AddCommGroup V] [Module K V]
  [AddCommGroup W] [Module K W]
```

## Phát biểu trước

Một cách bắt đầu tốt là viết mọi phát biểu hình thức của tệp trước, mỗi phát biểu với chứng minh `sorry`. Khi đó Lean kiểm tra rằng mỗi phát biểu là một hạng thức đúng có kiểu `Prop`, với các tên đã biết và các kiểu khớp nhau, và nó cảnh báo về mỗi `sorry`. Đây là định lý hạng và số khuyết ở dạng này, với các tên của Mathlib cho hạt nhân, ảnh và số chiều.

```text
open Module

theorem rank_nullity [FiniteDimensional K V] (T : V →ₗ[K] W) :
    finrank K V = finrank K (LinearMap.ker T) + finrank K (LinearMap.range T) := by
  sorry
```

```text
warning: declaration uses `sorry`
```

Một cảnh báo về `sorry` là tin tốt ở giai đoạn này: phát biểu có nghĩa. Khi mọi phát biểu của tệp chỉ cho cảnh báo này, kế hoạch đã hoàn tất, và các chứng minh có thể đến theo bất kỳ thứ tự nào đi theo các mũi tên.

::: pitfall pit:fla-missing-hypothesis (Một giả thiết mà cuốn sách chỉ nêu một lần)
A1 nói ở đầu Mục 6.3 rằng $V$ có số chiều hữu hạn, và sau đó không nhắc lại. Một phát biểu hình thức phải mang giả thiết đó. Không có `[FiniteDimensional K V]`, phát biểu ở trên là sai, và không chứng minh nào có thể tồn tại. Trong Mathlib, `Module.finrank K V` bằng $0$ khi `V` có số chiều vô hạn, theo bổ đề `Module.finrank_of_not_finite`. Lấy `V` là tích `K × (ℕ → K)` và `T` là phép chiếu lên thừa số thứ hai. Hạt nhân `K × {0}` của nó có `finrank` bằng $1$, ảnh `ℕ → K` của nó có `finrank` bằng $0$, và `V` có `finrank` bằng $0$. Phát biểu sẽ nói rằng $0 = 1 + 0$.
:::

Giai đoạn `sorry` chỉ tìm ra một lỗi như vậy nếu ta đọc từng phát biểu đối chiếu với cuốn sách. Trình kiểm tra chấp nhận phát biểu sai với `sorry` cũng như phát biểu đúng.

## Cách bố trí tệp

Thư viện math3-lean, mà Chương 11 mô tả, có một tệp Lean cho mỗi chương của cuốn sách. Tệp của A1, Chương 6 là `Math3/A1/Ch06LinearMaps.lean`. Tệp của ta theo cách bố trí của nó: một chú thích đầu tệp liệt kê các định nghĩa chính, một không gian tên cho mọi tên, và một tiêu đề cho mỗi mục của chương.

```lean
/-!
# Linear maps

The definitions and theorems of A1, Chapter 6, built on the vector spaces of Mathlib.
-/

open Module

namespace F4

/-! ### Linear maps (Section 9.2) -/

/-! ### Kernel and image (Section 9.3) -/

/-! ### Matrices (Section 9.4) -/

/-! ### The rank-nullity theorem (Section 9.6) -/

/-! ### Corollaries (Section 9.7) -/

end F4
```

Các chú thích `/-! ... -/` là tài liệu cho môđun, và các công cụ tài liệu của Lean hiển thị chúng như các tiêu đề. Mỗi định nghĩa và định lý có chú thích `/-- ... -/` riêng nhắc lại phát biểu của A1 bằng lời. Trong math3-lean, mỗi định nghĩa và định lý còn mang nhãn của cuốn sách, như Chương 11 giải thích. Mỗi mục của chương này trình bày phần tệp của mình. Mỗi phần cũng tự biên dịch được, với `import Mathlib` ở đầu, nên nó lặp lại dòng `variable`.

::: check chk:fla-plan
1. Trình kiểm tra có thể tìm ra những lỗi nào trong một hình thức hóa, và những lỗi nào nó không tìm ra được?
2. A1 chứng minh @cor:injective-iff-surjective từ @thm:rank-nullity-maps và @prop:kernel-injective. Điều này cho những mũi tên nào trong @fig:fla-opening?
3. Vì sao phát biểu của định lý hạng và số khuyết cần `[FiniteDimensional K V]`, nhưng không cần `[FiniteDimensional K W]`?
:::
