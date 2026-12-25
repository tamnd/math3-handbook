---
title: "Bài tập"
source: content/N8-fourier-analysis/12-applications-to-differential-equations/exercises.md
source_hash: "420fb8c4"
translator: agent
reviewed_by: ""
---

::: exercise exr:fpde-gaussian {level=1}
Giải $u_t = u_{xx}$ trên $\mathbb{R}$ với $u(x, 0) = e^{-\pi x^2}$. Tìm chiều cao và diện tích của $u(\cdot, t)$.
:::

::: exercise exr:fpde-standing {level=1}
Dùng công thức d’Alembert cho $f(x) = \sin x$ và $g = 0$. Viết nghiệm thành một tích, và tìm các điểm không bao giờ chuyển động.
:::

::: exercise exr:fpde-hyperbolic {level=1}
Tìm nhân tử của $\frac{\partial^2}{\partial x^2} - \frac{\partial^2}{\partial y^2}$ trên $\mathbb{R}^2$. Nó bằng không ở đâu?
:::

::: exercise exr:fpde-moments {level=2}
Chứng tỏ rằng $\int x_j K_t(x) \, dx = 0$ và $\int |x|^2 K_t(x) \, dx = 2nt$ trên $\mathbb{R}^n$. Nhiệt từ gốc tọa độ đã lan ra bao xa tại thời điểm $t$?
:::

::: exercise exr:fpde-one-wave {level=2}
Cho $n = 1$, cho $f \in \mathcal{S}(\mathbb{R})$ thực và $g = f'$. Chứng tỏ rằng nghiệm của phương trình sóng là một sóng đi về bên trái. So sánh hai phần của năng lượng của nó.
:::

::: exercise exr:fpde-plane-box {level=2}
Cho $f = \mathbf{1}_{[-1, 1]}$ và $u(x, y) = (P_y * f)(x)$.

1. Biểu diễn $u$ qua hàm arctang, và tìm $u(0, 1)$.
2. Tìm giới hạn của $u(1, y)$ khi $y \to 0$.
:::

::: exercise exr:fpde-double-pole {level=2}
Giải $-u'' + u = e^{-|x|}$ trong $\mathcal{S}'(\mathbb{R})$. $u$ khả vi liên tục bao nhiêu lần?
:::

::: exercise exr:fpde-multiplier-norm {level=2}
Cho $m$ bị chặn và đo được. Chứng tỏ rằng chuẩn của $T_m$ trên $L^2(\mathbb{R}^n)$ là $\lVert m \rVert_\infty$. Khi nào $T_m$ unita?
:::

::: exercise exr:fpde-backward {level=2}
Cho $f_k(x) = e^{-k} \cos(2\pi k x)$ với $k = 1, 2, \dots$. Tìm nghiệm bị chặn $u_k$ của $u_t = u_{xx}$ với $-1 \le t \le 0$ và $u_k(x, 0) = f_k(x)$. Chứng tỏ rằng $f_k$ và mọi đạo hàm của nó dần đến $0$ đều, trong khi $\sup_x |u_k(x, t)| \to \infty$ với mỗi $t < 0$.
:::

::: exercise exr:fpde-large-time {level=3}
Cho $f \in L^1(\mathbb{R}^n)$ và $M = \int f$. Chứng tỏ rằng $\lVert K_t * f - M K_t \rVert_1 \to 0$ khi $t \to \infty$. Theo nghĩa nào nhiệt quên mọi thứ trừ tổng lượng của nó?
:::

::: exercise exr:fpde-plane-growth {level=3}
Cho $u$ liên tục với $y \ge 0$ và điều hòa với $y > 0$, trong đó $u(x, 0) = 0$. Giả sử $|u(x, y)| \le C (1 + |x| + y)^a$ với $a < 1$. Chứng tỏ rằng $u = 0$. Vậy @thm:fpde-half-plane có một lớp duy nhất lớn hơn.
:::

::: exercise exr:fpde-poisson-regularity {level=3}
Cho $u \in L^2(\mathbb{R}^n)$ và $\Delta u \in H^s(\mathbb{R}^n)$ với một $s \in \mathbb{R}$ nào đó. Chứng tỏ rằng $u \in H^{s + 2}(\mathbb{R}^n)$. Chứng tỏ bằng một ví dụ rằng $u \in \mathcal{S}'(\mathbb{R}^n)$ là không đủ.
:::

