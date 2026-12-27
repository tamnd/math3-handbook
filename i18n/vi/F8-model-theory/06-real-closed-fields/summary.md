---
title: "Tóm tắt"
source: content/F8-model-theory/06-real-closed-fields/summary.md
source_hash: "7d3af238"
translator: agent
reviewed_by: ""
---

- Dãy Sturm của $x^3 - 3x + 1$ cho thấy có ba nghiệm thực mà không cần tính nghiệm nào (@ex:rcfm-chain). Đa thức bậc bốn $x^4 + ax + b$ không âm tại mọi điểm khi và chỉ khi $b \geq 0$ và $256 b^3 \geq 27 a^4$ (@ex:rcfm-quartic).
- Một trường là thực hình thức nếu $-1$ không phải là một tổng các bình phương. Một trường có một thứ tự khi và chỉ khi trường ấy là thực hình thức (@thm:rcfm-orderable). Ở đặc số khác $2$, một phần tử là một tổng các bình phương khi và chỉ khi phần tử ấy $\geq 0$ trong mỗi thứ tự (@cor:rcfm-positive).
- Một trường đóng thực là một trường thực hình thức không có mở rộng đại số thực hình thức nào ngoài chính nó (@def:rcfm-real-closed). Các điều kiện tương đương: các bình phương là các phần tử $\geq 0$ của một thứ tự và mỗi đa thức bậc lẻ có một nghiệm; hoặc $-1$ không phải là một bình phương và $R(i)$ là đóng đại số (@thm:rcfm-equivalents). Khi đó thứ tự là duy nhất, và các đa thức có tính chất giá trị trung gian (@cor:rcfm-intermediate).
- Định lý Sturm: trên một trường đóng thực, số nghiệm phân biệt của $p$ trong $(a, b)$ là $V(a) - V(b)$ nếu $p(a), p(b) \neq 0$ (@thm:rcfm-sturm). Số nghiệm không phụ thuộc vào việc chọn trường đóng thực nào chứa các hệ số (@cor:rcfm-sturm-line).
- Mỗi trường sắp thứ tự có một bao đóng thực, và giữa hai bao đóng thực có đúng một đẳng cấu trên trường ấy (@thm:rcfm-real-closure). Các số đại số thực tạo thành bao đóng thực của $\mathbb{Q}$ (@cor:rcfm-algebraic-part).
- Tarski: lý thuyết $\operatorname{RCF}$ có tính chất khử lượng từ trong $\mathcal{L}_{\mathrm{or}}$ (@thm:rcfm-tarski). Vậy lý thuyết này là đầy đủ, đầy đủ theo mô hình và quyết định được, và là lý thuyết của trường sắp thứ tự $\mathbb{R}$ (@cor:rcfm-decidable). Hình chiếu của một tập nửa đại số là nửa đại số (@cor:rcfm-tarski-seidenberg).
- Một tập con định nghĩa được của đường thẳng là một hợp hữu hạn của các điểm và các khoảng mở (@cor:rcfm-line). Bao đóng và phần trong của một tập nửa đại số là nửa đại số. Một hàm một biến định nghĩa được tăng không nhanh hơn một lũy thừa (@prop:rcfm-growth), nên hàm mũ và hàm sin không định nghĩa được (@ex:rcfm-not-definable).
- Artin: một đa thức không âm tại mọi điểm trên một trường đóng thực là một tổng các bình phương của những hàm hữu tỉ (@thm:rcfm-hilbert). Đa thức Motzkin không âm tại mọi điểm và không phải là một tổng các bình phương của những đa thức (@prop:rcfm-motzkin). Với $n$ biến, chỉ cần không quá $2^n$ bình phương (@thm:rcfm-pfister, phát biểu).
- Thuật toán của Cohen và Hörmander tính bảng dấu của một danh sách đa thức mà chỉ dùng các phép toán của trường và các dấu (@alg:rcfm-cohen-hormander, @thm:rcfm-cohen-hormander). Phép khử lượng từ trên các trường đóng thực có độ phức tạp mũ kép (@thm:rcfm-doubly-exponential, phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $V(a)$ | số lần đổi dấu trong dãy Sturm tại $a$ | 6.1, 6.4 |
| $V(\pm\infty)$ | số lần đổi dấu tại hai đầu của đường thẳng | 6.4 |
| $R(i)$ | trường $R[x]/(x^2 + 1)$, với $R$ là trường mà trong đó $-1$ không phải là một bình phương | 6.3 |
| $K^{\mathrm{a}}$ | trong một trường đóng thực, tập các phần tử đại số trên trường con $K$ | 6.5 |
| $\mathcal{L}_{\mathrm{or}}$ | ngôn ngữ $\{0, 1, +, -, \cdot, <\}$ của các vành sắp thứ tự | 6.6 |
| $\operatorname{RCF}$ | lý thuyết các trường sắp thứ tự đóng thực | 6.6 |
| $\operatorname{int} A$ | phần trong của tập $A$ | 6.7 |
| $\operatorname{sgn} a$ | dấu $-1$, $0$ hoặc $1$ của $a$ | 6.9 |
