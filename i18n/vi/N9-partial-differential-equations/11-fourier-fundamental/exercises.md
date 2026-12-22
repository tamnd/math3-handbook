---
title: "Bài tập"
source: content/N9-partial-differential-equations/11-fourier-fundamental/exercises.md
source_hash: "5fa0b2fd"
translator: agent
reviewed_by: ""
---

::: exercise exr:pfs-symbols {level=1}
Hãy cho ký hiệu và các không điểm thực của nó với $\frac{d}{dx} + 2$ trên $\mathbb{R}$, với $\Delta^2$ trên $\mathbb{R}^n$, với $\partial_x\partial_y$ và $\partial_x + i\partial_y$ trên $\mathbb{R}^2$, và với $i\partial_t + \Delta$ và $\partial_t^2 - \Delta + \mu^2$ trên $\mathbb{R}^n \times \mathbb{R}$ với $\mu > 0$. Biến đối ngẫu của $t$ là $\tau$.
:::

::: exercise exr:pfs-first-order {level=1}
Cho $a \in \mathbb{R}$. Hãy tìm một nghiệm cơ bản của $\frac{d}{dx} + a$ có giá nằm trong $[0, \infty)$, và một nghiệm cơ bản có giá nằm trong $(-\infty, 0]$. Nghiệm nào trong số này ôn hòa?
:::

::: exercise exr:pfs-third-order {level=1}
Hãy tìm hệ thức tán sắc của $u_t + u_{xxx} = 0$ trên đường thẳng, tốc độ pha và vận tốc nhóm. Bó sóng đi theo hướng nào?
:::

::: exercise exr:pfs-heat-semigroup {level=1}
Hãy viết ra biến đổi của $K_t$. Dùng nó để chứng minh $\int K_t \, dx = 1$ và $K_s * K_t = K_{s+t}$ với $s, t > 0$.
:::

::: exercise exr:pfs-exponential {level=2}
Cho $a > 0$. Hãy tìm nghiệm cơ bản của $\frac{d^2}{dx^2} - a^2$ trên $\mathbb{R}$ dần tới $0$ tại $\pm\infty$, và nghiệm cơ bản có giá nằm trong $[0, \infty)$. Hiệu của chúng là gì?
:::

::: exercise exr:pfs-heat-proof {level=2}
Chứng minh phần 1 của @prop:pfs-heat bằng biến đổi theo $x$, như trong các Bước 5 và 6 của chứng minh @thm:pfs-wave.
:::

::: exercise exr:pfs-complex {level=2}
Chứng minh mà không dùng lôgarit rằng $E = \frac{1}{2\pi(x + iy)}$ thỏa mãn $(\partial_x + i\partial_y)E = \delta$. Dùng tọa độ cực.
:::

::: exercise exr:pfs-difference {level=2}
1. Chứng minh rằng hai nghiệm cơ bản của $P(\partial)$ khác nhau một nghiệm của $P(\partial)u = 0$, và mỗi $u$ như vậy đều xuất hiện. Hãy tìm mọi nghiệm cơ bản của $\frac{d^2}{dx^2}$.
2. Chứng minh rằng $E$ của @eq:pfs-heat là nghiệm cơ bản tiến ôn hòa duy nhất của $\partial_t - \Delta$. Giá của biến đổi của hiệu hai nghiệm như vậy là gì?
:::

::: exercise exr:pfs-tensor {level=2}
Cho $E_1$ và $E_2$ là các hàm khả tích địa phương trên $\mathbb{R}$ với $P_1(\frac{d}{dx})E_1 = \delta$ và $P_2(\frac{d}{dx})E_2 = \delta$. Chứng minh rằng $E_1(x)E_2(y)$ là một nghiệm cơ bản của $P_1(\partial_x)P_2(\partial_y)$ trên $\mathbb{R}^2$. Hãy tìm một nghiệm cơ bản của $\partial_x\partial_y$.
:::

::: exercise exr:pfs-laplace-proof {level=3}
Chứng minh phần 2 của @prop:pfs-laplace. Hãy xét $m(t) = \int K_t\varphi \, dx$ với một hàm thử $\varphi$.
:::

::: exercise exr:pfs-bilaplacian {level=3}
Chứng minh rằng $-\frac{|x|}{8\pi}$ là một nghiệm cơ bản của $\Delta^2$ trên $\mathbb{R}^3$. Hãy tìm một nghiệm cơ bản xuyên tâm trên $\mathbb{R}^5$ có dạng $c|x|^{-1}$.
:::

::: exercise exr:pfs-three-weights {level=3}
Cho $m = 2$ trong @lem:pfs-weights.

1. Kiểm tra ba tổng bằng tính toán, và chứng minh rằng $\sum_j a_j\lambda_j^3 = \lambda_0 + \lambda_1 + \lambda_2$.
2. Dùng @eq:pfs-wagner với $\eta = 1$ và các $\lambda_j$ dương cho $\frac{d^2}{dx^2}$. Bạn tìm được nghiệm cơ bản nào?
:::

::: exercise exr:pfs-plane-wave {level=3}
Chứng minh phần 1 của @thm:pfs-wave khi $n = 2$ mà không dùng mặt cầu: quay $\xi$ về trục thứ nhất và lấy tích phân trước hết theo $x_2$. Sau đó, với $t > 0$, hãy viết dưới dạng tích phân nghiệm của $u_{tt} = \Delta u$ trên $\mathbb{R}^2$ với $u = g$, $u_t = h$ tại $t = 0$ và $g, h \in \mathcal{S}(\mathbb{R}^2)$.
:::

