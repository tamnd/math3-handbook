---
title: "Bài tập"
source: content/N9-partial-differential-equations/05-heat-equation/exercises.md
source_hash: "d9c36046"
translator: agent
reviewed_by: ""
---

::: exercise exr:pht-kernel-solves {level=1}
Cho $n = 1$. Hãy tính $\partial_t K_t(x)$ và $\partial_x^2 K_t(x)$ từ @eq:pht-kernel, và kiểm tra rằng chúng bằng nhau. Với những $x$ nào thì nhiệt độ tại $x$ tăng ở thời điểm $t$?
:::

::: exercise exr:pht-polynomial {level=1}
Với $n = 1$, hãy tìm các nghiệm ứng với dữ kiện $x^2$, $x^3$ và $x^4$ là đa thức theo $x$ và $t$. Tại sao @cor:pht-well-posed nói rằng mỗi nghiệm đó bằng @eq:pht-solution?
:::

::: exercise exr:pht-gaussian-width {level=1}
Cho $g(x) = e^{-|x|^2}$ trên $\mathbb{R}^3$. Hãy tìm $u$ bằng @lem:pht-gaussian-data. Tại thời điểm nào thì giá trị lớn nhất giảm xuống còn $\frac18$? Hãy kiểm tra rằng tích phân trên $\mathbb{R}^3$ không đổi.
:::

::: exercise exr:pht-half-time {level=1}
Trong lớp nóng @eq:pht-layer, hãy tìm thời điểm mà nhiệt độ tại tâm bằng $\frac12$. Hãy dùng $\operatorname{erf}(0.47694) = 0.5$. Thời điểm này thay đổi thế nào nếu lớp nóng là $|x| < b$?
:::

::: exercise exr:pht-semigroup {level=2}
Hãy chứng minh $K_s * K_t = K_{s+t}$ mà không dùng biến đổi Fourier. Hãy đưa về bình phương đủ theo $y$ trong số mũ $-\frac{|x - y|^2}{4s} - \frac{|y|^2}{4t}$.
:::

::: exercise exr:pht-decay {level=2}
Hãy chứng minh @prop:pht-decay. Với phần 3, hãy viết $t^{n/2}(u - mK_t)$ thành một tích phân theo $y$, và dùng tính chất $e^{-|z|^2/4}$ có gradient bị chặn.
:::

::: exercise exr:pht-reaction {level=2}
Cho $c$ là một số thực.

1. Hãy tìm nghiệm của $u_t = u_{xx} + cu$ trên $\mathbb{R}$ với dữ kiện liên tục bị chặn $g$, bằng một thừa số phụ thuộc vào $t$.
2. Vi khuẩn tăng trưởng với tốc độ $c > 0$ và lan ra với hệ số khuếch tán $1$ trên một khoảng $0 < x < L$, và chúng chết tại hai đầu. Với những $L$ nào thì quần thể $e^{\mu t} \sin \frac{\pi x}{L}$ tăng?
:::

::: exercise exr:pht-drift {level=2}
Hãy giải $u_t = u_{xx} + bu_x$ trên $\mathbb{R}$ với dữ kiện liên tục bị chặn bằng một hệ quy chiếu chuyển động, $u(x, t) = v(x + bt, t)$. Nếu $g(x) = e^{-x^2}$ thì giá trị lớn nhất nằm ở đâu tại thời điểm $t$?
:::

::: exercise exr:pht-odd {level=2}
Cho $g$ bị chặn và liên tục trên $\mathbb{R}$ và $u = K_t * g$.

1. Hãy chứng minh rằng $u(\cdot, t)$ lẻ nếu $g$ lẻ, và chẵn nếu $g$ chẵn.
2. Hãy tìm một công thức giống @eq:pht-half-line cho nửa đường thẳng với một đầu mút cách nhiệt, $u_x(0, t) = 0$, và chứng minh nó.
3. Một nửa đường thẳng $x > 0$ với đầu mút cách nhiệt có giá trị ban đầu bằng $1$ khi $x < 1$ và bằng $0$ khi $x > 1$. Hãy tìm nhiệt độ tại đầu mút.
:::

::: exercise exr:pht-explicit {level=3}
Hãy chứng minh @prop:pht-explicit.

1. Hãy chứng minh phần 1. Sau đó xét các số $E_j^k$ với $E_0^k = E_N^k = 0$ và $E_j^{k+1} = \lambda E_{j-1}^k + (1 - 2\lambda)E_j^k + \lambda E_{j+1}^k + r_j^k$, $|r_j^k| \le r$, và chứng minh rằng $\max_j |E_j^k| \le \max_j |E_j^0| + kr$.
2. Hãy đặt nghiệm chính xác vào lược đồ và chặn sai số của một bước bằng công thức Taylor. Từ đó suy ra phần 2.
3. Hãy chứng minh phần 3.
:::

