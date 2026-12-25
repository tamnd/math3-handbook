---
title: "Bài tập"
source: content/C6-signal-processing/02-sampling/exercises.md
source_hash: "c0a42ba0"
translator: agent
reviewed_by: ""
---

::: exercise exr:smpl-five-thousand {level=1}
Một âm $\sin(2\pi \cdot 5000\, t)$ được lấy mẫu với $8000$ mẫu mỗi giây. Bạn nghe thấy âm nào, và với dấu nào? Kiểm tra câu trả lời bằng các mẫu với $n = 0, 1, 2$.
:::

::: exercise exr:smpl-eighty-decibels {level=1}
Một bộ lượng tử hóa đều cần bao nhiêu bit để có tỉ số tín hiệu trên nhiễu ít nhất $80$ dB, với một sin dùng hết dải? Với số bit này, tỉ số trở thành bao nhiêu?
:::

::: exercise exr:smpl-every-second {level=1}
Cho $w = (\dots, 1, 0, 1, 0, \dots)$ với $w[n] = 1$ khi $n$ chẵn, và cho $x \in \ell^1$.

1. Viết $w[n]$ theo $(-1)^n$, và chứng minh rằng tín hiệu $w[n]\, x[n]$ có biến đổi $\frac12 \big( \hat x(\omega) + \hat x(\omega + \pi) \big)$.
2. Cho $\hat x(\omega) = 0$ khi $\frac\pi2 \le |\omega| \le \pi$. Bộ lọc nào trả lại $x$ từ $w[n]\, x[n]$?
:::

::: exercise exr:smpl-radio-band {level=1}
Các đài phát thanh điều tần dùng dải tần từ $88$ đến $108$ MHz. Tìm tốc độ lấy mẫu cho cả dải như trong @sec:smpl-irregular. Một đài ở $100$ MHz gập về tần số nào?
:::

::: exercise exr:smpl-folding {level=2}
Chứng minh @prop:smpl-folding. Trong phần 2, hãy xử lý cẩn thận trường hợp biên $\nu_0 = \frac F2$.
:::

::: exercise exr:smpl-folded-phase {level=2}
Cho $\nu_0$ và $s$ ứng với $\nu$ và $F$ như trong @prop:smpl-folding.

1. Chứng minh rằng các mẫu của $\cos(2\pi\nu t + \varphi)$ ở tốc độ $F$ là các mẫu của $\cos(2\pi\nu_0 t + s\varphi)$. Suy ra quy tắc về dấu của một sin.
2. Lấy mẫu $\sin(2\pi \cdot 3000\, t) + \sin(2\pi \cdot 5000\, t)$ ở tốc độ $8000$. Bạn được gì?
3. Các mẫu của $\cos(2\pi\nu t + \varphi)$ cho bạn biết gì về $\varphi$ khi $\nu = \frac F2$?
:::

::: exercise exr:smpl-hold {level=2}
Chứng minh @prop:smpl-hold.

1. Tìm biến đổi của hàm bằng $1$ trên $[\frac nF, \frac{n+1}{F})$ và bằng $0$ ở những chỗ khác, rồi cộng lại.
2. Chứng minh rằng $Lx(t) = \sum_n x[n]\, \Lambda(Ft - n)$ với hàm tam giác $\Lambda = \mathbf{1}_{[-1/2, 1/2]} * \mathbf{1}_{[-1/2, 1/2]}$, và tìm biến đổi của nó.
3. Với một thời điểm $t$ nằm giữa hai điểm lấy mẫu $a = \frac nF$ và $b = \frac{n+1}{F}$, chọn $c$ sao cho $\varphi(s) = f(s) - Lx(s) - c(s - a)(s - b)$ bằng $0$ tại $s = t$. Dùng định lý Rolle hai lần, và suy ra cận.
:::

