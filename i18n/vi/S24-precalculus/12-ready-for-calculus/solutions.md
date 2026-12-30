---
title: Lời giải
source: content/S24-precalculus/12-ready-for-calculus/solutions.md
source_hash: "bf59aee8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rfc-sketch
1. Tập xác định là toàn bộ đường thẳng số, nghiệm duy nhất là 0, và $f$ cùng dấu với $x$. Theo @prop:rfc-ends, $f(x) \to 0$ khi $x$ tăng. Với $x \le -1$, $f(x) \le -e^{|x|}$, nên $f$ xuống dưới mọi mức.
2. $g(-x) = g(x)$, nên $g$ là hàm chẵn: phác họa phần $x \ge 0$ rồi lấy đối xứng.
3. $30^5 = 24\,300\,000$, trong khi $e^{30} = 1.07 \cdot 10^{13}$. Vậy $e^x$ lớn hơn, và nó thắng theo @prop:rfc-ends.
4. Hình chữ nhật bao là $|x| \le 4$, $|y| \le 1$, các đỉnh là $(\pm 4, 0)$ và $(0, \pm 1)$, và các tiêu điểm là $(\pm\sqrt{15}, 0)$.
:::

::: answer chk:rfc-equations
1. $f(x) = x^3 + x - 1$ có $f(0) = -1$ và $f(1) = 1$. Khi đó $f(0.5) = -0.375$ và $f(0.75) = 0.172$, nên nghiệm nằm trong $[0.5, 0.75]$. Nghiệm đó là $0.6823$.
2. Ta cần $\frac{1}{2^{n+1}} < 0.001$, tức là $2^{n+1} > 1000$. Vì $2^{10} = 1024$ nên cần $n = 9$ bước.
3. Có. Các chỗ hổng của $\tan x$ tại $\frac{\pi}{2}$ và $\frac{3\pi}{2}$ nằm ngoài $[2, 4]$, nên sự đổi dấu chứng minh có một nghiệm, $x = \pi$.
4. Hai nghiệm. Với $k(x) = \ln x - x + 2$, ta có $k(0.1) < 0 < k(1)$ và $k(3) > 0 > k(4)$, cho $0.159$ và $3.146$. Theo @lem:rfc-log-bounds, $k$ đồng biến trên $(0, 1]$ và nghịch biến sau đó, nên không có nghiệm nào khác.
:::

::: answer chk:rfc-slope-area
1. $\frac{3^{0.01} - 1}{0.01} = 1.1047$, lớn hơn một chút so với $\ln 3 = 1.0986$.
2. $L_2 = \frac12\left(1 + \sqrt2\right) = 1.2071$ và $R_2 = \frac12\left(\sqrt2 + 2\right) = 1.7071$.
3. Máy tính lưu $2^h$ với khoảng 16 chữ số. Với $h = 10^{-15}$, $2^h - 1$ vào khoảng $7 \cdot 10^{-16}$, và chỉ một hoặc hai chữ số của nó còn đúng.
4. Hệ số góc cát tuyến là $6 + h$, dần tới 6, chính là chiều cao của $y = 2x$ tại 3.
:::

::: answer chk:rfc-approximation
1. $\sqrt{25 + h} \approx 5 + \frac{h}{10}$, nên $\sqrt{26} \approx 5.1$, với sai số không vượt quá $5 \cdot \frac18 \cdot \frac{1}{25^2} = 0.001$ (giá trị đúng $5.0990$).
2. $0.99^{20} \approx 0.8$ (giá trị đúng $0.8179$) và $e^{-0.03} \approx 0.97$ (giá trị đúng $0.97045$).
3. Xấp xỉ của hàm sin: sai số của nó nhỏ hơn $\frac{0.2^3}{2} = 0.004$, so với cận $\frac{0.04}{0.8} = 0.05$ của $e^x$.
4. $\ln x \approx x - 1$, nên $\ln 0.98 \approx -0.02$ (giá trị đúng $-0.0202$).
:::

::: answer chk:rfc-review
1. $x = 2\cos t$, $y = 2\sin t$ với $0 \le t \le 2\pi$, và $r = 2$ trong tọa độ cực.
2. $\pi \cdot 5 \cdot 4 = 20\pi = 62.83$.
3. Chương 1 và Chương 2 cho các đồ thị, Chương 8 cho nút côsin, và chương này cho phép chia đôi.
:::

## Bài tập

::: solution exr:rfc-sketch-xex
Tập xác định là toàn bộ đường thẳng số, nghiệm là $x = 0$, và $y$ cùng dấu với $x$. Theo @prop:rfc-ends, đồ thị tiến về trục $x$ ở bên phải, còn ở bên trái nó xuống dưới mọi mức. Bảng giá trị:

