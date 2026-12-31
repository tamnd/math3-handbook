---
title: "Tịnh tiến, co giãn và gập"
source: content/S24-precalculus/02-new-from-old/04-nfo-transformations.md
source_hash: "993fe7e9"
translator: agent
reviewed_by: ""
---

Một phép [[vertical-shift|tịnh tiến]] hay một phép [[vertical-stretch|co giãn]] đồ thị là phép hợp với một hàm số bậc nhất. S17 xét từng phép biến đổi một. Mục này gộp chúng thành một quy tắc, rồi lấy hợp với hàm giá trị tuyệt đối.

## Một quy tắc cho bốn phép biến đổi

Cho $a$, $b$, $c$ và $d$ là các số với $a \neq 0$ và $b \neq 0$, và đặt
$$ g(x) = a f(b(x - c)) + d. $$
Phần bên trong $b(x - c)$ là một hàm số bậc nhất của $x$, và phần bên ngoài $a u + d$ là một hàm số bậc nhất của giá trị $u = f(\cdot)$. Vậy $g$ là một chuỗi ba hàm số: bậc nhất, rồi $f$, rồi bậc nhất.

::: proposition prop:nfo-move (Mỗi điểm đi đến đâu)
Nếu $(u, v)$ là một điểm của đồ thị $f$ thì $\left(c + \frac{u}{b},\ a v + d\right)$ là một điểm của đồ thị $g$. Mỗi điểm của đồ thị $g$ đều đến từ đúng một điểm của đồ thị $f$ theo cách này.
:::

::: proof
Đặt $v = f(u)$ và $x = c + \frac{u}{b}$. Khi đó $b(x - c) = u$, nên $g(x) = a f(u) + d = a v + d$. Ngược lại, cho $(x, y)$ là một điểm của đồ thị $g$, và đặt $u = b(x - c)$. Khi đó $x = c + \frac{u}{b}$ và $y = a f(u) + d$, nên $(x, y)$ đến từ điểm $(u, f(u))$.
:::

Hãy đọc quy tắc thành hai nửa. Theo phương ngang, $u \mapsto c + \frac{u}{b}$ trước hết co giãn theo hệ số $\frac{1}{b}$ rồi tịnh tiến một đoạn $c$. Theo phương thẳng đứng, $v \mapsto a v + d$ trước hết co giãn theo hệ số $a$ rồi tịnh tiến một đoạn $d$. Một số $b$ âm lấy đối xứng đồ thị qua trục $y$, và một số $a$ âm lấy đối xứng nó qua trục $x$.

::: example ex:nfo-population (Số hành khách có mức trần)
Một thị trấn mở một tuyến xe buýt mới. Số hành khách mỗi ngày, $t$ tuần sau khi mở tuyến, được mô hình hóa bởi
$$ R(t) = \frac{3000}{1 + e^{-0.5(t - 10)}}. $$
Đây là $a L(b(t - c))$ với hàm logistic $L(x) = \frac{1}{1 + e^{-x}}$, $a = 3000$, $b = 0.5$, $c = 10$ và $d = 0$. Điểm $(0, \frac{1}{2})$ của $L$ đi đến $(10, 1500)$: sau 10 tuần, tuyến xe có một nửa số hành khách cuối cùng của nó. Phép co giãn theo phương ngang với hệ số $\frac{1}{b} = 2$ làm sự tăng trưởng chậm đi hai lần, và phép co giãn theo phương thẳng đứng đưa mức trần từ 1 lên 3000. @fig:nfo-transform vẽ hai đồ thị.
:::

::: figure fig:nfo-transform {fig=s24-nfo-transform width=0.95}
Bên trái: hàm logistic $y = \frac{1}{1 + e^{-x}}$, với điểm chính giữa $(0, \frac{1}{2})$ và mức trần $y = 1$. Bên phải: mô hình $R(t) = \frac{3000}{1 + e^{-0.5(t - 10)}}$, với điểm chính giữa được dời đến $(10, 1500)$ và mức trần đến $R = 3000$.
:::