::: exercise exr:smpl-lost-sample-three {level=2}
Một hàm $f$ có băng tần giới hạn trong $[-\frac16, \frac16]$ và được lấy mẫu tại các số nguyên, nên $\lambda = 3$. Mẫu $f(0)$ bị mất.

1. Viết công thức cho $f(0)$.
2. Thử công thức với $f(t) = \operatorname{sinc}(\frac t6)^2$, dùng các số hạng có $|n| \le 2$ rồi các số hạng có $|n| \le 5$.
:::

::: exercise exr:smpl-downsampling {level=2}
Chứng minh phần 2 của @prop:smpl-resampling. Sau đó kiểm tra công thức khi $M = 2$ với tín hiệu có $x[n] = a^n$ khi $n \ge 0$ và $x[n] = 0$ khi $n < 0$, trong đó $|a| < 1$.
:::

::: exercise exr:smpl-exchange-rates {level=2}
Cho $L, M \ge 1$. Chứng minh rằng $\downarrow_M \uparrow_L x = \uparrow_L \downarrow_M x$ với mọi tín hiệu $x$ khi và chỉ khi $L$ và $M$ không có ước chung nào lớn hơn $1$.
:::

::: exercise exr:smpl-sigma-delta-state {level=3}
Chứng minh @lem:smpl-sigma-delta-state.

1. Chứng minh rằng $|u[n-1]| \le 1$ kéo theo $|u[n]| \le 1$.
2. Cho trước $u[n]$ với $|u[n]| \le 1$. Chọn $q[n]$ theo dấu của $u[n] - x[n]$, và tìm $u[n-1]$. Kết luận.
3. Cách dựng lùi này có thỏa mãn cả quy tắc cho $q[n]$ trong @eq:smpl-sigma-delta không? Tìm ngoại lệ.
:::

::: exercise exr:smpl-nyquist-loss {level=3}
Cho $f$ có băng tần giới hạn trong $[-\frac F2, \frac F2]$ và được lấy mẫu ở tốc độ $F$, nên $\lambda = 1$.

1. Cho $E \ne \emptyset$ là một tập hữu hạn các số nguyên. Chứng minh rằng các mẫu với $n \notin E$ không nói gì về các mẫu với $n \in E$.
2. Bây giờ cho $f$ còn khả tích, với $\sum_n |f(\frac nF)| < \infty$. Chứng minh rằng $\sum_n (-1)^n f(\frac nF) = 0$.
3. Dùng $\operatorname{sinc}(t) + \operatorname{sinc}(t - 1)$ để chứng minh rằng không thể tìm lại hai mẫu bị mất, kể cả khi $f$ khả tích.
:::

::: exercise exr:smpl-constant-input {level=3}
Cho $x = (m + \theta)\Delta$ với $m$ nguyên và $0 \le \theta < 1$. Một cảm biến gửi $x$ đến một bộ lượng tử hóa đều, lần nào cũng cùng một $x$.

1. Khi không có nhiễu rung, trung bình của $N$ đầu ra là gì? Với những $x$ nào thì nó bằng $x$?
2. Cho $D$ có phân phối đều trên $[-\frac\Delta2, \frac\Delta2)$. Chứng minh rằng $Q(x + D)$ có trung bình $x$ và phương sai $\theta(1 - \theta)\Delta^2$, mặc dù nhiễu rung không được trừ đi.
3. Bạn cần bao nhiêu đầu ra với các nhiễu rung độc lập để độ lệch chuẩn của trung bình của chúng không quá $\frac{\Delta}{100}$ với mọi $x$? Câu trả lời là gì nếu nhiễu rung được trừ đi?
:::

::: exercise exr:smpl-bad-folding {level=3}
Cho $\psi$ là một hàm trơn bằng $0$ ở ngoài $[-\frac12, \frac12]$ và không bằng $0$ khắp nơi. Với $M \ge 1$, cho $f_M$ là hàm có biến đổi $\sum_{k=1}^{M} \psi(\xi - k)$. Lấy tốc độ $F = 1$.

