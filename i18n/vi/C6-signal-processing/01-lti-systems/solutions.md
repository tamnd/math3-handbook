---
title: "Lời giải"
source: content/C6-signal-processing/01-lti-systems/solutions.md
source_hash: "76661c4b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ltis-opening
1. Ở đây $x[n] = (-1)^n = e^{i\pi n}$, nên $\omega = \pi$. Các đầu ra lần lượt là $-\frac13 (-1)^n$, rồi $0$, rồi $\frac{1}{19} (-1)^n$ với bộ lọc đệ quy.
2. Thừa số $\frac13 (1 + 2 \cos \omega)$ bằng $0$ khi $\cos \omega = -\frac12$, nên $\omega = \frac{2\pi}{3}$. Một chu kỳ có $3$ mẫu. Trung bình cộng trên một chu kỳ đầy đủ của âm này bằng $0$.
3. Nó tuyến tính, vì $n (a x[n] + b z[n]) = a\, n x[n] + b\, n z[n]$. Nó không bất biến theo thời gian. Với đầu vào $Sx$ nó cho $n\, x[n-1]$, còn đầu ra bị làm trễ là $(n-1)\, x[n-1]$.
:::

::: answer chk:ltis-impulse
1. $h = \delta - S\delta$, tức là $h[0] = 1$ và $h[1] = -1$. Phép làm trễ ba bước có $h = S^3 \delta$, với một mẫu duy nhất là $h[3] = 1$.
2. Đầu ra là $2h + 5 S^2 h = (2, 2, 0, 0) + (0, 0, 5, 5) = (2, 2, 5, 5)$ tại các thời điểm $0, 1, 2, 3$.
3. Dãy $x[1], x[2], \dots$ hội tụ đến $3$, và một giới hạn Banach bằng giới hạn của dãy khi dãy hội tụ. Vậy $Tx$ là tín hiệu hằng $3$. Với $h = 0$, tổng cho $0$.
:::

::: answer chk:ltis-convolution
1. Các đa thức cho $(1 + 2t^2)(1 + t + t^2) = 1 + t + 3t^2 + 2t^3 + 2t^4$, nên đầu ra là $(1, 1, 3, 2, 2)$. Với đáp ứng đảo ngược, các tổng là $1$, $0 + 1$, $2 + 0 + 1$, $2 + 0$ và $2$.
2. Chỉ bộ lọc đệ quy là nhân quả. Hai bộ kia dùng $x[n+1]$. Hai bộ này là FIR, mỗi bộ có ba hệ số. Bộ lọc đệ quy có đáp ứng $0.1 \cdot 0.9^n$, không bao giờ bằng $0$ với $n \ge 0$, nên nó là IIR.
:::

::: answer chk:ltis-stability
1. Không, vì $\sum \frac{1}{n+1}$ phân kỳ. Khi đầu vào là bước nhảy đơn vị, đầu ra tại $n \ge 0$ là $1 + \frac12 + \dots + \frac{1}{n+1}$, và nó tăng không bị chặn.
2. $\lVert h \rVert_1 = 1 + 1 = 2$. Đầu vào $(-1)^n$ cho $(-1)^n - (-1)^{n-1} = 2 (-1)^n$ và đạt chuẩn đó.
:::

::: answer chk:ltis-frequency
1. $\hat h(\omega) = 1 - e^{-i\omega}$, với $\hat h(0) = 0$ và $\hat h(\pi) = 2$.
2. Độ lớn là $2$ và góc là $-\frac{\pi}{2}$, nên theo @prop:ltis-eigenvectors[(c)] đầu ra là $2 \cos\big( \frac{\pi n}{2} - \frac{\pi}{2} \big) = 2 \sin \frac{\pi n}{2}$.
3. Trên $\ell^2$, đó là giá trị lớn nhất của $\frac13 \lvert 1 + 2 \cos \omega \rvert$, bằng $1$, tại $\omega = 0$. Trên $\ell^\infty$, đó là $\lVert h \rVert_1 = 1$. Khi $h \ge 0$, cả hai chuẩn đều bằng $\hat h(0)$.
:::

::: answer chk:ltis-delay
1. $20 \log_{10} 0.5 = -6.02$ dB. Độ lợi ứng với $-40$ dB là $10^{-2} = 0.01$.
2. $\hat h(\omega) = e^{-3i\omega}$ có pha $-3\omega$. Cả hai độ trễ đều là $3$ mẫu.
:::

