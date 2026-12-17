---
title: Lời giải
source: content/S24-precalculus/02-new-from-old/solutions.md
source_hash: "71d6c640"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nfo-sums-products
1. Căn cần $x \ge -2$, và phân thức cần $x \neq 0$. Tập xác định là $x \ge -2$ với $x \neq 0$.
2. Vì $-1 \le \cos x \le 1$ nên đồ thị nằm giữa $y = 2x - 1$ và $y = 2x + 1$. Nó chạm đường thẳng trên tại những chỗ $\cos x = 1$, tức là tại $x = 2k\pi$, và chạm đường thẳng dưới tại những chỗ $\cos x = -1$, tức là tại $x = (2k + 1)\pi$, với $k$ là số nguyên.
3. $x^3$ lẻ và $\cos x$ chẵn, nên $x^3 \cos x$ lẻ theo @prop:nfo-parity. Tổng $x + \cos x$ không chẵn không lẻ: giá trị của nó tại 0 là $1 \neq 0$, nên nó không lẻ, và các giá trị của nó tại 1 và $-1$ xấp xỉ $1.54$ và $-0.46$, nên nó không chẵn.
4. $e^x > 0$ với mọi $x$, nên $(x - 2) e^x$ cùng dấu với $x - 2$. Nó dương khi $x > 2$.
:::

::: answer chk:nfo-quotients
1. Mẫu số $x^2 - 9 = (x - 3)(x + 3)$ bằng 0 tại $\pm 3$, nên tập xác định là $x \neq \pm 3$. Với $x \neq -3$, thương bằng $\frac{1}{x - 3}$. Đồ thị có một điểm bị khuyết tại $(-3, -\frac{1}{6})$ và một tiệm cận đứng $x = 3$.
2. Các không điểm là 0 và 3, và mẫu số bằng 0 tại $-1$. Một bảng xét dấu cho: âm khi $x < -1$, dương khi $-1 < x < 0$, âm khi $0 < x < 3$, dương khi $x > 3$. Vậy thương âm khi $x < -1$ và khi $0 < x < 3$.
3. Các giá trị xấp xỉ $0.49958$ và $0.4999958$. Thương có vẻ tiến gần $\frac{1}{2}$. @exr:nfo-cos-ratio giải thích vì sao.
4. $\frac{\sin (-x)}{-x} = \frac{-\sin x}{-x} = \frac{\sin x}{x}$. Nó là thương của hai hàm số lẻ.
:::

::: answer chk:nfo-compositions
1. $\sqrt{\cos x}$: lấy côsin, rồi lấy căn bậc hai. $e^{\sin x}$: lấy sin, rồi lấy lũy thừa của $e$. Hàm thứ hai xác định với mọi $x$; hàm thứ nhất chỉ xác định ở những chỗ $\cos x \ge 0$.
2. $f(g(x)) = 2x^2 + 1$ và $g(f(x)) = (2x + 1)^2 = 4x^2 + 4x + 1$. Chúng bằng nhau khi $2x^2 + 4x = 0$, tức là tại $x = 0$ và $x = -2$.
3. Trên $x \ge 0$, hàm bên trong $-x^2$ nghịch biến và $e^u$ đồng biến. Theo @prop:nfo-monotone, $e^{-x^2}$ nghịch biến.
4. $1 - e^x > 0$ nghĩa là $e^x < 1$, tức là $x < 0$.
:::

::: answer chk:nfo-transformations
1. Ở đây $a = 3$, $b = 1$, $c = -1$ và $d = -4$. Tịnh tiến sang trái 1, co giãn theo phương thẳng đứng với hệ số 3, rồi tịnh tiến xuống dưới 4. Đỉnh $(0, 0)$ đi đến $(-1, -4)$.
2. Viết $-\cos (2x + \pi) + 3 = -\cos \left(2\left(x + \frac{\pi}{2}\right)\right) + 3$. Biên độ là 1, chu kỳ là $\pi$, độ tịnh tiến là $\frac{\pi}{2}$ sang trái, và đường trung bình là $y = 3$. Thực ra $\cos (2x + \pi) = -\cos 2x$, nên hàm số chính là $\cos 2x + 3$.
3. $|x^2 - 4|$ lấy đối xứng cung parabol giữa $-2$ và 2 lên trên, nên nó có các điểm gấp tại $(\pm 2, 0)$ và giá trị 4 tại 0. $|x|^2 - 4 = x^2 - 4$, vì $|x|^2 = x^2$.
4. $2e^{3x - 6} = 2e^{3(x - 2)}$, nên $a = 2$, $b = 3$, $c = 2$ và $d = 0$. Theo @prop:nfo-move, điểm $(1, e)$ đi đến $\left(2 + \frac{1}{3}, 2e\right) = \left(\frac{7}{3}, 2e\right)$.
:::

