---
title: "Tóm tắt"
source: content/C17-convex-analysis/04-fenchel-rockafellar/summary.md
source_hash: "4f8cde4d"
translator: agent
reviewed_by: ""
---

- Một vectơ gồm các giá bị chặn là chứng chỉ cho tín hiệu đã khử nhiễu ở đầu chương: giá trị gốc và giá trị đối ngẫu trùng nhau (@sec:frdl-opening).
- Giá trị đối ngẫu của một bài toán được làm nhiễu là $v^{**}(0)$, và khi $p$ hữu hạn và không có khe, các nghiệm đối ngẫu chính là các dưới gradient của $v$ tại $0$ (@prop:frdl-value-biconjugate, @thm:frdl-stability).
- Cho $f$ và $g$ chính thường và lồi trên các không gian định chuẩn, với $g$ hữu hạn và liên tục tại một điểm của $A(\operatorname{dom} f)$. Khi đó $\inf (f + g \circ A) = \max (-f^* \circ A^* - g^*(-\cdot))$ (@thm:frdl-fenchel-rockafellar).
- Một ánh xạ đa trị có đồ thị lồi đóng giữa các không gian Banach là ánh xạ mở tại mỗi điểm thuộc phần trong đại số của miền giá trị (@thm:frdl-robinson-ursescu).
- Cho $X$ là một không gian Banach và $f, g \in \Gamma_0(X)$. Nếu nón sinh bởi $\operatorname{dom} f - \operatorname{dom} g$ là một không gian con đóng, thì $(f + g)^* = f^* \mathbin{\square} g^*$ với infimum đạt được (@thm:frdl-attouch-brezis).
- Với $f$ lồi, $G$ $K$-lồi và giá trị hữu hạn, một điểm Slater cho một nhân tử Lagrange trong $K^*$ ứng với ràng buộc $G(x) \le_K 0$ (@thm:frdl-lagrange).
- Cho $X$ compact, $f(\cdot, y)$ nửa liên tục dưới và tựa lồi, và $f(x, \cdot)$ nửa liên tục trên và tựa lõm. Khi đó $\min_x \sup_y f = \sup_y \min_x f$ (@thm:frdl-sion).
- Biến phân toàn phần, vận tải tối ưu và năng lượng của một thanh có các bài toán đối ngẫu trong các không gian hàm (@thm:frdl-kantorovich). Với thanh đàn hồi, khe là tổng của hai sai số (@cor:frdl-error-bound).
- $\inf (f - g) = \inf (g^* - f^*)$ với mọi $f$ và mọi $g \in \Gamma_0(X)$ (@thm:frdl-toland).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $F(x, u)$, $v(u)$ | một hàm nhiễu của một bài toán và hàm giá trị của nó | @sec:frdl-perturbation |
| $A^*$ | toán tử liên hợp của một ánh xạ tuyến tính liên tục $A$ | @sec:frdl-theorem |
| $\sigma_C$ | hàm tựa của một tập $C$ | @sec:frdl-theorem |
| $a \le_K b$ | thứ tự cho bởi một nón lồi $K$: $b - a \in K$ | @sec:frdl-lagrange |
| $K^*$ | nón đối ngẫu của $K$ | @sec:frdl-lagrange |
| $L(x, y)$ | hàm Lagrange $f(x) + \langle G(x), y \rangle$ | @sec:frdl-lagrange |
| $\Pi(\mu, \nu)$ | tập các kế hoạch vận tải có các phân phối biên $\mu$ và $\nu$ | @sec:frdl-applications |
