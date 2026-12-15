---
title: "Hàm số chẵn"
source: content/S17-functions-and-graphs/03-symmetry/01-eo-even.md
source_hash: "4989d259"
translator: agent
reviewed_by: ""
---

Hãy gấp một tờ giấy dọc theo trục $y$ của đồ thị $y = x^2$. Nửa bên trái của parabol rơi đúng lên nửa bên phải. Điểm $(-2, 4)$ trùng với điểm $(2, 4)$, và $(-3, 9)$ trùng với $(3, 9)$. Lí do là quy tắc $(-x)^2 = x^2$: hai đầu vào $x$ và $-x$ cho cùng một đầu ra. Trong mục này, ta đặt tên cho các hàm số có tính chất này và chứng minh điều nó có nghĩa đối với đồ thị.

## Định nghĩa

Trước hết ta cần một điều kiện về tập xác định. Nếu $f$ nhận 2 mà không nhận $-2$, ta không thể so sánh $f(2)$ với $f(-2)$.

::: definition def:eo-symmetric-domain (Tập đối xứng)
Một tập $D$ các số thực là đối xứng khi $-x$ thuộc $D$ với mọi $x$ thuộc $D$.
:::

Các tập $\mathbb{R}$, $[-3, 3]$, $(-1, 1)$ và “mọi $x \ne 0$” là đối xứng. Các tập $[0, \infty)$ và $[-1, 2]$ thì không.

::: definition def:eo-even (Hàm số chẵn)
Cho $f$ là một hàm số có tập xác định đối xứng $D$. Khi đó $f$ là chẵn khi $f(-x) = f(x)$ với mọi $x$ thuộc $D$.
:::

Các hàm số loại này là các **hàm số chẵn**. Các hàm số $x^2$, $x^4$, $x^6$, một hàm hằng, $\frac{1}{x^2 + 1}$ và $\frac{1}{x^2}$ là chẵn. Chẳng hạn, $\frac{1}{(-x)^2 + 1} = \frac{1}{x^2 + 1}$ với mọi $x$. Giá trị tuyệt đối $|x|$ của S10 cũng là chẵn, vì $|-x| = |x|$. Chương 4 nghiên cứu nó.

## Đồ thị của một hàm số chẵn

Phép đối xứng qua trục $y$ biến điểm $(p, q)$ thành $(-p, q)$. Ta nói một tập điểm là đối xứng qua trục $y$ khi phép đối xứng này biến tập đó thành chính nó.

::: theorem thm:eo-even-graph (Đồ thị của một hàm số chẵn)
Cho $f$ là một hàm số có tập xác định đối xứng. Khi đó $f$ là chẵn khi và chỉ khi đồ thị của nó đối xứng qua trục $y$: với mọi điểm $(p, q)$ của đồ thị, điểm $(-p, q)$ cũng nằm trên đồ thị.
:::

::: proof
Cho $f$ là chẵn, và lấy $(p, q)$ trên đồ thị. Khi đó $q = f(p)$. Số $-p$ thuộc tập xác định, và $f(-p) = f(p) = q$. Vậy $(-p, q)$ nằm trên đồ thị.

Bây giờ cho đồ thị có tính chất đó, và lấy $x$ thuộc tập xác định. Điểm $(x, f(x))$ nằm trên đồ thị, nên $(-x, f(x))$ cũng nằm trên đồ thị. Một điểm của đồ thị nằm phía trên $-x$ có độ cao $f(-x)$, nên $f(-x) = f(x)$. Vậy $f$ là chẵn.
:::

Theo ngôn ngữ của Chương 2, $f$ là chẵn khi và chỉ khi $f(-x) = f(x)$, tức là khi ảnh đối xứng $y = f(-x)$ của đồ thị chính là đồ thị đó (@thm:tr-mirror-y).

::: example ex:eo-quartic
Cho $f(x) = x^4 - 4x^2 + 3$. Khi đó $f(-x) = (-x)^4 - 4(-x)^2 + 3 = x^4 - 4x^2 + 3 = f(x)$, vì một lũy thừa bậc chẵn của $-x$ bằng lũy thừa cùng bậc của $x$. Vậy $f$ là chẵn. @fig:eo-even cho thấy đồ thị. Ta tìm các nghiệm bằng phép đặt $u = x^2$: $u^2 - 4u + 3 = (u - 1)(u - 3)$, nên $x^2 = 1$ hoặc $x^2 = 3$. Các nghiệm là $\pm 1$ và $\pm\sqrt3$. Chúng đi theo từng cặp, như định lí dự đoán.
:::

