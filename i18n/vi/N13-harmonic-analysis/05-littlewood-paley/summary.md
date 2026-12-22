---
title: "Tóm tắt"
source: content/N13-harmonic-analysis/05-littlewood-paley/summary.md
source_hash: "15c47be5"
translator: agent
reviewed_by: ""
---

- Các tổng $\sum_{j \le N} e_{2^j}$ và $\sum_{j \le N} e_j$ có cùng chuẩn trong $L^2$. Trong $L^4$ tổng thứ hai lớn hơn theo một thừa số cỡ $N^{1/4}$ (@ex:hlp-opening).
- Các tổng $\sum a_j r_j$ với các dấu ngẫu nhiên có các chuẩn tương đương trong mọi $L^p$ với $0 < p < \infty$ (@thm:hlp-khinchin). Vậy một toán tử tuyến tính bị chặn cũng bị chặn trên các danh sách hàm (@prop:hlp-marcinkiewicz-zygmund).
- Tổng của các mảnh $\Delta_j f$ là $f$ (@prop:hlp-decomposition), và với $1 < p < \infty$ các chuẩn của $Sf$ và $f$ trong $L^p$ tương đương (@thm:hlp-littlewood-paley).
- Trên đường thẳng các phép cắt sắc tại các lũy thừa của $2$ cho cùng kết quả (@thm:hlp-sharp). Với các khoảng tùy ý chỉ có thể có $p \ge 2$ (@rem:hlp-rubio).
- Với $1 < p, r < \infty$ các hàm cực đại của một danh sách thỏa mãn cận của $L^p$ với các giá trị trong $\ell^r$ (@thm:hlp-fefferman-stein). Tại $r = 1$ cận này sai (@ex:hlp-many-intervals).
- Các chuẩn của $g(f)$, $Af$ và $f$ trong $L^p$ tương đương với $1 < p < \infty$, và $\lVert g(f) \rVert_2 = \frac12 \lVert f \rVert_2$ (@thm:hlp-g-function).
- Nếu các tần số của $f$ nằm trong $|\xi| \le R$, mỗi đạo hàm tốn một thừa số $R$, và bước từ $L^p$ sang $L^q$ tốn một thừa số $R^{n(1/p - 1/q)}$ (@prop:hlp-bernstein).
- Hàm $f$ thuộc $H^s$ khi $\sum_j 2^{2js} \lVert \Delta_j f \rVert_2^2$ hữu hạn. Với $0 < \gamma < 1$, một hàm bị chặn $f$ thuộc $C^{0,\gamma}$ khi và chỉ khi $\lVert \Delta_j f \rVert_\infty \le C 2^{-j\gamma}$ (@thm:hlp-holder).
- Với $f \in L^p(\mathbb{T})$ và $1 < p < \infty$ ta có $S_{2^j} f \to f$ hầu khắp nơi (@thm:hlp-lacunary). Các chuỗi thưa có các chuẩn tương đương trong mọi $L^p$ với $p < \infty$ (@prop:hlp-lacunary-series).
- Biến đổi Fourier nhanh tính các mảnh (@alg:hlp-pieces), và hệ số góc của các lôgarit của độ lớn của chúng cho số mũ Hölder (@alg:hlp-exponent).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $r_j$ | các hàm Rademacher | @sec:hlp-khinchin |
| $\Delta_j f$ | mảnh của $f$ ở các tần số cỡ $2^j$ | @sec:hlp-decomposition |
| $\Delta_{<j} f$ | tổng của các mảnh dưới $j$ | @sec:hlp-decomposition |
| $Sf$ | hàm bình phương của $f$ | @sec:hlp-decomposition |
| $S_I f$ | phần của $f$ có các tần số trong $I$ | @sec:hlp-sharp |
| $D_j f$ | mảnh cắt sắc của $f$ ở các tần số từ $2^j$ đến $2^{j+1}$ | @sec:hlp-sharp |
| $g(f)$ | hàm của Littlewood và Paley từ mở rộng Poisson | @sec:hlp-g-function |
| $Af$ | tích phân diện tích | @sec:hlp-g-function |
| $[f]_\gamma$ | nửa chuẩn Hölder | @sec:hlp-norms |
| $V_j f$ | tổng riêng trơn trên đường tròn | @sec:hlp-lacunary |
