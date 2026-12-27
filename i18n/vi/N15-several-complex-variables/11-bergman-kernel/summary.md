---
title: "Tóm tắt"
source: content/N15-several-complex-variables/11-bergman-kernel/summary.md
source_hash: "fe4cc922"
translator: agent
reviewed_by: ""
---

- Không gian $A^2(\Omega)$ gồm các hàm chỉnh hình bình phương khả tích là một không gian con đóng của $L^2(\Omega)$, và sự hội tụ trong không gian này là hội tụ đều địa phương (@prop:berg-space).
- Nhân Bergman có tính tái sinh: $f(z) = \int_\Omega K_\Omega(z, w) \, f(w) \, d\lambda(w)$. Nhân này là $\sum_j e_j(z) \overline{e_j(w)}$ với mỗi hệ trực chuẩn đầy đủ, và $K_\Omega(z, z)$ là giá trị lớn nhất của $\lvert f(z) \rvert^2$ khi $\lVert f \rVert \le 1$ (@thm:berg-kernel).
- Đối với một ánh xạ song chỉnh hình $F$, ta có $K_\Omega(z, w) = \det F'(z) \, K_{\Omega'}(F(z), F(w)) \, \overline{\det F'(w)}$ (@thm:berg-transform).
- Với một trọng $e^{-\varphi}$, lý thuyết vẫn như vậy, và $\log K_\varphi(z, z)$ đa điều hòa dưới (@prop:berg-weight).
- Trên một miền Reinhardt, các đơn thức là một hệ trực giao đầy đủ (@prop:berg-reinhardt). Từ đó ta có nhân của hình cầu và của đa đĩa (@prop:berg-ball), của một ellipsoid và của tam giác Hartogs.
- Mêtric Bergman có ma trận $\partial_j \bar\partial_k \log K_\Omega(z, z)$. Trên một tập mở bị chặn, mêtric này dương, và các ánh xạ song chỉnh hình giữ nguyên mêtric này (@thm:berg-metric). Mêtric này đầy đủ nếu $\lvert f \rvert^2 / K_\Omega(z, z) \to 0$ ở biên với mọi $f \in A^2(\Omega)$ (@prop:berg-complete).
- Tại một điểm biên giả lồi mạnh của một tập mở giả lồi bị chặn, $d^{\, n+1} K_\Omega \to \frac{n!}{4 \pi^n} \prod_j \lambda_j$ dọc theo pháp tuyến, với các trị riêng của dạng Levi (@thm:berg-boundary). Chỉ phần của tập này ở gần điểm đó là quan trọng (@lem:berg-local).
- Một hàm CR thỏa mãn các phương trình Cauchy-Riemann tiếp xúc (@def:berg-cr). Một hàm trơn là hàm CR khi và chỉ khi hàm đó có một thác triển trơn $f_1$ với $\bar\partial f_1 = 0$ trên siêu mặt (@prop:berg-cr).
- Dạng Levi là phần của $[L, \bar L]$ ở ngoài không gian tiếp xúc phức (@prop:berg-commutator).
- Cho $n \ge 2$, và giả sử phần bù của $\overline\Omega$ liên thông. Mỗi hàm CR trơn trên $\partial\Omega$ là giá trị biên của một hàm chỉnh hình (@thm:berg-bochner).
- Ở gần một điểm của $\mathbb{C}^2$ có dạng Levi dương, một hàm CR thác triển được sang phía $\rho < 0$ (@thm:berg-lewy-extension).
- Nếu phương trình Lewy với vế phải $\psi'(t)$ có một nghiệm thuộc lớp $C^1$ ở gần $0$ thì $\psi$ giải tích thực ở gần $0$ (@thm:berg-lewy). Vậy đối với một số vế phải trơn, phương trình không có nghiệm.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $A^2(\Omega)$ | không gian Bergman, với tích trong $(g, f) = \int \bar g f$ | @sec:berg-kernel |
| $K_\Omega(z, w)$, $K_w$ | nhân Bergman, và hàm $K_\Omega(\cdot, w)$ | @sec:berg-kernel |
| $P_\Omega$ | phép chiếu Bergman | @sec:berg-kernel |
| $A^2(\Omega, \varphi)$, $K_\varphi$ | không gian và nhân đối với trọng $e^{-\varphi}$ | @sec:berg-kernel |
| $k_\Omega$ | nhân trên đường chéo, $k_\Omega(z) = K_\Omega(z, z)$ | @sec:berg-metric |
| $g_{j\bar k}$, $\lvert v \rvert_z$ | mêtric Bergman, và độ dài của $v$ tại $z$ | @sec:berg-metric |
| $d_\Omega(z, w)$ | khoảng cách Bergman | @sec:berg-metric |
| $G_\Omega$ | định thức của $(g_{j\bar k})$ chia cho $k_\Omega$, một bất biến của các ánh xạ song chỉnh hình | @sec:berg-metric |
| $H_p$ | không gian tiếp xúc phức của một siêu mặt tại $p$ | @sec:berg-hypersurface |
| $L$ | một trường Cauchy-Riemann tiếp xúc | @sec:berg-hypersurface |
| $\bar\partial_b$ | toán tử mà $\bar\partial$ cho ta trên một siêu mặt | @sec:berg-lewy |
