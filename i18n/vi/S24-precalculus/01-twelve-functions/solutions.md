---
title: Lời giải
source: content/S24-precalculus/01-twelve-functions/solutions.md
source_hash: "70c23146"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:twf-powers
1. Với $x = 0.3$: $x^4 = 0.0081 < x^3 = 0.027 < x = 0.3$. Với $x = 3$: $x = 3 < x^3 = 27 < x^4 = 81$.
2. $x^3 - x = x(x - 1)(x + 1)$, nên $x^3 = x$ đúng khi $x = -1$, $0$ và $1$. Đó là ba điểm mà đồ thị của $x$ và $x^3$ gặp nhau trong @fig:twf-powers.
3. $\frac{1}{(-x)^2} = \frac{1}{x^2}$, nên đó là hàm số chẵn. Tập xác định là $x \ne 0$. Tập giá trị là $y > 0$: mỗi $y > 0$ là giá trị tại $x = \frac{1}{\sqrt{y}}$.
4. Với $x > 0$, chia cho $\sqrt{x}$: $\sqrt{x} > x$ nghĩa là $1 > \sqrt{x}$, tức là $x < 1$. Vậy $\sqrt{x} > x$ đúng khi $0 < x < 1$. Tại 0 và tại 1 hai giá trị bằng nhau.
:::

::: answer chk:twf-exp-log
1. $x = \ln 5 \approx 1.609$ và $x = e^{-2} \approx 0.135$.
2. $L(3) = \frac{1}{1 + e^{-3}} \approx 0.9526$ và $L(-3) = \frac{1}{1 + e^{3}} \approx 0.0474$. Tổng là $1.0000$.
3. Nhân tử số và mẫu số của $\frac{1}{1 + e^{-x}}$ với $e^x$, và dùng $e^x e^{-x} = 1$.
4. $N(t) = 900$ nghĩa là $1 + 999 e^{-t} = \frac{10}{9}$, nên $999 e^{-t} = \frac{1}{9}$ và $e^t = 8991$. Vậy $t = \ln 8991 \approx 9.1$ ngày.
:::

::: answer chk:twf-waves
1. $x = -\frac{3\pi}{2}$, $-\frac{\pi}{2}$, $\frac{\pi}{2}$ và $\frac{3\pi}{2}$.
2. Biên độ là 2 và chu kỳ là $\frac{2\pi}{3}$. Các không điểm: $3x = \frac{\pi}{2} + k\pi$, nên $x = \frac{\pi}{6} + \frac{k\pi}{3}$ với $k$ là số nguyên.
3. Thay $x$ bởi $x - \frac{\pi}{2}$ trong @prop:twf-shift: $\cos\left(x - \frac{\pi}{2}\right) = \sin x$. Côsin là hàm chẵn, nên $\cos\left(x - \frac{\pi}{2}\right) = \cos\left(\frac{\pi}{2} - x\right)$.
:::

::: answer chk:twf-corners-steps
1. $\lfloor 3.99 \rfloor = 3$, $\lfloor -3.99 \rfloor = -4$, $\lfloor \pi \rfloor = 3$ và $\lfloor -\pi \rfloor = -4$.
2. $-2 \le x < -1$: trên trục số, một chấm tô đặc tại $-2$, một chấm rỗng tại $-1$ và đoạn thẳng nối giữa chúng.
3. $x - 1 = 3$ hoặc $x - 1 = -3$, nên $x = 4$ hoặc $x = -2$.
4. Với 59 g: $1.20 \times (\lfloor 2.95 \rfloor + 1) = 1.20 \times 3 = 3.60$ euro. Với 61 g: $1.20 \times (\lfloor 3.05 \rfloor + 1) = 4.80$ euro.
:::

::: answer chk:twf-features
1. $x^2$, $\sqrt{x}$, $e^x$ và $|x|$. Cả bốn hàm số đều không nhỏ hơn 0. Hàm phần nguyên không bị chặn trên cũng không bị chặn dưới.
2. $x$, $x^3$ và $\ln x$.
3. $|x|$.
4. Có. Vì $1 + x^2 \ge 1$ nên $0 < \frac{1}{1 + x^2} \le 1$. Đồ thị nằm trong dải $0 \le y \le 1$.
:::