::: exercise exr:pht-ancient {level=3}
Cho $u$ là một nghiệm bị chặn của $u_t = u_{xx}$ trên $\mathbb{R} \times (-\infty, 0]$, với các đạo hàm liên tục $u_t, u_x, u_{xx}$.

1. Hãy dùng @thm:pht-growth để viết $u(\cdot, t)$ dưới dạng $K_\tau * u(\cdot, t - \tau)$ với mỗi $\tau > 0$.
2. Hãy chứng minh rằng $u$ là hằng số.
3. Hãy tìm một nghiệm trên $\mathbb{R} \times (-\infty, 0]$ dương và không phải hằng số.
:::

::: exercise exr:pht-periodic {level=3}
Cho $g$ liên tục trên $\mathbb{R}$ với chu kỳ $1$, đặt $m = \int_0^1 g \, dy$, và cho $u = K_t * g$. Hãy chứng minh rằng
$$ |u(x, t) - m| \le \frac{1}{\sqrt{\pi t}} \max |g| . $$
Hãy viết $u$ thành một tích phân trên một chu kỳ với nhân $\sum_{j \in \mathbb{Z}} K_t(x - y + j)$, và so sánh tổng này với $\int_{\mathbb{R}} K_t = 1$. Chặn này có sắc khi $t$ lớn không?
:::