| $x$ | $-1$ | 0 | 0.5 | 1 | 2 | 3 | 5 |
|---|---|---|---|---|---|---|---|
| $y$ | $-2.718$ | 0 | 0.303 | 0.368 | 0.271 | 0.149 | 0.034 |

Điểm cao nhất là $(1, \frac1e)$, theo @exr:rfc-hump-general với $k = 1$.
:::

::: solution exr:rfc-sketch-rational
$f(-x) = \frac{-x}{x^2 + 1} = -f(x)$, nên $f$ là hàm lẻ. Với $x \ne 0$, $f(x) = \frac{1}{x + 1/x}$, và $x + \frac1x$ tăng không bị chặn về độ lớn ở cả hai đầu, nên $f$ dần tới 0. Cuối cùng $\frac12 - \frac{x}{x^2 + 1} = \frac{(x - 1)^2}{2(x^2 + 1)} \ge 0$, dấu bằng chỉ xảy ra tại $x = 1$, và tính lẻ cho $f \ge -\frac12$, dấu bằng chỉ xảy ra tại $x = -1$. Đồ thị đi tới từ sát phía dưới trục ở bên trái, xuống tới $(-1, -\frac12)$, đi lên qua gốc tọa độ tới $(1, \frac12)$ rồi lại xuống dần về phía trục.
:::

::: solution exr:rfc-domain-hunt
Tập xác định là $-2 < x < 2$ với $x \ne 1$. Tử số bằng 0 khi $4 - x^2 = 1$, tức là $x = \pm\sqrt3 = \pm 1.732$. Tử số dương khi $|x| < \sqrt3$ và âm khi $\sqrt3 < |x| < 2$. Kết hợp với dấu của $x - 1$, bảng xét dấu cho $f > 0$ trên $(-2, -\sqrt3)$ và $(1, \sqrt3)$, và $f < 0$ trên $(-\sqrt3, 1)$ và $(\sqrt3, 2)$. Gần $x = -2$, tử số xuống dưới mọi mức còn mẫu số gần $-3$, nên $f$ tăng không bị chặn. Gần $x = 2$, $f$ xuống dưới mọi mức. Gần $x = 1$, tử số gần $\ln 3$, nên $f$ giảm không bị chặn ở bên trái và tăng không bị chặn ở bên phải: một tiệm cận đứng.
:::

::: solution exr:rfc-ellipse-hyperbola
Vì $\frac{x^2}{9} = 1 + \frac{y^2}{4} \ge 1$ nên đường cong nằm ở nơi $|x| \ge 3$, và $y$ có thể là số bất kỳ. Các đỉnh là $(\pm 3, 0)$, và không có điểm nào trên trục $y$. Đường cong đối xứng qua cả hai trục. Với $y = \frac23\sqrt{x^2 - 9}$, bảng giá trị tại $x = 3, 4, 5, 6$ cho $y = 0, 1.764, 2.667, 3.464$. Đường elip nằm gọn trong một hình chữ nhật, nhưng đường hypebol có hai nhánh rời khỏi mọi hình chữ nhật, sát với các đường thẳng $y = \pm\frac23 x$.
:::

::: solution exr:rfc-bisect-cubic
Với $f(x) = x^3 - x - 1$, $f(1) = -1$ và $f(2) = 5$. Các trung điểm $1.5$, $1.25$, $1.375$, $1.3125$, $1.34375$ cho $f = 0.875$, $-0.297$, $0.225$, $-0.052$, $0.083$. Nghiệm nằm trong $[1.3125, 1.34375]$. Nghiệm đó là $1.3247$.
:::

::: solution exr:rfc-steps
Ta cần $\frac{4}{2^{n+1}} < 10^{-4}$, tức là $2^{n+1} > 40\,000$. Vì $2^{16} = 65\,536$ và $2^{15} = 32\,768$ nên $n = 15$. Với $10^{-8}$, ta cần $2^{n+1} > 4 \cdot 10^8$, và $2^{29} = 536\,870\,912$, nên $n = 28$.
:::