::: answer chk:ltis-matched
1. $r[0] = 3$, $r[1] = 1 \cdot 1 + (-1) \cdot 1 = 0$ và $r[2] = (-1) \cdot 1 = -1$. Theo tính đối xứng, $r[-1] = 0$ và $r[-2] = -1$. Đây là mã Barker độ dài 3.
2. Theo @eq:ltis-noise-gain, phương sai là $4 \cdot (1 + 1 + 1 + 1) = 16$.
3. $h[n] = \overline{s[2-n]}$ cho $h = (-i, 2, 1)$. Đầu ra tại thời điểm $2$ là $s[0] h[2] + s[1] h[1] + s[2] h[0] = 1 + 4 + i(-i) = 6$, năng lượng của $s$.
:::

::: answer chk:ltis-continuous
1. Hằng số là âm có $\xi = 0$, và $\hat h(0) = 1$. Vậy điện áp là $5$ vôn. Không có dòng điện nào chạy.
2. $RC = 10^{-3}$ s, nên tần số lại là $\frac{1}{2\pi RC} = 159.155$ héc. Chỉ tích $RC$ là quan trọng.
:::

## Bài tập

::: solution exr:ltis-convolve
Các bản sao là $1 \cdot (1, -1)$ từ thời điểm $0$, $2 \cdot (1, -1)$ từ thời điểm $1$ và $3 \cdot (1, -1)$ từ thời điểm $2$. Tổng của chúng là $(1, -1 + 2, -2 + 3, -3) = (1, 1, 1, -3)$. Với đáp ứng đảo ngược, các tổng là $1 \cdot 1$, rồi $2 \cdot 1 - 1$, rồi $3 \cdot 1 - 2$, và cuối cùng $-3$. Bộ lọc lấy hiệu của hai mẫu kề nhau, nên khi cộng đầu ra các số hạng triệt tiêu lẫn nhau. Theo ngôn ngữ đa thức, tổng các mẫu là giá trị tại $t = 1$, và $H(1) = 1 - 1 = 0$.
:::

::: solution exr:ltis-six-systems
1. Tuyến tính và bất biến theo thời gian, với $h = S^2\delta - 3\delta$.
2. Tuyến tính, không bất biến theo thời gian. Với đầu vào $Sx$ đầu ra là $x[-n-1]$, còn đầu ra bị làm trễ là $x[-(n-1)] = x[-n+1]$.
3. Không tuyến tính, vì đầu vào $0$ cho đầu ra $1$. Nó bất biến theo thời gian.
4. Không tuyến tính, vì hai đầu vào $x$ và $-x$ cho cùng một đầu ra. Nó bất biến theo thời gian.
5. Tuyến tính, không bất biến theo thời gian. Xung tại thời điểm $0$ đi ra với độ lớn $1$, còn xung tại thời điểm $2$ cho $0$.
6. Tuyến tính và bất biến theo thời gian. Với $j = k - 1$, $\sum_{k \le n} x[k-1] = \sum_{j \le n-1} x[j]$. Đáp ứng xung là bước nhảy đơn vị.
:::

::: solution exr:ltis-average-response
$\hat h(\omega) = \frac13 (1 + e^{-i\omega} + e^{-2i\omega}) = \frac13 e^{-i\omega} (1 + 2 \cos \omega)$. Các không điểm là $\omega = \pm \frac{2\pi}{3}$. Bộ lọc loại bỏ mọi tín hiệu có chu kỳ $3$ và trung bình $0$, vì phép lấy trung bình chạy trên một chu kỳ đầy đủ.

Trung bình cộng của mười hai giá trị có $\hat h(\omega) = \frac{1}{12} \sum_{k=0}^{11} e^{-ik\omega}$. Theo tổng của cấp số nhân, nó bằng $0$ đúng khi $e^{-12i\omega} = 1$ và $e^{-i\omega} \ne 1$, tức là tại $\omega = \frac{2\pi j}{12}$ với $j = 1, \dots, 11$. Các âm này hợp lại cho mọi quy luật có chu kỳ mười hai tháng và trung bình $0$. Vậy phép lấy trung bình loại bỏ sự thay đổi theo mùa và để lại xu hướng chậm.
:::

::: solution exr:ltis-chain
$\frac{1}{16}(1 + 4t + 6t^2 + 4t^3 + t^4) = \big( \frac{1+t}{2} \big)^4$. Vậy bộ lọc là trung bình cộng của hai số kề nhau, áp dụng bốn lần. Trung bình cộng của hai số có $\frac12(1 + e^{-i\omega}) = e^{-i\omega/2} \cos \frac{\omega}{2}$. Độ lợi của cả chuỗi bốn bộ lọc là $\cos^4 \frac{\omega}{2}$. Tại $\omega = \frac{\pi}{2}$ nó bằng $\big( \frac{1}{\sqrt2} \big)^4 = \frac14$, và $20 \log_{10} \frac14 = -12.04$ dB.
:::

