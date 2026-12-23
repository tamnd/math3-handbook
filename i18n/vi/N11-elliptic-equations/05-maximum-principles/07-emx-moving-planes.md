---
title: "Các mặt phẳng di động"
source: content/N11-elliptic-equations/05-maximum-principles/07-emx-moving-planes.md
source_hash: "657c9c9c"
translator: agent
reviewed_by: ""
---

## Một nghiệm trong một hình cầu có là hàm xuyên tâm không?

Trong một hình cầu, phương trình $-\Delta u = f(u)$ và điều kiện biên $u = 0$ không đổi dưới các phép quay. Vậy $u$ có phải là hàm xuyên tâm không? Nói chung thì không. Hàm riêng $x_1 g(|x|)$ của trị riêng thứ hai là một nghiệm ứng với một $f$ tuyến tính, và nó không xuyên tâm. Nhưng nó đổi dấu. Với các nghiệm *dương*, câu trả lời là có, với mọi hàm Lipschitz $f$.

Ý tưởng là so sánh $u$ với chính ảnh gương của nó. Cho $B = B_R$, và với $0 < \lambda < R$ đặt
$$ \Sigma_\lambda = \{ x \in B : x_1 > \lambda \} , \qquad x^\lambda = (2\lambda - x_1, x_2, \dots, x_n) , \qquad w_\lambda(x) = u(x^\lambda) - u(x) . $$ {#eq:emx-reflection}
Tập $\Sigma_\lambda$ là một *chỏm*, và $x^\lambda$ là ảnh gương của $x$ qua mặt phẳng $x_1 = \lambda$ (@fig:emx-moving-plane). Với $x \in \Sigma_\lambda$ ta có $|x|^2 - |x^\lambda|^2 = 4 \lambda (x_1 - \lambda) > 0$. Vậy $x^\lambda \in B$, và $w_\lambda$ xác định trên $\bar \Sigma_\lambda$. Ta muốn có $w_\lambda \ge 0$ với mọi $\lambda > 0$. Mặt phẳng bắt đầu tại $\lambda = R$, khi chỏm là rỗng, và di chuyển về phía tâm.

::: figure fig:emx-moving-plane {fig=n11-emx-moving-plane width=0.95}
(a) Mặt phẳng $x_1 = \lambda$ với $\lambda = 0.4$ trong đĩa đơn vị, chỏm $\Sigma_\lambda$, tô đậm, và ảnh gương của nó, tô nhạt. (b) Hàm $w_\lambda$ trên trục $x_2 = 0$ với $u = 1 - |x|^2$ và $\lambda = 0.2, 0.4, 0.6$. Nó là $4 \lambda (x_1 - \lambda)$: bằng $0$ trên mặt phẳng và dương trong chỏm.
:::

::: theorem thm:emx-moving-planes (Các nghiệm dương trong một hình cầu là hàm xuyên tâm)
Cho $f \colon [0, \infty) \to \mathbb{R}$ là Lipschitz trên mỗi khoảng bị chặn. Cho $u$ thuộc lớp $C^2$ trên hình cầu đóng $\bar B$, $B = B_R \subset \mathbb{R}^n$, với $-\Delta u = f(u)$ và $u > 0$ trong $B$ và $u = 0$ trên $\partial B$. Khi đó có một hàm $\varphi$ với $u(x) = \varphi(|x|)$, và $\varphi'(r) < 0$ với $0 < r < R$.
:::

::: proof
*Bước 1: phương trình.* Cho $\gamma$ là một hằng số Lipschitz của $f$ trên $[0, \max u]$. Trong $\Sigma_\lambda$ đặt $c_\lambda(x) = -\frac{f(u(x^\lambda)) - f(u(x))}{w_\lambda(x)}$ ở nơi $w_\lambda(x) \ne 0$, và $c_\lambda(x) = 0$ ở nơi khác. Hàm này đo được với $|c_\lambda| \le \gamma$, và $-\Delta w_\lambda + c_\lambda w_\lambda = 0$ trong $\Sigma_\lambda$. Trên biên của chỏm: trên mặt phẳng, $x^\lambda = x$ và $w_\lambda = 0$. Trên phần của mặt cầu với $x_1 > \lambda$ ta có $u(x) = 0$ và $x^\lambda \in B$, nên $w_\lambda > 0$. Do đó $w_\lambda \ge 0$ trên $\partial \Sigma_\lambda$, và $w_\lambda \ne 0$.

Ta khẳng định: *nếu $w_\lambda \ge 0$ trong $\Sigma_\lambda$, thì $w_\lambda > 0$ trong $\Sigma_\lambda$, và $\partial_1 u < 0$ trên $B \cap \{ x_1 = \lambda \}$.* Chỏm là lồi, nên nó liên thông. Theo @cor:emx-positive, với $c_\lambda$ có dấu bất kỳ, $w_\lambda > 0$ trong $\Sigma_\lambda$ hoặc $w_\lambda = 0$ ở đó. Do tính liên tục, trường hợp thứ hai mâu thuẫn với $w_\lambda > 0$ trên mặt cầu. Một điểm $x_0 \in B$ của mặt phẳng có một hình cầu trong nằm trong chỏm, với pháp tuyến hướng ra ngoài $-e_1$. Vậy hệ quả đó cho $-\partial_1 w_\lambda(x_0) < 0$. Vì $w_\lambda(x) = u(2\lambda - x_1, \dots) - u(x)$, ta có $\partial_1 w_\lambda(x_0) = -2 \, \partial_1 u(x_0)$, và khẳng định suy ra từ đó.

*Bước 2: khởi đầu.* Cho $\delta > 0$ với $\gamma \, C_n^2 \, \delta^{2/n} < 1$, như trong @prop:emx-small-volume. Với $\lambda$ gần $R$ ta có $|\Sigma_\lambda| < \delta$. Hàm $w_\lambda$ thuộc lớp $C^2$ trên chỏm đóng, nên nhận xét sau mệnh đề đó áp dụng được. Do đó $w_\lambda \ge 0$ trong $\Sigma_\lambda$.

*Bước 3: không dừng lại trước tâm.* Cho $\lambda^*$ là cận dưới đúng của mọi $\lambda \in (0, R)$ sao cho $w_\mu \ge 0$ trong $\Sigma_\mu$ với mọi $\mu \in [\lambda, R)$. Giả sử $\lambda^* > 0$. Do tính liên tục, $w_{\lambda^*} \ge 0$ trong $\Sigma_{\lambda^*}$: một điểm $x$ của chỏm này nằm trong $\Sigma_\mu$ với $\mu > \lambda^*$ đủ gần $\lambda^*$, và $w_\mu(x) \to w_{\lambda^*}(x)$. Theo khẳng định trên, $w_{\lambda^*} > 0$ ở đó.

Chọn một tập compact $K \subset \Sigma_{\lambda^*}$ với $|\Sigma_{\lambda^*} \setminus K| < \frac \delta2$. Hàm liên tục $w_{\lambda^*}$ có giá trị nhỏ nhất dương trên $K$. Vì $u$ liên tục đều, có một $\varepsilon \in (0, \lambda^*)$ sao cho $w_\lambda > 0$ trên $K$ và $|\Sigma_\lambda \setminus K| < \delta$ với $\lambda^* - \varepsilon < \lambda \le \lambda^*$. Tập mở $V = \Sigma_\lambda \setminus K$ có biên nằm trong $\partial \Sigma_\lambda \cup K$. Vậy $w_\lambda \ge 0$ trên $\partial V$, và $V$ nhỏ. @prop:emx-small-volume cho $w_\lambda \ge 0$ trong $V$, và do đó trong $\Sigma_\lambda$. Điều này mâu thuẫn với cách chọn $\lambda^*$. Vậy $\lambda^* = 0$.

*Bước 4: mọi hướng.* Bây giờ $w_\lambda \ge 0$ với mọi $\lambda \in (0, R)$. Theo khẳng định trên, $\partial_1 u < 0$ tại mọi điểm của $B$ với $x_1 > 0$. Cho $\lambda \to 0$, ta được $u(-x_1, x_2, \dots) \ge u(x)$ nếu $x_1 > 0$. Hàm $u(-x_1, x_2, \dots)$ là nghiệm của cùng bài toán đó, nên bất đẳng thức ngược lại cũng đúng. Do đó $u$ đối xứng qua mặt phẳng $x_1 = 0$. Hướng $e_1$ là tùy ý, vì bài toán không đổi dưới các phép quay. Vậy $u$ đối xứng qua mỗi mặt phẳng đi qua $0$.

Nếu $|x| = |y|$ và $x \ne y$, thì phép phản xạ qua mặt phẳng đi qua $0$ với pháp tuyến $x - y$ đưa $x$ tới $y$. Vậy $u(x) = u(y)$, và $u$ là hàm xuyên tâm. Với $\varphi(r) = u(r e_1)$ ta có $\varphi'(r) = \partial_1 u(r e_1) < 0$ với $0 < r < R$.
:::

Đây là **phương pháp mặt phẳng di động**. Dấu của $c_\lambda$ không biết trước. Nó không có vai trò gì, vì ta chỉ dùng nguyên lý cực đại trên các tập nhỏ.

## Điều gì không thể bỏ

::: example ex:emx-holder (Một hàm f không Lipschitz)
Cho $B = B_{\sqrt 2}$. Hàm $u_0(x) = 1 - (|x|^2 - 1)_+^3$ thuộc lớp $C^2$, dương trong $B$, bằng $0$ trên $\partial B$, và bằng $1$ với $|x| \le 1$. Thêm một bướu trên phần phẳng: $u(x) = u_0(x) + (1 - 4 |x - p|^2)_+^3$ với $|p| = \frac12$. Bướu này nằm trong $\bar B_{1/2}(p) \subset \bar B_1$. Vậy $u$ dương, thuộc lớp $C^2$ và không xuyên tâm.

Một phép tính cho $-\Delta u = 24 \, t (1 + t) + 6n \, t^2$ với $t = (1 - u)^{1/3}$ ở nơi $u < 1$, và $-\Delta u = 24 n \, \sigma^2 - 96 \, \sigma (1 - \sigma)$ với $\sigma = (u - 1)^{1/3}$ ở nơi $u > 1$. Vậy $-\Delta u = f(u)$ với một hàm liên tục $f$. Nhưng $f(s)$ có độ lớn cỡ $|s - 1|^{1/3}$ ở gần $s = 1$, và $f$ không Lipschitz ở đó.
:::

Miền cũng quan trọng, vì ảnh của chỏm phải nằm trong miền. Điều này đúng với một tập đối xứng qua mặt phẳng $x_1 = 0$ và lồi theo hướng $x_1$ (@exr:emx-convex-direction). Trong một hình vành khăn $\{ \rho < |x| < R \}$, ảnh của một chỏm rơi vào lỗ, và kết luận sai. Coffman tìm ra nhiều nghiệm dương trong một hình vành khăn mỏng trong mặt phẳng. Số các nghiệm khác nhau, khi không phân biệt các nghiệm chỉ khác nhau một phép quay, tiến tới vô cực khi tỉ số của hai bán kính tiến tới $1$ [@coffman1984]. @fig:emx-annulus cho thấy hai nghiệm của $-\Delta u = u^3$ mà chúng tôi đã tính.

::: figure fig:emx-annulus {fig=n11-emx-annulus width=0.95}
Các nghiệm dương của $-\Delta u = u^3$ trong hình vành khăn $1 < |x| < 2$ với $u = 0$ trên cả hai đường tròn, tính trên một lưới cực với $60$ khoảng theo $r$ và $256$ góc. Các đường mức ở $20$, $40$, $60$ và $80$ phần trăm của giá trị lớn nhất. (a) Nghiệm xuyên tâm. (b) Một nghiệm chỉ đạt giá trị lớn nhất ở một hướng.
:::

::: check chk:emx-moving-planes
1. Với những $x_1$ nào thì $w_\lambda$ trên trục xác định, nếu $R = 1$ và $\lambda = 0.4$? Hãy kiểm tra các giá trị trong @fig:emx-moving-plane (b).
2. Chứng minh dùng $u > 0$ trong $B$ ở đâu?
3. Cho $n = 1$ và $R = 1$. Hãy chứng minh định lý trong trường hợp này bằng định lý duy nhất cho bài toán giá trị ban đầu: lấy đối xứng của $u$ qua một điểm mà $u' = 0$.
4. Có thể xảy ra $\varphi'(R) = 0$ không? Điều đó có thể xảy ra nếu $f(0) \ge 0$ không?
:::
