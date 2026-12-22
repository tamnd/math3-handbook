---
title: "Bài tập"
source: content/N8-fourier-analysis/07-poisson-summation/exercises.md
source_hash: "966cfee9"
translator: agent
reviewed_by: ""
---

::: exercise exr:psum-exp {level=1}
Cho $f(x) = e^{-|x|}$. Chứng tỏ rằng $f_{\mathrm{per}}(x) = \frac{\cosh(x - 1/2)}{\sinh(1/2)}$ với $0 \le x \le 1$, bằng cách tính tổng hai chuỗi hình học. Tính $c_k(f_{\mathrm{per}})$ từ công thức này, và so sánh với @prop:psum-periodization-coefficients.
:::

::: exercise exr:psum-dual-lattice {level=1}
Cho $L$ là dàn trong $\mathbb{R}^2$ sinh bởi $(1, 0)$ và $(\frac12, 1)$.

1. Tìm $\operatorname{vol}(L)$ và một cơ sở của $L^*$. Kiểm tra bốn tích vô hướng của các vectơ cơ sở.
2. Chứng tỏ rằng $L^*$ là $L$ quay đi $90^\circ$. @thm:psum-lattice nói gì với $f(x) = e^{-\pi t|x|^2}$?
:::

::: exercise exr:psum-nyquist {level=1}
Tìm tốc độ Nyquist của $\cos(200\pi t) + \sin(300\pi t)$, với $t$ tính bằng giây. Tín hiệu được lấy mẫu $250$ lần mỗi giây. Tìm một tổng các sóng có tần số với môđun không quá $125$ có cùng các mẫu.
:::

::: exercise exr:psum-coth-a {level=2}
Cho $a > 0$.

1. Chứng minh rằng $\sum_{n \in \mathbb{Z}} \frac{1}{a^2 + n^2} = \frac{\pi}{a} \coth \pi a$.
2. Trừ đi số hạng $n = 0$, cho $a \to 0$, và suy ra rằng $\sum_{n \ge 1} \frac{1}{n^2} = \frac{\pi^2}{6}$.
:::

::: exercise exr:psum-zeta-four {level=2}
Cho $g = \Lambda * \Lambda$ với hàm tam giác $\Lambda$, nên $\hat g(\xi) = \operatorname{sinc}(\xi)^4$. Áp dụng công thức tổng Poisson cho $f(x) = 2g(2x)$, dùng $g(0) = \frac23$, và tìm $\sum_{k \ge 1} \frac{1}{k^4}$.
:::

::: exercise exr:psum-fejer {level=2}
Cho $N \ge 1$ là một số nguyên và $f(x) = N \operatorname{sinc}(Nx)^2$. Chứng tỏ rằng $f_{\mathrm{per}}(x)$ là nhân Fejér $\sum_{|k| < N} \big( 1 - \frac{|k|}{N} \big) e^{2\pi i k x}$. Từ trường hợp $N = 1$ suy ra rằng $\sum_{n \in \mathbb{Z}} \frac{1}{(x + n)^2} = \frac{\pi^2}{\sin^2 \pi x}$ với $x \notin \mathbb{Z}$, và tìm $\sum_{n \in \mathbb{Z}} \frac{1}{(2n + 1)^2}$.
:::

::: exercise exr:psum-heat-small {level=2}
1. Chứng tỏ rằng $H_t(\pi) = 2\sqrt{\pi/t} \, \sum_{k \ge 0} e^{-(2k+1)^2 \pi^2/(4t)}$, và tính $H_{0.1}(\pi)$ đến ba chữ số.
2. Chứng minh rằng $0 < H_t(\theta) - \sqrt{\pi/t} \; e^{-\theta^2/(4t)} \le H_t(\pi)$ với $|\theta| \le \pi$.
3. Một máy tính có mười sáu chữ số cộng chuỗi Fourier của $H_{0.1}(\pi)$. Nó có thể đạt được bao nhiêu chữ số đúng?
:::

::: exercise exr:psum-gauss-small {level=2}
Tính $G(3)$ bằng tay. Với $p = 7$ cho $\eta = \zeta + \zeta^2 + \zeta^4$ với $\zeta = e^{2\pi i/7}$. Tìm $\eta + \overline\eta$ và $\eta\overline\eta$, quyết định dấu của $\operatorname{Im} \eta$, và tìm $G(7)$. So sánh cả hai với @prop:psum-gauss-sum.
:::

::: exercise exr:psum-sine-own {level=2}
Cho $f(x) = A \sin(2\pi\nu x + \varphi)$ với $\nu > 0$, được lấy mẫu tại các điểm $\frac nW$.

1. Tìm các mẫu với $W = \nu$, tần số của chính sóng đó. Chúng cho thấy gì?
2. Tìm các mẫu với $W = 2\nu$, và đưa ra hai sóng khác nhau có tần số $\nu$ với cùng các mẫu.
3. Cho $W > 2\nu$. Chứng tỏ rằng $f(0)$ và $f(\frac1W)$ xác định $A \sin\varphi$ và $A \cos\varphi$, và do đó xác định sóng.
:::

