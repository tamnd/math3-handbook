---
title: "Tóm tắt"
source: content/G6-riemann-surfaces/05-divisors-line-bundles/summary.md
source_hash: "e1f56c12"
translator: agent
reviewed_by: ""
---

- Một ước là một tổng hữu hạn các điểm với hệ số nguyên, và bậc của nó là tổng các hệ số. Ước của một hàm khác không trên một mặt compact có bậc $0$, và nó xác định hàm đó sai khác một thừa số hằng (@def:divl-divisor, @def:divl-degree, @def:divl-principal, @thm:divl-principal-degree).
- Hai ước tương đương tuyến tính nếu chúng sai khác nhau ước của một hàm. Các ước chính tắc lập thành một lớp, có bậc $2g - 2$ (@def:divl-linear-equivalence, @def:divl-canonical).
- Trên $\mathbb{P}^1$, một ước là ước chính khi và chỉ khi bậc của nó bằng $0$. Trên $\mathbb{C}/\Lambda$, các điểm của nó còn phải có tổng bằng $0$, và $\operatorname{Cl}^0(\mathbb{C}/\Lambda)$ đẳng cấu với $\mathbb{C}/\Lambda$ (@prop:divl-sphere-classes, @prop:divl-torus-classes).
- Không gian $L(D)$ gồm các hàm $f$ với $\operatorname{div} f + D \geq 0$. Số chiều $l(D)$ của nó chỉ phụ thuộc vào lớp của $D$, bằng $0$ khi $\deg D < 0$ và không quá $\deg D + 1$ khi $\deg D \geq 0$ (@def:divl-space, @thm:divl-dimension-bound).
- Với $\deg D = d > 0$, số chiều $l(D)$ bằng $d + 1$ trên mặt cầu và bằng $d$ trên một xuyến. Trên $y^2 = h(x)$ với $\deg h = 2g + 1$, các $x^i y^j$ với $j \leq 1$ và $2i + (2g + 1) j \leq n$ lập thành một cơ sở của $L(n \infty)$ (@prop:divl-sphere-spaces, @prop:divl-torus-spaces, @prop:divl-hyperelliptic-basis, @alg:divl-basis, @alg:divl-divisor).
- Phân thớ đường $O(D)$ có các hàm chuyển $f_i/f_j$ lấy từ các phương trình địa phương. Các lát cắt chỉnh hình của nó là $L(D)$, và $O(D) \cong O(E)$ khi và chỉ khi $D \sim E$ (@def:divl-line-bundle, @def:divl-bundle-of-divisor, @thm:divl-bundle-divisor).
- Mọi phân thớ đường chỉnh hình trên một mặt compact đều có một lát cắt phân hình khác không, nên nó là một $O(D)$ nào đó. Điều này được phát biểu mà không chứng minh (@thm:divl-meromorphic-section).
- Các lát cắt của $K_X$ là các vi phân. Trên $\mathbb{P}^1$, phân thớ tự nhiên là $O(-1)$ và phân thớ chính tắc là $O(-2)$ (@prop:divl-canonical-bundle, @ex:divl-tautological, @ex:divl-canonical-sphere).
- Bậc của một phân thớ đường có một lát cắt phân hình khác không bằng $\frac{i}{2 \pi} \int_X \bar{\partial} \partial \log h$ với mỗi mêtric Hermite $h$. Mêtric Fubini-Study cho $\deg O(1) = 1$ (@def:divl-bundle-degree, @thm:divl-degree-curvature, @prop:divl-fubini-study).
- Một cơ sở của $L(D)$ với $l(D) = n + 1 \geq 1$ cho một ánh xạ chỉnh hình $\varphi_D$ vào $\mathbb{P}^n$. Nếu $|D|$ không có điểm cơ sở thì kéo lui các siêu phẳng cho các ước trong $|D|$. Trên một xuyến, $|3 [0]|$ cho một phép nhúng thành một đường bậc ba trơn (@def:divl-linear-system, @thm:divl-linear-system-map, @prop:divl-torus-cubic).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{Div}(X)$ | nhóm các ước trên $X$ | @sec:divl-divisors |
| $\deg(D)$ | bậc của ước $D$, cũng viết là $\deg D$; $\deg L$ là bậc của một phân thớ đường $L$ | @sec:divl-divisors |
| $D \ge E$ | ước $D - E$ không có hệ số âm | @sec:divl-divisors |
| $\operatorname{div} f$ | ước của một hàm, một vi phân hoặc một lát cắt của một phân thớ đường | @sec:divl-divisors |
| $D \sim E$ | $D$ và $E$ tương đương tuyến tính | @sec:divl-divisors |
| $\operatorname{Cl}(X)$ | nhóm lớp ước; $\operatorname{Cl}^0(X)$ là phần bậc $0$ | @sec:divl-divisors |
| $K$ | một ước chính tắc | @sec:divl-divisors |
| $S(D)$ | tổng các điểm của một ước trên $\mathbb{C}/\Lambda$ | @sec:divl-divisors |
| $L(D)$, $l(D)$ | không gian các hàm $f$ với $\operatorname{div} f + D \geq 0$, và số chiều của nó | @sec:divl-spaces |
| $O(D)$ | phân thớ đường của $D$; trên $\mathbb{P}^1$, $O(n) = O(n \infty)$ | @sec:divl-bundles |
| $K_X$ | phân thớ chính tắc của $X$ | @sec:divl-bundles |
| $\Theta$ | độ cong $\bar{\partial} \partial \log h_i$ của một mêtric Hermite | @sec:divl-degree |
| $\lvert D \rvert$ | hệ tuyến tính đầy đủ của $D$ | @sec:divl-linear-systems |
| $\varphi_D$ | ánh xạ vào không gian xạ ảnh cho bởi một cơ sở của $L(D)$ | @sec:divl-linear-systems |
