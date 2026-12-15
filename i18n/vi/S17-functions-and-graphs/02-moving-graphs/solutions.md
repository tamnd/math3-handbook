---
title: "Lời giải"
source: content/S17-functions-and-graphs/02-moving-graphs/solutions.md
source_hash: "a458a424"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tr-up-down
1. Điểm $(2, -5)$, nằm dưới $(2, -1)$ bốn đơn vị.
2. Nó là đồ thị của $y = \sqrt x$ được dịch lên trên 2 đơn vị. Tập xác định là $[0, \infty)$ và tập giá trị là $[2, \infty)$.
3. Tập giá trị là $[0 - 3, 3 - 3] = [-3, 0]$. Một nghiệm của $f(x) - 3$ là một nghiệm của phương trình $f(x) = 3$. Hàm số $f$ chỉ nhận giá trị 3 tại điểm cao nhất của nó, $x = -1$. Vậy có một nghiệm, $x = -1$.
4. $x^2 + 6x + k = (x + 3)^2 + k - 9$. Đỉnh là $(-3, k - 9)$, và parabol quay lên trên. Nó không gặp trục $x$ khi và chỉ khi đỉnh nằm phía trên trục: $k - 9 > 0$, tức là $k > 9$.
:::

::: answer chk:tr-left-right
1. Với $f(x + 3)$, điểm di chuyển sang trái 3 đơn vị, tới $(2, 2)$. Với $f(x - 1) + 4$, nó di chuyển sang phải 1 đơn vị và lên trên 4 đơn vị, tới $(6, 6)$.
2. Nó là $y = x^2$ được dịch sang trái 1 đơn vị và xuống dưới 5 đơn vị. Đỉnh là $(-1, -5)$ và tập giá trị là $[-5, \infty)$.
3. $g$ nhận $x$ khi $0 \le x - 2 \le 4$, nên tập xác định của nó là $[2, 6]$. $u$ nhận $x$ khi $0 \le x + 5 \le 4$, nên tập xác định của nó là $[-5, -1]$.
4. $y = \sqrt{x - 3} - 1$, với tập xác định $[3, \infty)$.
:::

::: answer chk:tr-stretch
1. $(4, -6)$ trên $y = 3f(x)$, và $(1, -2)$ trên $y = f(4x)$, vì $4 \cdot 1 = 4$.
2. Với $\frac12 f(x)$: tập xác định là $[-2, 6]$ và tập giá trị là $\left[\frac12, \frac52\right]$. Với $f(2x)$: đầu vào được chấp nhận khi $-2 \le 2x \le 6$, nên tập xác định là $[-1, 3]$; tập giá trị vẫn là $[1, 5]$.
3. $\left(\frac x3\right)^2 = \frac{x^2}{3^2} = \frac19 x^2$. Vậy đồ thị của $y = \frac19 x^2$ là parabol $y = x^2$ được kéo giãn tới gấp ba bề rộng, và cũng là chính parabol đó được co lại còn $\frac19$ chiều cao.
4. Có. Với $x \ge 0$, $\sqrt{9x} = \sqrt9 \cdot \sqrt x = 3\sqrt x$. Đó là phép co giãn theo phương thẳng đứng với hệ số 3. Nó cũng là phép co theo phương ngang với hệ số $\frac19$.
:::

::: answer chk:tr-reflect
1. $(2, -5)$, $(-2, 5)$ và $(-2, -5)$.
2. Đầu vào được chấp nhận khi $-x \ge 0$, nên tập xác định là $(-\infty, 0]$. Các giá trị $\sqrt{-x}$ lấp đầy $[0, \infty)$, nên tập giá trị là $(-\infty, 0]$. Đồ thị là đồ thị của $\sqrt x$ sau cả hai phép đối xứng, tức là sau một phép quay nửa vòng quanh gốc tọa độ.
3. $f(-x) = x^2 + 4x = (x + 2)^2 - 4$, với đỉnh $(-2, -4)$. $-f(x) = -x^2 + 4x = -(x - 2)^2 + 4$, với đỉnh $(2, 4)$. Đỉnh của $f$ là $(2, -4)$, và hai câu trả lời là các ảnh của nó qua hai trục.
4. Đầu vào $x$ được chấp nhận khi $1 \le -x \le 4$, tức là $-4 \le x \le -1$. Tập xác định là $[-4, -1]$.
:::

