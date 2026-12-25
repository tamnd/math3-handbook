---
title: "Bài tập"
source: content/N20-geometric-measure-theory/11-minimizing-hypersurfaces/exercises.md
source_hash: "9cebaa7d"
translator: agent
reviewed_by: ""
---

Luôn có $n \ge 2$, và “tập cực tiểu hóa” nghĩa là tập cực tiểu hóa chu vi.

::: exercise exr:mnsr-right-angle {level=1}
Một nhát cắt với các khoảng cách bằng nhau qua một góc $90°$ bỏ đi một tam giác có diện tích $a$. Nó tiết kiệm được độ dài bao nhiêu?
:::

::: exercise exr:mnsr-half-space {level=1}
Dùng trường không đổi $X = \nu$ để chứng minh rằng nửa không gian $H = \{ y \cdot \nu < 0 \}$ là một tập cực tiểu hóa trong $\mathbb{R}^n$.
:::

::: exercise exr:mnsr-complement {level=1}
Chứng minh rằng phần bù của một tập cực tiểu hóa trong $U$ là một tập cực tiểu hóa trong $U$. Giao của hai tập cực tiểu hóa có phải là một tập cực tiểu hóa không?
:::

::: exercise exr:mnsr-saddle {level=1}
Tìm diện tích của đồ thị của $x_1^2 - x_2^2$ trên hình tròn $\{ |x| < \rho \}$, và khai triển của nó khi $\rho \to 0$ tới số hạng đầu tiên sau $\pi\rho^2$.
:::

::: exercise exr:mnsr-two-planes {level=2}
Cho $E = \{ 0 < x_n < d \} \subset \mathbb{R}^n$. Bỏ đi hình trụ $\{ |z| < R \} \times [0, d]$. Với những tỉ số $R / d$ nào thì chu vi giảm?
:::

::: exercise exr:mnsr-upper-bound {level=2}
Cho $E$ là một tập cực tiểu hóa trong $U$ và $\overline{B}(x, r) \subset U$. Chứng minh rằng $P(E; B(x, r)) \le \frac12 n \omega_n r^{n-1}$. So sánh cận này với một nửa không gian khi $n = 2$.
:::

::: exercise exr:mnsr-infinite-volume {level=2}
Cho $E$ là một tập cực tiểu hóa trong $\mathbb{R}^n$ và $|E| > 0$. Chứng minh rằng $|E| = \infty$.
:::