::: solution exr:rfc-count-roots
Đặt $h(x) = e^x - 3x$. Với $x \le 0$, $h(x) > 0$. Với $s < t$, @lem:rfc-exp-line cho $e^t - e^s = e^s\left(e^{t-s} - 1\right) \ge e^s(t - s)$ và $e^t - e^s = e^t\left(1 - e^{-(t-s)}\right) \le e^t(t - s)$. Vậy $h(t) - h(s) \le (e^t - 3)(t - s) < 0$ khi $t < \ln 3$, và $h(t) - h(s) \ge (e^s - 3)(t - s) > 0$ khi $s > \ln 3$. Vậy $h$ nghịch biến trên $(-\infty, \ln 3]$ và đồng biến sau đó, với $h(\ln 3) = 3 - 3\ln 3 = -0.30$. Có đúng hai nghiệm. Vì $h(0.6) = 0.022$, $h(0.7) = -0.086$, $h(1.5) = -0.018$ và $h(1.6) = 0.153$, chúng nằm trong $[0.6, 0.7]$ và $[1.5, 1.6]$. Đó là $0.619$ và $1.512$.
:::

::: solution exr:rfc-iterate
Các số hạng là $0.6065$, $0.5452$, $0.5797$, $0.5601$, $0.5712$, $0.5649$. Chúng lần lượt nằm trên và dưới $0.567$. Đồ thị của $e^{-x}$ đi xuống tại nơi nó cắt đường thẳng $y = x$, nên hình mạng nhện xoắn quanh giao điểm theo một đường xoắn vuông, giống như với nút côsin.
:::

::: solution exr:rfc-secant-3x
$s(0.1) = 1.1612$, $s(-0.1) = 1.0404$, $s(0.01) = 1.1047$ và $s(-0.01) = 1.0926$. Phần đầu của chứng minh @prop:rfc-secant vẫn đúng khi thay 2 bởi 3, nên hệ số góc nằm giữa $1.0926$ và $1.1047$. Nó bằng $\ln 3 = 1.0986$.
:::

::: solution exr:rfc-secant-sym
$\frac12\left(s(h) + s(-h)\right) = \frac{(2^h - 1) + (1 - 2^{-h})}{2h} = \frac{2^h - 2^{-h}}{2h}$. Với $h = 0.1$, nó bằng $0.69370$, cách $\ln 2 = 0.69315$ không quá $0.0006$, trong khi $s(0.1)$ và $s(-0.1)$ lệch $0.025$ và $0.023$. Theo @prop:rfc-secant, hai sai số trái dấu nhau, và có độ lớn gần bằng nhau, nên chúng gần như triệt tiêu nhau khi lấy trung bình.
:::

::: solution exr:rfc-area-x2
$R_n = \frac1n \sum_{k=1}^{n} \left(\frac{k}{n}\right)^2 = \frac{n(n + 1)(2n + 1)}{6n^3} = \frac13\left(1 + \frac1n\right)\left(1 + \frac{1}{2n}\right)$, dần tới $\frac13$. Hệ số góc cát tuyến của $A$ tại $x$ là $\frac{(x + h)^3 - x^3}{3h} = x^2 + xh + \frac{h^2}{3}$, dần tới $x^2$. Diện tích dưới $x^2$ trên $[0, 1]$ là $A(1) - A(0) = \frac13$, khớp với kết quả trên.
:::

::: hint exr:rfc-area-ex
Các số hạng $e^{k/n}$ lập thành một cấp số nhân có công bội $e^{1/n}$. Để tìm giới hạn, hãy chặn $n\left(e^{1/n} - 1\right)$ bằng phần 4.
:::

::: solution exr:rfc-area-ex
$L_n = \frac1n \sum_{k=0}^{n-1} e^{k/n} = \frac1n \cdot \frac{e - 1}{e^{1/n} - 1}$. Phần 4 của @thm:rfc-five với $x = \frac1n$ cho $\frac1n \le e^{1/n} - 1 \le \frac1n + \frac{1}{n(n - 1)}$ với $n \ge 2$, nên $1 \le n\left(e^{1/n} - 1\right) \le 1 + \frac{1}{n - 1}$. Biểu thức ở giữa dần tới 1, và $L_n$ dần tới $e - 1 = 1.718$.
:::

::: solution exr:rfc-approx-mental
$\sqrt{4.2} = 2\sqrt{1.05} \approx 2.05$ (giá trị đúng $2.04939$). $\sqrt{8.9} = 3\sqrt{1 - \frac{1}{90}} \approx 3 - \frac{1}{60} = 2.98333$ (giá trị đúng $2.98329$). $1.003^{10} \approx 1.03$ (giá trị đúng $1.03041$). $e^{-0.02} \approx 0.98$ (giá trị đúng $0.98020$). $\ln 0.97 \approx -0.03$ (giá trị đúng $-0.03046$). $\sin 0.05 \approx 0.05$ (giá trị đúng $0.049979$).
:::

