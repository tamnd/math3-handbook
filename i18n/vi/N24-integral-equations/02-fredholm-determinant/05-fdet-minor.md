---
title: "Định thức con thứ nhất và nghiệm"
source: content/N24-integral-equations/02-fredholm-determinant/05-fdet-minor.md
source_hash: "574e9744"
translator: agent
reviewed_by: ""
---

Quy tắc Cramer cho nghiệm của một hệ tuyến tính dưới dạng thương của hai định thức. Fredholm tìm được tử số cho phương trình của mình theo cùng cách như mẫu số: đó là một chuỗi các tích phân của những định thức có thêm một hàng và thêm một cột.

::: definition def:fdet-minor (Định thức con thứ nhất của Fredholm)
Cho $k$ liên tục trên $[a, b]^2$. **Định thức con thứ nhất của Fredholm** đối với $k$ là
$$ D(x, y; \lambda) = \sum_{n=0}^\infty \frac{(-\lambda)^n}{n!} \, c_n(x, y) , \qquad c_n(x, y) = \int_a^b \!\! \cdots \! \int_a^b k\binom{x, s_1, \dots, s_n}{y, s_1, \dots, s_n} \, ds_1 \cdots ds_n , $$
với $c_0(x, y) = k(x, y)$.
:::

Theo @thm:fdet-hadamard-inequality, $|c_n(x, y)| \le (b - a)^n M^{n+1} (n + 1)^{(n+1)/2}$. Vậy chuỗi hội tụ đều với $x, y \in [a, b]$ và $\lambda$ trong một tập bị chặn, như trong @thm:fdet-limit. Định thức con thứ nhất liên tục theo $(x, y, \lambda)$ và là hàm nguyên theo $\lambda$. Với $\lambda = 0$, nó chính là nhân $k(x, y)$.

::: theorem thm:fdet-resolvent (Nghiệm dưới dạng một thương) {lean="none: Mathlib không có định thức Fredholm và không có nhân giải"}
Cho $k$ liên tục trên $[a, b]^2$.