::: answer chk:nfo-domain-hunt
1. Căn cần $-3 \le x \le 3$, và lôgarit cần $x > 0$. Tập xác định là $0 < x \le 3$.
2. Căn phải dương, vì nó nằm ở mẫu số: $x^2 - x - 6 = (x - 3)(x + 2) > 0$. Tập xác định là $x < -2$ hoặc $x > 3$.
3. $\sin x > 0$ trên $0 < x < \pi$ và trên $2\pi < x < 3\pi$. Hai khoảng này là tập xác định bên trong $0 < x < 4\pi$.
4. Không. Hàm thứ nhất cần $\frac{x}{x - 1} > 0$, tức là $x < 0$ hoặc $x > 1$. Hàm thứ hai cần $x > 0$ và $x > 1$, tức là $x > 1$. Chúng bằng nhau khi $x > 1$, nhưng chỉ hàm thứ nhất xác định khi $x < 0$.
:::

## Bài tập

::: solution exr:nfo-domain-sum
(a) $x \ge 1$ và $x < 5$: tập xác định là $1 \le x < 5$. (b) $x \neq 0$ và $x \ge -4$. (c) $x > 0$, vì $e^x$ xác định ở mọi nơi.
:::

::: solution exr:nfo-parity
(a) Lẻ: một hàm chẵn nhân với một hàm lẻ. (b) Lẻ: tổng của hai hàm lẻ. (c) Chẵn: thay $x$ bởi $-x$ chỉ đổi chỗ hai số hạng. (d) Không chẵn không lẻ: $x \cos x$ lẻ, nhưng số 1 làm hỏng điều đó, vì giá trị tại 1 xấp xỉ $1.54$ còn tại $-1$ xấp xỉ $0.46$. (e) Chẵn: thương của hai hàm lẻ.
:::

::: solution exr:nfo-cancel
$x^2 + x - 6 = (x + 3)(x - 2)$, nên với $x \neq 2$ thương bằng $x + 3$. Đồ thị là đường thẳng $y = x + 3$ với một điểm bị khuyết tại $(2, 5)$.
:::

::: solution exr:nfo-chains
(a) Nhân với 3 rồi cộng 1, sau đó lấy lũy thừa bậc năm. (b) Lấy côsin, rồi lấy lũy thừa của $e$. (c) Bình phương, cộng 1, rồi lấy lôgarit. (d) Trừ 2, lấy căn bậc hai, rồi lấy nghịch đảo.
:::

::: solution exr:nfo-compose-pair
$f(g(x)) = \sqrt{x} + 3$, với tập xác định $x \ge 0$. $g(f(x)) = \sqrt{x + 3}$, với tập xác định $x \ge -3$.
:::

::: solution exr:nfo-shift-read
Ở đây $a = -2$, $b = 1$, $c = 1$ và $d = 4$. Lấy đối xứng qua trục $x$ và co giãn theo phương thẳng đứng với hệ số 2, rồi tịnh tiến sang phải 1 và lên trên 4. Điểm $(0, 0)$ đi đến $(1, 4)$, và $(1, 1)$ đi đến $(2, -2 + 4) = (2, 2)$.
:::

::: solution exr:nfo-damped-cos
Đường bao là $y = \pm e^{-x}$. Đồ thị chạm đường bao trên tại những chỗ $\cos 2x = 1$, tức là tại $x = 0$, $\pi$ và $2\pi$, và chạm đường bao dưới tại những chỗ $\cos 2x = -1$, tức là tại $x = \frac{\pi}{2}$ và $\frac{3\pi}{2}$. Các không điểm của nó nằm tại $x = \frac{\pi}{4} + \frac{k\pi}{2}$. Các dao động nhỏ đi theo hệ số $e^{-\pi} \approx 0.043$ sau mỗi chu kỳ, nên sau dao động đầu tiên sóng khó nhìn thấy.
:::

::: solution exr:nfo-sign-chart
$\frac{x^2 - 1}{x^2 - 4x} = \frac{(x - 1)(x + 1)}{x(x - 4)}$. Các không điểm là $\pm 1$, và các tiệm cận đứng là $x = 0$ và $x = 4$. Đếm số nhân tử âm: dương khi $x < -1$, âm khi $-1 < x < 0$, dương khi $0 < x < 1$, âm khi $1 < x < 4$, dương khi $x > 4$.
:::

::: solution exr:nfo-hole-asymptote
$\frac{(x - 1)(x - 2)}{(x - 1)(x + 1)} = \frac{x - 2}{x + 1}$ với $x \neq 1$. Tại $x = 1$ thương đã rút gọn bằng $-\frac{1}{2}$, nên có một điểm bị khuyết tại $(1, -\frac{1}{2})$. Tại $x = -1$ tử số bằng $-3 \neq 0$, nên $x = -1$ là một tiệm cận đứng.
:::

::: solution exr:nfo-tan-ratio
Cho $0 < x < \frac{\pi}{2}$. Khi đó $\cos x > 0$, và theo @thm:nfo-sinc, $\frac{\tan x}{x} = \frac{\sin x}{x} \cdot \frac{1}{\cos x} > \cos x \cdot \frac{1}{\cos x} = 1$. Hàm số là hàm chẵn, nên điều tương tự đúng với $-\frac{\pi}{2} < x < 0$. Bảng cho $1.0926$, $1.00335$ và $1.0000333$. Khi $x$ tiến gần 0, cả $\frac{\sin x}{x}$ và $\cos x$ đều tiến gần 1, nên $\frac{\tan x}{x}$ tiến gần 1.
:::

