---
title: "Tính toán"
source: content/P8-high-dimensional-probability/07-matrix-concentration/09-mci-computing.md
source_hash: "f8b41b98"
translator: agent
reviewed_by: ""
---

Để tính $f(A)$ bằng @eq:mci-function, ta cần các vectơ riêng. Phương pháp năm 1846 của Jacobi làm cho $A$ ngày càng gần với một ma trận đường chéo, nhờ các phép quay trong mặt phẳng của hai tọa độ [@jacobi1846].

Cho $A$ là một ma trận đối xứng với $a_{pq} \ne 0$. Cho $R$ là phép quay với $Re_p = \cos\phi \, e_p - \sin\phi \, e_q$ và $Re_q = \sin\phi \, e_p + \cos\phi \, e_q$, giữ cố định mọi $e_j$ khác. Khi đó phần tử của $R^{\mathsf T} A R$ tại vị trí $(p, q)$ là $\frac12 (a_{pp} - a_{qq}) \sin 2\phi + a_{pq} \cos 2\phi$. Với
$$ \theta = \frac{a_{qq} - a_{pp}}{2 a_{pq}} , \qquad \tau = \tan \phi = \frac{\operatorname{sgn} \theta}{\lvert \theta \rvert + \sqrt{\theta^2 + 1}} \qquad (\operatorname{sgn} 0 = 1) $$ {#eq:mci-rotation}
số này bằng $0$, vì $\tau^2 + 2\theta\tau - 1 = 0$.

::: algorithm alg:mci-function (Một hàm của một ma trận đối xứng)
1. cho một ma trận đối xứng $A$ cỡ $n \times n$, một hàm số $f$ và một số $\eta > 0$
2. đặt $Q = I$
3. lặp lại trong khi tổng các bình phương ngoài đường chéo của $A$ lớn hơn $\eta^2$
4. | chọn $p < q$ có $\lvert a_{pq} \rvert$ lớn nhất
5. | cho $R$ là phép quay với $\tau$ từ @eq:mci-rotation
6. | thay $A$ bằng $R^{\mathsf T} A R$ và $Q$ bằng $QR$
7. trả về $Q \operatorname{diag}(f(a_{11}), \ldots, f(a_{nn})) Q^{\mathsf T}$
:::

::: proposition prop:mci-jacobi (Vòng lặp kết thúc) {lean="none: không có trong Mathlib"}
Cho $n \ge 2$, và gọi $h_k$ là tổng các bình phương ngoài đường chéo sau $k$ phép quay. Khi đó $h_{k+1} \le \big( 1 - \frac{2}{n(n-1)} \big) h_k$. Khi kết thúc, mỗi $a_{ii}$, theo một thứ tự thích hợp, sai khác một giá trị riêng của ma trận ban đầu không quá $\eta$.
:::

::: proof
Một phép quay giữ nguyên tổng của mọi bình phương. Trong các hàng và các cột $p$ và $q$, phép quay này biến đổi mỗi cặp $(a_{pj}, a_{qj})$ với $j \ne p, q$ bằng một phép quay. Vậy ngoài đường chéo, chỉ có hai phần tử tại $(p, q)$ và $(q, p)$ làm thay đổi tổng, và $h_{k+1} = h_k - 2a_{pq}^2$. Số lớn nhất trong $n(n-1)$ bình phương ít nhất bằng trung bình của chúng, nên $a_{pq}^2 \ge h_k/(n(n-1))$. Để chứng minh phần thứ hai, viết ma trận cuối cùng thành $D + E$ với $D$ là ma trận đường chéo. Khi đó $\lVert E \rVert \le \lVert E \rVert_F \le \eta$, và @cor:man-weyl chặn sự thay đổi của các giá trị riêng.
:::

Để tính $\log A$, các số $a_{ii}$ khi kết thúc phải dương. Điều này đúng nếu $\eta$ nhỏ hơn $\lambda_{\min}(A)$. Với các ma trận ngẫu nhiên $5 \times 5$ và $\eta = 10^{-14} \lVert A \rVert_F$, chương trình cần khoảng $33$ phép quay, còn cận là $612$. Các bài kiểm tra của chương trình kiểm tra $e^{\log A} = A$ với sai số không quá $10^{-12}$, và kiểm tra @thm:mci-golden-thompson và @thm:mci-lieb với các ma trận ngẫu nhiên cấp $5$.

Các giá trị riêng cũng cho ta chuẩn. Ta lấy tổng của @fig:mci-bernstein với $N = 20n$ số hạng. Khi đó $\sum_i \mathbb{E} X_i^2 = \frac{2N}{n} I$ và $\sigma^2 = 40$ với mọi $n$.

| $n$ | trung bình của $\lVert S \rVert$ | cận @eq:mci-expectation |
| --- | --- | --- |
| $5$ | $9.6$ | $14.3$ |
| $10$ | $11.0$ | $16.5$ |
| $20$ | $11.7$ | $18.4$ |
| $40$ | $12.2$ | $20.2$ |

Cận tăng như $\sqrt{\log n}$. Các trung bình trong mô phỏng vẫn nhỏ hơn $2\sigma = 12.6$. Với các tổng Gauss, $2\sigma$ là số hạng thứ nhất trong cận @eq:mci-free.

::: check chk:mci-computing
1. Hãy thực hiện một bước của @alg:mci-function cho ma trận có các hàng $(2, 1)$ và $(1, 2)$.
2. Thuật toán làm gì với một ma trận đường chéo?
3. Với $n = 2$, theo @prop:mci-jacobi thì cần nhiều nhất bao nhiêu phép quay?
:::
