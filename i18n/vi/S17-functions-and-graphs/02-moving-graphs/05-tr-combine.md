---
title: "Kết hợp nhiều phép biến đổi"
source: content/S17-functions-and-graphs/02-moving-graphs/05-tr-combine.md
source_hash: "722738b2"
translator: agent
reviewed_by: ""
---

Đồ thị của $y = -2(x + 1)^2 + 3$ là một parabol. Ta có thể tìm đỉnh của nó bằng cách của S15, nhưng ta cũng có thể nhìn thấy toàn bộ đồ thị cùng một lúc. Nó là parabol $y = x^2$ sau bốn phép biến đổi: một phép tịnh tiến, một phép co giãn, một phép đối xứng và một phép tịnh tiến thứ hai. Trong mục này, ta chứng minh một định lí bao quát mọi cách kết hợp như vậy, và ta học thứ tự của các phép biến đổi.

## Một định lí cho mọi phép biến đổi

Mọi phép biến đổi của chương này thay đổi một điểm $(p, q)$ theo một quy tắc có dạng $x \mapsto$ (số) $\cdot\, x +$ (số) trên mỗi tọa độ. Định lí tiếp theo gộp chúng lại với nhau.

::: theorem thm:tr-combined (Kết hợp các phép biến đổi)
Cho $f$ là một hàm số, cho $a \ne 0$, $b \ne 0$, $h$ và $k$ là các số, và đặt
$$ g(x) = a f\big(b(x - h)\big) + k $$
với mọi $x$ mà $b(x - h)$ thuộc tập xác định của $f$. Khi đó một điểm $(p, q)$ nằm trên đồ thị của $f$ khi và chỉ khi điểm
$$ \left(\frac{p}{b} + h, \ aq + k\right) $$
nằm trên đồ thị của $g$.
:::

::: proof
Lấy $(p, q)$ trên đồ thị của $f$, nên $p$ thuộc tập xác định của $f$ và $q = f(p)$. Đặt $x = \frac{p}{b} + h$. Khi đó $b(x - h) = b \cdot \frac{p}{b} = p$, là một số thuộc tập xác định của $f$. Vậy $x$ thuộc tập xác định của $g$, và $g(x) = a f(p) + k = aq + k$.

Bây giờ lấy $(c, r)$ trên đồ thị của $g$. Đặt $p = b(c - h)$. Khi đó $p$ thuộc tập xác định của $f$. Đặt $q = f(p)$. Khi đó $r = g(c) = a f(p) + k = aq + k$, và $\frac{p}{b} + h = (c - h) + h = c$. Vậy $(c, r)$ là điểm $\left(\frac{p}{b} + h, aq + k\right)$ với một điểm $(p, q)$ nào đó của đồ thị của $f$.
:::

Các định lí trước là các trường hợp đặc biệt. Phép tịnh tiến theo phương thẳng đứng ứng với $a = b = 1$ và $h = 0$. Phép tịnh tiến theo phương ngang ứng với $a = b = 1$ và $k = 0$. Các phép co giãn ứng với $h = k = 0$, và các phép đối xứng ứng với $a = -1$ hoặc $b = -1$.

## Thứ tự của các phép biến đổi

Định lí cũng cho ta thứ tự. Hoành độ mới $\frac{p}{b} + h$ nhận được từ $p$ qua hai bước: trước hết chia cho $b$, rồi cộng $h$. Tung độ mới $aq + k$ nhận được từ $q$ qua hai bước: trước hết nhân với $a$, rồi cộng $k$. Vậy theo mỗi phương, phép co giãn, cùng với phép đối xứng của nó khi hệ số âm, được thực hiện trước phép tịnh tiến. Các phép biến đổi theo phương ngang và các phép biến đổi theo phương thẳng đứng tác động lên những tọa độ khác nhau, nên chúng không ảnh hưởng tới nhau.

