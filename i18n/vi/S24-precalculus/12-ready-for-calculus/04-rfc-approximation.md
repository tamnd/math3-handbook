---
title: "Gần một điểm, đường cong gần như là một đường thẳng"
source: content/S24-precalculus/12-ready-for-calculus/04-rfc-approximation.md
source_hash: "bbffa169"
translator: agent
reviewed_by: ""
---

Hãy phóng to đồ thị của $e^x$ tại $(0, 1)$. Trong một khung nhìn có nửa độ rộng 1, đường cong và đường thẳng $y = 1 + x$ cách xa nhau ở hai mép. Trong một khung nhìn có nửa độ rộng $0.1$, khó mà phân biệt được chúng, như @fig:rfc-zoom cho thấy. Mục này biến hình ảnh đó thành các công thức có cận sai số.

::: figure fig:rfc-zoom {fig=s24-rfc-zoom width=1}
Đường cong $y = e^x$ và đường thẳng $y = 1 + x$ trong ba khung nhìn có tâm tại $(0, 1)$, với nửa độ rộng 1, $0.3$ và $0.1$. Mỗi khung nhìn được vẽ với cùng một kích thước, nên mỗi khung phóng to khung trước nó.
:::

## Đường thẳng khớp nhất

::: definition def:rfc-linear-approximation (Xấp xỉ tuyến tính)
Cho đường cong $y = f(x)$ có hệ số góc $m$ tại điểm $(a, f(a))$. **Xấp xỉ tuyến tính** của $f$ tại $a$ là đường thẳng
$$ L(x) = f(a) + m(x - a), $$
và ta viết $f(x) \approx L(x)$ với $x$ gần $a$. *Sai số* là $f(x) - L(x)$.
:::

Trong mọi đường thẳng qua $(a, f(a))$, tiếp tuyến có sai số nhỏ nhất. Với một đường thẳng khác, sai số co lại như $|x - a|$, nhưng với tiếp tuyến, sai số co lại như $(x - a)^2$. Ngược lại, một sai số cỡ $(x - a)^2$ xác định hệ số góc.

::: proposition prop:rfc-error-slope (Một sai số nhỏ xác định hệ số góc)
Giả sử có các số $m$ và $C$ sao cho
$$ |f(x) - f(a) - m(x - a)| \le C(x - a)^2 $$
với mọi $x$ gần $a$. Khi đó hệ số góc các cát tuyến $\frac{f(a + h) - f(a)}{h}$ dần tới $m$ khi $h$ dần tới 0. Vậy $m$ là hệ số góc của đường cong tại $a$, và không có số $m$ nào khác thỏa mãn một cận như vậy.
:::

::: proof
Đặt $x = a + h$ và chia cho $|h|$:
$$ \left| \frac{f(a + h) - f(a)}{h} - m \right| \le C|h|. $$
Vế phải dần tới 0, nên hệ số góc các cát tuyến dần tới $m$. Theo @prop:sql-unique, áp dụng cho $h = \frac1n$, chúng không thể đồng thời dần tới một số thứ hai.
:::

## Năm xấp xỉ

::: theorem thm:rfc-five (Năm xấp xỉ tuyến tính tại 0)
1. Với $x \ge 0$: $\ 0 \le 1 + \frac{x}{2} - \sqrt{1 + x} \le \frac{x^2}{8}$.
2. Với $x \ge 0$, số tự nhiên $n \ge 1$ và $nx \le \frac12$: $\ 0 \le (1 + x)^n - (1 + nx) \le (nx)^2$.
3. Với $0 < x < \frac{\pi}{2}$: $\ 0 < x - \sin x < \frac{x^3}{2}$.
4. Với $x < 1$: $\ 0 \le e^x - (1 + x) \le \frac{x^2}{1 - x}$.
5. Với $x > -1$: $\ 0 \le x - \ln(1 + x) \le \frac{x^2}{1 + x}$.

Vậy, gần $x = 0$,
$$ \sqrt{1 + x} \approx 1 + \frac{x}{2}, \quad (1 + x)^n \approx 1 + nx, \quad \sin x \approx x, \quad e^x \approx 1 + x, \quad \ln(1 + x) \approx x. $$
:::

::: proof
1. Vì $\left(1 + \frac{x}{2}\right)^2 = 1 + x + \frac{x^2}{4}$, hiệu hai bình phương cho
$$ 1 + \frac{x}{2} - \sqrt{1 + x} = \frac{x^2/4}{1 + \frac{x}{2} + \sqrt{1 + x}}. $$
Mẫu số lớn hơn hoặc bằng 2, nên sai số nằm giữa 0 và $\frac{x^2}{8}$.

