---
title: Tóm tắt
source: content/N3-real-analysis/01-metric-spaces/summary.md
source_hash: "7a0f4c59"
translator: agent
reviewed_by: ""
---

- Một mêtric trên một tập $X$ là một hàm $d$ với $d(x, y) \ge 0$, dấu bằng chỉ xảy ra khi $x = y$, với $d(x, y) = d(y, x)$, và với bất đẳng thức tam giác $d(x, z) \le d(x, y) + d(y, z)$ (@def:ms-metric-space). Một không gian mêtric là một tập cùng với một mêtric. Từ đó suy ra bất đẳng thức tam giác đảo $|d(x, z) - d(y, z)| \le d(x, y)$ (@prop:ms-reverse-triangle).
- Một tập mang nhiều mêtric. Mặt phẳng có $d_1$, $d_2$ và $d_\infty$, với $d_\infty \le d_2 \le d_1 \le 2 d_\infty$. Mỗi tập có mêtric rời rạc, mỗi phần của một không gian mêtric là một không gian con, và mặt cầu có khoảng cách theo đường tròn lớn.
- Các không gian dãy $\ell^1$, $\ell^2$ và $\ell^\infty$, và không gian $B(X)$ các hàm bị chặn với khoảng cách đều, là các không gian mêtric (@thm:ms-cauchy-schwarz-sequences, @thm:ms-uniform-distance). Trên $C[a, b]$, diện tích giữa hai đồ thị cũng là một mêtric.
- Khoảng cách Hamming đếm số vị trí mà hai từ khác nhau, và khoảng cách chỉnh sửa đếm số phép chỉnh sửa biến một xâu thành một xâu khác (@thm:ms-edit-distance). Một bảng tính khoảng cách chỉnh sửa trong thời gian tỉ lệ với $mn$ (@alg:ms-edit-distance). Một mã có khoảng cách tối thiểu $2e + 1$ sửa được $e$ lỗi, và cận đóng gói giới hạn kích thước của nó (@thm:ms-packing-bound).
- Khoảng cách $p$-adic $|x - y|_p$ trên $\mathbb{Q}$ là một siêu mêtric. Trong một không gian siêu mêtric, mỗi tam giác đều cân, mỗi điểm của một hình cầu là một tâm của nó, và hai hình cầu hoặc rời nhau hoặc lồng nhau (@thm:ms-ultrametric-balls).
- Các hình cầu mở và đóng $B(x, r)$ và $\overline{B}(x, r)$ có nhiều hình dạng. Một tập là bị chặn khi nó nằm trong một hình cầu, điều này xảy ra khi và chỉ khi đường kính của nó hữu hạn. Khoảng cách $d(x, A)$ từ một điểm đến một tập thỏa mãn $|d(x, A) - d(y, A)| \le d(x, y)$ (@prop:ms-distance-to-set-lipschitz).
- Một phép đẳng cự là một toàn ánh giữ nguyên khoảng cách. Các phép đẳng cự của $\mathbb{R}$ là $x \mapsto \pm x + c$. Các mêtric tích trên $X \times Y$ so sánh được với các hệ số, và các mêtric so sánh được có cùng các tập bị chặn (@prop:ms-product-metric).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $d(x, y)$ | khoảng cách giữa hai điểm của một không gian mêtric, giá trị của mêtric của nó; $d(x, A)$ là khoảng cách từ một điểm $x$ đến một tập $A$, cận dưới đúng của các khoảng cách $d(x, a)$ với $a$ thuộc $A$ | @sec:ms-metric-spaces |
| $\ell^p$ | không gian các dãy thực $x$ với $\sum_k \lvert x_k \rvert^p$ hữu hạn, với chuẩn $p$; $\ell^\infty$ là không gian các dãy bị chặn | @sec:ms-function-spaces |
| $d_H(u, v)$ | khoảng cách Hamming của hai từ cùng độ dài, số vị trí mà chúng khác nhau | @sec:ms-hamming |
| $d_E(s, t)$ | khoảng cách chỉnh sửa của hai xâu, số nhỏ nhất các phép chèn, xóa và thay biến xâu này thành xâu kia | @sec:ms-hamming |
| $v_p(x)$ | định giá $p$-adic của một số hữu tỉ khác không $x$, số mũ của số nguyên tố $p$ trong $x$ | @sec:ms-p-adic |
| $\lvert x\rvert_p$ | giá trị tuyệt đối $p$-adic của một số hữu tỉ $x$, bằng $p^{-v_p(x)}$ khi $x \ne 0$ và bằng 0 khi $x = 0$ | @sec:ms-p-adic |
| $B(x, r)$ | hình cầu mở bán kính $r$ quanh một điểm $x$ của một không gian mêtric; $B(X)$ là không gian các hàm thực bị chặn trên một tập $X$, với khoảng cách đều | @sec:ms-balls |
| $\overline{B}(x, r)$ | hình cầu đóng bán kính $r$ quanh một điểm $x$ của một không gian mêtric | @sec:ms-balls |
| $\operatorname{diam} A$ | đường kính của một tập $A$ của một không gian mêtric, cận trên đúng của các khoảng cách giữa hai điểm của nó | @sec:ms-balls |
