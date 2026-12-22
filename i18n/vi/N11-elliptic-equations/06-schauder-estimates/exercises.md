---
title: "Bài tập"
source: content/N11-elliptic-equations/06-schauder-estimates/exercises.md
source_hash: "d51bf010"
translator: agent
reviewed_by: ""
---

$0 < \gamma < 1$, nếu không nói gì khác, và $J$ là tích phân dao độ @eq:esc-oscillation.

::: exercise exr:esc-root {level=1}
Hãy chứng tỏ rằng $[\, |x|^\gamma \,]_\gamma = 1$ trên $\mathbb{R}^n$. Với những cặp $x$, $y$ nào thì thương trong nửa chuẩn bằng $1$?
:::

::: exercise exr:esc-log {level=1}
Cho $u(x) = x \log |x|$ trên $[-1, 1]$ với $u(0) = 0$. Hãy chứng tỏ rằng $u$ thuộc $C^{0,\gamma}$ với mọi $\gamma < 1$ và không thuộc $C^{0,1}$. Hãy dùng việc $u'$ thuộc $L^p$ với mỗi $p < \infty$.
:::

::: exercise exr:esc-composition {level=1}
Cho $u \in C^{0,\gamma}(\bar U)$ và $f \in C^{0,\beta}(\mathbb{R})$ với $0 < \beta \le 1$. Hãy chứng tỏ rằng $f(u)$ liên tục Hölder với số mũ $\beta\gamma$, và chặn nửa chuẩn của nó. Hãy cho một ví dụ mà không thể có số mũ nào lớn hơn.
:::

::: exercise exr:esc-not-dense {level=1}
Cho $u = |x|^\gamma$ trên $[-1, 1]$, và cho $v \in C^1[-1, 1]$. Hãy chứng tỏ $[u - v]_\gamma \ge 1$. Điều này nói gì về các hàm trơn trong $C^{0,\gamma}$?
:::