::: exercise exr:pht-mean-value {level=3}
Cho $u$ là một nghiệm trơn của $u_t = \Delta u$ gần gốc tọa độ của $\mathbb{R}^n \times \mathbb{R}$. Với $s < 0$, đặt $k(y, s) = K_{-s}(y)$, và với $r > 0$ nhỏ, gọi $E(r)$ là tập mọi $(y, s)$ với $s < 0$ và $k(y, s) > r^{-n}$. Hãy chứng minh rằng
$$ u(0, 0) = \frac{1}{4r^n} \iint_{E(r)} u(y, s) \, \frac{|y|^2}{s^2} \, dy \, ds . $$ {#eq:pht-mean-value}

1. Hãy mô tả $E(r)$, và chứng minh rằng nó nằm trong $-\frac{r^2}{4\pi} < s < 0$.
2. Đặt $w = \log k$ và $\psi = w + n\log r$. Hãy chứng minh rằng $w_s + \Delta w = -|\nabla w|^2$ và $|\nabla w|^2 = \frac{|y|^2}{4s^2}$.
3. Đặt $I(r) = \iint_{E(r)} u |\nabla w|^2 \, dy \, ds$. Hãy lấy tích phân từng phần, theo $y$ và theo $s$, để chứng minh rằng $I(r) = \iint_{E(r)} u \, \psi \, |\nabla w|^2 \, dy \, ds$.
4. Hãy suy ra $I'(r) = \frac nr I(r)$, và hoàn thành chứng minh.
:::

::: exercise exr:pht-slow {level=3}
Cho $g(x) = \cos \sqrt{\log(1 + x^2)}$ trên $\mathbb{R}$ và $u = K_t * g$.

1. Hãy chứng minh rằng $u(0, t) = \int_{\mathbb{R}} K_1(y) \, g(\sqrt t \, y) \, dy$.
2. Hãy chứng minh rằng $u(0, t) - g(\sqrt t) \to 0$ khi $t \to \infty$. Từ đó kết luận rằng $u(0, t)$ không có giới hạn.
3. Tại sao điều này không mâu thuẫn với @prop:pht-decay hay @exr:pht-periodic?
:::

::: exercise exr:pht-widder {level=4 source=widder1944}
Bài báo năm 1944 của Widder chứng minh rằng một nhiệt độ không bao giờ âm được xác định bởi giá trị ban đầu của nó. Cho $u \ge 0$ liên tục trên $\mathbb{R} \times [0, T]$, với $u_t = u_{xx}$ và các đạo hàm liên tục $u_t, u_x, u_{xx}$ khi $0 < t \le T$.

1. Cho $0 \le t < t + s \le T$. Hãy chứng minh rằng $\int_{\mathbb{R}} K_s(x - y) u(y, t) \, dy \le u(x, t + s)$. Trước hết hãy cắt bỏ $u(\cdot, t)$ bên ngoài một khoảng lớn, rồi so sánh trên một hình trụ dài.
2. Hãy suy ra rằng $u - K_t * u(\cdot, 0)$ là một nghiệm $\ge 0$ với giá trị ban đầu $0$. Vậy chỉ cần chứng minh: nếu $u(\cdot, 0) = 0$ thì $u = 0$.
3. Cho $u(\cdot, 0) = 0$ và $w(x, t) = \int_0^t u(x, s) \, ds$. Hãy chứng minh rằng $w_t = w_{xx} = u$, nên $w$ lồi theo $x$.
4. Hãy dùng phần 1 cho $w$ và tính lồi để chặn $w(x, t)$ bởi $Ce^{(|x| + 1)^2/(4s)}$ khi $t \le T - s$. Từ đó kết luận rằng $u = 0$.
5. Nghiệm của Tychonoff có giá trị ban đầu $0$ và khác $0$. Định lý nói gì về nghiệm đó?
:::

::: exercise exr:pht-tychonoff-1935 {level=4 source=tychonoff1935b}
Bài báo năm 1935 của Tychonoff tìm lớp hàm lớn nhất mà trong đó nghiệm là duy nhất. Cho $p > 1$, $\varphi_p(t) = e^{-1/t^p}$ khi $t > 0$ và $\varphi_p(t) = 0$ khi $t \le 0$.

1. Hãy chứng minh rằng có một số $\theta \in (0, 1)$ sao cho $|\varphi_p^{(k)}(t)| \le k! (\theta t)^{-k} e^{-1/(2t^p)}$ với mọi $k \ge 0$ và $t > 0$.
2. Hãy chứng minh rằng @eq:pht-tychonoff với $\varphi_p$ là một nghiệm trên $\mathbb{R}^2$ với $|u(x, t)| \le \exp\big( C|x|^{2p/(p-1)} \big)$.
3. Cho $\varepsilon > 0$. Hãy chứng minh rằng tính duy nhất không còn đúng trong lớp các nghiệm với $|u| \le Be^{b|x|^{2 + \varepsilon}}$.
4. Bài báo cũng xét nửa đường thẳng. Cho $u$ là một nghiệm khi $x > 0$, $0 < t \le T$, với $u_t$ và $u_{xx}$ liên tục ở đó. Giả sử nghiệm này liên tục khi $x \ge 0$, $0 \le t \le T$, với $u(x, 0) = 0$, $u(0, t) = 0$ và $|u| \le Ae^{ax^2}$. Hãy chứng minh rằng $u = 0$.
:::

::: exercise exr:pht-orders {level=2 compute=true}
Hãy dùng @alg:pht-schemes trên $(0, 1)$ với $N = 16, 32, 64, 128$ đến thời điểm $t = \frac18$. Giá trị ban đầu $\sum_m b_m \sin m\pi x$ có nghiệm chính xác $\sum_m b_m e^{-m^2 \pi^2 t} \sin m\pi x$.

1. Lấy giá trị ban đầu $x(1 - x)$. Hãy tìm cấp chính xác theo $h$ của lược đồ hiện với $\lambda = 0.4$ và $\lambda = \frac16$, và của lược đồ ẩn với $\lambda = 0.4$ và với $\tau = h$.
2. Lấy giá trị ban đầu bằng $1$ khi $\frac14 \le x \le \frac34$ và bằng $0$ ở những nơi khác. Trước hết lấy giá trị $1$ tại hai điểm lưới ở các bước nhảy, sau đó lấy giá trị $\frac12$ tại đó. Cấp chính xác thay đổi thế nào với $\lambda = 0.4$ và $\lambda = \frac16$?
:::

::: exercise exr:pht-lean-mass {level=1 lean=true}
Trong Lean với Mathlib, hãy chứng minh rằng nhân nhiệt một chiều có tích phân bằng $1$ với mọi $t > 0$. Hãy dùng `integral_gaussian`.
:::

## Cùng trao đổi

- Phép tính của Kelvin đúng, nhưng câu trả lời của ông sai gần $50$ lần. Năm 1862, người ta đã có thể kiểm chứng giả thiết nào trong các giả thiết của ông?
- Hãy giải thích cho một người bạn tại sao một bức tường dày gấp đôi cần thời gian gấp bốn. Một tảng thịt nướng cần bao lâu, nếu một tảng có chiều dài bằng một nửa theo mỗi hướng cần một giờ?
- Thanh của Tychonoff nóng lên không vì lý do gì. Đây là một sự thật về nhiệt, hay về phương trình?
- Dự án: hãy đo nhiệt độ trong một nồi cát, tại bề mặt và tại hai độ sâu, trong khi một ngọn đèn bật và tắt mỗi mười phút. Hãy tìm hệ số khuếch tán của cát từ độ tắt dần, và một lần nữa từ độ trễ.
