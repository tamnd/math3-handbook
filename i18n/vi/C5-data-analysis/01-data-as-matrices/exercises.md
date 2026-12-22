---
title: "Bài tập"
source: content/C5-data-analysis/01-data-as-matrices/exercises.md
source_hash: "da91c52f"
translator: agent
reviewed_by: ""
---

::: exercise exr:dmx-encode-three {level=1}
Một cột chứa các màu đỏ, lục, lam, lục, đỏ, đỏ. Hãy viết mã hóa one-hot $E$ của cột này. Một ma trận thiết kế có hệ số chặn và biến này cần bao nhiêu cột, và hạng của $[\mathbf{1} \ E]$ là bao nhiêu?
:::

::: exercise exr:dmx-mahalanobis-2x2 {level=1}
Cho $S = \begin{bmatrix} 4 & 2 \\ 2 & 3 \end{bmatrix}$, $x = (2, 1)$ và $y = (0, 0)$. Hãy tính $d_M(x, y)$ và so sánh nó với $\lVert x - y \rVert_2$. Vì sao khoảng cách Mahalanobis nhỏ hơn?
:::

::: exercise exr:dmx-rescaled-copy {level=1}
Cho $u \in \mathbb{R}^n$ là một cột có phương sai dương, và cho $v = a u + b \mathbf{1}$ với $a \ne 0$. Hãy chứng minh rằng hệ số tương quan mẫu của $u$ và $v$ bằng dấu của $a$.
:::

::: exercise exr:dmx-one-hot-rank {level=2}
Hãy chứng minh lại @prop:dmx-one-hot-rank từ ma trận Gram của $[\mathbf{1} \ E]$. Sau đó cho $E$ và $F$ là các mã hóa one-hot của hai biến có $k$ và $l$ mức, trong đó cả $kl$ cặp mức đều xuất hiện. Hãy chứng minh rằng $[\mathbf{1} \ E \ F]$ có hạng $k + l - 1$.
:::

::: exercise exr:dmx-mahalanobis-invariance {level=2}
Hãy chứng minh @thm:dmx-mahalanobis-invariance theo một cách thứ hai. Làm trắng $X$ và $Y$ bằng các nhân tử Cholesky $L_X$ và $L_Y$, rồi chứng minh rằng $Q = L_Y^{-1} A L_X$ là ma trận trực giao.
:::

::: exercise exr:dmx-gram-distance {level=2}
Hãy chứng minh @thm:dmx-gram-distance từ $d_{ij} = (e_i - e_j)^{\mathsf T} G (e_i - e_j)$, với các vectơ cơ sở chuẩn tắc $e_i$ của $\mathbb{R}^n$. Sau đó chứng minh rằng $J \mathbf{1} = 0$ và suy ra $-\frac12 J D J = J G J = X_c X_c^{\mathsf T}$.
:::

::: exercise exr:dmx-mean-imputation {level=2}
Trong @prop:dmx-mean-imputation, hãy điền $n - m$ lỗ hổng bằng một hằng số $c$ thay cho $\bar{x}_m$. Hãy chứng minh rằng tổng bình phương độ lệch của cột đã điền so với trung bình của nó là $(m - 1) s_m^2 + \frac{m(n - m)}{n} (\bar{x}_m - c)^2$. Giá trị $c$ nào cho phương sai nhỏ nhất?
:::

::: exercise exr:dmx-distance-concentration {level=3}
Trong @thm:dmx-distance-concentration, hãy cho $n = n_d$ tăng theo $d$. Hãy chứng minh rằng kết luận vẫn đúng khi $n_d / d \to 0$. Nếu $\xi$ bị chặn, hãy dùng bất đẳng thức Hoeffding để chứng minh rằng $\log(n_d)/d \to 0$ là đủ.
:::

::: exercise exr:dmx-whitening {level=3}
Hãy chứng minh @prop:dmx-whitening. Hãy chứng minh thêm rằng phép làm trắng PCA $\Lambda^{-1/2} V^{\mathsf T}(x_i - \bar{x})$ sai khác phép làm trắng Cholesky một ma trận trực giao.
:::