::: solution exr:ltis-eigenvectors
(b) Phương trình $Sx = \lambda x$ nói rằng $x[n-1] = \lambda\, x[n]$ với mọi $n$. Nếu $\lambda = 0$ thì $x = 0$, trường hợp ta đã loại. Vậy $x[n] = \lambda^{-1} x[n-1]$, và bằng quy nạp theo cả hai chiều, $x[n] = \lambda^{-n} x[0]$ với mọi $n \in \mathbb{Z}$. Vì $x \ne 0$ nên $x[0] \ne 0$. Nếu $\lvert \lambda \rvert < 1$ thì $\lvert x[n] \rvert \to \infty$ khi $n \to \infty$. Nếu $\lvert \lambda \rvert > 1$ thì $\lvert x[n] \rvert \to \infty$ khi $n \to -\infty$. Vậy một $x$ bị chặn có $\lvert \lambda \rvert = 1$. Viết $\lambda = e^{-i\omega}$. Khi đó $x = x[0]\, e_\omega$. Ngược lại, $S e_\omega = e^{-i\omega} e_\omega$.

(c) Nếu $h$ thực thì $\overline{\hat h(\omega)} = \sum_n h[n]\, e^{in\omega} = \hat h(-\omega)$. Tích chập với một $h$ thực biến phần thực của đầu vào thành phần thực của đầu ra. Đầu vào $e_\omega$ có phần thực $\cos \omega n$. Theo (a), đầu ra của nó là $\hat h(\omega)\, e^{i\omega n} = \lvert \hat h(\omega) \rvert\, e^{i(\omega n + \theta)}$, với phần thực $\lvert \hat h(\omega) \rvert \cos(\omega n + \theta)$.
:::

::: solution exr:ltis-step-response
Đáp ứng xung là $h[n] = (1-a)\, a^n$ với $n \ge 0$. Với đầu vào $u$, đầu ra là $y[n] = \sum_{k=0}^n h[k] = 1 - a^{n+1}$ khi $n \ge 0$ và bằng $0$ trước đó. Với $a = 0.9$ ta cần $0.9^{n+1} \le 0.05$, tức là $n + 1 \ge \frac{\log 0.05}{\log 0.9} = 28.4$. Vậy $y$ lần đầu đạt $0.95$ tại $n = 28$, tức là ở mẫu thứ 29 của bước nhảy.

Với một bộ lọc nhân quả ổn định, $y[n] = \sum_{k=0}^n h[k]$ dần tới $\sum_k h[k] = \hat h(0)$, vì chuỗi hội tụ.
:::

::: solution exr:ltis-autocorrelation
(a) $r_x[0] = \sum_n x[n]\, \overline{x[n]} = \lVert x \rVert_2^2$. Với $m = n - k$, $r_x[-k] = \sum_n x[n-k]\, \overline{x[n]} = \sum_m x[m]\, \overline{x[m+k]} = \overline{r_x[k]}$.

(b) $\langle S^k x, x \rangle = \sum_n \overline{x[n-k]}\, x[n] = r_x[k]$. Ánh xạ $x \mapsto \hat x$ giữ nguyên tích trong (@prop:ltwo-polarized, với chỉ số $-n$ thay cho $n$), và $S^k x$ có biến đổi $e^{-ik\omega} \hat x$. Vậy
$$ r_x[k] = \frac{1}{2\pi} \int_{-\pi}^{\pi} \overline{e^{-ik\omega}\, \hat x(\omega)}\; \hat x(\omega)\, d\omega = \frac{1}{2\pi} \int_{-\pi}^{\pi} \lvert \hat x(\omega) \rvert^2\, e^{ik\omega}\, d\omega . $$
Nếu $x \in \ell^1$ thì $\tilde x \in \ell^1$ và $r_x = x * \tilde x \in \ell^1$ theo @prop:ltis-convolution-rules. Theo @eq:ltis-product-rule, biến đổi của nó là $\hat x \cdot \overline{\hat x} = \lvert \hat x \rvert^2$.

