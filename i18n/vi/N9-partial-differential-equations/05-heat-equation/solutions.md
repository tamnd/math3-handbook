---
title: "Lời giải"
source: content/N9-partial-differential-equations/05-heat-equation/solutions.md
source_hash: "f24303f6"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pht-opening
1. Sau $9$ giờ. Thời gian tăng theo bình phương của khoảng cách.
2. Với $u = x$, cả hai vế bằng $0$. Với $u = x^2 + 2t$, cả hai vế bằng $2$. Ta có $x = t^{1/2} \cdot \frac{x}{\sqrt t}$, nên $\alpha = -\frac12$, và $x^2 + 2t = t \big( \frac{x^2}{t} + 2 \big)$, nên $\alpha = -1$.
3. Ta có $K_1(0) = (4\pi)^{-1/2} = 0.2821$. Giá trị này giảm theo thừa số $\sqrt{100} = 10$.
:::

::: answer chk:pht-cauchy
1. Ta có $u(x, t) = 3 + e^{-4t} \cos 2x$, theo tính tuyến tính và @ex:pht-gaussian.
2. Ở đây $a = \frac18$, nên với $0 < t < T_a = 2$.
3. Chặn trong @eq:pht-envelope có thừa số $(4\pi\tau_0)^{-n/2}$, và $p(z, \frac1t)$ chỉ bị chặn khi $\frac1t \le \frac{1}{\tau_0}$.
4. Ta có $u(x, t) = \int_{-\infty}^x K_t(z) \, dz = \frac12 \big( 1 + \operatorname{erf}\big( \frac{x}{\sqrt{4t}} \big) \big)$. Với $x$ cố định, đại lượng này dần tới $\frac12$.
:::

::: answer chk:pht-duhamel
1. Giá trị ban đầu $e^{-s} \cos x$ tại thời điểm $s$ trở thành $e^{-(t-s)} e^{-s} \cos x = e^{-t} \cos x$. Vậy $u = t e^{-t} \cos x$. Kiểm tra: $u_t = e^{-t} \cos x - u$ và $u_{xx} = -u$.
2. Trong Bước 2, cho các chặn của $h_{x_i}$ và $h_{x_i x_j}$, là những chặn cho phép lấy đạo hàm dưới dấu tích phân. Trong Bước 3, cho chặn khả tích, và trong Bước 4, cho độ lớn của phần bị cắt bỏ.
3. Chỉ có số hạng đầu, $h(x, t, t - \varepsilon) = 1$. Ở đây $h = 1$ và $\Delta h = 0$.
:::

::: answer chk:pht-half-line
1. Ta có $\frac{x}{\sqrt{4kt}} = \frac{0.1}{\sqrt{4 \cdot 10^{-6} \cdot 10^4}} = 0.5$. Nhiệt độ là $20 \cdot 0.5205 = 10.4$ độ.
2. Lũy thừa bậc hai, $T_0^2$. Nhiệt độ bằng một nửa cho tuổi bằng một phần tư, tức $24$ triệu năm.
3. Độ dài tỉ lệ với căn bậc hai của chu kỳ, và $35 \, \mathrm{m}$ gấp $10$ lần $3.5 \, \mathrm{m}$. Vậy chu kỳ là $100$ năm.
:::

::: answer chk:pht-maximum
1. Giá trị lớn nhất là $1$ tại $(0, 0)$, trên mặt đáy. Giá trị nhỏ nhất là $-2$ tại $(\pm 1, 1)$, trên các cạnh bên.
2. Có. Với mỗi $T' < T$, định lý đúng trên $\overline{U_{T'}}$, nên $u \le \max_{\Gamma_T} u$ khi $t < T$. Theo tính liên tục, điều này cũng đúng tại $t = T$.
3. Đặt $w = \frac{x(1-x)}{2}$. Khi đó $w_t = 0 = w_{xx} + 1$, và $w \ge 0 = u$ trên $\Gamma_T$. Phần 3 của @cor:pht-uniqueness-bounded cho $u \le w$.
:::

::: answer chk:pht-growth
1. Đặt $\sigma = S - t$, khi đó $\Phi_S = \sigma^{-1/2} e^{x^2/(4\sigma)}$. Ta có $\partial_t \Phi_S = \big( \frac{1}{2\sigma} + \frac{x^2}{4\sigma^2} \big) \Phi_S$. Ngoài ra $\partial_x \Phi_S = \frac{x}{2\sigma} \Phi_S$, và $\partial_x^2 \Phi_S = \big( \frac{1}{2\sigma} + \frac{x^2}{4\sigma^2} \big) \Phi_S$.
2. Cần chặn dưới $u \ge -Ae^{a|x|^2}$, tức là chặn trên cho $-u$. Chặn này đúng vì $u$ bị chặn.
3. Có. Chọn $a > 0$ với $4aT < 1$. Có một số $A$ sao cho $|x| \le Ae^{ax^2}$ với mọi $x$. Vậy cả $u$ và dữ kiện đều thỏa mãn các chặn, và @cor:pht-well-posed áp dụng được.
:::