::: solution exr:nfo-domain-hard
(a) Căn cần $-2 \le x \le 2$, lôgarit cần $x > -1$, và mẫu số cần $\ln (x + 1) \neq 0$, tức là $x \neq 0$. Tập xác định là $-1 < x \le 2$ với $x \neq 0$. (b) $e^x > 2$ nghĩa là $x > \ln 2$. (c) $x - \lfloor x \rfloor \ge 0$ với mọi $x$, nên tập xác định là cả trục số.
:::

::: solution exr:nfo-riders
Mức trần là 500 nghìn người chơi. Một nửa mức trần đạt được tại $t = 20$, khi số mũ bằng 0. Vào ngày phát hành, $N(0) = \frac{500}{1 + e^{6}} \approx \frac{500}{404.4} \approx 1.24$, khoảng 1240 người chơi.
:::

::: solution exr:nfo-abs-sin
$|\sin x|$ là một dãy các vòm bằng nhau nằm trên trục, và nó tuần hoàn với chu kỳ $\pi$. $\sin |x|$ bằng $\sin x$ khi $x \ge 0$ và bằng ảnh đối xứng của nó khi $x < 0$. Nó có một điểm gấp tại $x = 0$ và không có điểm gấp nào khác, nên nó không tuần hoàn: một phép tịnh tiến của một đồ thị tuần hoàn sẽ lặp lại điểm gấp.
:::

::: solution exr:nfo-compose-parity
Nếu $g$ chẵn thì $f(g(-x)) = f(g(x))$. Nếu $f$ và $g$ lẻ thì $f(g(-x)) = f(-g(x)) = -f(g(x))$. Vậy $e^{-x^2}$ chẵn, vì $-x^2$ chẵn, và $\sin (x^3)$ lẻ, vì $\sin$ và $x^3$ lẻ.
:::

::: hint exr:nfo-wave-fit
Đường trung bình nằm chính giữa 1 và 5, và biên độ bằng một nửa khoảng cách. Hàm sin đạt đỉnh tại $\frac{\pi}{2}$.
:::

::: solution exr:nfo-wave-fit
Biên độ là $a = \frac{5 - 1}{2} = 2$ và đường trung bình là $d = 3$. Chu kỳ $\frac{2\pi}{b} = 4$ cho $b = \frac{\pi}{2}$. Đỉnh của sin nằm tại $b(x - c) = \frac{\pi}{2}$, và ta muốn nó nằm tại $x = 1$: $\frac{\pi}{2}(1 - c) = \frac{\pi}{2}$, nên $c = 0$. Một câu trả lời là $y = 2 \sin \frac{\pi x}{2} + 3$. Mọi $c = 4k$ với $k$ là số nguyên cũng thỏa mãn.
:::

::: hint exr:nfo-cos-ratio
Viết thương thành $\frac{1}{2} \left(\frac{\sin (x/2)}{x/2}\right)^2$.
:::

::: solution exr:nfo-cos-ratio
$\frac{1 - \cos x}{x^2} = \frac{2 \sin^2 (x/2)}{x^2} = \frac{1}{2} \left(\frac{\sin (x/2)}{x/2}\right)^2$. Khi $x$ tiến gần 0 thì $\frac{x}{2}$ cũng vậy. Theo @thm:nfo-sinc, khi đó $\frac{\sin (x/2)}{x/2}$ tiến gần 1, nên thương tiến gần $\frac{1}{2}$.
:::

::: hint exr:nfo-two-roots
Cả hai căn đều cần một điều kiện về $\sin x$. Những số nào thỏa mãn cả hai?
:::

::: solution exr:nfo-two-roots
Căn thứ nhất cần $\sin x \ge 0$ và căn thứ hai cần $\sin x \le 0$. Cả hai chỉ đúng ở những chỗ $\sin x = 0$, tức là tại $x = k\pi$ với $k$ là số nguyên. Ở đó giá trị bằng 0. Vậy đồ thị là một dãy các điểm rời rạc $(k\pi, 0)$, không có gì ở giữa chúng.
:::

::: hint exr:nfo-x-plus-sin
Lấy $a > b$ và $t = \frac{a - b}{2}$. Chứng minh rằng $|\sin t| < t$ với mọi $t > 0$.
:::

::: solution exr:nfo-x-plus-sin
Cho $a > b$ và $t = \frac{a - b}{2} > 0$. Khi đó
$$ (a + \sin a) - (b + \sin b) = 2t + 2 \cos \frac{a + b}{2} \sin t. $$
Trước hết, $|\sin t| < t$: với $0 < t < \frac{\pi}{2}$ đây là @thm:nfo-sinc, và với $t \ge \frac{\pi}{2}$ ta có $|\sin t| \le 1 < \frac{\pi}{2} \le t$. Vậy số hạng thứ hai có độ lớn không vượt quá $2|\sin t| < 2t$, và hiệu là số dương. Vậy $a + \sin a > b + \sin b$ mỗi khi $a > b$.
:::