(c) Theo bất đẳng thức Cauchy-Schwarz, $\lvert r_x[k] \rvert \le \lVert S^k x \rVert_2 \lVert x \rVert_2 = \lVert x \rVert_2^2$. Cho $x \ne 0$ và giả sử đẳng thức xảy ra với một $k \ne 0$ nào đó. Khi đó $S^k x = c\, x$, và $\lvert c \rvert = 1$ vì hai vế có cùng chuẩn. Vậy $\lvert x[n-k] \rvert = \lvert x[n] \rvert$ với mọi $n$, và $\lvert x \rvert$ có chu kỳ $\lvert k \rvert$. Một tín hiệu tuần hoàn khác $0$ có năng lượng vô hạn, trái với $x \in \ell^2$.
:::

::: solution exr:ltis-remove-constant
(a) Các điều kiện là $h[0] + h[1] = 0$ và $h[0] - h[1] = 1$. Vậy $h = (\frac12, -\frac12)$. Đáp ứng tần số là $\frac12(1 - e^{-i\omega}) = i\, e^{-i\omega/2} \sin \frac{\omega}{2}$ với độ lợi $\lvert \sin \frac{\omega}{2} \rvert$.

(b) Theo @eq:ltis-rational, đáp ứng tần số là $\hat h(\omega) = \frac{1+a}{2} \cdot \frac{1 - e^{-i\omega}}{1 - a\, e^{-i\omega}}$. Tại $\omega = 0$ nó bằng $0$. Tại $\omega = \pi$ nó bằng $\frac{1+a}{2} \cdot \frac{2}{1+a} = 1$. Độ lợi thỏa mãn
$$ \lvert \hat h(\omega) \rvert^2 = \frac{(1+a)^2}{4} \cdot \frac{2 - 2 \cos \omega}{1 - 2a \cos \omega + a^2} . $$
Với $a = 0.9$ và $\omega = 0.5$, độ lợi là $0.979$. Bộ lọc của (a) có $\sin 0.25 = 0.247$ tại đó, nên nó cũng loại bỏ phần lớn các âm chậm. Bộ lọc đệ quy loại bỏ hằng số và giữ lại gần như mọi âm khác. Cái giá phải trả là một khởi đầu chậm: một hằng số bắt đầu tại một thời điểm nào đó tắt dần như $0.9^n$.
:::

::: solution exr:ltis-delay-at-zero
Đáp ứng xung là $h[n] = a^n$ với $n \ge 0$, và $\sum_n n\, a^n e^{-in\omega} = \frac{a e^{-i\omega}}{(1 - a e^{-i\omega})^2}$. Chia cho $\hat h$ ta được $\tau(\omega) = \operatorname{Re} \frac{a e^{-i\omega}}{1 - a e^{-i\omega}}$. Tại $\omega = 0$ nó bằng $\frac{a}{1-a}$. Tại $\omega = \pi$ nó bằng $\frac{-a}{1+a}$, một số âm khi $a > 0$. Khi $a < 0$, hai đầu của dải tần số đổi vai trò cho nhau: bộ lọc cho các âm nhanh đi qua, và nó làm trễ các âm ấy.
:::

::: solution exr:ltis-noise-gain
(a) Theo @eq:ltis-noise-gain, phương sai là $\sigma^2 \sum_n \lvert h[n] \rvert^2$. Theo bất đẳng thức Cauchy-Schwarz với hằng số $1$ trên $L$ hệ số, $1 = \lvert \sum_n h[n] \rvert^2 \le L \sum_n \lvert h[n] \rvert^2$. Vậy phương sai ít nhất là $\sigma^2/L$. Đẳng thức chỉ xảy ra khi cả $L$ hệ số bằng nhau, và khi đó mỗi hệ số là $\frac1L$.

(b) $\sum_{n \ge 0} (1-a)^2 a^{2n} = \frac{(1-a)^2}{1-a^2} = \frac{1-a}{1+a}$. Số này bằng $\frac1L$ khi $L = \frac{1+a}{1-a}$, nếu đó là một số nguyên. Theo @eq:ltis-linear-phase, trung bình cộng nhân quả của $L$ mẫu có độ trễ $\frac{L-1}{2} = \frac{a}{1-a}$, bằng độ trễ của bộ lọc đệ quy tại $\omega = 0$ (@exr:ltis-delay-at-zero). Với $a = 0.9$, ta được $L = 19$ và độ trễ $9$. Vậy bộ lọc đệ quy, chỉ lưu một giá trị, loại bỏ nhiễu trắng nhiều bằng trung bình cộng của 19 mẫu gần nhất, với cùng độ trễ cho các tín hiệu chậm.
:::

