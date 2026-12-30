---
title: "Bài tập"
source: content/F10-topos-theory/12-topos-mathlib/exercises.md
source_hash: "63deab44"
translator: agent
reviewed_by: ""
---

::: exercise exr:tmlb-presieve {level=1}
Cho `X : C`. Tiền sàng `Presieve.singleton (𝟙 X)` chỉ chứa ánh xạ đồng nhất của `X`. Khi nào nó là một sàng? `Sieve.generate` tạo ra sàng nào từ nó?
:::

::: exercise exr:tmlb-largest {level=1}
Hãy tìm tên mà Mathlib đặt cho tôpô lớn nhất của @ex:gtop-extremes, và vị trí của nó trong dàn các tôpô.
:::

::: exercise exr:tmlb-smallest {level=1}
Hãy tìm tên mà Mathlib đặt cho tôpô tầm thường của @ex:gtop-extremes. Đó có phải là cùng một từ như trong tập sách này không?
:::

::: exercise exr:tmlb-intersection {level=1}
Hãy tìm bổ đề trong `Sites/Grothendieck.lean` nói rằng giao của hai sàng phủ là phủ. Chứng minh của nó dùng những tiên đề nào của một tôpô?
:::

::: exercise exr:tmlb-empty-cover {level=2}
Giả sử sàng rỗng phủ `X` đối với `J`. Cho `F` là một bó nhận giá trị trong một phạm trù `A`. Chỉ ra rằng `F(X)` là một vật cuối của `A`, và hãy tìm tên của sự kiện này trong Mathlib.
:::

::: exercise exr:tmlb-groups {level=2}
Hãy giải thích vì sao Mathlib không cần định nghĩa mới nào cho các bó nhóm abel. Hãy phát biểu tiêu chuẩn đưa chúng về các bó tập hợp, cùng với các giả thiết mà hàm tử quên phải thỏa mãn.
:::

::: exercise exr:tmlb-space-levels {level=2}
Cho `T : Type u` là một không gian tôpô. Hãy cho biết các cấp vũ trụ của các vật và của các mũi tên của `Opens T`. Với những cấp `w` nào thì Lean tìm thấy phép bó hóa cho `Sheaf (Opens.grothendieckTopology T) (Type w)`?
:::

::: exercise exr:tmlb-types-classifier {level=2}
Chỉ ra rằng kiểu `ULift Prop`, cùng với ánh xạ chọn `True` từ kiểu có một phần tử, là một bộ phân loại vật con của `Type u`. Ánh xạ phân loại của một tập con của một kiểu là gì? Vì sao phát biểu dùng `ULift Prop` mà không dùng `Prop`?
:::

::: exercise exr:tmlb-germs {level=2}
Cho $P$ là tiền bó các hàm thực liên tục trên $\mathbb{R}$, và cho $\Phi$ là điểm của không gian tại $0$ (@ex:tmlb-space-point). Hãy mô tả thớ của $P$ tại $\Phi$. Hãy cho hai hàm khác nhau có cùng ảnh trong thớ đó.
:::

::: exercise exr:tmlb-transport {level=2}
Cho `e : C ≌ D` là một tương đương và `J` là một tôpô trên `C`. Tôpô nào trên `D` có phạm trù bó tương đương với phạm trù bó của `J`, và khai báo nào của Mathlib cho ta tương đương đó?
:::

::: exercise exr:tmlb-cont-not-cocont {level=2}
Hãy tìm một hàm tử giữa các site sao cho hàm tử đó liên tục và bảo toàn phủ, nhưng không đối liên tục. Gợi ý: gửi vật duy nhất của phạm trù có một mũi tên đến tập mở rỗng.
:::

::: exercise exr:tmlb-well-powered {level=2}
Chứng minh trong Lean rằng mọi phạm trù có tích thớ và có bộ phân loại đều là phạm trù lũy thừa tốt (@prop:tmlb-classifier-unique, phần 2).

```lean
theorem wellPowered_of_classifier {E : Type u} [Category.{v} E] [HasPullbacks E]
    (c : Subobject.Classifier E) : WellPowered.{v} E := by
  sorry
```
:::

::: exercise exr:tmlb-geom-structure {level=3}
Mục 12.6 lưu ý rằng ảnh trực tiếp được xác định bởi ảnh ngược. Hãy viết một cấu trúc `GeometricMorphism'` có ảnh ngược là hàm tử duy nhất của nó, và liệt kê các trường của nó. Sau đó hãy phát biểu, không chứng minh, rằng ánh xạ quên ảnh trực tiếp là toàn ánh. Hãy dùng `sorry` cho chứng minh.
:::

::: exercise exr:tmlb-giraud {level=3}
Hãy phát biểu định lý Giraud (@thm:gira-giraud) trong Lean cho `E : Type (u + 1)` với `[Category.{u} E]`. Hãy viết một cấu trúc cho các điều kiện (G1) đến (G5) với các vị từ của Mục 12.7, và dùng `sorry` cho chứng minh.
:::

::: exercise exr:tmlb-points-equiv {level=3}
Hãy dùng cấu trúc của Mục 12.6 cho một site nhỏ. Hãy phát biểu @prop:tmlb-point dưới dạng một tương đương giữa các cấu xạ hình học từ `Type u` đến `Sheaf J (Type u)` và các điểm. Hãy chú ý đến chiều của `Hom`. Hãy dùng `sorry` cho chứng minh.
:::

## Cùng trao đổi

1. *Giảng lại.* Hãy giải thích cho một người bạn vì sao Lean viết `g ≫ f` ở chỗ sách này viết $fg$, và bạn tránh sai sót như thế nào khi chuyển một công thức.
2. Mathlib phát biểu phần lớn các kết quả cho các site có kích thước bất kỳ, bằng các cấp vũ trụ. Điều này có tốt hơn các site nhỏ của Chương 3 không?
3. Một cấu trúc cho các cấu xạ hình học thì dễ viết. Vì sao một thư viện chậm đưa nó vào?
4. “Không tìm thấy” là một khẳng định về một phép tìm kiếm. Bạn sẽ làm cho bảng của Mục 12.7 đáng tin cậy hơn như thế nào?
