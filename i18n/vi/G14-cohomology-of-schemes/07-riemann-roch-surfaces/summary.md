---
title: "Tóm tắt"
source: content/G14-cohomology-of-schemes/07-riemann-roch-surfaces/summary.md
source_hash: "927e85a5"
translator: agent
reviewed_by: ""
---

- Trên một mặt xạ ảnh trơn $X$, số $\mathcal{L} \cdot \mathcal{M} = \chi(\mathcal{O}_X) - \chi(\mathcal{L}^{-1}) - \chi(\mathcal{M}^{-1}) + \chi(\mathcal{L}^{-1} \otimes \mathcal{M}^{-1})$ là đối xứng và song tuyến tính trên $\operatorname{Pic} X$. Với một đường cong $C$, số này là $C \cdot \mathcal{M} = \deg\mathcal{M}|_C$ (@thm:rrsf-pairing). Với hai đường cong không có thành phần chung, nó là một tổng các số địa phương (@prop:rrsf-local).
- Định lý Riemann-Roch là $\chi(D) = \frac{1}{2}D \cdot (D - K) + \chi(\mathcal{O}_X)$ (@thm:rrsf-riemann-roch). Công thức liên hợp là $2p_a(C) - 2 = C \cdot (C + K)$ (@cor:rrsf-adjunction). Nếu $D^2 > 0$ và $D \cdot H > 0$ thì một bội của $D$ là hữu hiệu (@cor:rrsf-effective).
- Một vành địa phương chính quy có số chiều $2$ là một miền phân tích duy nhất (@thm:rrsf-factorial). Vậy mỗi ước Weil trên một mặt trơn có các phương trình địa phương (@cor:rrsf-divisors).
- Phép nổ tại một điểm thêm vào một đường cong $E \cong \mathbb{P}^1$ với $E^2 = -1$. Nhóm Picard có thêm một hạng tử trực tiếp $\mathbb{Z}$, và $K_{\widetilde{X}} \sim \pi^\ast K_X + E$ (@thm:rrsf-blow-up). Qua phép nổ, $p_a$ của một đường cong có bội $m$ giảm $\frac{m(m - 1)}{2}$ (@cor:rrsf-multiplicity). Sau hữu hạn phép nổ, biến đổi ngặt là trơn (@cor:rrsf-resolution).
- Trên mặt phẳng được nổ tại sáu điểm, có $27$ lớp với $D^2 = -1$ và $K \cdot D = -1$ (@prop:rrsf-six-points).
- Nếu $H$ là dồi dào và $D \cdot H = 0$ thì $D^2 \leq 0$, với đẳng thức chỉ khi $D \equiv 0$ (@thm:rrsf-hodge-index). Vậy $D^2H^2 \leq (D \cdot H)^2$ (@cor:rrsf-hodge-inequality).
- Ước $D$ là dồi dào khi và chỉ khi $D^2 > 0$ và $D \cdot C > 0$ với mọi đường cong $C$ (@thm:rrsf-nakai-moishezon). Từ điều kiện thứ hai không suy ra điều kiện thứ nhất (@ex:rrsf-mumford).
- Một ước $D$ trên $C \times C'$ có các tích $a$ và $b$ với các thớ của hai phép chiếu thì có $D^2 \leq 2ab$ (@prop:rrsf-castelnuovo-severi). Điều này cho ta $|N - (q + 1)| \leq 2g\sqrt{q}$ với một đường cong có giống $g$ trên $\mathbb{F}_q$ (@thm:rrsf-weil-bound).
- Một phép nổ giữ nguyên $\chi(\mathcal{O}_X)$, $q$ và $p_g$, và nó làm $K^2$ giảm $1$ (@prop:rrsf-birational). Một mặt kẻ hình học trên một đường cong có giống $g$ có $q = g$, $p_g = 0$ và $K^2 = 8(1 - g)$ (@prop:rrsf-ruled). Công thức Noether là $12\chi(\mathcal{O}_X) = K^2 + e(X)$ (@thm:rrsf-noether, chỉ được phát biểu).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C \cdot D$ | số giao của hai ước hoặc hai bó khả nghịch | @sec:rrsf-intersection |
| $K$ | một ước chính tắc của mặt | @sec:rrsf-riemann-roch |
| $h^i(D)$ | số chiều của $H^i(X, \mathcal{O}_X(D))$ | @sec:rrsf-riemann-roch |
| $p_g$ | giống hình học $h^0(X, \omega_X)$ | @sec:rrsf-riemann-roch |
| $q$ | độ bất thường $h^1(X, \mathcal{O}_X)$, và trong @sec:rrsf-weil là số phần tử của một trường hữu hạn | @sec:rrsf-riemann-roch |
| $D \equiv E$ | tương đương số, $D \cdot C = E \cdot C$ với mọi đường cong $C$ | @sec:rrsf-index |
| $\operatorname{Num} X$ | nhóm các ước, sai khác tương đương số | @sec:rrsf-index |
| $\operatorname{NS}(X)$ | nhóm Néron-Severi | @sec:rrsf-index |
| $\Gamma_f$ | đồ thị của một cấu xạ giữa các đường cong, một đường cong trên tích của chúng | @sec:rrsf-weil |
| $e(X)$ | tổng đan dấu $2\chi(\mathcal{O}_X) - \chi(\Omega_X)$ của các số $h^j(X, \Omega_X^i)$ | @sec:rrsf-invariants |