::: answer chk:pht-tychonoff
1. Ở đây $\varphi' = 2t$, $\varphi'' = 2$ và các đạo hàm cấp cao hơn bằng $0$. Vậy $u = t^2 + tx^2 + \frac{x^4}{12}$, và $u_t = 2t + x^2 = u_{xx}$.
2. Cho sự hội tụ đều ở Bước 1 gần $t = 0$. Chặn thứ nhất, chứa $\frac8t$, chỉ cho hội tụ đều khi $t \ge \tau_0 > 0$.
3. Mọi số hạng của $u_x$ đều chứa lũy thừa lẻ của $x$, nên $v(0, t) = 0$. Nhưng $v$ khác $0$. Nếu không thì $u(x, t) = \varphi(t)$ với mọi $x$, và khi đó $u_{xx} = 0$ không bằng $u_t = \varphi'(t)$.
:::

::: answer chk:pht-smoothing
1. Với $|x|$ thì không, vì hàm này không giải tích tại $0$ (@prop:pht-interior). Với $x^2$ thì có: $u = x^2 + 2(t - 1)$.
2. Ở đó $\zeta = 1$ trên một tập mở, nên $\zeta_s$, $\nabla\zeta$ và $\Delta\zeta$ đều bằng $0$.
3. Sai số bằng $\varepsilon e^{100 \cdot 0.1} = \varepsilon e^{10}$, vào khoảng $22000 \, \varepsilon$.
:::

::: answer chk:pht-schemes
1. Với $\tau \le 5 \cdot 10^{-5}$. Vậy cần ít nhất $20000$ bước.
2. Với $\lambda = \frac12$, các giá trị là $0, \frac12, 0, \frac12, 0$. Với $\lambda = 1$, chúng là $0, 1, -1, 1, 0$.
3. Nếu $W_i$ lớn nhất nằm ở một đầu thì nó bằng $0$, và điều này cho số $0$ trong chặn thứ nhất của @eq:pht-implicit-maximum. Với sai số, ta dùng $E_0^k = E_N^k = 0$.
:::

::: answer chk:pht-p4-link
1. Xác suất bằng $\int_{-1}^1 K_{1/2}(x) \, dx = \operatorname{erf}\big( \frac{1}{\sqrt2} \big) = 0.683$.
2. Nghiệm là $u(x, t) = \mathbb{E} \, g(x + B_t) = (K_{t/2} * g)(x)$.
3. Kỳ vọng bằng $(K_{t/2} * \cos)(0) = e^{-t/2}$.
:::

## Bài tập

::: solution exr:pht-kernel-solves
Cả hai đều bằng $\big( \frac{x^2}{4t^2} - \frac{1}{2t} \big) K_t(x)$. Với đại lượng thứ hai, $\partial_x K_t = -\frac{x}{2t} K_t$, và lấy đạo hàm thêm một lần cho $-\frac{1}{2t} K_t + \frac{x^2}{4t^2} K_t$. Nhiệt độ tăng tại nơi $x^2 > 2t$, bên ngoài căn bậc hai của bình phương khoảng cách trung bình, và giảm ở bên trong.
:::

::: solution exr:pht-polynomial
Các nghiệm là $x^2 + 2t$, $x^3 + 6xt$ và $x^4 + 12x^2 t + 12t^2$. Với nghiệm cuối, $u_t = 12x^2 + 24t = u_{xx}$. Cho $T > 0$ và chọn $a > 0$ với $4aT < 1$. Một đa thức $q$ thỏa mãn $|q(x, t)| \le Be^{ax^2}$ với mọi $x$ và $0 \le t \le T$, với một số $B$ nào đó. Vậy dữ kiện thỏa mãn giả thiết của hệ quả, và $q$ nằm trong $\mathcal{E}_T$, nơi nghiệm là duy nhất. Điều này đúng với mọi $T$.
:::

::: solution exr:pht-gaussian-width
Với $c = -1$ và $n = 3$, ta có $u = (1 + 4t)^{-3/2} e^{-|x|^2/(1 + 4t)}$. Giá trị lớn nhất thỏa mãn $(1 + 4t)^{-3/2} = \frac18$ khi $1 + 4t = 4$, tức là tại $t = \frac34$. Tích phân của $e^{-|x|^2/q}$ trên $\mathbb{R}^3$ bằng $(\pi q)^{3/2}$, nên tích phân của $u$ bằng $\pi^{3/2}$ tại mọi thời điểm.
:::

