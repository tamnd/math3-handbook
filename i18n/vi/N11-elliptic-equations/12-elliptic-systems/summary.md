---
title: "Tóm tắt"
source: content/N11-elliptic-equations/12-elliptic-systems/summary.md
source_hash: "28210064"
translator: agent
reviewed_by: ""
---

- Một hệ tuyến tính có các hệ số $A_{ij}^{\alpha\beta}$, mỗi cặp thành phần có một ma trận. Hệ này eliptic theo nghĩa mạnh nếu $A\xi : \xi \ge a_0 |\xi|^2$ với mọi ma trận, và eliptic theo nghĩa yếu nếu điều này đúng với các ma trận $p \otimes q$ (@def:esy-legendre). Dạng $|\xi|^2 + t \det \xi$ tách hai điều kiện này (@prop:esy-separate).
- Với điều kiện Legendre-Hadamard và hệ số liên tục, năng lượng cưỡng bức, sai khác một bội của $\int |u|^2$ (@thm:esy-garding).
- Năng lượng đàn hồi chỉ phụ thuộc vào biến dạng $e(u)$. Với giá trị biên bằng $0$, ta có $\int |\nabla u|^2 \le 2 \int |e(u)|^2$ (@thm:esy-korn). Vì thế một vật bị ngàm có đúng một độ dời, cả khi $\lambda$ và $\mu$ có bước nhảy (@cor:esy-elasticity).
- Những gì dựa trên năng lượng và trên hệ số hằng vẫn đúng cho hệ: bất đẳng thức Caccioppoli, tính chính quy $H^2$ với hệ số Lipschitz, và $C^{1,\gamma}$ với hệ số liên tục Hölder (@thm:esy-linear).
- Những gì dựa trên nguyên lý cực đại hoặc trên các tập mức thì không còn đúng. Với $n = N \ge 3$, có một hệ tuyến tính với hệ số bị chặn mà một nghiệm là $x \, |x|^{-\gamma}$ với $\gamma > 1$, và nghiệm này không bị chặn (@thm:esy-de-giorgi).
- Hệ số trơn không giúp được gì nếu chúng phụ thuộc vào $u$. Trường $\frac{x}{|x|}$ là nghiệm của một hệ với hệ số trơn $A(u)$ (@prop:esy-giusti-miranda).
- Nếu năng lượng chuẩn hóa $E(x, r)$ nhỏ với một bán kính nhỏ, thì nó tiến tới $0$ như một lũy thừa của $r$ (@lem:esy-small-energy). Vậy một nghiệm của $\operatorname{div}(A(x, u) \nabla u) = 0$ liên tục Hölder ở ngoài một tập đóng $S$ với $\mathcal{H}^{n-2}(S) = 0$ (@thm:esy-partial).
- Trong mặt phẳng, $S$ rỗng (@cor:esy-plane). Với các ánh xạ vào mặt cầu có năng lượng nhỏ nhất, tập $S$ có số chiều không vượt quá $n - 3$, và $\frac{x}{|x|}$ trên hình cầu trong $\mathbb{R}^3$ cho thấy đây là cận tốt nhất (@rem:esy-schoen-uhlenbeck).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $e(u)$ | biến dạng, phần đối xứng của gradient của một độ dời u, viết là e(u) | @eq:esy-strain |
| $\sigma(u)$ | ứng suất của một vật đàn hồi có độ dời u, viết là \sigma(u) | @eq:esy-stress |
| $\lambda$ | hằng số Lamé thứ nhất, hệ số của divergence trong ứng suất | @eq:esy-stress |
| $\mu$ | hằng số Lamé thứ hai, một nửa hệ số của biến dạng trong ứng suất | @eq:esy-stress |
| $A_{ij}^{\alpha\beta}$ | các hệ số của một hệ eliptic | @eq:esy-coefficients |
| $\xi : \eta$ | tổng các tích của các phần tử tương ứng của hai ma trận cùng kích thước | @sec:esy-opening |
| $\operatorname{sym} \xi$ | phần đối xứng của một ma trận vuông | @sec:esy-opening |
| $p \otimes q$ | ma trận có các phần tử p^\alpha q_i, với một vectơ p của R^N và một vectơ q của R^n, viết là p \otimes q | @sec:esy-ellipticity |
| $\omega$ | hướng x/\|x\| của một điểm x | @sec:esy-counterexample |
| $E(x, r)$ | năng lượng chuẩn hóa, bằng r^(2-n) nhân với tích phân của \|grad u\|^2 trên hình cầu B_r(x), viết là E(x, r) | @eq:esy-scaled-energy |
| $\chi$ | môđun liên tục của các hệ số, một hàm lõm của bình phương khoảng cách | @eq:esy-modulus |
| $S$ | tập kỳ dị của một nghiệm yếu, gồm các điểm mà tại đó năng lượng chuẩn hóa không tiến tới 0 | @eq:esy-singular-set |