## Bài tập

::: solution exr:twf-sketch
So sánh mỗi hình vẽ phác với các đồ thị trong @sec:twf-powers đến @sec:twf-corners-steps. Một số điểm chính xác nên dùng: $(1, 1)$ trên $x$, $x^2$, $x^3$, $\frac{1}{x}$ và $\sqrt{x}$; $(0, 1)$ trên $e^x$; $(1, 0)$ trên $\ln x$; $(\frac{\pi}{2}, 1)$ trên $\sin x$; $(0, 1)$ trên $\cos x$; $(-1, 1)$ trên $|x|$; $(1.5, 1)$ trên $\lfloor x \rfloor$; $(0, \frac{1}{2})$ trên $L$.
:::

::: solution exr:twf-order
(a) $x^3 = 0.125 < x^2 = 0.25 < x = 0.5 < \sqrt{x} \approx 0.707 < \frac{1}{x} = 2$. (b) $\frac{1}{x} = 0.5 < \sqrt{x} \approx 1.414 < x = 2 < x^2 = 4 < x^3 = 8$.
:::

::: solution exr:twf-parity
(a) Chẵn: $(-x)^4 = x^4$. (b) Lẻ: $(-x)^5 - (-x) = -(x^5 - x)$. (c) Không chẵn không lẻ: giá trị tại 1 là 2 và giá trị tại $-1$ là 0. (d) Chẵn: $(-x)\sin(-x) = (-x)(-\sin x) = x \sin x$. (e) Chẵn: thay $x$ bởi $-x$ chỉ đổi chỗ hai số hạng. (f) Chẵn, vì $|-x| = |x|$.
:::

::: solution exr:twf-domains
(a) Tập xác định $x \ge 3$, tập giá trị $y \ge 0$. (b) Tập xác định $x > -2$, tập giá trị là mọi số thực. (c) Tập xác định $x \ne 1$, tập giá trị $y \ne 0$. (d) Tập xác định là mọi số thực, tập giá trị $y > 1$.
:::

::: solution exr:twf-exp-log-values
$e^{\ln 7} = 7$ và $\ln(e^{-3}) = -3$. Từ $e^{2x} = 9$: $2x = \ln 9$, nên $x = \ln 3 \approx 1.099$. Từ $\ln x = 3$: $x = e^3 \approx 20.09$.
:::

::: solution exr:twf-floor-values
$\lfloor 7.5 \rfloor = 7$, $\lfloor -7.5 \rfloor = -8$, $\lfloor \sqrt{50} \rfloor = 7$ vì $49 < 50 < 64$, và $\lfloor -e \rfloor = -3$ vì $e \approx 2.718$. $\lfloor 2x \rfloor = 3$ nghĩa là $3 \le 2x < 4$, tức là $1.5 \le x < 2$.
:::

::: solution exr:twf-waves-values
(a) Biên độ 4, chu kỳ $4\pi$, các không điểm $x = 2k\pi$. (b) Biên độ 1, chu kỳ 2, các không điểm $x = \frac{1}{2} + k$, với $k$ là số nguyên.
:::

::: solution exr:twf-logistic-values
$e^{-\ln 3} = \frac{1}{3}$, nên $L(\ln 3) = \frac{1}{1 + \frac13} = \frac{3}{4}$. $e^{\ln 3} = 3$, nên $L(-\ln 3) = \frac{1}{4}$. Tổng bằng 1, đúng như @prop:twf-logistic khẳng định.
:::

::: solution exr:twf-news
$N(0) = \frac{500}{125} = 4$. Một nửa số người biết tin khi $124 e^{-t} = 1$, tức là tại $t = \ln 124 \approx 4.8$ giờ. Khi $t$ lớn lên, $e^{-t}$ tiến gần 0, nên $N(t)$ tiến gần 500.
:::

