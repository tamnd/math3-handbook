---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/07-abel-jacobi/summary.md
source_hash: "7bd67943"
translator: agent
reviewed_by: ""
---

- Một cơ sở đồng điều chính tắc có các số giao $a_i \cdot b_j = \delta_{ij}$ và $a_i \cdot a_j = b_i \cdot b_j = 0$. Mỗi mặt compact đều có một cơ sở như vậy, và trên $y^2 = h(x)$ nó đến từ các chu trình trên các đoạn thẳng giữa các nghiệm của $h$ (@prop:ajac-intersection, @def:ajac-canonical-basis, @lem:ajac-crossing, @prop:ajac-hyperelliptic-basis).
- Với các dạng đóng, $\int_X \theta \wedge \eta = \sum_i (A_i(\theta) B_i(\eta) - B_i(\theta) A_i(\eta))$. Với một $\omega \neq 0$ chỉnh hình, số $\operatorname{Im} \sum_i \overline{A_i(\omega)} B_i(\omega)$ là dương (@thm:ajac-bilinear).
- Các vi phân chỉnh hình có một cơ sở chuẩn hóa với $\int_{a_k} \omega_j = \delta_{kj}$. Ma trận chu kỳ $Z_{kj} = \int_{b_k} \omega_j$ đối xứng và có phần ảo xác định dương (@prop:ajac-normalized, @def:ajac-period-matrix, @prop:ajac-symmetric, @prop:ajac-positive, @alg:ajac-periods).
- Các vectơ chu kỳ lập thành một lưới $\Lambda$ trong $\mathbb{C}^g$. Đa tạp Jacobi là xuyến phức $\mathbb{C}^g/\Lambda$, và ánh xạ Abel-Jacobi lấy tích phân các vi phân từ một điểm gốc (@thm:ajac-lattice, @def:ajac-jacobian, @def:ajac-abel-jacobi, @prop:ajac-torus-period).
- Định lý Abel: một ước $D$ bậc $0$ là ước của một hàm khi và chỉ khi $A(D) = 0$. Khi $g \geq 1$, ánh xạ Abel-Jacobi nhúng $X$ vào đa tạp Jacobi của nó (@prop:ajac-trace, @lem:ajac-weak-solution, @thm:ajac-abel, @thm:ajac-embedding).
- Phép nghịch đảo Jacobi: khi $g \geq 1$, mỗi điểm của đa tạp Jacobi có dạng $A(p_1) + \dots + A(p_g)$. Vậy các lớp ước bậc $0$ lập thành đa tạp Jacobi (@def:ajac-symmetric-power, @prop:ajac-symmetric-power, @thm:ajac-inversion, @prop:ajac-classes).
- Mỗi mặt Riemann compact giống $1$ song chỉnh hình với một xuyến $\mathbb{C}/\Lambda$ (@thm:ajac-genus-one).
- Hàm theta Riemann hội tụ vì $\operatorname{Im} Z$ xác định dương. Nó tuần hoàn dưới $\mathbb{Z}^g$ và tựa tuần hoàn dưới $Z\mathbb{Z}^g$. Khi giống bằng $1$, nó có một không điểm đơn modulo lưới (@def:ajac-theta, @prop:ajac-theta-converges, @prop:ajac-theta-periodicity, @prop:ajac-theta-zero, @alg:ajac-theta).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $a \cdot b$ | số giao của hai lớp trong $H_1(X, \mathbb{Z})$ | @sec:ajac-homology-basis |
| $A_i(\theta)$ | tích phân của một dạng đóng $\theta$ trên chu trình $a_i$ | @sec:ajac-bilinear |
| $B_i(\theta)$ | tích phân của một dạng đóng $\theta$ trên chu trình $b_i$ | @sec:ajac-bilinear |
| $Z$ | ma trận chu kỳ, với $Z_{kj} = \int_{b_k} \omega_j$ | @sec:ajac-bilinear |
| $\Pi(c)$ | vectơ các tích phân của $\omega_1, \dots, \omega_g$ trên $c$ | @sec:ajac-jacobian |
| $\Lambda$ | lưới các vectơ $\Pi(c)$ trong $\mathbb{C}^g$ | @sec:ajac-jacobian |
| $\operatorname{Jac} X$ | đa tạp Jacobi $\mathbb{C}^g/\Lambda$ của $X$ | @sec:ajac-jacobian |
| $A(p)$, $A(D)$ | ánh xạ Abel-Jacobi, và mở rộng của nó cho các ước | @sec:ajac-jacobian |
| $\operatorname{Sym}^d X$ | lũy thừa đối xứng cấp $d$, gồm các ước hữu hiệu bậc $d$ | @sec:ajac-inversion |
| $\theta(z, Z)$ | hàm theta Riemann | @sec:ajac-theta |
