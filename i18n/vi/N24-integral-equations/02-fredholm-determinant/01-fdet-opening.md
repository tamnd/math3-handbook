---
title: "Một định thức cỡ vô hạn"
source: content/N24-integral-equations/02-fredholm-determinant/01-fdet-opening.md
source_hash: "e68bfbcc"
translator: agent
reviewed_by: ""
---

Lấy nhân $k(x, y) = \min(x, y) - xy$ trên $[0, 1]$. Theo @prop:cst-string, phương trình $u = \lambda K u$ tương đương với $-u'' = \lambda u$ và $u(0) = u(1) = 0$: phương trình này mô tả các âm đơn của một sợi dây. Ta muốn giải $u - Ku = g$, tức là
$$ u(x) - \int_0^1 k(x, y) \, u(y) \, dy = g(x) . $$ {#eq:fdet-opening}

Một máy tính không thể lưu mọi giá trị $u(x)$. Máy có thể lưu $n$ giá trị trong số đó. Đặt $x_i = \frac in$ và thay tích phân bằng một tổng với bước $\frac1n$. Ta được một hệ cho các số $u_i \approx u(x_i)$:
$$ u_i - \frac1n \sum_{j=1}^n k(x_i, x_j) \, u_j = g(x_i) , \qquad i = 1, \dots, n . $$
Ma trận của hệ là $I - K_n$, trong đó $K_n$ có các phần tử $\frac1n k(x_i, x_j)$. Với $n = 2$, các nút là $\frac12$ và $1$. Phần tử duy nhất khác 0 của $K_2$ là $\frac12 k(\frac12, \frac12) = \frac18$, nên $\det(I - K_2) = \frac78$. Bảng sau cho thêm các định thức như vậy, và @fig:fdet-matrices vẽ hai trong số các ma trận.

| $n$ | 1 | 2 | 4 | 8 | 16 |
| --- | --- | --- | --- | --- | --- |
| $\det(I - K_n)$ | 1 | .875 | .84955 | .84347 | .84197 |

::: figure fig:fdet-matrices {fig=n24-fdet-matrices width=0.86}
Các ma trận $K_n$ với $n = 4$ (trái) và $n = 16$ (phải). Ô vuông đậm hơn ứng với phần tử lớn hơn của $nK_n$, từ 0 (trắng) đến $\frac14$.
:::

Các ma trận lớn dần lên, và các định thức có vẻ có một giới hạn. Một công thức tích tìm được giới hạn ấy.

::: example ex:fdet-opening (Giới hạn là một hàm sin)
Hàng cuối và cột cuối của $K_n$ bằng 0, vì $k(x, 1) = k(1, y) = 0$. Vậy ta chỉ dùng các chỉ số $i, j < n$. Mỗi hàm $x \mapsto k(x, x_j)$ bằng 0 tại $0$ và tại $1$. Hàm này tuyến tính ở bên trái và ở bên phải $x_j$, và hệ số góc của nó giảm đi 1 tại $x_j$. Vậy $-k(x_{i-1}, x_j) + 2k(x_i, x_j) - k(x_{i+1}, x_j)$ bằng $\frac1n$ khi $i = j$ và bằng 0 khi $i \ne j$.

Gọi $T$ là ma trận cỡ $n - 1$ với các phần tử 2 trên đường chéo, $-1$ ngay cạnh đường chéo và 0 ở các chỗ khác. Câu cuối ở trên nói rằng $T \cdot nK_n = \frac1n I$. Vậy với mỗi $\lambda$,
$$ \det(I - \lambda K_n) = \det\big(I - \tfrac{\lambda}{n^2} T^{-1}\big) = \frac{\det\big(T - \frac{\lambda}{n^2} I\big)}{\det T} . $$
Viết $2 - \frac{\lambda}{n^2} = 2 \cos s$. Định thức $d_m$ cỡ $m$ với các phần tử $2 \cos s$ trên đường chéo và $-1$ ngay cạnh đường chéo thỏa mãn $d_m = 2 \cos s \, d_{m-1} - d_{m-2}$, với $d_0 = 1$ và $d_1 = 2 \cos s$. Vậy $d_m = \frac{\sin (m + 1) s}{\sin s}$, và khi $s \to 0$ biểu thức này cho $m + 1$. Do đó
$$ \det(I - \lambda K_n) = \frac{\sin ns}{n \sin s} , \qquad \sin \frac s2 = \frac{\sqrt\lambda}{2n} . $$ {#eq:fdet-opening-exact}
Với $\lambda = 1$, công thức này cho các số của bảng. Khi $n \to \infty$, ta có $ns \to \sqrt\lambda$ và $n \sin s \to \sqrt\lambda$, nên giới hạn là
$$ D(\lambda) = \frac{\sin \sqrt\lambda}{\sqrt\lambda} , \qquad D(1) = \sin 1 = .84147\ldots $$
:::

Vế phải là một hàm chẵn của $\sqrt\lambda$, nên là một hàm nguyên của $\lambda$. Các không điểm của hàm này là $\lambda = n^2 \pi^2$ với $n = 1, 2, \dots$ (@fig:fdet-sine). Vậy giới hạn đã giữ lại tính chất chính của một định thức: nó bằng 0 khi và chỉ khi phương trình thuần nhất $u - \lambda K u = 0$ có một nghiệm $u \neq 0$.

Điều này có đúng với mỗi nhân không? Cấp của một không điểm có nghĩa gì? Và còn lại gì khi nhân không liên tục, hoặc khi chỉ có một toán tử? Đó là các câu hỏi của chương này.

::: check chk:fdet-opening
1. Tính $\det(I - \lambda K_3)$ cho nhân của mục này, và so sánh với @eq:fdet-opening-exact khi $\lambda = 1$.
2. Lấy $k(x, y) = 1$ trên $[0, 1]^2$. Tìm $\det(I - \lambda K_n)$ với mỗi $n$, và tìm các $\lambda$ sao cho $u = \lambda K u$ có một nghiệm $u \ne 0$.
3. Với những $\lambda < 0$ nào thì $D(\lambda) = \frac{\sin\sqrt\lambda}{\sqrt\lambda}$ bằng 0?
:::