::: example ex:tr-parabola-steps
Vẽ $y = -2(x + 1)^2 + 3$. Ở đây $f(x) = x^2$, $a = -2$, $b = 1$, $h = -1$ và $k = 3$. Điểm $(p, q)$ đi tới $(p - 1, -2q + 3)$. @fig:tr-steps cho thấy các bước.

(a) Dịch parabol sang trái 1 đơn vị: $y = (x + 1)^2$. Đỉnh đi tới $(-1, 0)$.

(b) Kéo giãn nó tới gấp đôi chiều cao: $y = 2(x + 1)^2$.

(c) Lấy đối xứng nó qua trục $x$: $y = -2(x + 1)^2$.

(d) Dịch nó lên trên 3 đơn vị: $y = -2(x + 1)^2 + 3$. Đỉnh là $(-1, 3)$.

Các điểm $(0, 0)$, $(1, 1)$ và $(-1, 1)$ đi tới $(-1, 3)$, $(0, 1)$ và $(-2, 1)$. Parabol quay xuống dưới, và tập giá trị của nó là $(-\infty, 3]$.
:::

::: figure fig:tr-steps {fig=s17-tr-steps width=1}
Từ $y = x^2$ tới $y = -2(x + 1)^2 + 3$ qua bốn bước. Trong mỗi hình, đường cong nét đứt là kết quả của bước đó. (a) Sang trái 1 đơn vị. (b) Kéo giãn với hệ số 2. (c) Đối xứng qua trục $x$. (d) Lên trên 3 đơn vị.
:::

## Đầu vào phải có dạng b(x - h)

Để đọc ra $h$ từ một công thức, hãy viết đầu vào của $f$ dưới dạng $b(x - h)$. Hãy đặt hệ số $b$ ra ngoài trước.

::: example ex:tr-root-steps
Vẽ $y = \sqrt{4 - 2x}$, và tìm tập xác định của nó. Viết $4 - 2x = -2(x - 2)$. Vậy $f(x) = \sqrt x$, $a = 1$, $b = -2$, $h = 2$ và $k = 0$. Điểm $(p, q)$ đi tới $\left(-\frac{p}{2} + 2, q\right)$. @fig:tr-root cho thấy các bước.

(a) Co đồ thị của $\sqrt x$ lại còn một nửa bề rộng: $y = \sqrt{2x}$.

(b) Lấy đối xứng nó qua trục $y$: $y = \sqrt{-2x}$.

(c) Dịch nó sang phải 2 đơn vị: $y = \sqrt{-2(x - 2)} = \sqrt{4 - 2x}$.

Điểm đầu $(0, 0)$ đi tới $(2, 0)$. Điểm $(4, 2)$ đi tới $(0, 2)$, và đúng là $\sqrt{4 - 0} = 2$. Tập xác định của $\sqrt x$ là $p \ge 0$, nên tập xác định của $g$ là tập các số $2 - \frac{p}{2}$ với $p \ge 0$, tức là $(-\infty, 2]$. Điều này phù hợp với điều kiện $4 - 2x \ge 0$. Tập giá trị là $[0, \infty)$.
:::

::: figure fig:tr-root {fig=s17-tr-root width=1}
Từ $y = \sqrt x$ tới $y = \sqrt{4 - 2x}$ qua ba bước. Trong mỗi hình, đường cong nét đứt là kết quả của bước đó. (a) Co lại còn một nửa bề rộng. (b) Đối xứng qua trục $y$. (c) Sang phải 2 đơn vị. Điểm đầu di chuyển từ $(0, 0)$ tới $(2, 0)$.
:::

::: pitfall pit:tr-factor-first (Đặt hệ số ra ngoài trước)
Đồ thị của $f(2x - 6)$ không phải là đồ thị của $f(2x)$ được dịch sang phải 6 đơn vị. Viết $2x - 6 = 2(x - 3)$. Vậy $h = 3$, và đồ thị là đồ thị của $f(2x)$ được dịch sang phải 3 đơn vị. Với $f(x) = x^2$, đỉnh của $(2x - 6)^2$ ở tại $x = 3$, nơi $2x - 6 = 0$.
:::