::: exercise exr:dmx-ball-volume {level=3}
Hãy chứng minh @prop:dmx-ball-volume. Hãy chứng minh rằng $V_d = V_{d-2} \cdot 2\pi/d$ bằng cách lấy tích phân theo hai tọa độ đầu ở dạng tọa độ cực, và kiểm tra công thức với $d = 1$ và $d = 2$. Hãy suy ra $V_d \to 0$ và $V_d/2^d \to 0$ từ công thức Stirling.
:::

::: exercise exr:dmx-star {level=3}
Cho hình sao có tâm $c$ và các lá $a_1, a_2, a_3$, với khoảng cách đường đi bằng 1 từ tâm đến một lá và bằng 2 giữa hai lá. Hãy chứng minh rằng các khoảng cách này thỏa bất đẳng thức tam giác. Hãy chứng minh rằng không có điểm nào trong một không gian Euclid có các khoảng cách đó, bằng cách dùng trường hợp đẳng thức trong bất đẳng thức tam giác.
:::

::: exercise exr:dmx-schoenberg {level=4 source=schoenberg1935}
Cho $D$ là một ma trận bất tương đồng cỡ $n$. Hãy chứng minh định lý Schoenberg: có các điểm $x_1, \ldots, x_n \in \mathbb{R}^k$ với $d_{ij} = \lVert x_i - x_j \rVert_2^2$ khi và chỉ khi $-\frac12 J D J$ nửa xác định dương với hạng không quá $k$.
:::

::: exercise exr:dmx-rubin {level=4 source=rubin1976}
Cho phân phối của dữ liệu có một tham số $\theta$, và phân phối của $R$ khi biết dữ liệu có một tham số riêng $\phi$. Hãy chứng minh rằng dưới MAR, hàm hợp lý của $\theta$ từ $X_{\mathrm{obs}}$ và $R$ tỷ lệ với hàm hợp lý từ $X_{\mathrm{obs}}$ khi bỏ qua $R$. Hãy cho một ví dụ MNAR trong đó việc bỏ qua $R$ làm lệch ước lượng của một trung bình.
:::

::: exercise exr:dmx-compute-shares {level=2 compute=true}
Hãy dùng `examples/C5/describe` để tính tỷ phần phương sai của bốn số đo chim cánh cụt cho dữ liệu thô, cho dữ liệu chuẩn hóa và cho dữ liệu có khối lượng tính bằng kilôgam. Hãy giải thích từng hướng chính thứ nhất.
:::

::: exercise exr:dmx-lean {level=2 lean=true}
Hãy chứng minh trong Lean, với Mathlib, rằng $X^{\mathsf T} X$ nửa xác định dương với mọi ma trận thực $X$. Hãy dùng `Matrix.posSemidef_conjTranspose_mul_self`.
:::

::: lean exr:dmx-lean
:::

::: exercise exr:dmx-iris-correlation {level=1 compute=true}
Hãy tính ma trận tương quan mẫu của bốn số đo hoa diên vĩ. Cặp nào có hệ số tương quan lớn nhất? Hãy tính lại trong từng loài và so sánh.
:::

::: exercise exr:dmx-penguin-mahalanobis {level=2 compute=true}
Với mỗi loài chim cánh cụt, hãy tính khoảng cách Mahalanobis từ mỗi con chim đến trung bình của loài nó, với ma trận hiệp phương sai của loài đó. Con chim nào của mỗi loài ở xa nhất, và đó là một lỗi hay một con chim có thật?
:::

::: exercise exr:dmx-digits-ratio {level=2 compute=true}
@sec:dmx-dimension tìm được tỷ số trung vị 4.12 giữa khoảng cách lớn nhất và khoảng cách nhỏ nhất với các ảnh chữ số. Hãy lấy 1797 điểm với $d$ tọa độ độc lập phân phối đều trên $[0, 1]$. Hãy tìm $d$ nhỏ nhất để tỷ số trung vị xuống dưới 4.12, và giải thích $d$ này cho ta biết gì về các chữ số.
:::

## Cùng trao đổi

- Một đồng nghiệp chuẩn hóa mọi cột trước mỗi phân tích. Khi nào bạn sẽ đề nghị người đó dừng lại?
- Điền khuyết bằng trung bình là mặc định của nhiều chương trình. Bạn sẽ kiểm tra điều gì trước khi chấp nhận nó?
- Dữ liệu không thể phân biệt MAR với MNAR. Bạn sẽ lập luận cho một trong hai thế nào trong một báo cáo?
