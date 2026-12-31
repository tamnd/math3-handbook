---
title: "Tóm tắt"
source: content/D13-posets-lattices-matroids/13-zaslavsky-theorem/summary.md
source_hash: "ad5a4b7a"
translator: agent
reviewed_by: ""
---

- Ba đường thẳng ở vị trí tổng quát tạo ra $7$ miền, và $1$ miền bị chặn; ba đường thẳng đi qua một điểm tạo ra $6$ miền, và không miền nào bị chặn. Các giá trị $\chi(-1)$ và $\chi(1)$ cho các số này, sai khác về dấu (@sec:zsl-opening).
- Hai điểm nằm ngoài các siêu phẳng nằm trong cùng một miền nếu không siêu phẳng nào cắt đoạn thẳng nối chúng, tức là nếu chúng có cùng vectơ dấu (@def:zsl-region). Các miền là mở và lồi (@prop:zsl-convex). Một miền là bị chặn tương đối nếu mỗi $f_H$ đều bị chặn trên nó (@def:zsl-bounded), và điều này nghĩa là bị chặn trong dạng cốt yếu (@prop:zsl-essential).
- Thêm một siêu phẳng thì số miền tăng thêm số miền của sắp xếp hạn chế, và các miền bị chặn tương đối theo cùng quy tắc đó khi hạng không giảm (@lem:zsl-recursion). Vậy $R(\mathcal{A}) = (-1)^n \chi(\mathcal{A}, -1)$ và $B(\mathcal{A}) = (-1)^{\operatorname{rank} \mathcal{A}} \chi(\mathcal{A}, 1)$. Đây là định lý Zaslavsky (@thm:zsl-zaslavsky).
- Ở vị trí tổng quát, $R = \sum_{i \le n} \binom{m}{i}$ và, với $m \ge 1$, $B = \binom{m-1}{n}$ (@cor:zsl-general-position). Các sắp xếp bện, Shi, Catalan, Linial và nửa thứ tự trong $\mathbb{R}^3$ lần lượt có $6$, $16$, $30$, $7$ và $19$ miền (@sec:zsl-counting).
- Các miền của một sắp xếp của một đồ thị là các định hướng không chu trình của đồ thị, nên số các miền đó bằng $(-1)^n P(G, -1)$ (@prop:zsl-orientations). Các miền của sắp xếp bện là $n!$ thứ tự, và các tường của nó là các phép đổi chỗ của Chương 2 (@sec:zsl-orientations).
- Các mặt có số chiều $k$ là các miền của các sắp xếp trong các không gian giao có số chiều $k$ (@def:zsl-face). Số các mặt đó là $f_k = \sum_{\dim x = k} \sum_{y \ge x} \lvert \mu(x, y) \rvert$ (@thm:zsl-faces), và $\sum_k (-1)^k f_k = (-1)^n$ (@cor:zsl-euler).
- Bất biến beta $\beta(M) = (-1)^{r-1} \chi'(M, 1)$ tuân theo phép xóa và phép co, bằng không trên các tổng trực tiếp, và dương chính xác với các matroid liên thông không có phần tử khuyên trên một tập khác rỗng (@def:zsl-beta, @thm:zsl-beta). Khi một siêu phẳng của một sắp xếp tâm đi ra vô cực, có $\beta(M)$ miền bị chặn tương đối, với mọi cách chọn siêu phẳng đó (@cor:zsl-infinity).
- Phép đỗ xe vòng tròn của Pollak chỉ ra rằng có $(n + 1)^{n-1}$ hàm đỗ xe độ dài $n$ (@def:zsl-parking, @thm:zsl-parking). Đây cũng là số miền của $\mathcal{S}_n$ và số cây trên $n + 1$ đỉnh. Cách gán nhãn của Pak và Stanley là một song ánh từ tập các miền lên tập các hàm đỗ xe (@thm:zsl-pak-stanley).
- Trên $\mathbb{C}$, theo Orlik và Solomon, phần bù của một sắp xếp tâm có đa thức Poincaré $\sum_X \mu(X) (-t)^{r(X)}$ (@thm:zsl-orlik-solomon). Giá trị của nó tại $1$ là số miền của sắp xếp thực có cùng các phương trình (@sec:zsl-outlook).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $f_H$ | hàm $f_H(x) = a_H \cdot x - b_H$ của phương trình được chọn cho một siêu phẳng $H$ | @sec:zsl-regions |
| $\bigcup \mathcal{A}$ | hợp của các siêu phẳng của một sắp xếp $\mathcal{A}$ | @sec:zsl-regions |
| $\sigma(x)$ | vectơ dấu của một điểm $x$ nằm ngoài các siêu phẳng, với các thành phần $\sigma_H(x)$ | @sec:zsl-regions |
| $R(\mathcal{A})$ | số miền của một sắp xếp thực $\mathcal{A}$ | @sec:zsl-regions |
| $B(\mathcal{A})$ | số miền bị chặn tương đối của một sắp xếp thực $\mathcal{A}$ | @sec:zsl-regions |
| $o_C$ | định hướng không chu trình của một đồ thị $G$ cho bởi một miền $C$ của $\mathcal{A}_G$ | @sec:zsl-orientations |
| $C_w$ | miền của sắp xếp bện có $x_{w(1)} < \dots < x_{w(n)}$, với một hoán vị $w$ | @sec:zsl-orientations |
| $\varphi_x$ | một song ánh afin từ $\mathbb{R}^{\dim x}$ lên một không gian giao $x$ | @sec:zsl-faces |
| $\mathcal{A}^x$ | sắp xếp trong $\mathbb{R}^{\dim x}$ gồm các siêu phẳng $\varphi_x^{-1}(K \cap x)$ | @sec:zsl-faces |
| $x(z)$ | giao của các siêu phẳng chứa một điểm $z$ | @sec:zsl-faces |
| $f_k(\mathcal{A})$ | số mặt có số chiều $k$ của một sắp xếp $\mathcal{A}$ | @sec:zsl-faces |
| $\beta(M)$ | bất biến $\beta$ của một matroid $M$ | @sec:zsl-beta |
| $S(N)$ | tổng $\sum_A (-1)^{\lvert A \rvert} r_N(A)$ trên các tập con của tập nền của một matroid $N$ | @sec:zsl-beta |
| $\theta$ | song ánh afin từ $\mathbb{R}^{n-1}$ lên siêu phẳng song song với $H$ đi qua một điểm $p$ | @sec:zsl-beta |
| $c_K$ | vectơ $(a_K \cdot w_1, \dots, a_K \cdot w_{n-1})$ với một cơ sở $w_1, \dots, w_{n-1}$ của $H$ | @sec:zsl-beta |
| $K^{\theta}$ | siêu phẳng $\theta^{-1}(K)$ của $\mathbb{R}^{n-1}$ | @sec:zsl-beta |
| $\mathcal{D}_H$ | sắp xếp trong $\mathbb{R}^{n-1}$ gồm các siêu phẳng $K^{\theta}$ với $K \neq H$ | @sec:zsl-beta |
| $\Phi$ | song ánh tuyến tính $(y, s) \mapsto s p + y_1 w_1 + \dots + y_{n-1} w_{n-1}$ từ $\mathbb{R}^n$ lên $\mathbb{R}^n$ | @sec:zsl-beta |
| $\mathrm{PF}_n$ | tập các hàm đỗ xe độ dài $n$ | @sec:zsl-shi |
| $e(w)$ | chỗ còn trống sau phép đỗ xe vòng tròn của một dãy $w$ | @sec:zsl-shi |
| $w + k$ | dãy các số $w_i + k$, lấy theo modulo $n + 1$ trong $\{1, \dots, n + 1\}$ | @sec:zsl-shi |
| $R_0$ | miền của $\mathcal{S}_n$ có $x_1 > x_2 > \dots > x_n > x_1 - 1$ | @sec:zsl-shi |
| $\lambda(R)$ | nhãn Pak và Stanley của một miền $R$ của $\mathcal{S}_n$ | @sec:zsl-shi |
| $M_{\mathcal{A}}$ | phần bù trong $\mathbb{C}^{\ell}$ của một sắp xếp phức tâm $\mathcal{A}$ | @sec:zsl-outlook |
| $b_i(M_{\mathcal{A}})$ | các số Betti của $M_{\mathcal{A}}$ | @sec:zsl-outlook |
| $\pi(\mathcal{A}, t)$ | đa thức Poincaré $\sum_i b_i(M_{\mathcal{A}}) t^i$ của $M_{\mathcal{A}}$ | @sec:zsl-outlook |
| $\mathcal{A}_{\mathbb{R}}$ | sắp xếp thực có cùng các phương trình với một sắp xếp phức $\mathcal{A}$ | @sec:zsl-outlook |