::: pitfall pit:tr-order (Các phép biến đổi đầu vào theo sai thứ tự)
Các phép biến đổi đầu vào không phải lúc nào cũng cho cùng một kết quả khi thực hiện theo thứ tự khác. Lấy đối xứng đồ thị của $\sqrt x$ qua trục $y$, rồi dịch nó sang phải 2 đơn vị. Phép đối xứng thay $x$ bởi $-x$ và cho $\sqrt{-x}$. Phép tịnh tiến thay $x$ bởi $x - 2$ và cho $\sqrt{-(x - 2)} = \sqrt{2 - x}$, với tập xác định $(-\infty, 2]$. Theo thứ tự ngược lại, ta được $\sqrt{x - 2}$, rồi $\sqrt{-x - 2}$, với tập xác định $(-\infty, -2]$. Mỗi phép biến đổi thay $x$ trong công thức hiện tại, và nó không thay đổi các phần khác.
:::

## Mọi parabol là một parabol

Định lí cho thấy mọi parabol có cùng một hình dạng, ở những tỉ lệ khác nhau.

::: proposition prop:tr-all-parabolas (Một hình dạng cho mọi parabol)
Cho $a \ne 0$. Đồ thị của $y = ax^2 + bx + c$ là ảnh của đồ thị của $y = x^2$ qua một phép co giãn theo phương thẳng đứng với hệ số $|a|$, một phép đối xứng qua trục $x$ khi $a < 0$, và hai phép tịnh tiến.
:::

::: proof
Theo phương pháp hoàn thành bình phương của S15, $ax^2 + bx + c = a(x - h)^2 + k$ với $h = -\frac{b}{2a}$ và $k = c - \frac{b^2}{4a}$. Áp dụng @thm:tr-combined với $f(x) = x^2$, hệ số $a$, hệ số 1 ở đầu vào, và các phép tịnh tiến $h$ và $k$. Một hệ số $a < 0$ là phép co giãn với hệ số $|a|$ cùng với phép đối xứng qua trục $x$.
:::

::: example ex:tr-fraction-moved
Trong @ex:dom-range-fraction, ta đã thấy rằng $\frac{x + 1}{x - 2}$ không bao giờ nhận giá trị 1. Bây giờ ta thấy vì sao. Viết $x + 1 = (x - 2) + 3$. Khi đó
$$ \frac{x + 1}{x - 2} = 1 + \frac{3}{x - 2}. $$
Đây là $a f(x - h) + k$ với $f(x) = \frac1x$, $a = 3$, $h = 2$ và $k = 1$. Hàm số $\frac1x$ không bao giờ nhận giá trị 0, nên $\frac{3}{x - 2}$ không bao giờ nhận giá trị 0, và tổng không bao giờ nhận giá trị 1. Đồ thị là đồ thị của $\frac1x$ được kéo giãn tới gấp ba chiều cao, dịch sang phải 2 đơn vị và dịch lên trên 1 đơn vị.
:::

::: check chk:tr-combine
1. Điểm $(2, 4)$ nằm trên đồ thị của $f$. Điểm nào nằm trên đồ thị của $y = 3f(x - 1) - 2$, và điểm nào nằm trên đồ thị của $y = -f(2x) + 1$?
2. Mô tả đồ thị của $y = \frac12 (x - 4)^2 - 1$ bằng các phép biến đổi đồ thị của $y = x^2$. Cho biết đỉnh và tập giá trị.
3. Tìm $h$ cho đồ thị của $y = \sqrt{3x + 6}$, được viết dưới dạng $\sqrt{3(x - h)}$. Tìm tập xác định.
4. Đồ thị của $y = x^2$ được dịch sang trái 2 đơn vị, rồi được lấy đối xứng qua trục $y$. Viết công thức. Nó có giống công thức theo thứ tự ngược lại không?
:::