::: exercise exr:esc-product-laplacian {level=2}
Cho $H$ là một đa thức điều hòa trên $\mathbb{R}^n$, thuần nhất bậc $m$, và cho $g$ thuộc lớp $C^2$ trên $(0, \infty)$. Hãy chứng tỏ
$$ \Delta \big( H(x) \, g(r) \big) = H(x) \Big( g''(r) + \frac{n - 1 + 2m}{r} \, g'(r) \Big) , \qquad r = |x| . $$
Hãy suy ra @eq:esc-product-laplacian. Sau đó, với mỗi $n \ge 2$, hãy tìm một hàm phụ thuộc vào tất cả $n$ biến, có Laplacian liên tục, và có một đạo hàm cấp hai không bị chặn.
:::

::: exercise exr:esc-no-solution {level=2}
Cho $f$ là hàm liên tục của @prop:esc-counterexample. Hãy chứng tỏ rằng với mọi $\rho > 0$, không có hàm $v$ nào thuộc lớp $C^2$ trên $B_\rho$ với $-\Delta v = f$.
:::

::: exercise exr:esc-interpolation-line {level=2}
Cho $I$ là một khoảng có độ dài ít nhất là $\delta > 0$, và cho $u \in C^{2,\gamma}(\bar I)$. Đặt $M_k = \sup_I |u^{(k)}|$.

1. Hãy chứng tỏ $M_1 \le \frac2\delta M_0 + \delta M_2$ và $M_2 \le \frac2\delta M_1 + \delta^\gamma [u'']_\gamma$.
2. Hãy kết luận $M_2 \le \frac{32}{\delta^2} M_0 + 2 \delta^\gamma [u'']_\gamma$.
:::

::: exercise exr:esc-liouville {level=2}
Cho $A$ là một ma trận hằng, đối xứng, xác định dương, và cho $u \in C^2(\mathbb{R}^n)$ thỏa mãn $\sum_{i,j} a_{ij} \, \partial_{ij} u = 0$ và $|u(x)| \le K (1 + |x|)^{2 + \beta}$ với $0 < \beta < 1$. Hãy chứng tỏ rằng $u$ là một đa thức bậc không vượt quá $2$. Trước hết hãy giải thích vì sao ở đây @eq:esc-interior-scaled đúng với mọi $R > 0$.
:::

::: exercise exr:esc-harmonic-decay {level=2}
Cho $n \ge 2$, và cho $v$ điều hòa trong $B_R$ và thuộc $L^2(B_R)$. Hãy chứng minh @eq:esc-decay với $C = 1$ trong cả hai bất đẳng thức.

1. Hãy chứng tỏ rằng $v^2$ là hàm điều hòa dưới, và suy ra rằng $r^{-n} \int_{B_r} v^2 \, dx$ tăng theo $r$.
2. Đặt $w = v - v(0)$, và gọi $s(r)$ là tích phân của $w(r\theta)^2$ trên mặt cầu đơn vị. Hãy chứng tỏ $s'(r) = 2 r^{1-n} \int_{B_r} |\nabla v|^2 \, dx$, và $\frac{s(r)}{r^2}$ là hàm tăng.
3. Hãy chứng tỏ rằng $r^{-n-2} J(v, B_r)$ là hàm tăng. Với những $v$ nào thì nó là hằng?
:::

::: exercise exr:esc-uniqueness-needed {level=2}
Cho $U$ và $L$ như trong @thm:esc-global, không có điều kiện về dấu của $c$.

1. Cho $u_1 \in C^{2,\gamma}(\bar U)$, $u_1 \ne 0$, với $L u_1 = 0$ trong $U$ và $u_1 = 0$ trên $\partial U$. Hãy chứng tỏ rằng @eq:esc-global không có số hạng $\sup_U |u|$ là sai với mọi $C$.
2. Giả sử $u = 0$ là hàm duy nhất trong $C^{2,\gamma}(\bar U)$ với $Lu = 0$ và giá trị biên $0$. Hãy chứng tỏ rằng có thể bỏ số hạng này, với một hằng số phụ thuộc vào $L$.
:::

::: exercise exr:esc-dini {level=3}
Cho $f$ liên tục trên $B_1$ với $|f(x) - f(y)| \le \omega(|x - y|)$, trong đó $\omega$ tăng trên $(0, 2)$ và $\int_0^1 \frac{\omega(r)}{r} \, dr < \infty$. Cho $u \in H^1(B_1)$ là một nghiệm yếu của $-\Delta u = f$. Hãy chứng tỏ rằng $u$ thuộc lớp $C^2$ trên $B_1$.

1. Hãy chứng tỏ $J(D^2 u, B_r) \le C \big( \frac rR \big)^{n+2} J(D^2 u, B_R) + C R^n \omega(R)^2$ với các hình cầu có cùng tâm $x_0$ trong $B_1$.
2. Gọi $h_k$ là căn của $J(D^2 u, B_{\theta^k R}) / |B_{\theta^k R}|$. Hãy chọn $\theta$ sao cho $h_{k+1} \le \frac12 h_k + C \omega(\theta^k R)$, và chứng tỏ rằng $\sum_k h_k$ hội tụ.
3. Hãy chứng tỏ rằng các trung bình của $D^2 u$ trên các hình cầu $B_{\theta^k R}(x_0)$ hội tụ đều với $x_0$ trong một tập compact.
:::

::: exercise exr:esc-fredholm {level=3}
Hãy chứng minh @cor:esc-fredholm. Cho $\sigma \ge 0$ là một hằng số với $c + \sigma \ge 0$, và gọi $S$ là toán tử nghiệm của $L + \sigma$ với giá trị biên bằng không. Hãy chứng tỏ rằng $S$ là một toán tử compact trên $Y = C^{0,\gamma}(\bar U)$, viết bài toán thành $u - \sigma S u = S f$, và dùng @thm:fred-alternative.
:::

::: exercise exr:esc-strong {level=3}
Cho $a_{ij} = a_{ji}$ và $f$ thuộc $C^{0,\gamma}(\bar B_1)$ với $A \xi \cdot \xi \ge a_0 |\xi|^2$. Cho $u \in H^2(B_1)$ thỏa mãn $-\sum_{i,j} a_{ij} \, \partial_{ij} u = f$ hầu khắp nơi. Hãy chứng tỏ rằng $u \in C^{2,\gamma}(\bar B_{1/2})$ sau khi thay đổi trên một tập có độ đo không. Hãy theo ba bước trong chứng minh của @thm:esc-divergence với $D^2 u$ thay cho $\nabla u$.
:::

::: exercise exr:esc-neumann {level=3}
Cho $v \in H^1(B_R^+)$ thỏa mãn $\int_{B_R^+} \nabla v \cdot \nabla \varphi \, dx = 0$ với mọi $\varphi \in H^1(B_R^+)$ triệt tiêu ở gần phần cong của biên. Đây là dạng yếu của $\Delta v = 0$ với $\partial_n v = 0$ trên mặt đáy phẳng.

1. Hãy chứng tỏ rằng thác triển chẵn $v(x', -x_n) = v(x', x_n)$ điều hòa trong $B_R$.
2. Đặt $J'(\nabla v, E) = \sum_{i<n} J(\partial_i v, E) + \int_E |\partial_n v|^2 \, dx$. Hãy chứng minh $J'(\nabla v, B_r^+) \le C \big( \frac rR \big)^{n+2} J'(\nabla v, B_R^+)$.
3. Cho $f \in C^{0,\gamma}(\bar B_1^+)$, và cho $u \in C^2(\bar B_1^+)$ thỏa mãn $-\Delta u = f$ và $\partial_n u = 0$ trên mặt đáy phẳng. Phải thay đổi điều gì trong chứng minh của @lem:esc-half-ball để được cùng ước lượng?
:::

::: exercise exr:esc-potential {level=4 source=schauder1934}
Schauder làm việc với các thế vị, không phải với các tích phân trên hình cầu. Đây là ước lượng trung tâm. Cho $n \ge 2$, $f \in C_c^\infty(\mathbb{R}^n)$ và $u = \Phi * f$ với nghiệm cơ bản $\Phi$ của $-\Delta$. Đặt $K = \partial_{ij} \Phi$ ở ngoài $0$.

1. Hãy chứng tỏ rằng $K$ thuần nhất bậc $-n$ và có tích phân $0$ trên mỗi mặt cầu tâm $0$.
2. Hãy chứng tỏ $\displaystyle \partial_{ij} u(x) = \lim_{R \to \infty} \int_{B_R(x)} K(x - y) \big( f(y) - f(x) \big) \, dy - \frac{\delta_{ij}}{n} f(x)$.
3. Hãy chứng minh $[D^2 u]_\gamma \le C [f]_\gamma$, trong đó $C$ chỉ phụ thuộc vào $n$ và $\gamma$. Với hai điểm cách nhau một khoảng $\rho$, hãy tách tích phân tại bán kính $2\rho$. Các điều kiện $\gamma > 0$ và $\gamma < 1$ được dùng ở đâu?
:::

::: exercise exr:esc-kellogg {level=4 source=kellogg1931}
Kellogg nghiên cứu các đạo hàm của hàm điều hòa ở biên. Đây là câu hỏi của ông cho đĩa đơn vị. Cho $g$ là một hàm trên đường tròn đơn vị với $[g]_\gamma < \infty$ theo góc, và cho $u$ là hàm điều hòa trong đĩa với các giá trị biên $g$. Cho $F$ chỉnh hình trong đĩa với phần thực $u$, và đặt $d = 1 - |z|$.

1. Hãy chứng tỏ $|F'(z)| = |\nabla u(z)| \le C [g]_\gamma \, d^{\gamma - 1}$ bằng công thức Poisson.
2. Hãy suy ra $|F(z) - F(z')| \le C [g]_\gamma |z - z'|^\gamma$ trong đĩa.
3. Cho $g$ thuộc lớp $C^2$ với $[g'']_\gamma < \infty$. Hãy chứng tỏ rằng $D^2 u$ liên tục Hölder với số mũ $\gamma$ tới tận đường tròn.
:::

::: exercise exr:esc-gradient-exponent {level=2 compute=true}
Trong đĩa đơn vị, đặt $A = (1 + r^{1/2}) I$. Phương trình $\operatorname{div}(A \nabla u) = 0$ có một nghiệm $u = g(r) \cos \theta$ với $g(r) = r \sum_{j \ge 0} \alpha_j r^{j/2}$ và $\alpha_0 = 1$.

1. Hãy tìm một hệ thức truy hồi cho $\alpha_j$. $\alpha_1$ nói gì về số mũ của $\nabla u$ tại $0$?
2. Hãy tính số mũ của $\partial_1 u$ bằng `Exponent` với $k = 2, 4, \dots, 12$. Bạn có thể tin giá trị với $k = 4$ đến mức nào?
:::

::: exercise exr:esc-lean-scales {level=2 lean=true}
Hãy chứng minh trong Lean hệ thức truy hồi trong @lem:esc-iteration. Cho $0 \le \theta < \sigma$ và $B \ge 0$, và giả sử $y_{k+1} \le \theta y_k + B \sigma^k$ với mọi $k$, và $y_0 \ge 0$. Khi đó $y_k \le \big( y_0 + \frac{B}{\sigma - \theta} \big) \sigma^k$ với mọi $k$.
:::

## Thảo luận

- Tính liên tục là một điều kiện tự nhiên, còn tính liên tục Hölder trông có vẻ nhân tạo. Vì sao phương trình lại ưa điều kiện thứ hai hơn?
- Ước lượng tiên nghiệm được chứng minh cho những hàm có thể không tồn tại. Còn ở đâu trong toán học người ta liệt kê các tính chất của một đối tượng trước rồi mới tìm ra nó?
- Đóng băng một hệ số là một mô hình ở thang nhỏ. Những mô hình nào trong vật lý hoặc kinh tế được đóng băng theo nghĩa này, và khi nào chúng thất bại?
- Dự án: ghi lại một âm thanh hoặc một đường biểu diễn nhiệt độ, và đo số mũ Hölder của nó trên nhiều thang thời gian bằng trung bình bình phương khoảng cách tới giá trị trung bình. Có một số mũ duy nhất không?