::: solution exr:ltis-banach-limit
Mở rộng $L$ lên các dãy số phức bằng $L(u + iv) = L(u) + iL(v)$ với $u, v$ thực. Khi đó $L$ tuyến tính trên $\mathbb{C}$, và nó vẫn bỏ qua số hạng đầu. Vậy $T$ tuyến tính.

*Bị chặn.* Cho $x \in \ell^\infty$ và viết $L(x)$ thay cho $L(x[1], x[2], \dots)$. Chọn $\alpha$ với $e^{i\alpha} L(x) = \lvert L(x) \rvert$. Khi đó $\lvert L(x) \rvert = L(e^{i\alpha} x)$ là số thực, nên nó bằng $L(v)$ với dãy số thực $v[n] = \operatorname{Re}(e^{i\alpha} x[n])$. Vì $v[n] \le \lVert x \rVert_\infty$ và $L$ không âm trên các dãy không âm, $L(v) \le \lVert x \rVert_\infty L(1) = \lVert x \rVert_\infty$. Vậy $\lVert T \rVert \le 1$. Tín hiệu hằng $1$ có $T1 = 1$, vì $L(1, 1, \dots) = 1$. Vậy $\lVert T \rVert = 1$.

*Bất biến theo thời gian.* $T(Sx)$ là hằng số $L(x[0], x[1], x[2], \dots)$. Bỏ số hạng đầu ta được $L(x[1], x[2], \dots)$. Vậy $T(Sx) = Tx$. Tín hiệu $Tx$ là hằng, nên cũng có $S(Tx) = Tx$.

*Đáp ứng xung.* $\delta[1] = \delta[2] = \dots = 0$, nên $T\delta$ là hằng số $L(0, 0, \dots) = 0$.
:::

::: solution exr:ltis-hilbert
Cho $m(\omega) = -i$ trên $(0, \pi)$ và $m(\omega) = i$ trên $(-\pi, 0)$. Theo @eq:ltis-inversion, tín hiệu có biến đổi $m$ là
$$ \frac{1}{2\pi} \Big( i \int_{-\pi}^0 e^{in\omega}\, d\omega - i \int_0^\pi e^{in\omega}\, d\omega \Big) = \frac{1}{2\pi} \int_0^\pi (-i) \big( e^{in\omega} - e^{-in\omega} \big)\, d\omega = \frac1\pi \int_0^\pi \sin n\omega\, d\omega . $$
Với $n \ne 0$ nó bằng $\frac{1 - \cos \pi n}{\pi n} = \frac{1 - (-1)^n}{\pi n}$, và với $n = 0$ nó bằng $0$. Vậy nó bằng $\frac{2}{\pi n}$ khi $n$ lẻ và bằng $0$ khi $n$ chẵn, tức chính là $h$. Do đó $h \in \ell^2$ và $\hat h = m$.

Theo @thm:ltis-multiplier, $T_m$ là một hệ LTI bị chặn trên $\ell^2$ với chuẩn $\lVert m \rVert_\infty = 1$. Đáp ứng xung của nó là $h$, và theo @thm:ltis-convolution với $p = 2$ nó là $x \mapsto x * h$. Vì $\lvert m \rvert = 1$ hầu khắp nơi, $\lVert T_m x \rVert_2 = \lVert m \hat x \rVert_2 = \lVert x \rVert_2$. Vì $m^2 = -1$ hầu khắp nơi, $T_m T_m x = -x$.

Tổng $\sum_n \lvert h[n] \rvert = \frac4\pi \big( 1 + \frac13 + \frac15 + \dots \big)$ phân kỳ. Theo @thm:ltis-stability, bộ lọc không ổn định.
:::

::: solution exr:ltis-unbounded
Với $h, x \in \ell^2$, bất đẳng thức Cauchy-Schwarz cho $\sum_k \lvert x[k]\, h[n-k] \rvert \le \lVert x \rVert_2 \lVert h \rVert_2$. Vậy $x * h$ tồn tại và bị chặn.

Lấy $h[n] = \frac1n$ với $n \ge 1$ và $h[n] = 0$ trong trường hợp còn lại. Với $N \ge 2$, cho $x[k] = 1$ khi $1 \le k \le 2N$ và $x[k] = 0$ trong trường hợp còn lại, nên $\lVert x \rVert_2^2 = 2N$. Với $N < n \le 2N$, đầu ra là $\sum_{j=1}^{n-1} \frac1j \ge \sum_{j=1}^{N} \frac1j \ge \log N$. Vậy $\lVert x * h \rVert_2^2 \ge N (\log N)^2$, và $\lVert x * h \rVert_2 / \lVert x \rVert_2 \ge \frac{1}{\sqrt2} \log N$. Không hằng số nào chặn được số này với mọi $N$.

