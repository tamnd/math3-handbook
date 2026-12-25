---
title: "Tóm tắt"
source: content/F9-forcing/08-easton/summary.md
source_hash: "019aba6a"
translator: agent
reviewed_by: ""
---

- ZFC chứng minh hai luật cho hàm continuum: $2^\kappa$ không giảm, và $\operatorname{cf}(2^\kappa) > \kappa$ (@prop:east-laws).
- Trên một mô hình của GCH, poset $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ cho $2^\kappa = \lambda$ nếu $\kappa$ là chính quy và $\operatorname{cf}(\lambda) > \kappa$. Các giá trị khác là những giá trị nhỏ nhất mà hai luật cho phép (@thm:east-one).
- Hai bước theo thứ tự sai có thể làm mất các bản số, vì poset của mô hình mới chứa những điều kiện mới (@prop:east-order). Khi cả hai poset đều đến từ mô hình nền, thứ tự không quan trọng.
- Bổ đề Easton: cho $\mathbb{P}$ có điều kiện $\lambda^+$-xích và cho $\mathbb{Q}$ là $\lambda^+$-đóng trong $M$. Khi đó $\mathbb{P}$ giữ điều kiện xích của mình sau $\mathbb{Q}$, và sau $\mathbb{P}$, poset $\mathbb{Q}$ không thêm hàm nào từ $\lambda$ vào các số thứ tự (@lem:east-easton).
- Tích Easton có một tọa độ cho mỗi bản số trong miền xác định của $E$, và ở phía dưới mỗi bản số không đạt tới được, giá của mỗi điều kiện đều bị chặn (@def:east-product). Tại mỗi $\lambda$ chính quy, ta cắt được tích này thành một phần có điều kiện $\lambda^+$-xích và một phần $\lambda^+$-đóng (@lem:east-split).
- Định lý Easton: trên một mô hình của GCH, nếu hàm Easton $E$ là một tập, thì $E$ cho một mô hình có cùng các bản số và thỏa mãn $2^\kappa = E(\kappa)$ (@thm:east-easton). Định lý cũng đúng cho một lớp định nghĩa được (@thm:east-class), nhưng không phải mọi lớp các điều kiện đều bảo toàn các tiên đề của ZFC.
- Trong các mô hình này, với $\kappa$ kỳ dị, $2^\kappa$ là $2^{<\kappa}$ hoặc là bản số kế tiếp của $2^{<\kappa}$ (@prop:east-singular), và giả thuyết về bản số kỳ dị đúng (@prop:east-sch-models).
- Định lý Silver: một bản số kỳ dị có độ đồng cuối không đếm được không bao giờ là bản số đầu tiên mà tại đó GCH không đúng (@thm:east-silver). Đối với $\aleph_\omega$, tình hình có thể khác, nếu sự tồn tại của một số loại bản số lớn là phi mâu thuẫn.
- Khi có SCH, các giá trị $2^\kappa$ tại các bản số chính quy xác định mọi lũy thừa $\kappa^\lambda$ (@prop:east-powers).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $2^{<\kappa}$ | cận trên nhỏ nhất của $2^\mu$ với các bản số $\mu < \kappa$ | @sec:east-opening |
| $E$ | một hàm Easton | @sec:east-product |
| $\mathbb{P}_E$ | tích Easton của $E$ | @sec:east-product |
| $\mathbb{P}_E^{\le \lambda}$, $\mathbb{P}_E^{> \lambda}$ | phần dưới và phần trên của $\mathbb{P}_E$ tại $\lambda$ | @sec:east-product |
| $G^{\le \lambda}$ | phần của bộ lọc generic $G$ nằm trong $\mathbb{P}_E^{\le \lambda}$ | @sec:east-theorem |