2. Cận dưới là bất đẳng thức Bernoulli @prop:dbl-bernoulli. Với cận trên, [[binomial-theorem-school|định lý nhị thức]] cho $(1 + x)^n - 1 - nx = \sum_{k=2}^{n} \binom{n}{k} x^k$. Với $k \ge 2$, $\binom{n}{k} = \frac{n(n-1)\cdots(n-k+1)}{k!} \le \frac{n^k}{2}$, nên với $t = nx \le \frac12$, tổng không vượt quá
$$ \frac12\left(t^2 + t^3 + t^4 + \cdots\right) = \frac{t^2}{2(1 - t)} \le t^2. $$

3. Theo @thm:nfo-sinc, $x \cos x < \sin x < x$, nên $0 < x - \sin x < x(1 - \cos x)$. Theo @prop:rad-cos-bound, $1 - \cos x < \frac{x^2}{2}$.

4. Cận dưới là @lem:rfc-exp-line. Áp dụng cho $-x$, cùng bổ đề đó cho $e^{-x} \ge 1 - x > 0$, nên $e^x \le \frac{1}{1 - x}$ và
$$ e^x - 1 - x \le \frac{1}{1 - x} - (1 + x) = \frac{1 - (1 - x^2)}{1 - x} = \frac{x^2}{1 - x}. $$

5. Theo @lem:rfc-log-bounds, $\frac{x}{1 + x} \le \ln(1 + x) \le x$, nên $0 \le x - \ln(1 + x) \le x - \frac{x}{1 + x} = \frac{x^2}{1 + x}$.
:::

Các cận này cũng đúng, sai khác một hằng số, ở bên trái của 0. Với $|x| \le \frac12$, các cận ở phần 4 và phần 5 không vượt quá $2x^2$. Phần 1 đúng với $-\frac12 \le x < 0$, khi đó mẫu số lớn hơn $1.2$. Chứng minh của phần 2 với $|x|$ thay cho $x$ chặn sai số bởi $(nx)^2$ khi $|nx| \le \frac12$. Phần 3 mở rộng được cho $x$ âm vì hàm sin là hàm lẻ. Vậy @prop:rfc-error-slope áp dụng được cho từng phần, và hệ số góc của năm đường cong tại $x = 0$ là $\frac12$, $n$, 1, 1 và 1. Với $e^x$, điều này phù hợp với @sec:rfc-slope-area. @fig:rfc-lines thể hiện bốn trong các đường cong đó cùng với đường thẳng của chúng.

::: figure fig:rfc-lines {fig=s24-rfc-lines width=1}
Bốn đường cong và xấp xỉ tuyến tính của chúng tại 0, với $-1 \le x \le 1$: (a) $\sqrt{1 + x}$ và $1 + \frac{x}{2}$; (b) $\sin x$ và $x$; (c) $e^x$ và $1 + x$; (d) $\ln(1 + x)$ và $x$. Mỗi đường cong tiếp xúc với đường thẳng của nó tại 0 và uốn ra xa ở cả hai phía.
:::

## Sai số co lại nhanh đến đâu

Bảng cho các sai số tại $x = 0.1$ và $x = 0.01$, cùng tỉ số của mỗi sai số với $x^2$, hoặc với $x^3$ đối với hàm sin.

| xấp xỉ | sai số tại $0.1$ | sai số tại $0.01$ | sai số $\div x^2$ tại $0.1$ |
|---|---|---|---|
| $\sqrt{1 + x} \approx 1 + \frac{x}{2}$ | 0.001191 | 0.0000124 | 0.119 |
| $e^x \approx 1 + x$ | 0.005171 | 0.0000502 | 0.517 |
| $\ln(1 + x) \approx x$ | 0.004690 | 0.0000497 | 0.469 |
| $\sin x \approx x$ | 0.000167 | 0.000000167 | $0.1666$ (sai số $\div x^3$) |

Khi $x$ nhỏ đi mười lần, ba sai số đầu nhỏ đi một trăm lần, và tỉ số của chúng với $x^2$ ổn định gần $\frac18$, $\frac12$ và $\frac12$. Sai số của hàm sin nhỏ đi một nghìn lần: hàm sin là hàm lẻ, nên nó không có số hạng chứa $x^2$. N1 giải thích các số $\frac18$, $\frac12$ và $\frac16$ bằng chuỗi Taylor, chuỗi này thêm các lũy thừa $x^2$, $x^3$, và cứ thế, vào đường thẳng.

## Xa khỏi 0

