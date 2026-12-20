---
title: Thể tích của quả cầu trong n chiều
source: content/N2-multivariable-calculus/11-change-of-variables/05-cov-ball.md
source_hash: "eb07e673"
translator: agent
reviewed_by: ""
---

Quả cầu đơn vị trong $\mathbb{R}^n$ là tập các điểm cách gốc tọa độ một khoảng không quá 1. Với $n = 1, 2, 3$, thể tích của nó là 2, $\pi$ và $\frac43 \pi$. Tiếp theo là gì? Mục này tìm tất cả các số đó bằng một công thức truy hồi. Đáp số chứa một điều bất ngờ: thể tích tăng cho đến chiều 5 rồi giảm về 0.

## Một công thức truy hồi

Ký hiệu $B_n(R)$ là quả cầu đóng bán kính $R$ tâm tại gốc tọa độ của $\mathbb{R}^n$, và đặt $\omega_n = v(B_n(1))$ là **thể tích của quả cầu đơn vị**. Quả cầu đo được Jordan, vì biên của nó, mặt cầu, là hợp của đồ thị của hai hàm liên tục $\pm \sqrt{1 - x_1^2 - \dots - x_{n-1}^2}$ (@prop:content-zero-graph). Ánh xạ $\mathbf{x} \mapsto R\mathbf{x}$ có ma trận $RI$ với định thức $R^n$, và nó biến $B_n(1)$ lên $B_n(R)$. Vậy theo @thm:linear-change-volume
$$ v\big( B_n(R) \big) = \omega_n R^n . $$ {#eq:cov-ball-scaling}

::: theorem thm:volume-ball (Thể tích của quả cầu)
Các thể tích $\omega_n$ thỏa mãn $\omega_1 = 2$, $\omega_2 = \pi$, và
$$ \omega_n = \frac{2\pi}{n} \, \omega_{n-2} \qquad \text{với } n \ge 3 . $$ {#eq:cov-ball-recursion}
Do đó, với $k \ge 1$,
$$ \omega_{2k} = \frac{\pi^k}{k!} , \qquad \omega_{2k+1} = \frac{2^{k+1} \pi^k}{1 \cdot 3 \cdot 5 \cdots (2k+1)} . $$
:::

::: proof
Các giá trị $\omega_1 = 2$ và $\omega_2 = \pi$ là độ dài của $[-1, 1]$ và diện tích của hình tròn đơn vị. Cho $n \ge 3$, và viết một điểm của $\mathbb{R}^n$ dưới dạng $(\mathbf{y}, \mathbf{z})$ với $\mathbf{y}$ thuộc $\mathbb{R}^{n-2}$ và $\mathbf{z}$ thuộc $\mathbb{R}^2$. Điểm đó nằm trong quả cầu đơn vị khi $\lVert \mathbf{y} \rVert^2 \le 1 - \lVert \mathbf{z} \rVert^2$. Vậy với một $\mathbf{z}$ cố định trong hình tròn đơn vị $D$, lát cắt của quả cầu là quả cầu $B_{n-2}\big( \sqrt{1 - \lVert \mathbf{z} \rVert^2} \big)$ trong $\mathbb{R}^{n-2}$, có thể tích $\omega_{n-2} (1 - \lVert \mathbf{z} \rVert^2)^{(n-2)/2}$ theo @eq:cov-ball-scaling. Với $\mathbf{z}$ nằm ngoài $D$, lát cắt là rỗng. Theo định lý Fubini (@thm:fubini-box) cho hàm bằng 1 trên quả cầu và bằng 0 ở những chỗ khác, với $\mathbf{z}$ là biến ngoài,
$$ \omega_n = \iint_D \omega_{n-2} \big( 1 - \lVert \mathbf{z} \rVert^2 \big)^{(n-2)/2} \, dA . $$
Trong tọa độ cực (@thm:polar-integral) với $\lVert \mathbf{z} \rVert = r$,
$$ \omega_n = \omega_{n-2} \int_0^{2\pi} \int_0^1 (1 - r^2)^{(n-2)/2} \, r \, dr \, d\theta = \omega_{n-2} \cdot 2\pi \Big[ -\frac{(1 - r^2)^{n/2}}{n} \Big]_0^1 = \frac{2\pi}{n} \, \omega_{n-2} . $$
Với $n = 2k$ chẵn, áp dụng công thức truy hồi $k - 1$ lần, xuống đến $\omega_2 = \pi$: $\omega_{2k} = \frac{2\pi}{2k} \cdot \frac{2\pi}{2k - 2} \cdots \frac{2\pi}{4} \cdot \pi = \frac{\pi^k}{k!}$. Với $n = 2k + 1$ lẻ, đi xuống đến $\omega_1 = 2$: $\omega_{2k+1} = \frac{2\pi}{2k+1} \cdots \frac{2\pi}{3} \cdot 2 = \frac{2^{k+1} \pi^k}{3 \cdot 5 \cdots (2k+1)}$.
:::

::: lean thm:volume-ball
:::

Với $n = 3$, công thức truy hồi cho $\omega_3 = \frac{2\pi}{3} \cdot 2 = \frac43 \pi$, giá trị trong @ex:cov-ball-volume. Hai công thức trên là một công thức duy nhất khi dùng hàm gamma của N1 (@def:gamma-function): $\omega_n = \pi^{n/2} / \Gamma\big( \frac{n}{2} + 1 \big)$ với mọi $n$, vì $\Gamma(k + 1) = k!$ và $\Gamma(\frac12) = \sqrt\pi$. @exr:cov-ball-recursion yêu cầu bạn kiểm tra điều này.

## Số chiều lớn

Bảng sau liệt kê các giá trị đầu tiên.

| $n$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 10 | 12 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| $\omega_n$ | 2 | 3.1416 | 4.1888 | 4.9348 | 5.2638 | 5.1677 | 4.7248 | 4.0587 | 2.5502 | 1.3353 | 0.0258 |

Theo @eq:cov-ball-recursion, $\omega_n > \omega_{n-2}$ khi $2\pi/n > 1$, tức là với $n \le 6$, và $\omega_n < \omega_{n-2}$ với $n \ge 7$. Giá trị lớn nhất là $\omega_5 \approx 5.264$. Với $n$ lớn, các thừa số $2\pi/n$ nhỏ, và $\omega_n \to 0$ nhanh hơn mọi lũy thừa: $\omega_{2k} = \pi^k / k!$ là một số hạng của chuỗi của $e^\pi$. @fig:cov-ball-volumes cho thấy các giá trị đó.

::: figure fig:cov-ball-volumes {fig=n2-ball-volumes width=0.75}
Thể tích $\omega_n$ của quả cầu đơn vị trong $\mathbb{R}^n$ với $n = 1, \dots, 20$ (các chấm), và tỉ lệ $\omega_n / 2^n$ của hình lập phương $[-1, 1]^n$ mà quả cầu chiếm (các ô vuông, theo thang lôgarit ở bên phải). Thể tích lớn nhất tại $n = 5$. Tỉ lệ giảm từ 1 tại $n = 1$ xuống $0.0025$ tại $n = 10$ và xuống $2.5 \cdot 10^{-8}$ tại $n = 20$.
:::

Quả cầu đơn vị nằm trong hình lập phương $[-1, 1]^n$ có thể tích $2^n$, và hình lập phương lớn lên trong khi quả cầu co lại. Trong chiều 10, quả cầu chỉ chiếm một phần tư của một phần trăm hình lập phương. Các góc chiếm phần còn lại: góc $(1, \dots, 1)$ cách tâm một khoảng $\sqrt{n}$, trong khi mỗi điểm của quả cầu cách tâm không quá 1. Điều này quan trọng với các phương pháp Monte Carlo ném các điểm ngẫu nhiên vào một hình lập phương để ước lượng thể tích của một quả cầu (@exr:cov-ball-monte-carlo): trong chiều cao, gần như mọi điểm đều rơi ra ngoài quả cầu.

Điều bất ngờ thứ hai là thể tích của một quả cầu nằm ở đâu. Lớp vỏ gồm các điểm có $1 - \varepsilon \le \lVert \mathbf{x} \rVert \le 1$ có thể tích $\omega_n \big( 1 - (1 - \varepsilon)^n \big)$ theo @eq:cov-ball-scaling, nên nó chiếm tỉ lệ $1 - (1 - \varepsilon)^n$ của quả cầu. Với $n = 100$ và $\varepsilon = 0.05$, tỉ lệ này là $1 - 0.95^{100} \approx 0.994$. Trong chiều cao, gần như toàn bộ thể tích của một quả cầu nằm gần bề mặt của nó.

::: remark rem:cov-sphere-area (Diện tích của mặt cầu)
Thể tích của lớp vỏ giữa các bán kính $R$ và $R + \Delta R$ là $\omega_n \big( (R + \Delta R)^n - R^n \big) \approx n \omega_n R^{n-1} \Delta R$. Vậy mặt cầu bán kính $R$ trong $\mathbb{R}^n$ có diện tích $n \omega_n R^{n-1}$, đạo hàm của thể tích theo bán kính. Với $n = 2$, đây là độ dài $2\pi R$ của đường tròn, và với $n = 3$, đây là diện tích $4\pi R^2$ của mặt cầu. Chương 14 định nghĩa diện tích của một mặt và chứng minh trường hợp $n = 3$.
:::

::: check chk:cov-ball
1. Tính $\omega_4$ và $\omega_5$ từ @eq:cov-ball-recursion.
2. Bao nhiêu phần thể tích của quả cầu đơn vị trong $\mathbb{R}^{10}$ nằm trong khoảng cách $\frac12$ từ tâm?
:::