::: answer chk:tr-combine
1. Với $3f(x - 1) - 2$: $(2 + 1, 3 \cdot 4 - 2) = (3, 10)$. Với $-f(2x) + 1$: $b = 2$, $a = -1$, nên $\left(\frac22, -4 + 1\right) = (1, -3)$.
2. Dịch $y = x^2$ sang phải 4 đơn vị, co nó lại còn một nửa chiều cao, và dịch nó xuống dưới 1 đơn vị. Đỉnh là $(4, -1)$ và tập giá trị là $[-1, \infty)$.
3. $3x + 6 = 3(x + 2) = 3(x - (-2))$, nên $h = -2$. Tập xác định là tập các số thỏa mãn $3x + 6 \ge 0$, tức là $[-2, \infty)$.
4. Phép tịnh tiến cho $(x + 2)^2$. Phép đối xứng thay $x$ bởi $-x$ và cho $(-x + 2)^2 = (x - 2)^2$. Theo thứ tự ngược lại, phép đối xứng cho $(-x)^2 = x^2$ và phép tịnh tiến cho $(x + 2)^2$. Hai kết quả khác nhau.
:::

## Bài tập

::: solution exr:tr-points
(a) $(3, 3)$ (b) $(7, -2)$ (c) $(2, -5)$ (d) $(3, -4)$ (e) $(1, -2)$ (f) $(3, 2)$ (g) $(-3, -2)$
:::

::: solution exr:tr-describe
(a) Xuống dưới 7 đơn vị. (b) Sang phải 5 đơn vị. (c) Sang trái 2 đơn vị và lên trên 1 đơn vị. (d) Một phép co giãn theo phương thẳng đứng với hệ số 3. (e) Phép đối xứng qua trục $x$, rồi lên trên 4 đơn vị.
:::

::: solution exr:tr-formula
(a) $y = \sqrt x + 4$ (b) $y = \sqrt{x + 3}$ (c) $y = -\sqrt x$ (d) $y = \sqrt{-x}$ (e) $y = 2\sqrt x$
:::

::: solution exr:tr-shape-table
(a) $(-3, 0)$, $(-1, 2)$, $(1, -1)$, $(3, 1)$. Tập xác định là $[-3, 3]$ và tập giá trị là $[-1, 2]$.

(b) $(-6, 1)$, $(-4, 3)$, $(-2, 0)$, $(0, 2)$. Tập xác định là $[-6, 0]$ và tập giá trị là $[0, 3]$.

(c) $(-3, 3)$, $(-1, 9)$, $(1, 0)$, $(3, 6)$. Tập xác định là $[-3, 3]$ và tập giá trị là $[0, 9]$.

(d) $(3, 1)$, $(1, 3)$, $(-1, 0)$, $(-3, 2)$. Tập xác định là $[-3, 3]$ và tập giá trị là $[0, 3]$.
:::

::: solution exr:tr-domain-range
(a) Tập xác định là $[-2, 4]$ và tập giá trị là $[1, 5]$.

(b) Tập xác định là $[1, 7]$ và tập giá trị là $[-1, 3]$.

(c) Tập xác định là $[-2, 4]$ và tập giá trị là $[-3, 1]$.

(d) Đầu vào được chấp nhận khi $-2 \le \frac x2 \le 4$, nên tập xác định là $[-4, 8]$. Tập giá trị là $[-1, 3]$.

(e) Tập xác định là $[-2, 4]$. Các giá trị $2y - 1$ với $-1 \le y \le 3$ lấp đầy $[-3, 5]$, nên tập giá trị là $[-3, 5]$.
:::

::: solution exr:tr-match
(i) C (ii) B (iii) D (iv) A
:::

::: solution exr:tr-vertex
(a) Sang phải 1 đơn vị, một phép co giãn theo phương thẳng đứng với hệ số 2, xuống dưới 8 đơn vị. Đỉnh là $(1, -8)$ và tập giá trị là $[-8, \infty)$.

(b) Sang trái 3 đơn vị, phép đối xứng qua trục $x$, lên trên 2 đơn vị. Đỉnh là $(-3, 2)$ và tập giá trị là $(-\infty, 2]$.

(c) Sang phải 4 đơn vị, một phép co theo phương thẳng đứng với hệ số $\frac12$. Đỉnh là $(4, 0)$ và tập giá trị là $[0, \infty)$.

(d) $x^2 - 6x + 5 = (x - 3)^2 - 4$. Vậy sang phải 3 đơn vị và xuống dưới 4 đơn vị. Đỉnh là $(3, -4)$ và tập giá trị là $[-4, \infty)$.
:::