::: exercise exr:pfs-liouville {level=3}
1. Giả sử ký hiệu của $P(\partial)$ trên $\mathbb{R}^n$ không có không điểm thực nào, có thể trừ $\xi = 0$. Chứng minh rằng mỗi nghiệm ôn hòa của $P(\partial)u = 0$ là một đa thức.
2. Cho $u$ điều hòa trên $\mathbb{R}^n$ với $|u(x)| \le C(1 + |x|)^N$. Chứng minh rằng $u$ là một đa thức bậc không quá $N$.
:::

::: exercise exr:pfs-malgrange1956 {level=4 source=malgrange1956}
Các chứng minh đầu tiên của Malgrange và của Ehrenpreis [@ehrenpreis1954] bắt đầu từ một ước lượng cho $P(\partial)\varphi$ và dùng định lý Hahn-Banach. Dưới đây là một ước lượng loại này. Cho $P$ có bậc $m$ với $P_m(\eta) \ne 0$ với một $\eta \in \mathbb{R}^n$ nào đó.

1. Cho $p(z)$ là một đa thức một biến bậc $m$ với hệ số cao nhất $a$, và cho $F$ chỉnh hình trên $\mathbb{C}$. Chứng minh rằng $|aF(0)| \le \frac{1}{2\pi} \int_0^{2\pi} |p(e^{i\theta})F(e^{i\theta})| \, d\theta$. Đa thức $z^m \, \overline{p(1/\bar z)}$ có cùng môđun trên đường tròn đơn vị.
2. Cho $\varphi \in C_c^\infty(\mathbb{R}^n)$ bằng $0$ khi $|x| > R$. Áp dụng phần 1 cho $p(z) = P(2\pi i\xi + z\eta)$ và $F(z) = \int \varphi(x) e^{-(2\pi i\xi + z\eta) \cdot x} \, dx$, và chứng minh rằng $|P_m(\eta)| \, \lVert\varphi\rVert_{L^2} \le e^{|\eta|R} \, \lVert P(\partial)\varphi \rVert_{L^2}$.
3. Cho $U$ bị chặn và mở, và $f \in L^2(U)$. Dùng phần 2 cho $P(-\partial)$ để tìm $u \in L^2(U)$ với $P(\partial)u = f$ theo nghĩa phân bố.
:::

::: exercise exr:pfs-lewy1957 {level=4 source=lewy1957}
Cho $z = x + iy$ và $L = \partial_x + i\partial_y - 2iz\partial_t$ trên $\mathbb{R}^3$. Giả sử $u$ thuộc lớp $C^1$ gần $0$ và $Lu = \psi'(t)$ với một hàm thực $\psi$ lớp $C^1$.

1. Với $r > 0$ nhỏ, đặt $V(r^2, t) = \int_{|z| = r} u(x, y, t) \, dz$. Chứng minh rằng $V_s = i\pi\psi' + iV_t$ với $s = r^2$.
2. Chứng minh rằng $V + \pi\psi$ chỉnh hình theo $t + is$ khi $s > 0$, liên tục đến tận $s = 0$ và nhận giá trị thực tại đó. Dùng phép phản xạ, hãy kết luận rằng $\psi$ giải tích gần $0$.
3. Hãy tìm một hàm trơn $f$ sao cho $Lu = f$ không có nghiệm lớp $C^1$ nào gần $0$.
:::

::: exercise exr:pfs-period {level=2 compute=true}
Giải phương trình truyền nhiệt với $g = e^{-x^2}$ bằng @alg:pfs-spectral với $N = 256$ và $t = 1$.

1. Hãy tính sai số lớn nhất trên lưới với $\ell = 8, 12, 16, 20$, và so sánh với @eq:pfs-period-error.
2. Hãy tính sai số tại $x = 0$ với $\ell = 8$. Những bản tịnh tiến nào gây ra nó?
3. Bạn sẽ lấy chu kỳ nào cho $t = 4$ và một sai số nhỏ hơn $10^{-6}$?
:::

::: exercise exr:pfs-lean {level=2 lean=true}
Trong Lean với Mathlib, cho $x$, $y$ và $z$ là ba số thực khác nhau. Chứng minh rằng các trọng số của @lem:pfs-weights khi $m = 2$ có tổng bằng $0$. Dùng `field_simp` và `ring`.
:::

## Cùng trao đổi

- Hai người tìm được hai nghiệm cơ bản khác nhau của cùng một toán tử. Họ có thể kiểm tra cả hai bằng cách nào, và nên dùng nghiệm nào?
- Nhiệt đến mọi nơi cùng một lúc, còn âm thanh thì không. Bạn thấy điều này ở đâu trong các hình của $E$ và $W$?
- Vì sao một hòn đá ném xuống ao tạo ra các vòng tròn có bước sóng khác nhau, mặc dù cú rơi không có bước sóng nào?
- Dự án: hãy ghi âm mười giây của một lò xo hoặc một sợi dây kim loại dài được gõ một lần. Vẽ một hình biểu diễn thời gian theo tần số bằng các biến đổi Fourier thời gian ngắn. Tìm thời điểm đến của mỗi tần số, và so sánh vận tốc nhóm với mô hình $u_{tt} + a^2 u_{xxxx} = 0$.
