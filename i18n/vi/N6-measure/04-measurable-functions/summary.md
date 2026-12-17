---
title: Tóm tắt
source: content/N6-measure/04-measurable-functions/summary.md
source_hash: "0186ebe1"
translator: agent
reviewed_by: ""
---

- Một ánh xạ đo được kéo các tập đo được về các tập đo được (@def:mfn-measurable). Với một hàm thực, chỉ cần kiểm tra các tập $\{f > t\}$ (@prop:mfn-test-sets). Các hàm liên tục và các hàm đơn điệu đo được Borel (@prop:mfn-continuous-borel), và hợp của các ánh xạ đo được là đo được (@prop:mfn-composition).
- Trên đường thẳng thực mở rộng $\overline{\mathbb{R}}$ (@def:mfn-extended-reals), tổng, tích, giá trị lớn nhất và thương của các hàm đo được là đo được (@thm:mfn-operations), và cận trên đúng, cận dưới đúng, lim sup, lim inf và giới hạn từng điểm của một dãy cũng vậy (@thm:mfn-limits).
- Một hàm đơn giản có một dạng chuẩn $\sum a_i \mathbf{1}_{A_i}$ với các giá trị phân biệt và các tập rời nhau (@def:mfn-simple). Mỗi hàm đo được $f \ge 0$ là giới hạn tăng của các hàm bậc thang $\varphi_n = s_n \circ f$, đều ở những chỗ $f$ bị chặn (@thm:mfn-simple-approx, @alg:mfn-staircase).
- Với một độ đo đầy đủ, một thay đổi trên một tập không và một giới hạn hầu khắp nơi giữ nguyên tính đo được của một hàm (@prop:mfn-ae-change). Mỗi hàm đo được Lebesgue bằng hầu khắp nơi một hàm đo được Borel (@prop:mfn-borel-version).
- Trên một không gian có độ đo hữu hạn, hội tụ hầu khắp nơi là hội tụ hầu đều (@thm:mfn-egorov, @alg:mfn-egorov). Cái bướu trượt cho thấy độ đo hữu hạn là cần thiết.
- Một hàm đo được Lebesgue trên $\mathbb{R}$ liên tục trên một tập đóng có phần bù với độ đo nhỏ, và ở đó nó trùng với một hàm liên tục trên $\mathbb{R}$ (@thm:mfn-lusin).
- Một ánh xạ đo được $T$ mang một độ đo $\mu$ tới độ đo ảnh $T_*\mu(B) = \mu(T^{-1}(B))$ (@def:mfn-image, @prop:mfn-image-measure). Ánh xạ bình phương mang độ đo Lebesgue trên $[0, 1]$ tới một độ đo có mật độ $\frac{1}{2\sqrt y}$, và ánh xạ phân vị mang nó tới một luật bất kỳ trên $\mathbb{R}$. Hàm phân phối $\lambda_f(t) = \mu\{|f| > t\}$ giảm và liên tục bên phải (@prop:mfn-distribution-function).
- Một biến ngẫu nhiên là một hàm đo được, và luật của nó là độ đo ảnh của nó (@sec:mfn-link-p1).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\overline{\mathbb{R}}$ | đường thẳng thực mở rộng $[-\infty, \infty]$ | @sec:mfn-operations |
| $T_*\mu$ | độ đo ảnh của $\mu$ qua một ánh xạ đo được $T$ | @sec:mfn-image |
