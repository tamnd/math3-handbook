---
title: "Tóm tắt"
source: content/N7-functional-analysis/12-schwartz-distributions/summary.md
source_hash: "234c9989"
translator: agent
reviewed_by: ""
---

- Một nửa chuẩn là một chuẩn có thể triệt tiêu trên các vectơ khác không (@def:lcvx-seminorm). Một họ nửa chuẩn tách điểm cho một không gian lồi địa phương (@def:lcvx-locally-convex). Một ánh xạ tuyến tính liên tục khi và chỉ khi mỗi nửa chuẩn ở đích bị chặn bởi hữu hạn nửa chuẩn ở nguồn (@prop:lcvx-continuity), và định lý Hahn-Banach đúng (@thm:lcvx-hahn-banach). Không có chuẩn nào trên $\mathbb{R}^{\mathbb{N}}$ liên tục (@cor:lcvx-no-norm).
- Một họ đếm được cho mêtric @eq:lcvx-metric (@thm:lcvx-frechet-metric). Một không gian đầy đủ loại này là một không gian Fréchet (@def:lcvx-frechet), và các định lý ánh xạ mở và Banach-Steinhaus đúng trong nó (@thm:lcvx-frechet-baire).
- Hàm bướu trơn và có giá compact (@prop:lcvx-bump). Các hàm thử $\mathcal{D}(\Omega)$ hội tụ với các giá nằm trong cùng một tập compact và với mọi đạo hàm hội tụ đều (@def:lcvx-test-function). Các hàm làm trơn biến một hàm thành hàm trơn, và chứng tỏ rằng $C_c^\infty(\Omega)$ trù mật trong $L^p(\Omega)$ (@thm:lcvx-mollifier-density).
- Một phân bố là một dạng tuyến tính trên $C_c^\infty(\Omega)$ với chặn @eq:lcvx-distribution-bound (@def:lcvx-distribution). Các hàm khả tích địa phương, các độ đo, $\delta_a$ và $\operatorname{pv} \frac{1}{x}$ là các phân bố (@prop:lcvx-function-determined, @prop:lcvx-principal-value). Cấp có thể vô hạn (@prop:lcvx-order), và một phân bố có giá tại một điểm là một tổng hữu hạn các đạo hàm của $\delta$ (@prop:lcvx-point-support).
- Mỗi phân bố có mọi đạo hàm, với $\langle \partial^\alpha u, \varphi \rangle = (-1)^{|\alpha|} \langle u, \partial^\alpha \varphi \rangle$ (@def:lcvx-derivative). Vậy $H' = \delta$ và $(\log |x|)' = \operatorname{pv} \frac{1}{x}$ (@prop:lcvx-heaviside). Các giới hạn yếu cho $\sin(n x) \to 0$ và $n \mathbf{1}_{[0, 1/n]} \to \delta$ (@prop:lcvx-limits).
- Một nghiệm cơ bản thỏa mãn $L E = \delta$ (@def:lcvx-fundamental). Với toán tử Laplace trong mặt phẳng và trong không gian, đó là $\frac{1}{2\pi} \log |x|$ và $-\frac{1}{4 \pi |x|}$ (@thm:lcvx-fundamental-laplace). Khi đó $u = E * f$ giải $L u = f$ (@prop:lcvx-solve), và mỗi toán tử với hệ số hằng có một nghiệm cơ bản (@thm:lcvx-malgrange-ehrenpreis).
- Các hàm chỉnh hình $H(U)$ trên một tập mở khác rỗng $U$ lập thành một không gian Fréchet mà trong đó các tập đóng bị chặn là compact, nên không có chuẩn nào cho tôpô của nó (@prop:lcvx-holomorphic-frechet).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $X'$ | các dạng tuyến tính liên tục trên một không gian lồi địa phương $X$ | @sec:lcvx-seminorms |
| $C_c^\infty(\Omega)$ | các hàm trơn có giá compact trong $\Omega$ | @sec:lcvx-test-functions |
| $\mathcal{D}_K$ | các hàm thử có giá nằm trong một tập compact $K$, với các chuẩn $p_m$ | @sec:lcvx-test-functions |
| $\mathcal{D}(\Omega)$ | không gian các hàm thử trên một tập mở $\Omega$ | @sec:lcvx-test-functions |
| $\rho_\varepsilon$ | hàm làm trơn $\varepsilon^{-n} \rho(x / \varepsilon)$ | @sec:lcvx-test-functions |
| $\mathcal{D}'(\Omega)$ | không gian các phân bố trên một tập mở $\Omega$ | @sec:lcvx-distributions |
| $\langle u, \varphi \rangle$ | giá trị của một phân bố $u$ tại một hàm thử $\varphi$ | @sec:lcvx-distributions |
| $\delta_a$ | delta Dirac tại $a$, với $\langle \delta_a, \varphi \rangle = \varphi(a)$ | @sec:lcvx-distributions |
| $\operatorname{pv} \frac{1}{x}$ | giá trị chính của $1/x$, một phân bố trên $\mathbb{R}$ | @sec:lcvx-distributions |
| $\operatorname{supp} u$ | giá của một phân bố $u$ | @sec:lcvx-distributions |
| $\partial^\alpha u$ | đạo hàm của một phân bố $u$ | @sec:lcvx-derivatives |
| $H$ | hàm Heaviside, tức hàm chỉ thị của $(0, \infty)$ | @sec:lcvx-derivatives |
| $u * f$ | tích chập của một phân bố và một hàm thử | @sec:lcvx-fundamental |
| $H(U)$ | không gian các hàm chỉnh hình trên một tập mở khác rỗng $U$ | @sec:lcvx-link-n5 |
