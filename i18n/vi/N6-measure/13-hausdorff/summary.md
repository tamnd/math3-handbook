---
title: Tóm tắt
source: content/N6-measure/13-hausdorff/summary.md
source_hash: "9b2a27b2"
translator: agent
reviewed_by: ""
---

- Một độ đo ngoài trên một không gian mêtric là độ đo ngoài mêtric nếu nó cộng tính trên các tập cách nhau một khoảng dương (@def:haus-metric-outer). Khi đó mọi tập Borel đều qua được phép thử của Carathéodory (@thm:haus-metric-borel).
- Độ đo Hausdorff $\mathcal{H}^s(E)$ là giới hạn khi $\delta \to 0$ của các tổng nhỏ nhất $\sum_j (\operatorname{diam} U_j)^s$ trên các δ-phủ của $E$ (@def:haus-measure). Nó là một độ đo ngoài mêtric, nên là một độ đo trên các tập Borel (@thm:haus-properties). $\mathcal{H}^0$ là độ đo đếm (@prop:haus-counting).
- Một ánh xạ Lipschitz với hằng số $L$ nhân $\mathcal{H}^s$ với nhiều nhất $L^s$, một phép đẳng cự giữ nguyên nó, và một phép đồng dạng với tỉ số $r$ nhân nó với $r^s$ (@prop:haus-lipschitz, @prop:haus-scaling). Trên $\mathbb{R}$, $\mathcal{H}^1 = m^*$. Trên $\mathbb{R}^n$ Euclid, $\mathcal{H}^n = \kappa_n m_n$ với $1 \le \kappa_n \le n^{n/2}$ (@prop:haus-lebesgue-line). Thật ra $\kappa_n = 2^n/\alpha_n$, điều mà ta phát biểu không chứng minh. Với khoảng cách $d_\infty$, $\mathcal{H}^n = m_n$.
- $\mathcal{H}^s(E)$ nhảy từ $\infty$ xuống $0$ tại một giá trị của $s$, đó là số chiều Hausdorff (@thm:haus-jump, @def:haus-dimension). Nó đơn điệu, ổn định đếm được và không tăng qua các ánh xạ Lipschitz (@prop:haus-countable-stability). Các tập đếm được có số chiều $0$, và các tập mở khác rỗng của $\mathbb{R}^n$ có số chiều $n$. Các đường cong lớp $C^1$ có đạo hàm khác không có số chiều $1$ (@ex:haus-dimension-examples).
- Số chiều đồng dạng của các tỉ số $r_i$ là nghiệm $s$ của $\sum_i r_i^s = 1$ (@def:haus-similarity-dimension, @alg:haus-similarity). Tập hút $F$ của các phép đồng dạng có $\mathcal{H}^s(F) \le (\operatorname{diam} F)^s$. Dưới điều kiện tập mở, $\dim_H F = s$, điều mà ta phát biểu không chứng minh (@thm:haus-self-similar).
- Nguyên lý phân bố khối lượng cho các cận dưới (@thm:haus-mass-distribution). Với độ đo Cantor nó cho $\frac12 \le \mathcal{H}^s(C) \le 1$ khi $s = \log 2/\log 3$ (@prop:haus-cantor).
- Số chiều đếm hộp đếm các khối lập phương của một lưới cạnh $\delta$ cắt một tập (@def:haus-box-dimension), và $\dim_H \le \underline{\dim}_B \le \overline{\dim}_B$ (@thm:haus-box-compare). Các số hữu tỉ của $[0, 1]$ có số chiều đếm hộp $1$ và số chiều Hausdorff $0$. Với một tập tự đồng dạng có các tỉ số bằng nhau và thỏa điều kiện tập mở, hai số chiều bằng nhau, và hệ số góc của một đường khớp log-log ước lượng chúng (@alg:haus-box-count).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\operatorname{diam} A$, $\operatorname{dist}(A, B)$ | đường kính của một tập, và khoảng cách giữa hai tập | @sec:haus-metric-outer |
| $\mathcal{H}^s_\delta$, $\mathcal{H}^s$ | các tổng Hausdorff với các phủ có đường kính không quá $\delta$, và độ đo Hausdorff $s$ chiều | @sec:haus-measure |
| $\alpha_n$, $\kappa_n$ | thể tích của hình cầu đơn vị trong $\mathbb{R}^n$, và hằng số với $\mathcal{H}^n = \kappa_n m_n$ | @sec:haus-measure |
| $m_n(E)$ | độ đo Lebesgue của một tập $E \subseteq \mathbb{R}^n$, từ Chương 3 | @sec:haus-measure |
| $\dim_H E$ | số chiều Hausdorff của $E$ | @sec:haus-dimension |
| $\varphi(s)$ | tổng $\sum_i r_i^s$ của các lũy thừa của các tỉ số | @sec:haus-self-similar |
| $\mu_c$ | độ đo Cantor, có hàm phân phối là hàm Cantor $c$ | @sec:haus-self-similar |
| $N_\delta(E)$ | số khối lập phương lưới có cạnh $\delta$ cắt $E$ | @sec:haus-box |
| $\underline{\dim}_B E$, $\overline{\dim}_B E$, $\dim_B E$ | số chiều đếm hộp dưới, trên và thông thường | @sec:haus-box |
