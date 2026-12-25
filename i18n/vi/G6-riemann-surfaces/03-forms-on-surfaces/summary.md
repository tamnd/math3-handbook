---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/03-forms-on-surfaces/summary.md
source_hash: "a9fde773"
translator: agent
reviewed_by: ""
---

- Mỗi $1$-dạng phức trên một mặt Riemann là tổng của một dạng kiểu $(1, 0)$, về mặt địa phương là $f \, dz$, và một dạng kiểu $(0, 1)$, về mặt địa phương là $f \, d\bar{z}$. Một hàm trơn chỉnh hình đúng khi $\bar{\partial} f = 0$ (@def:sdf-type, @def:sdf-dolbeault, @prop:sdf-holomorphic-dbar).
- Một vi phân chỉnh hình hay phân hình về mặt địa phương là $f \, dz$ với $f$ chỉnh hình hay phân hình. Cấp của nó tại một điểm không phụ thuộc vào bản đồ (@def:sdf-holomorphic-differential, @def:sdf-meromorphic-differential, @def:sdf-order).
- Trên $y^2 = h(x)$ giống $g \geq 1$, các vi phân $x^j \, dx/y$ với $0 \leq j \leq g - 1$ chỉnh hình và độc lập. Trên một đường cong phẳng trơn bậc $d \geq 3$, các dạng $P \, dx/f_y$ với $\deg P \leq d - 3$ cũng vậy, và chúng tạo thành một không gian số chiều $(d - 1)(d - 2)/2$ (@prop:sdf-hyperelliptic-differentials, @thm:sdf-plane-curve-differentials).
- Trên một mặt compact giống $g$ có một hàm phân hình khác hằng, mỗi vi phân phân hình khác không đều có bậc $2g - 2$ (@thm:sdf-degree).
- Một dạng kiểu $(1, 0)$ đóng đúng khi nó chỉnh hình. Chu kỳ của một dạng đóng chỉ phụ thuộc vào lớp đồng điều, và dạng đó bằng $dF$ trên $X$ đúng khi mọi chu kỳ đều bằng $0$ (@thm:sdf-closed, @thm:sdf-period-map, @def:sdf-period).
- Các chu kỳ của $dz$ trên $\mathbb{C}/\Lambda$ là $\Lambda$. Một chu kỳ thực của $dx/y$ trên một đường cong bậc ba có ba nghiệm thực là $2 \pi/M(\sqrt{e_1 - e_3}, \sqrt{e_1 - e_2})$ (@ex:sdf-torus-periods, @eq:sdf-agm-period, @alg:sdf-agm, @alg:sdf-loop-integral).
- Thặng dư của một vi phân không phụ thuộc vào bản đồ, và trên một mặt compact tổng các thặng dư bằng $0$ (@def:sdf-residue, @prop:sdf-residue-chart, @thm:sdf-residue-theorem).
- Toán tử sao quay các đối vectơ một góc vuông và chỉ phụ thuộc vào cấu trúc phức. Tích trong $\int \omega \wedge \star \bar{\eta}$ được định nghĩa trên các $1$-dạng trơn có giá compact. Hai kiểu trực giao với nhau, và $i \int \omega \wedge \bar{\omega} > 0$ với mọi vi phân chỉnh hình $\omega$ khác không trên một mặt compact (@def:sdf-star, @prop:sdf-star-conformal, @def:sdf-inner-product, @thm:sdf-positivity, @prop:sdf-orthogonal).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\omega^{1,0}$ | phần kiểu $(1, 0)$ của một $1$-dạng $\omega$; phần kiểu $(0, 1)$ là $\omega^{0,1}$ | @sec:sdf-forms |
| $\partial \omega$ | với một hàm $f$, $\partial f$ là phần kiểu $(1, 0)$ của $df$; với một $1$-dạng, $\partial \omega = d(\omega^{0,1})$ | @sec:sdf-forms |
| $\bar{\partial} \omega$ | toán tử Dolbeault: với một hàm $f$, $\bar{\partial} f$ là phần kiểu $(0, 1)$ của $df$; với một $1$-dạng, $\bar{\partial} \omega = d(\omega^{1,0})$ | @sec:sdf-forms |
| $\Omega(X)$ | không gian vectơ các vi phân chỉnh hình trên $X$ | @sec:sdf-holomorphic |
| $\operatorname{ord}_p \omega$ | cấp của một vi phân phân hình $\omega$ tại $p$ | @sec:sdf-holomorphic |
| $\deg(\omega)$ | tổng các cấp của $\omega$ | @sec:sdf-degree |
| $\operatorname{per}_\omega$ | ánh xạ chu kỳ $H_1(X, \mathbb{Z}) \to \mathbb{C}$ của một dạng đóng $\omega$ | @sec:sdf-integration |
| $\operatorname{Res}_p \omega$ | thặng dư của $\omega$ tại $p$ | @sec:sdf-residues |
| $\star \omega$ | toán tử sao trên các $1$-dạng, $\star (P \, dx + Q \, dy) = - Q \, dx + P \, dy$ | @sec:sdf-star |
| $\langle \omega, \eta \rangle$ | tích trong $\int_X \omega \wedge \star \bar{\eta}$ của các $1$-dạng có giá compact | @sec:sdf-star |