::: solution exr:twf-power-four
Với $0 < x < 1$, nhân $x < 1$ với $x^3 > 0$: $x^4 < x^3$. Tổng quát, $x^4 - x^3 = x^3(x - 1)$. Biểu thức này dương khi $x^3$ và $x - 1$ cùng dấu: khi $x > 1$ và khi $x < 0$.
:::

::: solution exr:twf-unbounded
Cho $M$ là một số bất kỳ, và đặt $K = |M| + 1$, khi đó $K > M$ và $-K < M$. Tại $x = K^2$ ta có $\sqrt{x} = K > M$, nên không có $M$ nào là cận trên của $\sqrt{x}$. Tại $x = \frac{1}{K}$ ta có $\frac{1}{x} = K > M$, và tại $x = -\frac{1}{K}$ ta có $\frac{1}{x} = -K < M$. Vậy không có $M$ nào là cận trên hay cận dưới của $\frac{1}{x}$.
:::

::: solution exr:twf-bounded-sum
$|\sin x + \cos x| \le |\sin x| + |\cos x| \le 2$, nên $\sin x + \cos x$ bị chặn. Hàm số $x \sin x$ không bị chặn: tại $x = \frac{\pi}{2} + 2k\pi$ giá trị của nó là $\frac{\pi}{2} + 2k\pi$, vượt qua mọi cận khi $k$ lớn lên. Tại $x = \frac{3\pi}{2} + 2k\pi$ giá trị của nó là $-\left(\frac{3\pi}{2} + 2k\pi\right)$, nên nó cũng không bị chặn dưới.
:::

::: solution exr:twf-name
(a) $\sin x$. Côsin là hàm chẵn còn hàm logistic không phải hàm lẻ. (b) $\ln x$. (c) $\lfloor x \rfloor$. (d) $e^x$. Hàm nghịch đảo cũng không bao giờ bằng không, nhưng nó còn nhận giá trị âm.
:::

::: hint exr:twf-logistic-inverse
Viết $1 + e^{-x} = \frac{1}{y}$ và lấy lôgarit ở bước cuối.
:::

::: solution exr:twf-logistic-inverse
Từ $y = \frac{1}{1 + e^{-x}}$ ta có $1 + e^{-x} = \frac{1}{y}$, nên $e^{-x} = \frac{1 - y}{y}$. Số này dương vì $0 < y < 1$. Lấy lôgarit, $-x = \ln \frac{1 - y}{y}$, nên $x = \ln \frac{y}{1 - y}$. Hàm số ngược có tập xác định $0 < y < 1$, chính là tập giá trị của $L$, và tập giá trị của nó là mọi số thực, chính là tập xác định của $L$.
:::

::: hint exr:twf-ceiling
Với (a), đặt $n = \lfloor -x \rfloor$ và viết $n \le -x < n + 1$. Nhân với $-1$. Với (b), một khối lượng $w$ với $20(k - 1) < w \le 20k$ bắt đầu $k$ khối.
:::

::: solution exr:twf-ceiling
(a) Đặt $n = \lfloor -x \rfloor$. Khi đó $n \le -x < n + 1$, nên $-n - 1 < x \le -n$. Số nguyên $-n$ không nhỏ hơn $x$, và số nguyên nhỏ hơn liền trước $-n - 1$ thì nhỏ hơn $x$. Vậy $-n$ là số nguyên nhỏ nhất không nhỏ hơn $x$, tức là $\lceil x \rceil = -n = -\lfloor -x \rfloor$. (b) Nếu $20(k - 1) < w \le 20k$ thì lá thư bắt đầu $k$ khối. Chia cho 20 ta được $k - 1 < \frac{w}{20} \le k$, nên $k = \lceil \frac{w}{20} \rceil$ và giá cước là $1.20 \lceil \frac{w}{20} \rceil$. Với $w = 40$ công thức cho $2.40$ euro. Nếu $w$ không phải là bội của 20 thì $\lceil \frac{w}{20} \rceil = \lfloor \frac{w}{20} \rfloor + 1$, và công thức khớp với @ex:twf-postage.
:::