::: exercise exr:mnsr-revolution {level=2}
Cho $\rho > 0$ là một hàm lớp $C^2$ trên một khoảng. Mặt tròn xoay $\{ x_1^2 + x_2^2 = \rho(x_3)^2 \}$ có diện tích $2\pi \int \rho \sqrt{1 + \rho'^2} \, ds$.

1. Giả sử diện tích có đạo hàm $0$ với mọi thay đổi của $\rho$ có giá compact. Chứng minh rằng $\rho \rho'' = 1 + \rho'^2$, và các nghiệm là $\rho(s) = a \cosh \frac{s - b}{a}$ với $a > 0$.
2. Cho $E$ là tập nằm bên trong mặt $\rho(s) = \cosh s$, $s \in \mathbb{R}$. Tập $E$ có phải là một tập cực tiểu hóa trong $\mathbb{R}^3$ không?
:::

::: exercise exr:mnsr-arc {level=2}
Cho $0 < \theta \le 2\pi$.

1. Với những $\lambda$ nào thì $-g'' = \lambda g$ trên $(0, \theta)$ với $g(0) = g(\theta) = 0$ có một nghiệm $g > 0$?
2. Cho $u(r, \varphi) = r^\alpha g(\varphi)$ là điều hòa và dương trong hình quạt có góc $\theta$, với giá trị $0$ trên hai tia của nó. Tìm $\alpha$. Với những $\theta$ nào thì $u$ thuần nhất bậc $1$?
:::

::: exercise exr:mnsr-plane {level=2}
Cho $E$ là một tập cực tiểu hóa trong $\mathbb{R}^2$ với $\partial E \ne \emptyset$. Chứng minh rằng $E$ là một nửa mặt phẳng, không dùng các nón thu nhỏ. Dùng phần 1 của @cor:mnsr-low và @ex:mnsr-strip.
:::

::: exercise exr:mnsr-difference {level=2}
Cho $u, v \in C^2(D)$ là các nghiệm của phương trình mặt cực tiểu và cho $w = v - u$. Tìm một ma trận đối xứng xác định dương $A(z)$ với $\operatorname{div}(A \nabla w) = 0$.
:::

::: exercise exr:mnsr-limit {level=2}
Cho $R_j \to \infty$, và cho $E_j$ là một tập cực tiểu hóa trong $B(0, R_j)$ với $0 \in \partial E_j$.

1. Chứng minh rằng một dãy con hội tụ tới một tập cực tiểu hóa $E$ trong $\mathbb{R}^n$, và $E$ cùng phần bù của nó có thể tích vô hạn.
2. Tìm các tập $E_j$ có biên trơn, $0 \in \partial E_j$ và $P(E_j) \to 0$ sao cho $|E| = 0$.
:::

::: exercise exr:mnsr-ball-almost {level=2}
Cho $B = B(0, \rho)$. Chứng minh rằng $B$ không phải là một tập cực tiểu hóa trong $\mathbb{R}^n$, nhưng là một tập gần cực tiểu hóa với $\Lambda = \frac n\rho$ và $r_0 = \infty$. Chứng minh rằng không có $\Lambda$ nào nhỏ hơn dùng được với $r_0 = \infty$. Dùng trường $X(y) = \frac y\rho$ với $|y| \le \rho$ và $X(y) = \frac{y}{|y|}$ với $|y| > \rho$.
:::

::: exercise exr:mnsr-scherk-newton {level=2 compute=true}
Chạy @alg:mnsr-newton cho mặt Scherk trên $[-L, L]^2$ với $L = 1.3$ và $L = 1.5$, và với $8$, $16$ và $32$ bước trên mỗi cạnh. So sánh các sai số với các sai số khi $L = 1$, và giải thích sự khác nhau.
:::

::: exercise exr:mnsr-monotone {level=3}
Cho $E$ là một tập cực tiểu hóa trong $\mathbb{R}^n$ với $0 \in \partial E$, và cho $\partial E \setminus \{ 0 \}$ là trơn. Đặt $p(r) = P(E; B(0, r))$. So sánh $E$ trong $B(0, r)$ với nón trên $E \cap \partial B(0, r)$. Chứng minh rằng $p(r) \le \frac{r}{n-1} p'(r)$ với hầu hết mọi $r$, và $r^{1-n} p(r)$ không giảm.
:::

::: exercise exr:mnsr-density-gap {level=3}
Chứng minh rằng có một $\varepsilon > 0$ chỉ phụ thuộc vào $n$ sao cho $\Theta(E, x) \ge 1 + \varepsilon$ với mỗi tập cực tiểu hóa $E$ trong một tập con mở của $\mathbb{R}^n$ và mỗi $x \in \operatorname{sing}(E)$.
:::

::: exercise exr:mnsr-lean {level=3 lean=true}
Cho $a, b > 0$ và $c > -1$. Chứng minh trong Lean rằng $\sqrt{a^2 + b^2 - 2abc} < a + b$. Điều này nói gì về một nhát cắt qua một góc?
:::

::: exercise exr:mnsr-plane-of-singular-points {level=4}
Cho $N \ge 3$ như trong @thm:mnsr-dimension-reduction, và cho $C$ là một nón cực tiểu hóa kỳ dị trong $\mathbb{R}^N$. Đặt $E = C \times \mathbb{R}^2 \subset \mathbb{R}^{N+2}$.

1. Tìm $\operatorname{sing}(E)$ và $\mathcal{H}^2\big( \operatorname{sing}(E) \cap \overline{B}(0, 1) \big)$. Cận của định lý có đạt được không?
2. Tìm mọi nón phóng to của $E$ tại các điểm $(0, q)$ với $q \in \mathbb{R}^2$, và tại các điểm $(y, q)$ với $y \in \partial C$ và $y \ne 0$.
3. Bây giờ cho $K$ là một nón cực tiểu hóa bất kỳ trong $\mathbb{R}^{N+2}$ với $\mathcal{H}^2(\operatorname{sing}(K)) > 0$. Chứng minh rằng thêm hai phép phóng to nữa dẫn từ $K$ tới một nón $C' \times \mathbb{R}^2$ với một nón cực tiểu hóa kỳ dị $C'$ trong $\mathbb{R}^N$.
4. Chứng minh của bạn cho phần 3 thất bại ở đâu nếu bạn chỉ biết rằng $\operatorname{sing}(K) \ne \emptyset$?
:::

## Cùng trao đổi

1. Một mặt dừng ở trạng thái cân bằng, còn một tập cực tiểu hóa có diện tích nhỏ nhất. Những bước nào của chương này cần tính chất thứ hai?
2. Số $\varepsilon(n)$ đến từ một chứng minh bằng phản chứng. Bạn có thể dùng @thm:mnsr-epsilon để kiểm tra rằng một mặt cho trước là trơn không?
3. Vì sao một sự kiện về các nón trong $\mathbb{R}^3$ nói được điều gì đó về các tập kỳ dị trong $\mathbb{R}^{100}$?

Dự án: vẽ một đa giác có các góc trên giấy kẻ ô vuông làm dữ liệu trong một hình tròn. Để lát cắt cực tiểu của Chương 6 tìm các tập có chi phí nhỏ nhất với bốn và với tám điểm ảnh kề, rồi so sánh các góc của chúng với @sec:mnsr-computing.