::: solution exr:tr-sqrt-family
(a) Sang phải 1 đơn vị và lên trên 2 đơn vị. Điểm đầu là $(1, 2)$. Tập xác định là $[1, \infty)$ và tập giá trị là $[2, \infty)$.

(b) Sang trái 4 đơn vị, rồi phép đối xứng qua trục $x$. Điểm đầu là $(-4, 0)$. Tập xác định là $[-4, \infty)$ và tập giá trị là $(-\infty, 0]$.

(c) Phép đối xứng qua trục $y$, rồi lên trên 1 đơn vị. Điểm đầu là $(0, 1)$. Tập xác định là $(-\infty, 0]$ và tập giá trị là $[1, \infty)$.

(d) Sang phải 3 đơn vị, rồi một phép co giãn theo phương thẳng đứng với hệ số 2. Điểm đầu là $(3, 0)$. Tập xác định là $[3, \infty)$ và tập giá trị là $[0, \infty)$.
:::

::: solution exr:tr-reciprocal
(a) $2x + 1 = 2(x - 1) + 3$, nên $\frac{2x + 1}{x - 1} = 2 + \frac{3}{x - 1}$. Do đó $k = 2$ và $a = 3$.

(b) Đồ thị của $\frac1x$ được co giãn theo phương thẳng đứng với hệ số 3, dịch sang phải 1 đơn vị và dịch lên trên 2 đơn vị.

(c) Tập xác định là mọi $x \ne 1$. Hàm số $\frac1x$ nhận mọi giá trị trừ 0, vì $\frac1x = y$ có nghiệm $x = \frac1y$ với $y \ne 0$. Vậy $\frac{3}{x - 1}$ nhận mọi giá trị trừ 0, và $2 + \frac{3}{x - 1}$ nhận mọi giá trị trừ 2. Tập giá trị là $(-\infty, 2) \cup (2, \infty)$.
:::

::: solution exr:tr-find-formula
$g(x) = f(x - 3) + 1 = (x - 3)^2 - 2(x - 3) + 1 = x^2 - 6x + 9 - 2x + 6 + 1 = x^2 - 8x + 16 = (x - 4)^2$. Kiểm tra: $f(x) = (x - 1)^2 - 1$ có đỉnh $(1, -1)$. Các phép biến đổi đưa đỉnh này tới $(4, 0)$, là đỉnh của $(x - 4)^2$.
:::

::: solution exr:tr-line
(a) Phép tịnh tiến sang phải cho $y = 2(x - 3) + 1 = 2x - 5$. Phép tịnh tiến xuống dưới cho $y = 2x + 1 - 6 = 2x - 5$. Hai đường thẳng là một.

(b) Phép tịnh tiến sang phải cho $y = m(x - h) + c = mx + c - mh$. Đây là $y = mx + c$ được dịch xuống dưới $mh$ đơn vị.
:::

::: solution exr:tr-roots
(a) $f(x - 3) = 0$ khi và chỉ khi $x - 3$ bằng $-2$, $1$ hoặc $5$, nên $x$ bằng $1$, $4$ hoặc $8$.

(b) $2x$ bằng $-2$, $1$ hoặc $5$, nên $x$ bằng $-1$, $\frac12$ hoặc $\frac52$.

(c) $-x$ bằng $-2$, $1$ hoặc $5$, nên $x$ bằng $2$, $-1$ hoặc $-5$.

(d) $4f(x) = 0$ khi và chỉ khi $f(x) = 0$, nên các nghiệm là $-2$, $1$ và $5$.

(e) $\frac x3$ bằng $-2$, $1$ hoặc $5$, nên $x$ bằng $-6$, $3$ hoặc $15$.
:::

::: solution exr:tr-balls
(a) Độ cao là $h(t) + 15 = 20t - 5t^2 + 15$. Nó bằng 0 khi $t^2 - 4t - 3 = 0$, nên $t = 2 + \sqrt7 \approx 4.65$ giây. Nghiệm còn lại $2 - \sqrt7$ là số âm.

(b) Độ cao là $h(t - 1) = 20(t - 1) - 5(t - 1)^2$ với $1 \le t \le 5$. Các độ cao bằng nhau khi
$$ 20t - 5t^2 = 20t - 20 - 5t^2 + 10t - 5, $$
tức là $0 = 10t - 25$, nên $t = 2.5$ giây. Khi đó cả hai quả bóng ở độ cao $h(2.5) = 50 - 31.25 = 18.75$ m. Quả bóng thứ nhất đang rơi xuống, và quả bóng thứ ba đang bay lên.
:::