::: hint exr:twf-frac-part
Viết $x = n + t$ với $n = \lfloor x \rfloor$. Khi đó $0 \le t < 1$ theo @prop:twf-floor.
:::

::: solution exr:twf-frac-part
Đồ thị là một lưỡi cưa: trên mỗi khoảng $n \le x < n + 1$ nó là đoạn thẳng đi lên từ $(n, 0)$ đến $(n + 1, 1)$, với một chấm tô đặc ở đầu mút trái và một chấm rỗng ở đầu mút phải. Theo @prop:twf-floor, $0 \le x - \lfloor x \rfloor < 1$, và mỗi $t$ với $0 \le t < 1$ là giá trị tại $x = t$. Vậy tập giá trị là $0 \le y < 1$, và hàm số bị chặn. Vì $\lfloor x + 1 \rfloor = \lfloor x \rfloor + 1$ nên giá trị tại $x + 1$ bằng giá trị tại $x$: chu kỳ là 1.
:::

::: hint exr:twf-sin-x
Với $|x| \ge 1$, dùng $|\sin x| \le 1$. Với $0 < x < 1$, so sánh độ cao của điểm $(\cos x, \sin x)$ với cung có độ dài $x$ đi từ $(1, 0)$ đến điểm đó.
:::

::: solution exr:twf-sin-x
Với $|x| \ge 1$: $|\sin x| \le 1 \le |x|$. Tại $x = 0$ cả hai vế đều bằng 0. Cho $0 < x < 1$, và đặt $P = (\cos x, \sin x)$ trên đường tròn đơn vị. Vì $x < \frac{\pi}{2}$ nên $P$ nằm trong góc phần tư thứ nhất, và $\sin x$ là khoảng cách từ $P$ đến trục $x$. Khoảng cách này không vượt quá độ dài dây cung từ $(1, 0)$ đến $P$. Dây cung không dài hơn cung từ $(1, 0)$ đến $P$, mà cung này có độ dài $x$. Vậy $\sin x \le x$. Với $-1 < x < 0$, áp dụng kết quả này cho $-x$ và dùng tính lẻ của hàm sin.
:::

::: hint exr:twf-hermite
Viết $x = n + t$ với $n = \lfloor x \rfloor$ và $0 \le t < 1$. Xét riêng hai trường hợp $t < \frac{1}{2}$ và $t \ge \frac{1}{2}$.
:::

::: solution exr:twf-hermite
Viết $x = n + t$ với $n = \lfloor x \rfloor$ và $0 \le t < 1$. Với số nguyên $n$, $\lfloor n + s \rfloor = n + \lfloor s \rfloor$. Nếu $0 \le t < \frac{1}{2}$ thì $0 \le 2t < 1$ và $\frac12 \le t + \frac12 < 1$. Vậy $\lfloor 2x \rfloor = 2n$, và vế phải là $n + n = 2n$. Nếu $\frac{1}{2} \le t < 1$ thì $1 \le 2t < 2$ và $1 \le t + \frac{1}{2} < \frac32$. Vậy $\lfloor 2x \rfloor = 2n + 1$, và vế phải là $n + (n + 1) = 2n + 1$.
:::

::: hint exr:twf-reciprocal-close
Bình phương khoảng cách từ $(x, \frac{1}{x})$ đến gốc tọa độ là $x^2 + \frac{1}{x^2}$. Hãy viết nó thành một bình phương cộng với một số.
:::

::: solution exr:twf-reciprocal-close
Bình phương khoảng cách là $x^2 + \frac{1}{x^2} = \left(x - \frac{1}{x}\right)^2 + 2 \ge 2$. Dấu bằng xảy ra đúng khi $x = \frac{1}{x}$, tức là $x^2 = 1$. Vậy các điểm gần nhất là $(1, 1)$ và $(-1, -1)$, cách gốc tọa độ $\sqrt{2}$, và mọi điểm khác của đồ thị đều ở xa hơn.
:::