::: exercise exr:psum-poisson-variation {level=3}
Cho $f$ khả vi liên tục trên $\mathbb{R}$ với $f, f' \in L^1(\mathbb{R})$. Không có giả thiết nào về $\hat f$.

1. Chứng tỏ rằng $|f(x)| \le \int_n^{n+1} (|f| + |f'|)$ với $n \le x \le n + 1$. Suy ra rằng $\sum_n f(x + n)$ hội tụ tuyệt đối và đều trên $[0, 1]$.
2. Chứng tỏ rằng $|f_{\mathrm{per}}(b) - f_{\mathrm{per}}(a)| \le \int_a^b \sum_n |f'(x + n)| \, dx$, nên $f_{\mathrm{per}}$ có biến phân bị chặn trên $[0, 1]$.
3. Kết luận rằng $\sum_n f(n) = \lim_{K \to \infty} \sum_{|k| \le K} \hat f(k)$.
:::

::: exercise exr:psum-theta-hermite {level=3}
1. Cho $f \in \mathcal{S}(\mathbb{R})$ với $\hat f = \lambda f$ và $\lambda \ne 1$. Chứng tỏ rằng $\sum_n f(n) = 0$.
2. Theo @exr:ftr-derivative-gaussian, $h(x) = (x^2 - \frac{1}{4\pi}) e^{-\pi x^2}$ có $\hat h = -h$. Suy ra rằng $\vartheta'(1) = -\frac14 \vartheta(1)$.
3. Chứng tỏ rằng $\varphi(u) = e^{u/2} \vartheta(e^{2u})$ là một hàm chẵn của $u \in \mathbb{R}$, và chứng minh lại phần 2 từ $\varphi'(0) = 0$.
:::

::: exercise exr:psum-lattice-theta {level=3}
Với một dàn $L$ trong $\mathbb{R}^n$ và $\operatorname{Re} z > 0$ cho $\vartheta_L(z) = \sum_{v \in L} e^{-\pi z|v|^2}$.

1. Chứng tỏ rằng $\vartheta_{L^*}(\frac1t) = \operatorname{vol}(L) \, t^{n/2} \, \vartheta_L(t)$ với $t > 0$. Suy ra rằng $t^{n/2} \vartheta_L(t) \to \frac{1}{\operatorname{vol}(L)}$ khi $t \to 0$.
2. Cho $L^* = L$, và cho $|v|^2$ là một số nguyên chẵn với mọi $v \in L$. Chứng tỏ rằng $\vartheta_L(\frac{1}{z + i}) = (\sqrt{z + i})^n \, \vartheta_L(z)$.
3. Ánh xạ $z \mapsto \frac{1}{z + i}$ cho ánh xạ đồng nhất khi áp dụng ba lần, và nó giữ cố định $e^{-\pi i/6}$. Suy ra từ phần 2 rằng $n$ là một bội của $8$.
:::

::: exercise exr:psum-oversampling {level=3}
Cho $f$ liên tục và có băng tần giới hạn trong $[-\frac12, \frac12]$, và cho $W > 1$. Cho $\hat\kappa$ bằng $1$ trên $[-\frac12, \frac12]$, bằng $0$ với $|\xi| \ge W - \frac12$, và tuyến tính ở giữa.

1. Chứng tỏ rằng $\kappa(x) = W \operatorname{sinc}(Wx) \operatorname{sinc}((W - 1)x)$, bằng cách viết $\hat\kappa$ thành tích chập của hai hàm hộp.
2. Chứng tỏ rằng $f(x) = \frac1W \sum_n f(\frac nW) \, \kappa(x - \frac nW)$, với sự hội tụ tuyệt đối.
3. Với một $x$ cố định, so sánh sai số của tổng trên $|n| \le N$ với sai số của @eq:psum-sampling. Chứng tỏ rằng nó là $O(N^{-3/2})$, trong khi lập luận cho @eq:psum-sampling cho $O(N^{-1/2})$.
:::

::: exercise exr:psum-zeta-general {level=3}
Cho $f \in \mathcal{S}(\mathbb{R})$ chẵn, và cho $M_f(s) = \int_0^\infty f(t) t^{s-1} \, dt$ với $\operatorname{Re} s > 0$.

1. Với $\operatorname{Re} s > 1$ chứng tỏ rằng $\zeta(s) M_f(s) = \int_0^\infty \sum_{n \ge 1} f(nt) \, t^{s-1} \, dt$.
2. Dùng $\sum_n f(nt) = \frac1t \sum_k \hat f(\frac kt)$ trên $(0, 1)$ để chứng tỏ rằng
$$ \zeta(s) M_f(s) = \int_1^\infty \sum_{n \ge 1} \big( f(nt) t^{s-1} + \hat f(nt) t^{-s} \big) \, dt + \frac{\hat f(0)}{2(s - 1)} - \frac{f(0)}{2s} . $$
3. Suy ra rằng $\zeta(s) M_f(s) = \zeta(1 - s) M_{\hat f}(1 - s)$ với $0 < \operatorname{Re} s < 1$. Hàm $f(x) = e^{-\pi x^2}$ cho gì?
:::

::: exercise exr:psum-shannon {level=4 source=shannon1949b}
Định lý 1 của Shannon nói rằng một hàm của thời gian không có tần số nào trên $F$ chu kỳ mỗi giây được xác định bởi các tung độ của nó tại các điểm cách nhau $\frac{1}{2F}$ giây.

1. Suy ra điều này từ @thm:psum-sampling. Nói rõ lập luận của Shannon bao gồm những hàm nào, và nó dùng ở đâu việc $\hat f$ triệt tiêu bên ngoài băng tần.
2. Giả sử chỉ các mẫu tại $\frac{n}{2F}$ với $1 \le n \le 2FT$ khác $0$, trong đó $2FT$ là một số nguyên. Chứng tỏ rằng các hàm này tạo thành một không gian có số chiều $2FT$, và $\int |f|^2$ bằng $\frac{1}{2F}$ lần bình phương khoảng cách từ vectơ các mẫu đến $0$.
3. Shannon nói thêm, không chứng minh, rằng các giá trị của $f$ và $f'$ tại các điểm lấy mẫu cách một điểm lấy một điểm là đủ. Hãy chứng minh điều đó.
:::

::: exercise exr:psum-jacobi {level=4 source=jacobi1829}
Lý thuyết của Jacobi dùng ba chuỗi theta. Với $t > 0$ cho $\vartheta_3 = \vartheta$, $\vartheta_2(t) = \sum_n e^{-\pi (n + 1/2)^2 t}$ và $\vartheta_4(t) = \sum_n (-1)^n e^{-\pi n^2 t}$.

1. Chứng tỏ rằng $\vartheta_4(\frac1t) = \sqrt t \, \vartheta_2(t)$.
2. Xếp các cặp $(m, n)$ trong $\vartheta_3(t)^2$ và $\vartheta_4(t)^2$ theo tính chẵn lẻ của $m + n$. Chứng tỏ rằng $\vartheta_3(t)^2 + \vartheta_4(t)^2 = 2\vartheta_3(2t)^2$ và $\vartheta_3(t)^2 - \vartheta_4(t)^2 = 2\vartheta_2(2t)^2$. Chứng tỏ theo cùng cách rằng $\vartheta_2(t)^2 = 2\vartheta_2(2t) \vartheta_3(2t)$.
3. Suy ra đẳng thức Jacobi $\vartheta_3^4 = \vartheta_2^4 + \vartheta_4^4$.
:::

::: exercise exr:psum-theta-compute {level=2 compute=true}
Viết một chương trình tính $\vartheta(t)$ từ các số hạng $|n| \le N$ của chuỗi của nó, và cả dưới dạng $t^{-1/2} \vartheta(\frac1t)$ từ các số hạng $|n| \le N'$. Với $t = 0.01$, $0.1$ và $1$, tìm các $N$ và $N'$ nhỏ nhất mà sai số dưới $5 \cdot 10^{-10}$. In ra $\vartheta(t)$ và $\sqrt t \, \vartheta(t)$ tại $t = 0.01$ từ cả hai tổng.
:::

::: exercise exr:psum-lean {level=2 lean=true}
Mathlib có quy luật của hàm theta dưới tên `Real.tsum_exp_neg_mul_int_sq`: với `0 < a` nó viết tổng của `Real.exp (-π * a * n ^ 2)` trên các số nguyên thành `1 / a ^ (1 / 2 : ℝ)` nhân với tổng của `Real.exp (-π / a * n ^ 2)`. Phát biểu và chứng minh trong Lean dạng $\sqrt a \, \sum_n e^{-\pi a n^2} = \sum_n e^{-\pi n^2/a}$ với `√a`.
:::

## Cùng trao đổi

- Các điểm của $\mathbb{Z}$ không thể phân biệt một sóng có tần số $k$ với một hằng số. Hãy giải thích cho một bạn cùng lớp vì sao chỉ một nhận xét này nằm sau công thức tổng Poisson, công thức hình thang và sự gập các tần số.
- Trong một bộ phim, các bánh xe của một chiếc ô tô có thể trông như quay ngược. Hãy giải thích điều này bằng @cor:psum-aliasing.
- Dự án: ghi lại hoặc tính một tín hiệu có tần số cao nhất đã biết. Lấy mẫu nó trên và dưới tốc độ Nyquist của nó, dựng lại nó bằng @alg:psum-sampling, và trình bày các kết quả.