::: solution exr:pht-half-time
Ta cần $\frac{1}{2\sqrt t} = 0.47694$, nên $t = \frac{1}{4 \cdot 0.47694^2} = 1.099$. Với lớp nóng $|x| < b$, hàm $u(bx, b^2 t)$ là nghiệm của bài toán thứ nhất, nên thời điểm cần tìm là $1.099 \, b^2$.
:::

::: solution exr:pht-semigroup
Ta có
$$ -\frac{|x - y|^2}{4s} - \frac{|y|^2}{4t} = -\frac{s + t}{4st} \Big| y - \frac{t}{s + t} x \Big|^2 - \frac{|x|^2}{4(s + t)} . $$
Thật vậy, các số hạng chứa $|y|^2$ và $x \cdot y$ khớp nhau, và với $|x|^2$ ta cần $\frac{1}{4s} = \frac{t}{4s(s + t)} + \frac{1}{4(s + t)}$, điều này đúng. Tích phân theo $y$ của hàm mũ thứ nhất bằng $\big( \frac{4\pi st}{s + t} \big)^{n/2}$. Cùng với các thừa số $(4\pi s)^{-n/2} (4\pi t)^{-n/2}$, ta được $(4\pi(s + t))^{-n/2}$. Vậy tích chập bằng $K_{s+t}(x)$.
:::