::: figure fig:eo-even {fig=s17-eo-even width=0.8}
Hàm số chẵn $y = x^4 - 4x^2 + 3$. Phép đối xứng qua trục $y$ biến đồ thị thành chính nó. Các nghiệm $\pm1$ và $\pm\sqrt3$ đi theo từng cặp, và hai điểm thấp nhất cũng vậy.
:::

## Một nửa công việc

Định lí giúp tiết kiệm công sức. Để vẽ một hàm số chẵn, hãy vẽ đồ thị với $x \ge 0$ rồi lấy đối xứng nó qua trục $y$. Để tìm các giá trị của một hàm số chẵn, hãy tìm chúng với $x \ge 0$. Tập giá trị của $f$ là tập giá trị của $f$ trên phần tập xác định có $x \ge 0$, vì $f(-x)$ lặp lại giá trị $f(x)$.

::: example ex:eo-bump
Cho $f(x) = \frac{1}{x^2 + 1}$. Hàm số này chẵn, nên ta xét $x \ge 0$. Ở đó, khi $x$ tăng, $x^2 + 1$ tăng, nên phân số giảm. Tại $x = 0$ nó bằng 1, và nó luôn dương. Với $0 < y \le 1$, đầu vào $x = \sqrt{\frac1y - 1}$ cho $f(x) = y$. Vậy tập giá trị là $(0, 1]$. Đồ thị là một cái bướu có đỉnh tại $(0, 1)$, và nó giống nhau ở cả hai phía.
:::

## Không chẵn

Để chứng minh một hàm số là chẵn, ta phải chỉ ra $f(-x) = f(x)$ với mọi $x$ thuộc tập xác định. Để chứng minh nó không chẵn, chỉ cần một $x$ với $f(-x) \ne f(x)$.

::: example ex:eo-not-even
(a) Cho $f(x) = x^2 + 2x$ trên $\mathbb{R}$. Khi đó $f(1) = 3$ và $f(-1) = -1$. Vậy $f$ không chẵn. Đồ thị của nó là một parabol có trục đối xứng $x = -1$, chứ không phải $x = 0$.

(b) Cho $g(x) = x^2$ trên tập xác định $[-1, 2]$. Tập xác định không đối xứng: $g$ nhận 2 mà không nhận $-2$. Vậy $g$ không chẵn, mặc dù quy tắc của nó là quy tắc của một hàm số chẵn. @fig:eo-not-even cho thấy cả hai trường hợp.
:::

::: figure fig:eo-not-even {fig=s17-eo-not-even width=1}
Hai hàm số không chẵn. (a) $y = x^2 + 2x$: các điểm phía trên $1$ và $-1$ có độ cao khác nhau. (b) $y = x^2$ trên $[-1, 2]$: tập xác định không đối xứng, và phần đồ thị trên $(1, 2]$ không có ảnh đối xứng.
:::

::: pitfall pit:eo-one-pair (Một cặp điểm không phải là một chứng minh)
Hàm số $f(x) = x^2 + x^3 - x$ có $f(1) = 1$ và $f(-1) = 1$. Điều này không làm cho nó chẵn: $f(2) = 10$ nhưng $f(-2) = -2$. Các giá trị bằng nhau tại một cặp đầu vào không chứng minh được điều gì. Một chứng minh tính chẵn phải dùng một $x$ tùy ý.
:::

::: check chk:eo-even
1. Những hàm số nào sau đây là chẵn trên tập xác định tự nhiên của chúng: $3x^2 - 5$, $x^2 - x$, $\frac{2}{x^4 + 1}$, $\sqrt{x}$, $\sqrt{9 - x^2}$?
2. Một hàm số chẵn $f$ có $f(4) = -7$ và $f(-1) = 2$. Tìm $f(-4)$ và $f(1)$.
3. Đồ thị của một hàm số chẵn đi qua $(3, 5)$ và $(-2, 0)$. Cho biết thêm hai điểm của đồ thị.
4. Hàm hằng $f(x) = 6$ trên $\mathbb{R}$ có chẵn không? Nó có chẵn trên tập xác định $[0, 1]$ không?
:::
