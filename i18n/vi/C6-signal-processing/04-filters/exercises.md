---
title: "Bài tập"
source: content/C6-signal-processing/04-filters/exercises.md
source_hash: "78d6f0b0"
translator: agent
reviewed_by: ""
---

::: exercise exr:fltr-read {level=1}
Hãy xem hình (b) trong @fig:fltr-specification.

1. Đọc các đầu mút $\omega_p$ và $\omega_s$ của các dải và các sai số $\delta_p$ và $\delta_s$. Tìm độ suy giảm tính bằng đêxiben.
2. Đếm các điểm cực trị của sai số trong hai dải, kể cả các đầu mút của các dải. Đây có phải là bộ lọc tốt nhất với 11 hệ số cho một trọng số nào đó không?
:::

::: exercise exr:fltr-one-two-one {level=1}
Tìm biên độ của các hệ số $(1, 2, 1)$. Bộ lọc này thuộc loại nào? Tính độ lợi tại $0$, $\frac\pi2$ và $\pi$. Loại của nó có bắt buộc không điểm tại $\pi$ không?
:::

::: exercise exr:fltr-sixty-decibels {level=1}
Một bộ lọc có độ suy giảm 60 dB. Nó làm giảm độ lớn của một âm trong dải chắn bao nhiêu lần, và làm giảm năng lượng của âm đó bao nhiêu lần? Độ suy giảm nào làm một âm yếu đi 50 lần?
:::

::: exercise exr:fltr-high-pass {level=2}
Cho $h$ là một bộ lọc pha tuyến tính với $M + 1$ hệ số, và cho $g[n] = (-1)^n h[n]$.

1. Chứng minh rằng $\hat g(\omega) = \hat h(\omega - \pi)$.
2. Cho $h$ đáp ứng yêu cầu @eq:fltr-specification của một bộ lọc thông thấp. Các dải của $g$ là gì?
3. $g$ thuộc loại nào nếu $h$ thuộc loại I, và thuộc loại nào nếu $h$ thuộc loại II? So sánh với các không điểm bắt buộc trong @prop:fltr-four-types.
:::

::: exercise exr:fltr-type-two {level=2}
Chứng minh phần (b) của @prop:fltr-four-types.
:::

::: exercise exr:fltr-window {level=2}
Chứng minh @prop:fltr-window. Bạn dùng tính hữu hạn của $w$ ở đâu?
:::

::: exercise exr:fltr-kaiser-eighty {level=2}
Dùng quy tắc của Kaiser cho độ suy giảm 80 dB và một dải chuyển tiếp rộng $0.05\pi$. Quy tắc cho bao nhiêu hệ số, và bạn cần bao nhiêu hệ số cho loại I? Đầu ra của bộ lọc loại I đến muộn bao lâu, nếu có 8000 mẫu mỗi giây?
:::

::: exercise exr:fltr-two-taps {level=2}
Tín hiệu $x$ có hiệp phương sai $0.9^{\lvert k \rvert}$, và bản ghi là $y = x + w$ với nhiễu trắng có phương sai $1$. Tìm bộ lọc Wiener với các hệ số $h[0]$ và $h[1]$ và sai số của nó. So sánh sai số này với sai số của bộ lọc tốt nhất chỉ có một hệ số.
:::

::: exercise exr:fltr-predict {level=2}
Cho $x$ và $y$ như trong @exr:fltr-two-taps.

1. Dự báo $x[n+2]$ từ $x[n], x[n-1], \dots, x[n-L+1]$, không có nhiễu. Tìm các hệ số tốt nhất và sai số.
2. Bây giờ ta chỉ biết $y$. Chứng minh rằng dự báo tốt nhất của $x[n+1]$ từ $y[n], \dots, y[n-L+1]$ bằng $0.9$ lần ước lượng tốt nhất của $x[n]$ từ cùng các số đó.
3. Cho $e$ là sai số của ước lượng tốt nhất của $x[n]$. Chứng minh rằng sai số của dự báo là $0.19 + 0.81\, e$. Tính sai số này với $L = 2$.
:::

::: exercise exr:fltr-two-intervals {level=2}
Tìm bộ lọc tốt nhất với ba hệ số cho các dải $[0, \frac\pi4]$ và $[\frac{3\pi}{4}, \pi]$ với $W = 1$. Cho biết sai số của nó, và dùng @thm:fltr-alternation để chứng minh rằng nó là tốt nhất. So sánh nó với bộ lọc lý tưởng bị cắt.
:::

::: exercise exr:fltr-least-squares {level=3}
Chứng minh @prop:fltr-least-squares.

1. Chứng minh rằng $J(a) = a^{\mathsf T} Q a - 2 b^{\mathsf T} a + \int_0^\pi W D^2\, d\omega$.
2. Chứng minh rằng $a^{\mathsf T} Q a > 0$ với $a \ne 0$. Vì sao điều kiện $W \ne 0$ tại một điểm là chưa đủ?
3. Đưa về dạng bình phương và hoàn tất chứng minh.
:::

::: exercise exr:fltr-lower-bound {level=3}
Chứng minh @prop:fltr-lower-bound. Giả sử một đa thức $q$ bậc không quá $r - 1$ có sai số lớn nhất nhỏ hơn $\min_i \lvert e(x_i) \rvert$. Đếm các không điểm của $q - p$.
:::