::: solution exr:pht-decay
1. Ta có $K_t(z) \le (4\pi t)^{-n/2}$ với mọi $z$, và $|u| \le \int K_t(x - y) |g(y)| \, dy$.
2. Theo @thm:fub-tonelli, hàm $K_t(x - y) g(y)$ khả tích trên $\mathbb{R}^n \times \mathbb{R}^n$, vì $\iint K_t(x - y) |g(y)| \, dx \, dy = \int |g|$. Vậy @thm:fub-fubini cho $\int u \, dx = \int g(y) \int K_t(x - y) \, dx \, dy = m$.
3. Đặt $\phi(z) = e^{-|z|^2/4}$. Gradient của nó có độ dài $\frac{|z|}{2} \phi(z) \le 1$, nên theo định lý giá trị trung bình, $|\phi(z) - \phi(z')| \le |z - z'|$. Ngoài ra $|\phi(z) - \phi(z')| \le 1$. Vì $t^{n/2} K_t(z) = (4\pi)^{-n/2} \phi(z/\sqrt t)$,
$$ t^{n/2} |u(x, t) - mK_t(x)| \le (4\pi)^{-n/2} \int_{\mathbb{R}^n} \min\Big( 1, \frac{|y|}{\sqrt t} \Big) |g(y)| \, dy . $$
Vế phải không phụ thuộc vào $x$. Hàm dưới dấu tích phân không vượt quá $|g|$ và dần tới $0$ khi $t \to \infty$ với mỗi $y$. Theo @thm:mct-dominated, tích phân dần tới $0$.
:::

::: solution exr:pht-reaction
1. Đặt $v = e^{-ct} u$. Khi đó $v_t = e^{-ct}(u_t - cu) = v_{xx}$ và $v(\cdot, 0) = g$. Vậy $u = e^{ct} (K_t * g)$ là một nghiệm, và nó là nghiệm duy nhất trong $\mathcal{E}_T$, vì $v$ là nghiệm duy nhất.
2. Hàm này giải phương trình nếu $\mu = c - \frac{\pi^2}{L^2}$. Nó tăng khi và chỉ khi $L > \frac{\pi}{\sqrt c}$.
:::

::: solution exr:pht-drift
Nếu $v_t = v_{xx}$ và $u(x, t) = v(x + bt, t)$ thì $u_t = bv_x + v_t = bu_x + u_{xx}$. Vậy $u(x, t) = (K_t * g)(x + bt)$. Với $g = e^{-x^2}$ ta được $u = (1 + 4t)^{-1/2} e^{-(x + bt)^2/(1 + 4t)}$, với giá trị lớn nhất tại $x = -bt$.
:::

::: solution exr:pht-odd
1. Thực hiện phép đổi biến $y \to -y$ trong $u(-x, t) = \int K_t(-x - y) g(y) \, dy$, và dùng tính chẵn của $K_t$. Kết quả là $\int K_t(x - y) g(-y) \, dy$, bằng $-u(x, t)$ hoặc $u(x, t)$.
2. Với $g$ bị chặn và đo được trên $(0, \infty)$, đặt $u(x, t) = \int_0^\infty (K_t(x - y) + K_t(x + y)) g(y) \, dy$. Đây là $K_t * \tilde g$ với thác triển chẵn $\tilde g$, nên @thm:pht-cauchy cho phương trình và giới hạn $g(x_0)$ tại các điểm $x_0 > 0$ nơi $g$ liên tục. Theo phần 1 và tính trơn, $u(\cdot, t)$ là một hàm trơn chẵn, nên $u_x(0, t) = 0$.
3. Thác triển chẵn chính là lớp nóng. Vậy $u(0, t) = \operatorname{erf}\big( \frac{1}{2\sqrt t} \big)$.
:::

::: solution exr:pht-explicit
1. Cho $\lambda \le \frac12$, và cho mọi $U_j^k$ nằm trong $[a, b]$ với $a \le 0 \le b$. Với $0 < j < N$, giá trị $U_j^{k+1}$ là một trung bình của ba giá trị trong số đó với các trọng số $\ge 0$ có tổng bằng $1$. Vậy nó cũng nằm trong $[a, b]$, và hai giá trị $0$ ở hai đầu cũng vậy. Quy nạp cho phần 1. Tương tự, $\max_j |E_j^{k+1}| \le \max_j |E_j^k| + r$, và quy nạp cho chặn với $kr$.
2. Đặt $u_j^k = u(jh, t_k)$. Công thức Taylor theo $t$ cho $\frac{u_j^{k+1} - u_j^k}{\tau} = u_t(jh, t_k) + \frac\tau2 u_{tt}(jh, \xi)$ với một thời điểm $\xi$ nằm giữa $t_k$ và $t_{k+1}$. Công thức Taylor theo $x$ đến cấp $4$, cho $u_{j+1}^k$ và $u_{j-1}^k$, cho một sai phân cấp hai sai khác $u_{xx}(jh, t_k)$ không quá $\frac{h^2}{12} M$. Vì $u_t = u_{xx}$ (tại $t = 0$ thì theo tính liên tục),
$$ u_j^{k+1} = \lambda u_{j-1}^k + (1 - 2\lambda) u_j^k + \lambda u_{j+1}^k + \tau\varrho_j^k , \qquad |\varrho_j^k| \le M \Big( \frac\tau2 + \frac{h^2}{12} \Big) . $$
Sai số $E_j^k = U_j^k - u_j^k$ bằng $0$ tại hai đầu và khi $k = 0$. Vậy bước 1 với $r = \tau M \big( \frac\tau2 + \frac{h^2}{12} \big)$ cho chặn cần tìm, vì $k\tau = t_k$.
3. Nếu $U_j^k = q(-1)^j$ thì $U_j^{k+1} = q(-1)^j(-\lambda + 1 - 2\lambda - \lambda) = (1 - 4\lambda) q (-1)^j$. Với $\lambda > \frac12$ ta có $1 - 4\lambda < -1$, nên các lũy thừa không bị chặn.
:::

::: solution exr:pht-ancient
Cho $|u| \le M$.

1. Cố định $t \le 0$ và $\tau > 0$. Hàm $(x, s) \mapsto u(x, t - \tau + s)$ với $0 \le s \le \tau$ là một nghiệm bị chặn với giá trị ban đầu $u(\cdot, t - \tau)$, và $K_s * u(\cdot, t - \tau)$ là một nghiệm khác. Theo @thm:pht-growth, áp dụng cho hiệu và cho số đối của nó, hai nghiệm bằng nhau. Lấy $s = \tau$.
2. Với $x, x'$ thực, ta có
$$ |u(x, t) - u(x', t)| \le M \int_{\mathbb{R}} |K_\tau(x - y) - K_\tau(x' - y)| \, dy \le M |x - x'| \int_{\mathbb{R}} |K_\tau'(z)| \, dz = \frac{M|x - x'|}{\sqrt{\pi\tau}} . $$
Ở bước thứ hai, hãy viết hiệu thành một tích phân của $K_\tau'$ và đổi thứ tự lấy tích phân. Bước cuối chính là @eq:pht-kernel-gradient. Bây giờ cho $\tau \to \infty$, trong khi vế trái không phụ thuộc vào $\tau$. Vậy $u(\cdot, t)$ là hằng số với mỗi $t$. Khi đó $u_t = u_{xx} = 0$, và $u$ là hằng số.
3. Lấy $u = e^{x + t}$.
:::

::: solution exr:pht-periodic
Ta cắt tích phân trên $\mathbb{R}$ thành các tích phân trên những khoảng có độ dài $1$. Vì $g$ có chu kỳ $1$,
$$ u(x, t) = \sum_{j \in \mathbb{Z}} \int_0^1 K_t(x - y + j) g(y) \, dy = \int_0^1 P(x - y) g(y) \, dy , \qquad P(z) = \sum_{j \in \mathbb{Z}} K_t(z + j) . $$
Ta có $\int_{\mathbb{R}} K_t = \sum_j \int_0^1 K_t(z + j + s) \, ds$. Với $0 \le s \le 1$, hiệu $|K_t(z + j) - K_t(z + j + s)|$ không vượt quá $\int_{z+j}^{z+j+1} |K_t'|$. Ta lấy tổng theo $j$:
$$ |P(z) - 1| \le \int_{\mathbb{R}} |K_t'| = 2K_t(0) = \frac{1}{\sqrt{\pi t}} . $$
Vậy $|u - m| = \big| \int_0^1 (P(x - y) - 1) g(y) \, dy \big| \le \frac{1}{\sqrt{\pi t}} \max |g|$.

Chặn này không sắc. Hàm $u(\cdot, s) - m$ tuần hoàn với trung bình $0$. Nếu ta xuất phát từ nó, chặn cho biết sau khoảng thời gian $\frac4\pi$, giá trị lớn nhất của nó giảm ít nhất một nửa. Lặp lại điều này, ta thấy $\max |u(\cdot, t) - m|$ giảm theo hàm mũ. Giá trị ban đầu $\cos 2\pi x$ cho tốc độ thực sự $e^{-4\pi^2 t}$.
:::

::: solution exr:pht-mean-value
1. Đặt $\sigma = -s$. Điều kiện $(4\pi\sigma)^{-n/2} e^{-|y|^2/(4\sigma)} > r^{-n}$ có nghĩa là $|y|^2 < 2n\sigma \log\frac{r^2}{4\pi\sigma}$. Vậy $E(r)$ khác rỗng chỉ khi $0 < \sigma < \frac{r^2}{4\pi}$. Lát cắt của nó tại thời điểm $-\sigma$ là một hình cầu bán kính $\rho(\sigma)$, trong đó $\rho(\sigma)^2 = 2n\sigma \log\frac{r^2}{4\pi\sigma} \to 0$ khi $\sigma \to 0$. Với $r$ nhỏ, bao đóng của $E(r)$ nằm trong miền $u$ trơn.
2. Vì $K_t$ giải phương trình truyền nhiệt nên $k_s = -\Delta k$. Vậy $w_s + \Delta w = \frac{k_s}{k} + \frac{\Delta k}{k} - \frac{|\nabla k|^2}{k^2} = -|\nabla w|^2$. Từ $w = -\frac n2 \log(4\pi\sigma) - \frac{|y|^2}{4\sigma}$ ta được $\nabla w = -\frac{y}{2\sigma}$.
3. Hàm $\psi$ dương trong $E(r)$ và bằng $0$ trên mép của mỗi lát cắt, và $\nabla\psi = \nabla w$, $\psi_s = w_s$. Trên mỗi lát cắt, ta lấy tích phân từng phần, trước hết với $\psi$ rồi với $\frac{\psi^2}{2}$:
$$ \int u |\nabla w|^2 \, dy = -\int \psi (\nabla u \cdot \nabla w + u \Delta w) \, dy = \int \Big( \frac{\psi^2}{2} \Delta u + u \psi w_s + u \psi |\nabla w|^2 \Big) \, dy . $$
Ở đây ta đã dùng $-\int \psi \nabla\psi \cdot \nabla u = \int \frac{\psi^2}{2} \Delta u$ và phần 2. Ta có $u\psi w_s = u \big( \frac{\psi^2}{2} \big)_s$. Ta lấy tích phân trên $s < -\varepsilon$, và lấy tích phân từng phần theo $s$, với $\frac{\psi^2}{2}$ được thác triển bằng $0$ bên ngoài $E(r)$; hàm thác triển này có đạo hàm liên tục. Kết quả là $-\iint u_s \frac{\psi^2}{2}$ cộng với số hạng $\int u \frac{\psi^2}{2} \, dy$ tại $s = -\varepsilon$. Ở đó $\psi \le \frac n2 \log\frac{r^2}{4\pi\varepsilon}$, và thể tích của lát cắt bằng một hằng số nhân với $\big( \varepsilon \log\frac{r^2}{4\pi\varepsilon} \big)^{n/2}$, nên số hạng này dần tới $0$. Vì $u_s = \Delta u$ nên các số hạng chứa $\frac{\psi^2}{2}$ triệt tiêu nhau. Mọi tích phân đều hội tụ: trên lát cắt, $|\nabla w|^2 \le \frac{n}{2\sigma} \log\frac{r^2}{4\pi\sigma}$, nên tích phân của nó không vượt quá một lũy thừa của logarit nhân với $\sigma^{n/2 - 1}$.
4. Đặt $\psi_+ = \max(\psi, 0)$. Theo phần 3, $I(r) = \iint u |\nabla w|^2 \psi_+ \, dy \, ds$ trên mọi $(y, s)$ với $s < 0$. Xem như hàm của $r$, $\psi_+$ bằng $0$ hoặc bằng $w + n\log r$, với đạo hàm bằng $0$ hoặc $\frac nr$, trừ trên tập $\psi = 0$, là tập có độ đo $0$. Theo định lý hội tụ bị trội, $I'(r) = \frac nr \iint_{E(r)} u |\nabla w|^2 = \frac nr I(r)$. Vậy $r^{-n} I(r)$ là hằng số.

Còn lại phải cho $r \to 0$. Gọi $c$ là giá trị của $r^{-n} I(r)$ khi $u = 1$. Vì $E(r)$ co về gốc tọa độ và $u$ liên tục tại đó, $r^{-n} I(r) \to c \, u(0, 0)$, nên $r^{-n} I(r) = c \, u(0, 0)$ với mọi $r$ nhỏ. Để tính $c$, ta dùng $\int_{|y| < \rho} |y|^2 \, dy = \frac{n\omega_n}{n + 2} \rho^{n+2}$ và biến $l = \log\frac{r^2}{4\pi\sigma}$, với $\rho^2 = 2n\sigma l$ và $d\sigma = -\sigma \, dl$:
$$ c = r^{-n} \int \frac{1}{4\sigma^2} \, \frac{n\omega_n}{n + 2} (2n\sigma l)^{n/2 + 1} \, d\sigma = \frac{n\omega_n (2n)^{n/2+1}}{4(n + 2)(4\pi)^{n/2}} \int_0^\infty l^{n/2+1} e^{-nl/2} \, dl . $$
Tích phân cuối bằng $\big( \frac2n \big)^{n/2+2} \Gamma\big( \frac n2 + 2 \big)$, và $\Gamma\big( \frac n2 + 2 \big) = \frac{n + 2}{2} \Gamma\big( \frac n2 + 1 \big)$. Vậy $c = \pi^{-n/2} \omega_n \Gamma\big( \frac n2 + 1 \big) = 1$. Vì $|\nabla w|^2 = \frac{|y|^2}{4s^2}$, đây chính là @eq:pht-mean-value.
:::

::: solution exr:pht-slow
1. Thay $y$ bằng $\sqrt t \, y$ trong $\int K_t(y) g(y) \, dy$. Vì $\sqrt t \, K_t(\sqrt t \, y) = K_1(y)$, ta được điều cần chứng minh.
2. Cho $y \ne 0$, và đặt $p = \sqrt{\log(1 + ty^2)}$ và $q = \sqrt{\log(1 + t)}$. Khi đó
$$ p - q = \frac{1}{p + q} \log\frac{1 + ty^2}{1 + t} \to 0 \qquad (t \to \infty) , $$
vì logarit dần tới $\log y^2$ và $p + q \to \infty$. Vậy $g(\sqrt t \, y) - g(\sqrt t) \to 0$ với mỗi $y \ne 0$. Hàm dưới dấu tích phân $K_1(y) \big( g(\sqrt t \, y) - g(\sqrt t) \big)$ không vượt quá $2K_1(y)$, nên @thm:mct-dominated cho $u(0, t) - g(\sqrt t) \to 0$. Số $q$ tăng liên tục đến $\infty$, nên $g(\sqrt t) = \cos q$ nhận các giá trị $1$ và $-1$ tại những thời điểm lớn tùy ý. Do đó $u(0, t)$ đến gần $1$ và gần $-1$ hết lần này đến lần khác.
3. Dữ kiện không khả tích và cũng không tuần hoàn.
:::

::: solution exr:pht-widder
1. Cố định $t$, và cho $S \le T - t$. Cho $\chi$ liên tục với $0 \le \chi \le 1$, $\chi = 1$ khi $|y| \le R$ và $\chi = 0$ khi $|y| \ge R + 1$. Đặt $v(x, s) = \int K_s(x - y) \chi(y) u(y, t) \, dy$. Dữ kiện $\chi u(\cdot, t)$ liên tục và không vượt quá một số $M$ nào đó, nên $v$ là một nghiệm, liên tục khi $s \ge 0$. Với $|x| \ge r > R + 1$ và $0 < s \le S$, phần 2 của @prop:pht-kernel cho $v(x, s) \le M \int_{|z| \ge r - R - 1} K_s(z) \, dz \le \frac{2SM}{(r - R - 1)^2}$. Khi $r$ lớn, đại lượng này không vượt quá một số $\varepsilon > 0$ cho trước. Trên hình trụ trên $(-r, r)$, nghiệm $v - \varepsilon$ không vượt quá $u(x, t + s)$ trên biên parabolic: tại $s = 0$ vì $\chi \le 1$, và tại $|x| = r$ vì $u \ge 0$. Theo @thm:pht-maximum, điều này đúng ở bên trong. Cho $r \to \infty$ và $\varepsilon \to 0$. Vậy $v \le u(\cdot, t + \cdot)$. Cho $R \to \infty$. Theo định lý hội tụ đơn điệu, ta được điều cần chứng minh.
2. Đặt $g = u(\cdot, 0)$. Theo phần 1, $\int K_T(y) g(y) \, dy \le u(0, T)$ hữu hạn, nên $G(y) = g(y) e^{-y^2/(4T)}$ khả tích. Chứng minh của @thm:pht-cauchy vẫn đúng với $a = \frac{1}{4T}$ và chặn $g = G e^{ay^2}$, trong đó hàm khả tích $G$ thay cho hằng số $A$. Ở Bước 1, hàm dưới dấu tích phân có thêm thừa số $G(y)$. Ở Bước 3, chặn khi $|z| > \delta$ và $|x| \le R$ là
$$ K_t(z) \, e^{|x - z|^2/(4T)} \le e^{R^2/(2T)} \, (4\pi t)^{-1/2} \, e^{-\delta^2/(8t)} \qquad \Big( t \le \frac T4 \Big) , $$
và đại lượng này dần tới $0$. Vậy $K_t * g$ là một nghiệm khi $0 < t < T$, liên tục khi $t \ge 0$ với giá trị ban đầu $g$. Theo phần 1, nó không vượt quá $u$. Vậy hiệu là một nghiệm $\ge 0$ trên $[0, T)$ với giá trị ban đầu $0$.
3. Hàm $u$ liên tục, nên $w$ có đạo hàm liên tục $w_t = u$. Với $\varepsilon > 0$, đặt $w_\varepsilon(x, t) = \int_\varepsilon^t u \, ds$. Ta được lấy đạo hàm dưới dấu tích phân, nên $\partial_x^2 w_\varepsilon = \int_\varepsilon^t u_s \, ds = u(x, t) - u(x, \varepsilon)$. Do đó, với các số $\alpha_\varepsilon, \beta_\varepsilon$,
$$ w_\varepsilon(x, t) = \alpha_\varepsilon + \beta_\varepsilon x + \int_0^x (x - y) \big( u(y, t) - u(y, \varepsilon) \big) \, dy . $$
Cho $\varepsilon \to 0$. Vế trái dần tới $w$, và $u(y, \varepsilon) \to 0$ đều trên các tập bị chặn. Vậy $\alpha_\varepsilon$ và $\beta_\varepsilon$ cũng hội tụ, và $w = \alpha + \beta x + \int_0^x (x - y) u(y, t) \, dy$. Vậy $w_{xx} = u = w_t \ge 0$, và $w$ lồi theo $x$.
4. Theo tính lồi, $w(x, t) \le \frac12 \big( w(x + z, t) + w(x - z, t) \big)$. Lấy trung bình theo $0 \le z \le 1$, ta được $w(x, t) \le \frac12 \int_{x-1}^{x+1} w(y, t) \, dy$. Trên khoảng này, $K_s(y) \ge (4\pi s)^{-1/2} e^{-(|x| + 1)^2/(4s)}$. Hàm $w$ thỏa mãn các giả thiết của phần 1. Nó tăng theo $t$, vì $w_t = u \ge 0$. Vậy với $t \le T - s$
$$ w(x, t) \le \sqrt{\pi s} \, e^{(|x| + 1)^2/(4s)} \int_{\mathbb{R}} K_s(y) w(y, t) \, dy \le \sqrt{\pi s} \, e^{(|x| + 1)^2/(4s)} \, w(0, T) . $$
Vì $(|x| + 1)^2 \le 2x^2 + 2$, đây là một chặn dạng @eq:pht-growth-solution. Theo @thm:pht-growth, $w \le 0$ trên $[0, T - s]$. Vậy $w = 0$ và $u = w_t = 0$ ở đó. Số $s > 0$ là tùy ý, và $u$ liên tục, nên $u = 0$ trên $[0, T]$. Trong phần 2, khoảng là $[0, T)$. Ta dùng kết quả trên $[0, T']$ với mỗi $T' < T$.
5. Nghiệm đó nhận giá trị âm trong $\mathbb{R} \times (0, T]$ với mỗi $T > 0$, dù nhỏ đến đâu.
:::

::: solution exr:pht-tychonoff-1935
1. Trên $\operatorname{Re} z > 0$, hàm $z^{-p}$ chỉnh hình với nhánh chính của logarit. Hàm $(1 + w)^{-p}$ liên tục tại $w = 0$ với giá trị $1$, nên có một $\theta \in (0, 1)$ sao cho $\operatorname{Re} (1 + w)^{-p} \ge \frac12$ khi $|w| \le \theta$. Trên đường tròn $|z - t| = \theta t$ ta có $z = t(1 + w)$ và $|e^{-1/z^p}| \le e^{-1/(2t^p)}$. Ước lượng Cauchy (@thm:cif-estimates) cho điều cần chứng minh.
2. Đặt $s = \frac1t$. Giá trị lớn nhất của $s^k e^{-s^p/2}$ đạt tại $s^p = \frac{2k}{p}$, nên $|\varphi_p^{(k)}| \le k! \, C_1^k \, k^{k/p}$ với một hằng số $C_1$. Điều này cũng đúng khi $t \le 0$, nơi mọi đạo hàm bằng $0$. Các chặn của các số hạng ở Bước 1 trong chứng minh của @thm:pht-tychonoff giờ có tỉ số cỡ $k^{1 + 1/p}/k^2$. Các tỉ số này dần tới $0$ vì $p > 1$. Vậy chuỗi hội tụ như trước. Như trong phần 3 ở đó, $|u| \le \exp\big( \frac{x^2 s}{\theta} - \frac{s^p}{2} \big)$. Với $x \ne 0$, đặt $s = |x|^{2/(p-1)} \sigma$. Số mũ bằng $|x|^{2p/(p-1)} \big( \frac\sigma\theta - \frac{\sigma^p}{2} \big)$, và biểu thức trong ngoặc có cực đại hữu hạn $C$ trên $\sigma > 0$.
3. Lấy $p \ge 1 + \frac2\varepsilon$. Khi đó $\frac{2p}{p-1} = 2 + \frac{2}{p-1} \le 2 + \varepsilon$. Vì $|x|^q \le 1 + |x|^{2+\varepsilon}$ khi $q \le 2 + \varepsilon$, nghiệm trong phần 2 nằm trong lớp này, và nghiệm $0$ cũng vậy. Cả hai đều có giá trị ban đầu $0$.
4. Lặp lại Bước 1 của chứng minh @thm:pht-growth trên khoảng $U = (0, r)$ thay cho hình cầu, với $v = u - \mu\Phi_S$. Trên mặt đáy và tại $x = 0$ ta có $v \le 0$, và tại $x = r$ ta có $v \le 0$ khi $r$ lớn. Vậy $v \le 0$, và cho $\mu \to 0$ ta được $u \le 0$ khi $t \le \frac{1}{8a}$. Điều tương tự đúng với $-u$. Sau đó tiếp tục theo từng bước.
:::

::: solution exr:pht-orders
1. Các hệ số sin của $x(1 - x)$ bằng $\frac{8}{(m\pi)^3}$ với $m$ lẻ và bằng $0$ với $m$ chẵn. Các sai số lớn nhất tại các điểm lưới như sau.

| $N$ | hiện, $\lambda = 0.4$ | hiện, $\lambda = \frac16$ | ẩn, $\lambda = 0.4$ | ẩn, $\tau = h$ |
|---|---|---|---|---|
| $16$ | $4.19 \cdot 10^{-4}$ | $2.11 \cdot 10^{-7}$ | $1.01 \cdot 10^{-3}$ | $2.36 \cdot 10^{-2}$ |
| $32$ | $1.04 \cdot 10^{-4}$ | $1.32 \cdot 10^{-8}$ | $2.53 \cdot 10^{-4}$ | $1.29 \cdot 10^{-2}$ |
| $64$ | $2.61 \cdot 10^{-5}$ | $8.22 \cdot 10^{-10}$ | $6.33 \cdot 10^{-5}$ | $6.79 \cdot 10^{-3}$ |
| $128$ | $6.51 \cdot 10^{-6}$ | $5.14 \cdot 10^{-11}$ | $1.58 \cdot 10^{-5}$ | $3.48 \cdot 10^{-3}$ |

Logarit cơ số $2$ của các thương cho các cấp chính xác $2$, $4$, $2$ và, một cách chậm chạp, $1$.

2. Các hệ số giờ là $\frac{2}{m\pi} \big( \cos \frac{m\pi}{4} - \cos \frac{3m\pi}{4} \big)$. Với giá trị $1$ tại các bước nhảy, sai số với $\lambda = 0.4$ là $2.33 \cdot 10^{-2}$ khi $N = 16$ và $3.18 \cdot 10^{-3}$ khi $N = 128$, và cấp chính xác chỉ là $1$. Giá trị ban đầu trên lưới là một khối rộng quá khoảng $h$. Với giá trị $\frac12$ tại đó, các sai số là $2.30 \cdot 10^{-3}$ và $3.59 \cdot 10^{-5}$, và cấp chính xác lại là $2$. Với $\lambda = \frac16$, cấp chính xác cũng là $1$ hoặc $2$, và không còn là $4$. Phép thử `TestOrdersAtJump` của gói lặp lại phần 2.
:::

::: solution exr:pht-lean-mass
Mathlib phát biểu `integral_gaussian b : ∫ x : ℝ, Real.exp (-b * x ^ 2) = √(π / b)`. Ta dùng nó với $b = \frac{1}{4t}$ và đưa thừa số hằng ra ngoài tích phân.

```lean
import Mathlib.Analysis.SpecialFunctions.Gaussian.GaussianIntegral

open Real MeasureTheory

theorem heat_kernel_mass {t : ℝ} (ht : 0 < t) :
    ∫ x : ℝ, (√(4 * π * t))⁻¹ * exp (-(1 / (4 * t)) * x ^ 2) = 1 := by
  rw [integral_const_mul, integral_gaussian]
  have h : π / (1 / (4 * t)) = 4 * π * t := by field_simp
  rw [h]
  exact inv_mul_cancel₀ (by positivity)
```
:::