::: example ex:nfo-wave (Một sóng)
Đồ thị của $y = 2 \sin \left(3\left(x - \frac{\pi}{6}\right)\right) + 1$ là sóng sin với $a = 2$, $b = 3$, $c = \frac{\pi}{6}$ và $d = 1$. [[amplitude|Biên độ]] của nó là 2, chu kỳ là $\frac{2\pi}{3}$, nó bị tịnh tiến sang phải $\frac{\pi}{6}$, và [[midline|đường trung bình]] của nó là $y = 1$. Không điểm $(0, 0)$ của $\sin$ đi đến $(\frac{\pi}{6}, 1)$, và đỉnh $(\frac{\pi}{2}, 1)$ đi đến $(\frac{\pi}{6} + \frac{\pi}{6}, 3) = (\frac{\pi}{3}, 3)$.
:::

::: pitfall pit:nfo-factor-shift (Đặt $b$ ra ngoài trước khi đọc phép tịnh tiến)
Đồ thị của $y = \sin (2x - \pi)$ bị tịnh tiến một đoạn $\frac{\pi}{2}$, không phải $\pi$. Hãy viết $2x - \pi = 2\left(x - \frac{\pi}{2}\right)$ trước, rồi đọc ra $c = \frac{\pi}{2}$. Tương tự, $f(2x - 6) = f(2(x - 3))$ bị tịnh tiến một đoạn 3.
:::

## Gập bằng giá trị tuyệt đối

[[absolute-value-function|Hàm giá trị tuyệt đối]] có thể đặt bên ngoài hoặc bên trong một hàm số, và hai vị trí cho các đồ thị khác nhau.

1. $y = |f(x)|$. Ở những chỗ $f(x) \ge 0$ không có gì thay đổi, còn ở những chỗ $f(x) < 0$ giá trị đổi dấu. Vậy các phần của đồ thị nằm dưới trục $x$ được lấy đối xứng lên trên.
2. $y = f(|x|)$. Với $x \ge 0$ đây là $f(x)$. Với $x < 0$ nó là $f(-x)$, giá trị tại điểm đối xứng. Vậy nửa bên phải của đồ thị $f$ được giữ lại, và ảnh đối xứng của nó qua trục $y$ thay thế nửa bên trái.

::: proposition prop:nfo-fold (Hai cách gập)
Với mọi hàm số $f$, hàm số $f(|x|)$ là hàm chẵn, và $|f(x)| \ge 0$ với mọi $x$ thuộc tập xác định của $f$.
:::

::: proof
$f(|-x|) = f(|x|)$, vì $|-x| = |x|$. Và một giá trị tuyệt đối không bao giờ âm.
:::

::: example ex:nfo-abs-log (Hai cách gập lôgarit)
Lôgarit âm trên $0 < x < 1$. Vì vậy $|\ln x|$ lấy đối xứng phần đó lên trên: đồ thị của nó đi xuống từ các giá trị lớn đến 0 tại $x = 1$, rồi đi theo $\ln x$. Mặt khác, $\ln |x|$ xác định với mọi $x \neq 0$, và đồ thị của nó gồm đồ thị của $\ln x$ cùng với ảnh đối xứng của nó ở bên trái. @fig:nfo-abs-log vẽ cả hai. Lưu ý rằng các cách gập làm thay đổi tập xác định: $|\ln x|$ cần $x > 0$, nhưng $\ln |x|$ chỉ cần $x \neq 0$.
:::

::: figure fig:nfo-abs-log {fig=s24-nfo-abs-log width=0.95}
Bên trái: $y = |\ln x|$ lấy đối xứng phần của $y = \ln x$ (nét đứt) nằm dưới trục, và có một điểm gấp tại $(1, 0)$. Bên phải: $y = \ln |x|$ xác định với $x \neq 0$, và nửa bên trái của nó là ảnh đối xứng của nửa bên phải.
:::

::: check chk:nfo-transformations
1. Mô tả cách đồ thị của $y = 3 (x + 1)^2 - 4$ nhận được từ $y = x^2$. Đỉnh đi đến đâu?
2. Tìm biên độ, chu kỳ, độ tịnh tiến và đường trung bình của $y = -\cos (2x + \pi) + 3$.
3. Phác họa $y = |x^2 - 4|$ và $y = |x|^2 - 4$. Hàm nào bằng $x^2 - 4$?
4. Điểm $(1, e)$ của đồ thị $e^x$ đi đến đâu trên đồ thị của $2e^{3x - 6}$?
:::