::: exercise exr:fltr-wiener-infinite {level=3}
Chứng minh @prop:fltr-wiener-infinite.

1. Cho $u = (\delta - h) * x$ và $v = h * w$ với $h \in \ell^1$. Chứng minh rằng $\mathbb{E}\, \lvert u[n] - v[n] \rvert^2 = c_u[0] + c_v[0]$, và viết số này thành một tích phân theo các tần số.
2. Chứng minh @eq:fltr-complete-square.
3. Dùng @thm:gelf-wiener để chứng minh rằng $\frac{S_x}{S_x + S_w}$ là biến đổi của một dãy trong $\ell^1$. Hoàn tất chứng minh, kể cả tính duy nhất.
:::

::: exercise exr:fltr-step-bound {level=3}
Một bộ lọc biết học với hai hệ số có đầu vào với hiệp phương sai $0.9^{\lvert k \rvert}$. Giả sử các giả thiết của @prop:fltr-lms-mean được thỏa mãn.

1. Tìm $R$, các trị riêng và các vectơ riêng của nó, và cận cho bước $\mu$.
2. Bước nào làm sai số trung bình nhỏ đi nhanh nhất, nếu bạn không biết hướng của nó? Cần bao nhiêu bước để có thừa số $\frac{1}{1000}$?
3. Với bước tốt nhất, nhiễu trắng có phương sai $1$ cần bao nhiêu bước?
:::

::: exercise exr:fltr-parks-mcclellan {level=4 source=parksmcclellan1972}
Viết một báo cáo về phương pháp của Parks và McClellan. Giải thích tài liệu đó đưa việc thiết kế một bộ lọc về một bài toán xấp xỉ như thế nào, và tìm tập tham chiếu tiếp theo ra sao. So sánh điều này với các bước 4 và 5 của @alg:fltr-exchange. Sau đó viết một chương trình cho các bộ lọc loại II: chia đáp ứng mong muốn cho $\cos \frac\omega2$ và thay đổi trọng số. Thử nó với 74 hệ số và các dải của @ex:fltr-kaiser.
:::

::: exercise exr:fltr-lms-square {level=4 source=widrowhoff1960}
Ta nghiên cứu sai số của một bộ lọc biết học sau nhiều bước, với đầu vào và nhiễu của @eq:fltr-lms-square.

1. Chứng minh rằng $\mathbb{E}\, e[n]^2 = \sigma^2 + \mathbb{E}\, \lVert u_n \rVert^2$, và tìm giới hạn của nó với $0 < \mu < \frac{2}{L+2}$. Khi $\mu$ nhỏ, phần thêm vào bằng bao nhiêu phần của $\sigma^2$?
2. Bây giờ cho các vectơ đầu vào độc lập với một ma trận $R$ xác định dương tùy ý. Với $\mu$ nhỏ, ma trận $C = \lim \mathbb{E}\, [u_n u_n^{\mathsf T}]$ gần với một nghiệm của $RC + CR = \mu \sigma^2 R$. Giải thích vì sao, giải phương trình này, và tìm sai số thêm vào $\operatorname{tr} RC$.
3. Kiểm tra kết quả bằng một chương trình, trước hết với các vectơ độc lập, rồi với các cửa sổ liên tiếp của một tín hiệu.
4. Đọc trong tài liệu đó cách máy điều chỉnh các trọng số của nó, và so sánh quy tắc này với @eq:fltr-lms.
:::

::: exercise exr:fltr-exchange-run {level=2 compute=true}
Viết một chương trình cho @alg:fltr-exchange. Thiết kế các bộ lọc với 33, 63 và 67 hệ số cho dải thông đến $0.45\pi$ và dải chắn từ $0.55\pi$ với $W = 1$. In độ suy giảm, số cực trị luân phiên của sai số và số bước. Bạn nhận thấy điều gì khi xem cách một hệ số một?
:::

::: exercise exr:fltr-lean {level=2 lean=true}
Bộ lọc $y[n] = x[n] + a\, y[n-1]$ có các hệ số $a^n$ với $n \ge 0$. Đáp ứng của nó tại $\omega = 0$ là tổng của chúng. Phát biểu và chứng minh trong Lean rằng với một số thực $x$ có $\lvert x \rvert < 1$, chuỗi $\sum_n x^n$ hội tụ và có tổng $\frac{1}{1 - x}$.
:::

::: lean exr:fltr-lean
:::

## Cùng trao đổi

- Giải thích cho một người bạn vì sao không bộ lọc nào bỏ hết mọi âm dưới 100 Hz và giữ nguyên mọi âm trên đó. Thay vào đó, một bộ lọc với độ suy giảm 40 dB làm gì?
- Bạn dạy định lý luân phiên cho một lớp chỉ biết các đường thẳng. Dùng hằng số tốt nhất và đường thẳng tốt nhất trên hai khoảng để cho thấy vì sao có thể làm nhỏ hơn một sai số có quá ít lần luân phiên.
- Dự án: ghi âm giọng bạn bên cạnh một cái quạt hoặc một dây điện. Xem phổ, viết một yêu cầu, và thiết kế bộ lọc ngắn nhất mà bạn có thể. Hãy nghe kết quả.
