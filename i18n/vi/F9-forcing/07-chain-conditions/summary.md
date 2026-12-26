---
title: "Tóm tắt"
source: content/F9-forcing/07-chain-conditions/summary.md
source_hash: "8649501a"
translator: agent
reviewed_by: ""
---

- Nếu $\mathbb{P}$ có $\theta$-cc và $\theta$ là chính quy, thì mỗi hàm mới có một phủ gồm các tập có lực lượng nhỏ hơn $\theta$ trong $M$ (@lem:pcar-approximation). Vậy các bản số và các độ đồng cuối từ $\theta$ trở lên được bảo toàn (@thm:pcar-cc).
- Cho $|\alpha|^{<\kappa} < \theta$ với mọi $\alpha < \theta$, trong đó $\theta > \kappa$ chính quy. Khi đó trong $\theta$ tập có lực lượng nhỏ hơn $\kappa$ luôn có một hệ Δ có lực lượng $\theta$ (@thm:pcar-delta-system). Vậy $\operatorname{Fn}(I, J, \kappa)$ có $(|J|^{<\kappa})^+$-cc (@cor:pcar-fn).
- Một poset $\kappa$-đóng không thêm hàm mới nào trên các số thứ tự nhỏ hơn $\kappa$, và nó bảo toàn các bản số không vượt quá $\kappa$ (@thm:pcar-closed). Để có kết luận này, chỉ cần poset là $\kappa$-phân phối (@prop:pcar-distributive).
- Nếu $2^{<\kappa} = \kappa$ và $\lambda^\kappa = \lambda$, thì $\operatorname{Fn}(\lambda \times \kappa, 2, \kappa)$ làm cho $2^\kappa = \lambda$ và bảo toàn mọi bản số (@thm:pcar-add-subsets).
- Forcing với $\mathbb{P} \times \mathbb{Q}$ cũng là forcing với $\mathbb{P}$ trên $M$ rồi với $\mathbb{Q}$ trên $M[G]$, theo thứ tự nào cũng được (@thm:pcar-product).
- Tính chất Knaster được bảo toàn bởi các tích hữu hạn (@prop:pcar-knaster). Tính chất ccc thì không: bình phương của một cây Suslin chuẩn tắc không có ccc (@prop:pcar-suslin-square).
- Khi có GCH, phép sụp $\lambda$ xuống $\kappa$ loại bỏ các bản số lớn hơn $\kappa$ và không vượt quá $\lambda$ hoặc $\lambda^+$ (@prop:pcar-collapse). Phép sụp Lévy làm cho một $\theta$ không đạt tới được trở thành bản số kế tiếp của $\kappa$ (@thm:pcar-levy-collapse).
- Một poset là thích đáng nếu có các điều kiện chủ của các mô hình con đếm được (@def:pcar-proper). Các poset có ccc và các poset $\sigma$-đóng là thích đáng, và các poset thích đáng bảo toàn $\omega_1$ và các tập con dừng của $\omega_1$ (@thm:pcar-proper).
- Với một tập dừng $S \subseteq \omega_1$, poset $\mathbb{C}_S$ thêm một tập club nằm trong $S$ và không thêm số thực mới nào (@thm:pcar-club-shooting).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta$-cc | mỗi phản xích có lực lượng nhỏ hơn $\theta$ | @sec:pcar-chain-condition |
| $\lambda^{<\kappa}$ | cận trên nhỏ nhất của $\lambda^\mu$ với các bản số $\mu < \kappa$ | @sec:pcar-delta-system |
| $\mathbb{P} \times \mathbb{Q}$ | tích của hai poset | @sec:pcar-product |
| $G \times H$ | bộ lọc generic trên một tích, được cho bởi hai phần của nó | @sec:pcar-product |
| $\mathbb{P}_T$ | cây $T$ được xem như một poset, trong đó các đỉnh cao hơn là mạnh hơn | @sec:pcar-knaster |
| $\operatorname{Col}(\kappa, {<}\theta)$ | phép sụp Lévy đưa mọi số thứ tự nhỏ hơn $\theta$ xuống $\kappa$ | @sec:pcar-collapse |
| $\delta_X$ | số thứ tự $X \cap \omega_1$ của một mô hình con sơ cấp đếm được $X$ | @sec:pcar-proper |
| $\mathbb{C}_S$ | poset gồm các tập con đóng đếm được của $S$ có phần tử lớn nhất | @sec:pcar-proper |