1. Tìm $P_1 f_M$ và $\lVert f_M - P_1 f_M \rVert$.
2. Tìm các mẫu của $f_M$ và chuẩn của $Sf_M$, theo ký hiệu của @prop:smpl-prefilter.
3. Chứng minh rằng $\lVert f_M - Sf_M \rVert = \sqrt{1 + M}\, \lVert f_M - P_1 f_M \rVert$.
:::

::: exercise exr:smpl-second-order {level=4 source=daubechiesdevore2003}
Một bộ chuyển đổi sigma-delta bậc hai có hai trạng thái, $u[n] = u[n-1] + x[n] - q[n]$ và $v[n] = v[n-1] + u[n]$.

1. Chứng minh rằng $x[n] - q[n] = v[n] - 2v[n-1] + v[n-2]$.
2. Cho $|v[n]| \le K$ với mọi $n \in \mathbb{Z}$. Cho $g_1$ như trong @thm:smpl-sigma-delta, khả vi liên tục hai lần và có $g_1''$ khả tích. Chứng minh rằng các bit sau khi lọc cho $f$ với sai số không quá $\frac{K}{\lambda^2} \int |g_1''|$.
3. Quy tắc chọn bit bây giờ phải giữ cho $v$ bị chặn. Đọc trong tài liệu nguồn cách chọn các bit khi $|x[n]| \le a < 1$, và giải thích chứng minh. Thử quy tắc đó bằng một chương trình.
:::

::: exercise exr:smpl-landau {level=4 source=landau1967}
Viết một bản báo cáo về định lý Landau trong @sec:smpl-irregular. Giải thích phát biểu cho một khoảng và cho hai dải $\pm[a, b]$. Sau đó giải thích ý tưởng của chứng minh, vốn đếm các hàm có phổ nằm trong $T$ và có gần như toàn bộ năng lượng nằm trong một khoảng thời gian dài.
:::

::: exercise exr:smpl-sigma-delta-run {level=2 compute=true}
Viết một chương trình cho @alg:smpl-sigma-delta. Lấy hàm $f$ của @fig:smpl-sigma-delta, nhân $g_1(s) = 2 \operatorname{sinc}(2s) \operatorname{sinc}(s)$, các mẫu trên $[-30, 30]$ và trạng thái ban đầu $0$. Tìm sai số lớn nhất trên $[-4, 4]$ với $\lambda = 8, 16, 32, 64, 128$ và so sánh với $\frac C\lambda$. Điều gì xảy ra nếu $q[n]$ là dấu của $x[n]$?
:::

::: exercise exr:smpl-lean {level=2 lean=true}
Trong Mathlib, `Real.sinc x` là $\frac{\sin x}{x}$ với giá trị $1$ tại $0$. Phát biểu và chứng minh trong Lean rằng $|\operatorname{sinc} x| \le 1$ với mọi $x$, rằng giá trị tại $0$ là $1$, và rằng `Real.sinc (π * n)` bằng $0$ với mỗi số nguyên $n \ne 0$.
:::

::: lean exr:smpl-lean
:::

## Cùng trao đổi

- Một người bạn nói: "Tôi ghi âm với $8000$ mẫu mỗi giây, rồi sau đó dùng một chương trình để dọn các âm cao." Hãy giải thích điều gì sai ở đây.
- Làm tròn là một sai số, nhiễu cũng là một sai số, thế mà nhiễu cộng vào trước khi làm tròn lại cho kết quả tốt hơn. Hãy giải thích điều này với một đầu vào hằng bằng $0.4$ bước.
- Dự án: dùng điện thoại quay phim một bánh xe hoặc một cánh quạt đang quay, với số khung hình mỗi giây đã biết. Liệt kê các tốc độ quay thật phù hợp với đoạn phim, và tìm tốc độ đúng nhờ một đoạn phim thứ hai quay với số khung hình khác.