Tổng quát, giả sử $x \mapsto x * h$ là một ánh xạ bị chặn từ $\ell^2$ vào $\ell^2$. Nó là LTI, nên theo @thm:ltis-multiplier, $\hat h$ nằm trong $L^\infty$. Vậy mỗi $h \in \ell^2$ có biến đổi không bị chặn ở ngoài mọi tập có độ đo không là một ví dụ, và đó là tất cả các ví dụ: với $\hat h \in L^\infty$, hệ $T_{\hat h}$ bị chặn và bằng tích chập theo @thm:ltis-convolution. Chẳng hạn, $h$ có $\hat h(\omega) = \lvert \omega \rvert^{-1/4}$ trên $[-\pi, \pi]$ nằm trong $\ell^2$, vì $\lvert \omega \rvert^{-1/2}$ khả tích.
:::

::: solution exr:ltis-colored-noise
Vì $g^* w = \sum_j \overline{g_j}\, w_j$, ta có $\mathbb{E}\, \lvert g^* w \rvert^2 = \sum_{j,k} \overline{g_j}\, K_{jk}\, g_k = g^* K g$. Số này dương khi $g \ne 0$. Ma trận $K$ là Hermite và xác định dương, nên nó có một căn bậc hai $K^{1/2}$ cũng Hermite và xác định dương, với nghịch đảo $K^{-1/2}$. Đặt $f = K^{1/2} g$ và $z = K^{-1/2} s$. Khi đó $g^* s = f^* z$ và $g^* K g = f^* f$. Theo bất đẳng thức Cauchy-Schwarz,
$$ \lvert g^* s \rvert^2 = \lvert f^* z \rvert^2 \le (f^* f)(z^* z) = (g^* K g)(s^* K^{-1} s) . $$
Đẳng thức xảy ra đúng khi $f = c\,z$, tức là $g = c\, K^{-1} s$ với $c \ne 0$. Khi $K = \sigma^2 I$, đây là bộ lọc phối hợp, $g = c\, s$. Khi các phần tử không tương quan, $K$ là ma trận chéo và $g_j = c\, s_j / \sigma_j^2$: một mẫu có nhiều nhiễu nhận trọng số nhỏ.

Phép tính này cũng cho một phương pháp. Nhân bản ghi với $K^{-1/2}$. Việc này làm cho nhiễu thành trắng và biến $s$ thành $z$. Sau đó dùng bộ lọc phối hợp của $z$.
:::

::: solution exr:ltis-barker-search
Viết mỗi dãy thành các bit của một số. Hàm `LowSides` trong `examples/C6/lti/` so sánh số đó với chính nó dời đi $k$ bit, và số lượng dấu khác nhau cho ta $r[k]$. Với 13 dấu, nó tìm được 4 trong 8192 dãy: mã của Mục 1.7, mã đối của nó, mã có được khi cứ hai dấu đổi một dấu, và mã đối của mã này. Đổi mọi dấu giữ nguyên $r[k]$, còn cứ hai dấu đổi một dấu thì nhân $r[k]$ với $(-1)^k$. Mã đọc ngược chính là mã có được khi cứ hai dấu đổi một dấu, nên việc đảo ngược không cho gì mới.

Kết quả đếm cho các độ dài khác như sau.

| Độ dài | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| ------- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Số dãy | 4 | 4 | 8 | 4 | 0 | 4 | 0 | 0 | 0 | 4 | 0 | 4 | 0 | 0 | 0 |
:::

::: solution exr:ltis-lean-energy
Viết lại mỗi số hạng thành $(1/4)^n$, rồi dùng tổng của chuỗi hình học, $(1 - \frac14)^{-1} = \frac43$.

```lean
import Mathlib

theorem ltis_energy_half : ∑' n : ℕ, ((1 / 2 : ℝ) ^ n) ^ 2 = 4 / 3 := by
  have h : ∀ n : ℕ, ((1 / 2 : ℝ) ^ n) ^ 2 = (1 / 4 : ℝ) ^ n := by
    intro n
    rw [← pow_mul, mul_comm, pow_mul]
    norm_num
  rw [tsum_congr h, tsum_geometric_of_norm_lt_one (by norm_num)]
  norm_num
```
:::
