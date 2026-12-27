---
title: "Tóm tắt"
source: content/G16-symplectic-geometry/11-capacities-hofer/summary.md
source_hash: "628403ed"
translator: agent
reviewed_by: ""
---

- Một dung lượng là một kích thước của các tập trong $\mathbb{R}^{2n}$, đơn điệu dưới các phép nhúng symplectic, đổi tỉ lệ như một diện tích, và cho $\pi$ với $B^{2n}(1)$ và $Z(1)$ (@def:hofr-capacity). Bề rộng $w_G$ là dung lượng nhỏ nhất và $c_Z$ là dung lượng lớn nhất (@prop:hofr-extremal).
- Mọi dung lượng cho $\min_j a_j$ với $E(a)$ và $P(a)$ (@prop:hofr-ellipsoid). Vậy hai ellipsoid có cùng thể tích có thể có các dung lượng khác nhau.
- Dung lượng Hofer-Zehnder là cận trên đúng của $\max H$ trên các hàm không có quỹ đạo đóng nhanh (@def:hofr-hz-capacity). Nó là một dung lượng theo @thm:nsqz-periodic (@thm:hofr-hz).
- Nếu một dải các mức có dung lượng hữu hạn, thì một tập trù mật các mức của nó mang quỹ đạo đóng (@thm:hofr-dense-orbits). Một siêu mặt compact kiểu tiếp xúc trong $\mathbb{R}^{2n}$ mang một quỹ đạo đóng (@thm:hofr-weinstein-rn).
- Một vi phôi là giới hạn đều của các vi phôi symplectic thì là symplectic (@thm:hofr-eliashberg-gromov). Chứng minh so sánh một ánh xạ với đạo hàm của nó trên các ellipsoid nhỏ (@lem:hofr-cover).
- Chuẩn Hofer của một ánh xạ Hamilton là cận dưới đúng của $\int_0^1 \operatorname{osc} H_t \, dt$ (@def:hofr-hofer-norm). Khoảng cách $\lVert \varphi^{-1}\psi \rVert$ bất biến dưới các phép nhân bên trái và bên phải (@cor:hofr-bi-invariant).
- Một phép trượt dời $B^{2n}(r)$ khỏi chính nó với năng lượng $\pi r^2$ (@prop:hofr-displace-ball), và không ánh xạ nào làm được điều đó với năng lượng nhỏ hơn $\frac12\pi r^2$ (@thm:hofr-energy-capacity). Vậy khoảng cách Hofer trên $\operatorname{Ham}(\mathbb{R}^{2n})$ là một mêtric (@cor:hofr-nondegenerate).
- Hình cầu nhỏ nhất chứa một ảnh symplectic của $E(1, a)$ đi theo một cầu thang với các số Fibonacci cho đến $\tau^4$, và theo thể tích từ $\frac{289}{36}$ trở lên (@thm:hofr-staircase).
- Bất đẳng thức của Viterbo $c(K)^n \le n!\operatorname{vol}(K)$ sai với tích của hai ngũ giác (@thm:hofr-pentagon). Với $c_{EHZ}$ trên các tích đối xứng $K \times K^\circ$ nó tương đương với giả thuyết Mahler.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
|---|---|---|
| $c$ | một dung lượng symplectic | @sec:hofr-capacities |
| $w_G(A)$ | bề rộng Gromov, cận trên đúng của $\pi r^2$ trên các hình cầu nhúng được vào | @sec:hofr-capacities |
| $c_Z(A)$ | dung lượng trụ | @sec:hofr-capacities |
| $P(a)$ | đa đĩa $\{ \pi\lvert z_j\rvert^2 < a_j \}$ | @sec:hofr-capacities |
| $m(H)$ | giá trị lớn nhất của $H$ | @sec:hofr-hofer-zehnder |
| $c_{HZ}(U)$ | dung lượng Hofer-Zehnder | @sec:hofr-hofer-zehnder |
| $\operatorname{osc} f$ | dao độ $\max f - \min f$ | @sec:hofr-norm |
| $L(H)$ | độ dài Hofer $\int_0^1 \operatorname{osc} H_t \, dt$ | @sec:hofr-norm |
| $\lVert \varphi \rVert$ | chuẩn Hofer của một ánh xạ Hamilton | @sec:hofr-norm |
| $d(\varphi, \psi)$ | khoảng cách Hofer $\lVert \varphi^{-1}\psi \rVert$ | @sec:hofr-norm |
| $e(A)$ | năng lượng dời của một tập | @sec:hofr-energy |
| $s(a)$ | cận dưới đúng của các $\mu$ sao cho $E(1, a)$ nhúng symplectic được vào hình cầu $E(\mu, \mu)$ | @sec:hofr-staircase |
| $N(a, b)$ | các số $ia + jb$ theo thứ tự tăng dần | @sec:hofr-staircase |
| $c_{EHZ}(K)$ | dung lượng Ekeland-Hofer-Zehnder của một miền lồi | @sec:hofr-viterbo |
| $h_T$ | hàm tựa của $T$ | @sec:hofr-viterbo |
| $K^\circ$ | vật đối cực của $K$ | @sec:hofr-viterbo |
