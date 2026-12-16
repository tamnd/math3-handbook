---
title: "Tóm tắt"
source: content/C1-numerical-analysis/03-interpolation/summary.md
source_hash: "d6ffcc14"
translator: agent
reviewed_by: ""
---

- Với các nút phân biệt, có đúng một đa thức nội suy trong $\mathcal{P}_n$; định thức Vandermonde là $\prod_{i < j} (x_j - x_i)$ (@def:itp-vandermonde, @prop:itp-vandermonde-det), nhưng cơ sở đơn thức có điều kiện xấu (@fig:itp-vandermonde).
- Công thức trọng tâm tính giá trị đa thức nội suy bằng $O(n)$ phép toán từ các trọng số $w_j = 1/\ell'(x_j)$ (@def:itp-node-polynomial, @prop:itp-barycentric). Các trọng số cách đều là $(-1)^{j} \binom{n}{j}$, các trọng số Chebyshev là $(-1)^{j} \delta_j$ (@prop:itp-weights-equispaced, @prop:itp-weights-chebyshev).
- Tỉ sai phân là đối xứng và thỏa mãn một hệ thức truy hồi (@prop:itp-divided-symmetric); chúng cho dạng Newton (@prop:itp-newton), và $f[x_0, \dots, x_n] = f^{(n)}(\xi)/n!$ (@thm:itp-divided-mean).
- Sai số là $f^{(n + 1)}(\xi) \ell(x)/(n + 1)!$ (@thm:itp-error). Với các nút cách đều, $\lvert \ell \rvert$ gần hai đầu lớn hơn ở giữa khoảng $2^{n}$ lần.
- Phép nội suy sai khác xấp xỉ tốt nhất trong phạm vi một thừa số $1 + \Lambda_n$ (@thm:itp-lebesgue). $\Lambda_n$ tăng như $2^{n}$ với các điểm cách đều, điều này giải thích hiện tượng Runge, và như $\log n$ với các điểm Chebyshev (@prop:itp-chebyshev-log).
- Phép nội suy Hermite cho giá trị và độ dốc có một nghiệm duy nhất trong $\mathcal{P}_{2n + 1}$ và sai số $f^{(2n + 2)}(\xi) \ell(x)^2/(2n + 2)!$ (@thm:itp-hermite).
- Một spline bậc ba tự nhiên đến từ một hệ ba đường chéo trội đường chéo (@prop:itp-spline-system) và có $\int s''^2$ nhỏ nhất trong các hàm nội suy (@thm:itp-holladay); spline có ràng buộc đầu mút có sai số $\frac{5}{384} h^4 \lVert f^{(4)} \rVert_\infty$.

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\ell(x)$ | đa thức nút $(x - x_0)(x - x_1) \cdots (x - x_n)$ của các điểm nội suy | @sec:itp-barycentric |
| $f[x_0, \dots, x_k]$ | tỉ sai phân của $f$ tại các nút $x_0, \dots, x_k$ | @sec:itp-newton |
| $\Lambda_n$ | hằng số Lebesgue của $n + 1$ điểm nội suy | @sec:itp-runge |