1. Với mọi $x, y$ và $\lambda$,
$$ \begin{aligned} D(x, y; \lambda) &= k(x, y) \, D(\lambda) + \lambda \int_a^b k(x, z) \, D(z, y; \lambda) \, dz \\ &= k(x, y) \, D(\lambda) + \lambda \int_a^b D(x, z; \lambda) \, k(z, y) \, dz . \end{aligned} $$ {#eq:fdet-minor}
2. Nếu $D(\lambda) \ne 0$, thì $u - \lambda K u = g$ có đúng một nghiệm $u \in C[a, b]$ với mỗi $g \in C[a, b]$, và
$$ u(x) = g(x) + \lambda \int_a^b \frac{D(x, y; \lambda)}{D(\lambda)} \, g(y) \, dy . $$ {#eq:fdet-solution}
:::

::: proof
*Phần 1.* Khai triển định thức cỡ $n + 1$ trong $c_n(x, y)$ theo hàng thứ nhất $k(x, y), k(x, s_1), \dots, k(x, s_n)$ của nó. Phần tử đầu tiên cho $k(x, y) \, k\binom{s_1, \dots, s_n}{s_1, \dots, s_n}$. Phần tử $k(x, s_j)$ có dấu $(-1)^j$. Định thức con ứng với phần tử này có các hàng $s_1, \dots, s_n$ và các cột $y, s_1, \dots, s_n$ không có $s_j$. Chuyển hàng $s_j$ lên trên cùng, việc này cho dấu $(-1)^{j-1}$. Vậy số hạng này là
$$ - k(x, s_j) \; k\binom{s_j, s_1, \dots, \widehat{s_j}, \dots, s_n}{y, \; s_1, \dots, \widehat{s_j}, \dots, s_n} , $$
trong đó dấu mũ đánh dấu một điểm bị bỏ đi. Lấy tích phân theo $s_1, \dots, s_n$. Tất cả $n$ số hạng cho cùng một số, nên
$$ c_n(x, y) = k(x, y) \, c_n - n \int_a^b k(x, z) \, c_{n-1}(z, y) \, dz . $$
Nhân với $\frac{(-\lambda)^n}{n!}$ rồi cộng theo $n$. Thừa số của số hạng cuối là $-n \frac{(-\lambda)^n}{n!} = \lambda \frac{(-\lambda)^{n-1}}{(n-1)!}$, và ta được đẳng thức thứ nhất. Khai triển theo cột thứ nhất cho đẳng thức thứ hai.

*Phần 2.* Gọi $R$ là toán tử với nhân liên tục $\frac{D(x, y; \lambda)}{D(\lambda)}$. Chia @eq:fdet-minor cho $D(\lambda)$. Hai dòng nói rằng $R = K + \lambda K R = K + \lambda R K$. Vậy
$$ (I - \lambda K)(I + \lambda R) = I + \lambda (R - K - \lambda K R) = I , \qquad (I + \lambda R)(I - \lambda K) = I . $$
Do đó $I - \lambda K$ là một song ánh của $C[a, b]$ với nghịch đảo $I + \lambda R$, và đây là @eq:fdet-solution.
:::

Nhân $\frac{D(x, y; \lambda)}{D(\lambda)}$ của $R$ là *nhân giải*. Với $|\lambda|$ nhỏ, nhân giải là chuỗi $\sum_{n \ge 1} \lambda^{n-1} k_n(x, y)$, trong đó $k_n$ là nhân của $K^n$ (xem chứng minh của @prop:fdet-log). Đây là chuỗi của @def:volt-resolvent đối với một nhân Volterra. Chuỗi có thể phân kỳ khi $|\lambda|$ lớn, nhưng thương thì xác định với mỗi $\lambda$ thỏa mãn $D(\lambda) \ne 0$. Thương này là một hàm phân hình của $\lambda$.

::: example ex:fdet-resolvent (Sợi dây)
Cho $k(x, y) = \min(x, y) - xy$ và $\lambda \ne n^2\pi^2$. Với $\omega = \sqrt\lambda$, nhân giải là
$$ R(x, y; \lambda) = \frac{\sin(\omega x) \, \sin(\omega (1 - y))}{\omega \sin \omega} \quad (x \le y) , \qquad R(x, y; \lambda) = R(y, x; \lambda) . $$
Để kiểm tra, ta cố định $y$ và đặt $r(x) = R(x, y; \lambda)$. Khi đó $-r'' = \omega^2 r$ ở cả hai phía của $y$, $r(0) = r(1) = 0$, và $r'$ giảm một lượng $\frac{\cos(\omega y) \sin(\omega(1 - y)) + \sin(\omega y) \cos(\omega(1 - y))}{\sin\omega} = 1$ tại $y$. Hàm $k(x, y) + \lambda \int k(x, z) \, r(z) \, dz$ của $x$ có cùng ba tính chất ấy, với $-(\;)'' = \lambda r$. Vậy hiệu của hai hàm là tuyến tính và bằng 0 tại hai đầu mút, nên hiệu bằng 0.

Với $D(\lambda) = \frac{\sin\omega}{\omega}$, định thức con thứ nhất là $\frac{1}{\lambda} \sin(\omega x) \sin(\omega(1 - y))$ khi $x \le y$. Đây là một hàm nguyên của $\lambda$, đúng như phải có. Tại $\lambda = n^2\pi^2$, định thức con này là một bội của $\sin(n\pi x) \sin(n\pi y)$. @fig:fdet-resolvent cho thấy $R$ với ba giá trị của $\lambda$.
:::

::: figure fig:fdet-resolvent {fig=n24-fdet-resolvent width=0.82}
Nhân giải $R(x, y; \lambda)$ của nhân $\min(x, y) - xy$ với $y = 0.3$, xem là hàm của $x$. Nét liền: $\lambda = 5$, ở dưới không điểm đầu tiên $\pi^2$ của $D$. Nét đứt: $\lambda = 20$, ở giữa $\pi^2$ và $4\pi^2$. Nét chấm: $\lambda = 0$, chính là nhân đã cho. Hệ số góc của mỗi đường cong giảm đi 1 tại $x = 0.3$.
:::

Bây giờ ta có thể chứng minh rằng các không điểm của $D$ chính là những số cần tìm. Trong chứng minh, định thức con thứ nhất cho một nghiệm của phương trình thuần nhất.

::: theorem thm:fdet-zeros (Các không điểm của định thức) {lean="none: Mathlib không có định thức Fredholm"}
Cho $k$ liên tục trên $[a, b]^2$.

1. Ta có $D'(\lambda) = - \displaystyle\int_a^b D(x, x; \lambda) \, dx$ với mỗi $\lambda \in \mathbb{C}$.
2. Ta có $D(\lambda_0) = 0$ khi và chỉ khi $\lambda_0$ là một giá trị đặc trưng của $k$.
:::

::: proof
*Phần 1.* Theo định nghĩa, $\int_a^b c_{n-1}(x, x) \, dx = c_n$. Vậy $D'(\lambda) = - \sum_{n \ge 1} \frac{(-\lambda)^{n-1}}{(n-1)!} c_n = - \int_a^b D(x, x; \lambda) \, dx$. Ta được phép lấy tích phân từng số hạng của chuỗi, vì chuỗi hội tụ đều.

*Phần 2.* Nếu $D(\lambda_0) \ne 0$, thì $u = \lambda_0 K u$ chỉ có nghiệm $0$ theo @thm:fdet-resolvent. Bây giờ cho $D(\lambda_0) = 0$. Vì $D(0) = 1$, hàm $D$ không đồng nhất bằng 0, và $\lambda_0$ là một không điểm có cấp hữu hạn $m \ge 1$ nào đó. Khai triển định thức con thứ nhất theo các lũy thừa của $\lambda - \lambda_0$:
$$ D(x, y; \lambda) = \sum_{j \ge 0} h_j(x, y) \, (\lambda - \lambda_0)^j . $$
Các hệ số $h_j$ liên tục, vì công thức Cauchy viết chúng thành các tích phân của $D(x, y; \lambda)$ trên một đường tròn. Không phải tất cả các hệ số này đều bằng 0, vì nếu tất cả bằng 0 thì $D' = 0$ theo phần 1. Gọi $p$ là số $j$ nhỏ nhất với $h_j \ne 0$. Theo phần 1, hàm $D'$ có một không điểm cấp ít nhất $p$ tại $\lambda_0$. Cấp của không điểm này là $m - 1$, nên $p \le m - 1$.

Chia dòng thứ nhất của @eq:fdet-minor cho $(\lambda - \lambda_0)^p$ và cho $\lambda \to \lambda_0$. Số hạng $k(x, y) D(\lambda)$ tiến tới 0, vì $p < m$. Còn lại
$$ h_p(x, y) = \lambda_0 \int_a^b k(x, z) \, h_p(z, y) \, dz . $$
Chọn $y$ sao cho $u(x) = h_p(x, y)$ không phải là hàm không. Khi đó $u = \lambda_0 K u$, và $\lambda_0$ là một giá trị đặc trưng.
:::

Như vậy, phần 3 của @thm:fdet-alternative được chứng minh lại cho các nhân liên tục mà không cần định lý nào về toán tử compact.

::: check chk:fdet-minor
1. Tính $D(x, y; \lambda)$ cho $k(x, y) = xy$ trên $[0, 1]$ từ định nghĩa. Dùng kết quả để viết nghiệm của $u - \lambda K u = g$.
2. Với nhân của @ex:fdet-resolvent, tìm $\int_0^1 D(x, x; \lambda) \, dx$ từ công thức của định thức con thứ nhất, và so sánh với $-D'(\lambda)$.
3. Nhân chuyển vị $k^{\mathsf T}$ có định thức $D$ và định thức con thứ nhất $D(y, x; \lambda)$. Vì sao?
:::