Một phép đổi biến chuyển năm xấp xỉ sang các điểm khác. Gần $x = 100$,
$$ \sqrt{100 + h} = 10\sqrt{1 + \frac{h}{100}} \approx 10\left(1 + \frac{h}{200}\right) = 10 + \frac{h}{20}. $$
Đường thẳng $10 + \frac{h}{20}$ là xấp xỉ tuyến tính của $\sqrt{x}$ tại 100, với hệ số góc $\frac{1}{20}$. Phần 1 của @thm:rfc-five chặn sai số của nó bởi $10 \cdot \frac{1}{8}\left(\frac{h}{100}\right)^2 = \frac{h^2}{8000}$ với $h \ge 0$.

::: example ex:rfc-mental (Tính nhẩm)
$\sqrt{101} \approx 10.05$ (giá trị đúng $10.0499$, cận sai số $\frac{1}{8000}$). $\sqrt{4.1} = 2\sqrt{1.025} \approx 2.025$ (giá trị đúng $2.02485$). $1.02^5 \approx 1.10$ (giá trị đúng $1.10408$, cận sai số $0.1^2 = 0.01$). $e^{0.05} \approx 1.05$ (giá trị đúng $1.05127$). $\ln 1.03 \approx 0.03$ (giá trị đúng $0.02956$).
:::

## Hai ứng dụng

::: example ex:rfc-pendulum (Đồng hồ quả lắc)
Một con lắc có chiều dài $L$ dao động với các góc nhỏ có chu kỳ $T = 2\pi\sqrt{L/g}$, với $g = 9.81$ mét trên giây bình phương. Với $L = 1$ m, $T = 2.006$ s. Chính công thức này dựa trên [[small-angle-approximation|xấp xỉ góc nhỏ]] $\sin\theta \approx \theta$ cho lực kéo của trọng trường.

Vào một ngày ấm, thanh treo dài thêm $0.01\%$. Chu kỳ mới là
$$ T\sqrt{1.0001} \approx T\left(1 + \frac{0.0001}{2}\right) = 1.00005\,T. $$
Đồng hồ chạy chậm $0.005\%$. Một ngày có $86\,400$ giây, nên đồng hồ chậm đi khoảng $0.00005 \cdot 86\,400 = 4.32$ giây mỗi ngày.
:::

::: example ex:rfc-interest (Lãi kép và quy tắc 70)
Một khoản vay tăng $1\%$ mỗi tháng. Sau một năm nó đã tăng theo thừa số $1.01^{12}$. Phần 2 của @thm:rfc-five cho $1.01^{12} \approx 1.12$, một mức tăng $12\%$, với sai số nhiều nhất là $0.12^2 = 0.0144$. Thừa số đúng là $1.12683$, một mức tăng $12.7\%$. [[compound-interest|Lãi kép]] thêm vào $0.7\%$ dư ra đó dưới dạng lãi trên lãi.

Tiền cần bao lâu để nhân đôi với lãi suất $r\%$ mỗi năm? Ta cần $\left(1 + \frac{r}{100}\right)^n = 2$, tức là $n = \frac{\ln 2}{\ln(1 + r/100)}$. Phần 5 cho $\ln\left(1 + \frac{r}{100}\right) \approx \frac{r}{100}$, nên
$$ n \approx \frac{100 \ln 2}{r} = \frac{69.3}{r} \approx \frac{70}{r}. $$
Với $5\%$, quy tắc 70 cho 14 năm. Giá trị đúng là $14.2$ năm.
:::

::: pitfall pit:rfc-far (Quá xa điểm, hoặc dùng độ)
Một xấp xỉ tuyến tính chỉ tốt ở gần điểm của nó. Tại $x = 1$, $e^x \approx 1 + x$ cho 2 thay vì $2.718$, và $\sqrt{1 + 3} \approx 2.5$ thay vì 2. Cái bẫy thứ hai là đơn vị: $\sin x \approx x$ đúng khi dùng radian. $\sin 5^\circ$ không gần 5; hãy đổi đơn vị trước, $5^\circ = 0.0873$, và $\sin 5^\circ = 0.0872$.
:::

::: check chk:rfc-approximation
1. Ước lượng $\sqrt{26}$ bằng một xấp xỉ tuyến tính tại 25, và chặn sai số.
2. Ước lượng $0.99^{20}$ và $e^{-0.03}$.
3. Tại $x = 0.2$, xấp xỉ nào tốt hơn: $\sin x \approx x$ hay $e^x \approx 1 + x$? Dùng các cận sai số.
4. Tìm xấp xỉ tuyến tính của $\ln x$ tại $x = 1$, và dùng nó để ước lượng $\ln 0.98$.
:::