::: solution exr:rfc-cube-root
$\left(1 + \frac{x}{3}\right)^3 = 1 + x + \frac{x^2}{3} + \frac{x^3}{27}$, khác $1 + x$ một số hạng cỡ $x^2$. Vậy $1 + \frac{x}{3}$ lớn hơn một chút so với căn bậc ba của $1 + x$ khi $x > 0$ nhỏ. Khi đó $\sqrt[3]{28} = 3\sqrt[3]{1 + \frac{1}{27}} \approx 3\left(1 + \frac{1}{81}\right) = 3.0370$ (giá trị đúng $3.0366$), và $\sqrt[3]{1.06} \approx 1.02$ (giá trị đúng $1.0196$).
:::

::: solution exr:rfc-tangent-at-4
$\sqrt{4 + h} = 2\sqrt{1 + \frac{h}{4}} \approx 2 + \frac{h}{4}$, nên đường thẳng là $L(x) = 2 + \frac{x - 4}{4}$. Phần 1 của @thm:rfc-five chặn sai số bởi $2 \cdot \frac18\left(\frac{h}{4}\right)^2 = \frac{h^2}{64}$. Với $h = 0.41$, giá trị ước lượng là $2.1025$, và giá trị đúng là $2.1$: sai số $0.0025$ nhỏ hơn $\frac{0.41^2}{64} = 0.0026$.
:::

::: hint exr:rfc-rule-70
Đặt $x = \frac{r}{100}$ trong $\frac{x}{1 + x} \le \ln(1 + x) \le x$, rồi lấy nghịch đảo.
:::

::: solution exr:rfc-rule-70
Với $x = \frac{r}{100}$, @lem:rfc-log-bounds cho $\frac{1}{x} \le \frac{1}{\ln(1 + x)} \le \frac{1 + x}{x} = \frac1x + 1$. Nhân với $\ln 2$: $\frac{100\ln 2}{r} \le n \le \frac{100\ln 2}{r} + \ln 2$, và $100\ln 2 = 69.3$, $\ln 2 = 0.693 < 0.7$. Với $r = 2, 5, 10$, các giá trị đúng là $35.0$, $14.2$ và $7.27$, so với $\frac{70}{r} = 35$, $14$ và $7$.
:::

::: hint exr:rfc-hump-general
Làm theo chứng minh của @prop:rfc-hump với $k$ thay cho 2: so sánh $k\ln\frac{t}{s}$ với $t - s$.
:::

::: solution exr:rfc-hump-general
Với $0 < s < t$, $\ln\frac{f(t)}{f(s)} = k\ln\frac{t}{s} - (t - s)$. Như trong @prop:rfc-hump, $\frac{t - s}{t} < \ln\frac{t}{s} < \frac{t - s}{s}$. Nếu $t \le k$ thì $k\ln\frac{t}{s} > \frac{k}{t}(t - s) \ge t - s$, nên $f$ đồng biến. Nếu $s \ge k$ thì $k\ln\frac{t}{s} < \frac{k}{s}(t - s) \le t - s$, nên $f$ nghịch biến. Các giá trị đỉnh là $\frac1e = 0.368$, $\frac{4}{e^2} = 0.541$ và $\frac{27}{e^3} = 1.344$, tại $x = 1, 2, 3$. Cả ba đường cong đều bắt đầu tại gốc tọa độ và chìm dần về phía trục ở bên phải; $k$ càng lớn thì đỉnh càng đến muộn và càng cao.
:::

::: hint exr:rfc-log-area
Dải từ $q^k$ tới $q^{k+1}$ có độ rộng $q^k(q - 1)$. Nhân với các chiều cao $q^{-k}$ và $q^{-k-1}$.
:::

::: solution exr:rfc-log-area
Trên dải từ $q^k$ tới $q^{k+1}$, đường cong $\frac1x$ giảm từ $q^{-k}$ xuống $q^{-k-1}$. Hình chữ nhật có chiều cao bên phải có diện tích $q^k(q - 1) \cdot q^{-k-1} = 1 - \frac1q$, và hình chữ nhật có chiều cao bên trái có diện tích $q - 1$. Mỗi diện tích đều như nhau với cả $n$ dải, nên các tổng là $n\left(1 - 2^{-1/n}\right) = s\left(-\frac1n\right)$ và $n\left(2^{1/n} - 1\right) = s\left(\frac1n\right)$. Vì $\frac1x$ giảm, diện tích nằm giữa hai tổng này, và theo @prop:rfc-secant cả hai đều dần tới $\ln 2$. Vậy diện tích dưới $\frac1x$ từ 1 đến 2 là $\ln 2$. Đây là khởi đầu của một định nghĩa thứ hai của lôgarit, định nghĩa mà N1 dùng.
:::
