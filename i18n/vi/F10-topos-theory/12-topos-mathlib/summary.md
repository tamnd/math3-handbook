---
title: "Tóm tắt"
source: content/F10-topos-theory/12-topos-mathlib/summary.md
source_hash: "fa722e72"
translator: agent
reviewed_by: ""
---

- Mathlib dựng một sàng theo hai bước: một tiền sàng là một vị từ trên các mũi tên vào `X`, và một sàng thêm `downward_closed`. Hợp thành $fg$ của sách này là `g ≫ f` trong Lean (@sec:tmlb-opening).
- `GrothendieckTopology` có ba tiên đề của Chương 2, và `Presieve.IsSheaf` là điều kiện bó cho các kiểu. Một tiền bó nhận giá trị trong một phạm trù là một bó khi các ánh xạ từ mỗi vật cố định lập thành một bó tập hợp (@def:tmlb-sheaf-values, @prop:tmlb-values).
- Lean ghi lại kích thước bằng các cấp vũ trụ. Lean tìm thấy phép bó hóa cho các bó các kiểu khi các giá trị có cấp ít nhất bằng cấp của các vật và của các mũi tên. Điều này bao gồm mọi site nhỏ (@prop:tmlb-small-site). Trên một site lớn, điều đó có thể không xảy ra (@fig:tmlb-universes).
- `Subobject.Classifier` không đòi hỏi $\Omega_0$ là vật cuối, nhưng nó kéo theo điều này. Một bộ phân loại biểu diễn các vật con, buộc phạm trù là lũy thừa tốt, và là duy nhất sai khác một đẳng cấu duy nhất (@prop:tmlb-classifier-unique). Mathlib có các bộ phân loại cho các tiền bó và cho các bó trên mỗi site.
- Một điểm của một site là một hàm tử vào các tập, có phạm trù các phần tử đối lọc, và gửi các phủ thành các họ toàn ánh đồng thời. Đây là các hàm tử phẳng liên tục của Chương 7 (@prop:tmlb-point). Từ các họ điểm bảo thủ suy ra rằng có đủ điểm.
- Trong Mathlib, các tiền bó và các bó là đóng Descartes. Một hàm tử giữa các site có thể bảo toàn phủ, đối liên tục (@def:tmlb-cocontinuous), liên tục, hoặc là một site con trù mật. Phép tương đương `IsDenseSubsite.sheafEquiv` là bổ đề so sánh. Một cấu trúc cho các cấu xạ hình học thì viết ngắn gọn.
- Tại commit `fc4f59e5`, trong bảng 26 định lý chính, 7 định lý có trong Mathlib, 9 định lý có một phần, và phép tìm kiếm của chúng tôi không tìm thấy 10 định lý (@fig:tmlb-map). Phép tìm kiếm không tìm thấy lý thuyết topos sơ cấp.
- Các công trình gần đây gồm các tập cô đặc và các khẳng định về các $(\infty,1)$-topos trong các bản tiền ấn phẩm của tháng 12 năm 2026. Bài toán thứ nhất của Lawvere có một lời giải đã được công bố, và một bản tiền ấn phẩm khẳng định đã giải được bài toán thứ tư của ông.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $g \gg f$ | hợp thành của hai cấu xạ của một phạm trù theo thứ tự của các mũi tên, trước hết $g$ rồi $f$; sách này viết nó là $fg$ | @sec:tmlb-opening |
| $\mathsf{Sh}(\mathcal{C}, J; \mathcal{A})$ | các bó trên $(\mathcal{C}, J)$ nhận giá trị trong $\mathcal{A}$ | @sec:tmlb-topologies |
| $u_! S$, $u^\ast R$ | phép đẩy tới và phép kéo lùi các sàng theo một hàm tử | @sec:tmlb-functors |