::: exercise exr:fpde-decay {level=3}
Cho $u$ là nghiệm của phương trình Schrödinger tự do với dữ kiện $f$.

1. Cho $f \in L^1 \cap L^2$ và $2 \le p \le \infty$. Chứng tỏ rằng $\lVert u(t) \rVert_p \le (4\pi|t|)^{-n(\frac12 - \frac1p)} \lVert f \rVert_1^{1 - \frac2p} \lVert f \rVert_2^{\frac2p}$.
2. Cho $f \in L^2(\mathbb{R}^n)$ và $R > 0$. Chứng tỏ rằng $\int_{|x| \le R} |u(x, t)|^2 \, dx \to 0$ khi $|t| \to \infty$.
:::

::: exercise exr:fpde-kirchhoff {level=3}
Cho $f, g \in \mathcal{S}(\mathbb{R}^3)$ và $t > 0$. Chứng tỏ rằng trung bình của $e^{2\pi i y \cdot \xi}$ trên mặt cầu $|y| = t$ là $\frac{\sin(2\pi t|\xi|)}{2\pi t|\xi|}$. Suy ra @eq:fpde-kirchhoff từ @thm:fpde-wave.
:::

::: exercise exr:fpde-fourier-line {level=4 source=fourier1822}
Cho $f$ liên tục trên $\mathbb{R}$ với $|f(x)| \le A e^{ax^2}$ với $A, a > 0$ nào đó. Chứng tỏ rằng tích phân của Fourier
$$ u(x, t) = \frac{1}{\sqrt\pi} \int_{-\infty}^\infty f \big( x + 2\sqrt t \, q \big) \, e^{-q^2} \, dq $$
hội tụ với $0 < t < \frac{1}{4a}$, rằng nó là nghiệm của $u_t = u_{xx}$ ở đó, và rằng $u(x, t) \to f(x_0)$ khi $(x, t) \to (x_0, 0)$. Chứng tỏ rằng không thể cải thiện thời gian $\frac{1}{4a}$.
:::

::: exercise exr:fpde-tychonoff {level=4 source=tychonoff1935b}
Cho $g(t) = e^{-1/t^2}$ với $t > 0$ và $g(t) = 0$ với $t \le 0$. Chứng tỏ rằng
$$ u(x, t) = \sum_{k=0}^\infty \frac{g^{(k)}(t)}{(2k)!} \, x^{2k} $$
có đạo hàm mọi cấp trên $\mathbb{R}^2$, là nghiệm của $u_t = u_{xx}$ và bằng không với $t \le 0$, nhưng không bằng không với $t > 0$. Gợi ý: dùng ước lượng Cauchy trên đường tròn bán kính $\theta t$ quanh $t$, với một $\theta > 0$ nhỏ cố định, để chặn $g^{(k)}(t)$ bởi $\frac{k!}{(\theta t)^k} e^{-1/(2t^2)}$.
:::

::: exercise exr:fpde-heat-compute {level=2 compute=true}
Chạy @alg:fpde-heat với $f(x) = e^{-\pi x^2}$ và $t = 1$ với $L = 8$, $16$, $24$ và $N = 128$, $256$, $512$. So sánh với nghiệm của @exr:fpde-gaussian. Giải thích cỡ của sai số lớn nhất bằng các bản sao của $f$ ở khoảng cách $L$.
:::

::: exercise exr:fpde-lean {level=2 lean=true}
Phát biểu trong Lean rằng toán tử Laplace của một hàm Schwartz trên $\mathbb{R}^n$ bằng $-(2\pi)^2$ nhân với toán tử có nhân tử $|\xi|^2$, áp dụng cho hàm đó. Chứng minh nó từ Mathlib.
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao một giọt mực lan ra còn một âm thanh thì đến nơi, chỉ dùng hai thừa số tại một tần số cao.
- Thảo luận với nhóm của bạn: phương trình truyền nhiệt cho ngay một nhiệt độ khác không ở xa. Đây có phải là một khuyết điểm của mô hình không?
- Dạy lại ý chính bằng lời của bạn: vì sao một phương trình với hệ số hằng là một phương trình nhỏ cho mỗi tần số?
- Dự án: chạy bó sóng với $k = 0$, $1$ và $2$. Đo tâm và độ rộng của nó tại vài thời điểm, và so sánh chúng với @ex:fpde-packet.