::: solution exr:tr-order-inside
(a) Phép co giãn cho $\sqrt{\frac x3}$. Phép tịnh tiến thay $x$ bởi $x + 2$ và cho $\sqrt{\frac{x + 2}{3}}$, với tập xác định $[-2, \infty)$.

(b) Phép tịnh tiến cho $\sqrt{x + 2}$. Phép co giãn thay $x$ bởi $\frac x3$ và cho $\sqrt{\frac x3 + 2}$, với tập xác định $[-6, \infty)$. Hai đồ thị khác nhau: các điểm đầu của chúng là $(-2, 0)$ và $(-6, 0)$.
:::

::: hint exr:tr-cubic
Đặt $x = u + 2$. Khi đó $x^3 - 6x^2 + 9x - 4 = u^3 - 3u - 2$. Vậy $y = (x - 2)^3 - 3(x - 2) - 2$: đồ thị của $y = x^3 - 3x$ được dịch sang phải 2 đơn vị và xuống dưới 2 đơn vị. Để tìm ra số 2, hãy chọn phép tịnh tiến làm mất số hạng chứa $u^2$.
:::

::: hint exr:tr-zigzag
(a) Cho $f(x)$ là khoảng cách từ $x$ tới số nguyên chẵn gần nhất. Đồ thị là một đường răng cưa đi qua $(0, 0)$, $(1, 1)$, $(2, 0)$, $(3, 1)$, và cứ thế tiếp tục. Hai số $x$ và $x - 2$ có cùng khoảng cách tới số nguyên chẵn gần nhất. (b) Phương trình $f(y - 2) = f(y)$ với $y = x + 2$ cho $f(x + 2) = f(x)$. Quy nạp theo $n \ge 0$ cho $f(x + 2n) = f(x)$. Với $n = -k$ và $k > 0$, áp dụng điều này cho số $x - 2k$: $f(x) = f\big((x - 2k) + 2k\big) = f(x - 2k)$.
:::

::: hint exr:tr-lines-two-ways
Các phép biến đổi theo phương thẳng đứng: co giãn $y = x$ với hệ số $m$ (kèm một phép đối xứng khi $m < 0$) và dịch nó lên trên $c$ đơn vị. Các phép biến đổi theo phương ngang: $mx + c = m\left(x + \frac cm\right)$, nên dùng $b = m$ và $h = -\frac cm$ trong @thm:tr-combined.
:::

::: hint exr:tr-hyperbola
(a) $\frac{1}{bx} = \frac1b \cdot \frac1x$. (b) Điểm $\left(p, \frac1p\right)$ đi tới $\left(2p, \frac{1}{2p}\right)$, là một điểm nằm trên đồ thị. Mọi điểm $\left(c, \frac1c\right)$ đến từ $\left(\frac c2, \frac2c\right)$.
:::

::: hint exr:tr-reverse
Đồng nhất $\frac pb + h = 3p - 6$ và $aq + k = -2q + 1$: $b = \frac13$, $h = -6$, $a = -2$, $k = 1$. Vậy $g(x) = -2f\left(\frac{x + 6}{3}\right) + 1$. Tập xác định là tập các số $3p - 6$ với $0 \le p \le 2$, tức là $[-6, 0]$.
:::

::: hint exr:tr-merton
(a) Trung điểm của $(p, q)$ và $(2m - p, 2c - q)$ là $(m, c)$. Trong @thm:tr-combined, lấy $a = -1$, $b = -1$, $h = 2m$ và $k = 2c$. (b) $2c - v(T - t) = 2u + rT - u - rT + rt = u + rt$. (c) Trên $[0, m]$, đồ thị nằm dưới đường thẳng $y = c$, và trên $[m, T]$, đồ thị nằm trên đường thẳng đó. Phép quay nửa vòng biến phần thiếu dưới $y = c$ ở bên trái thành phần nằm trên $y = c$ ở bên phải. Vậy diện tích bằng diện tích của hình chữ nhật có chiều rộng $T$ và chiều cao $c$. (d) Vận tốc tại thời điểm 5 giây là 5 m mỗi giây, nên quãng đường là $10 \cdot 5 = 50$ m.
:::
