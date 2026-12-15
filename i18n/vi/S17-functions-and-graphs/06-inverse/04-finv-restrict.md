---
title: "Thu hẹp tập xác định"
source: content/S17-functions-and-graphs/06-inverse/04-finv-restrict.md
source_hash: "4802c7cf"
translator: agent
reviewed_by: ""
---

Hàm bình phương $x \mapsto x^2$ không là đơn ánh, nên nó không có hàm số ngược. Nhưng nửa bên phải của đồ thị của nó vượt qua phép thử đường thẳng nằm ngang. Nếu ta chỉ giữ các đầu vào $x \ge 0$, hàm số mới có hàm số ngược, và hàm số ngược này là căn bậc hai. Trong mục này ta cắt bớt tập xác định theo cách đó.

## Thu hẹp

::: definition def:finv-restriction (Thu hẹp)
Cho $f$ là một hàm số, và cho $D$ là một tập số nằm trong tập xác định của nó. Thu hẹp của $f$ trên $D$ là hàm số có tập xác định $D$ và cùng quy tắc với $f$.
:::

Các **thu hẹp** giữ nguyên quy tắc và làm tập xác định nhỏ đi. Đồ thị của một thu hẹp là phần đồ thị của $f$ nằm phía trên $D$. Một thu hẹp của một hàm số đơn ánh là đơn ánh. Một hàm số không là đơn ánh có thể có những thu hẹp là đơn ánh, và những thu hẹp này có hàm số ngược.

::: example ex:finv-square-root (Căn bậc hai là một hàm số ngược)
Cho $s$ là thu hẹp của $x \mapsto x^2$ trên $[0, \infty)$. Theo @prop:finv-square-increasing, $s$ đồng biến, nên nó là đơn ánh theo @prop:finv-monotone. Tập giá trị của nó là $[0, \infty)$, vì mỗi $y \ge 0$ bằng $s(\sqrt y)$. Với $y \ge 0$, số $s^{-1}(y)$ là số $x \ge 0$ mà $x^2 = y$. Đó chính là định nghĩa của $\sqrt y$. Vậy $s^{-1}(x) = \sqrt x$ với tập xác định $[0, \infty)$.

Thu hẹp của $x \mapsto x^2$ trên $(-\infty, 0]$ cũng là đơn ánh. Hàm số ngược của nó đưa $y \ge 0$ tới số $x \le 0$ mà $x^2 = y$, tức là tới $-\sqrt y$. @fig:finv-restrict cho thấy cả hai thu hẹp và cả hai hàm số ngược.
:::

::: figure fig:finv-restrict {fig=s17-finv-restrict width=1}
(a) Nửa bên phải của parabol $y = x^2$ (nét liền) và ảnh đối xứng $y = \sqrt x$ của nó (nét đứt). (b) Nửa bên trái của parabol (nét liền) và ảnh đối xứng $y = -\sqrt x$ của nó (nét đứt). Trục đối xứng $y = x$ là nét chấm.
:::

Hai quy tắc triệt tiêu của @prop:finv-cancel cho thu hẹp $s$ đọc là $\sqrt{x^2} = x$ với $x \ge 0$, và $(\sqrt x)^2 = x$ với $x \ge 0$. Quy tắc thứ nhất cần đến thu hẹp. Với $x < 0$, @prop:surd-sqrt-square cho $\sqrt{x^2} = |x| = -x$. Đây lại là lỗi hay gặp của Chương 5: căn bậc hai làm ngược lại phép bình phương chỉ trên $[0, \infty)$.

## Hàm số bậc hai

Đồ thị của một hàm số bậc hai là một parabol, và trục đối xứng đi qua đỉnh chia nó thành hai nửa. Mỗi nửa vượt qua phép thử đường thẳng nằm ngang. Ở dạng đỉnh, hàm số ngược của mỗi nửa dễ tìm.

::: proposition prop:finv-quadratic (Hàm số ngược của một nửa parabol)
Cho $a > 0$, và cho $f(x) = a(x - p)^2 + q$ trên tập xác định $[p, \infty)$. Khi đó $f$ đồng biến, tập giá trị của nó là $[q, \infty)$, và
$$ f^{-1}(x) = p + \sqrt{\frac{x - q}{a}}, \qquad x \ge q. $$
:::

::: proof
Giả sử $p \le x_1 < x_2$. Khi đó $0 \le x_1 - p < x_2 - p$. Theo @prop:finv-square-increasing, $(x_1 - p)^2 < (x_2 - p)^2$. Nhân với $a > 0$ và cộng $q$: $f(x_1) < f(x_2)$. Vậy $f$ đồng biến.

Cho $y \ge q$. Ta giải $y = a(x - p)^2 + q$ với $x \ge p$. Phương trình cho $(x - p)^2 = \frac{y - q}{a}$, và vế phải không nhỏ hơn 0. Vì $x - p \ge 0$, ta được $x - p = \sqrt{\frac{y - q}{a}}$, nghiệm duy nhất với $x \ge p$. Vậy mỗi $y \ge q$ là một giá trị của $f$, đúng một lần. Với $y < q$ không có nghiệm, vì $a(x - p)^2 \ge 0$. Vậy tập giá trị là $[q, \infty)$, và $f^{-1}(y) = p + \sqrt{\frac{y - q}{a}}$.
:::

::: example ex:finv-quadratic (Hai nửa của một parabol)
Cho $f(x) = x^2 - 4x + 1$. Tìm hàm số ngược của các thu hẹp của nó trên $[2, \infty)$ và trên $(-\infty, 2]$.

Hoàn thành bình phương: $f(x) = (x - 2)^2 - 3$, với đỉnh $(2, -3)$. Theo @prop:finv-quadratic với $a = 1$, $p = 2$ và $q = -3$, thu hẹp trên $[2, \infty)$ có hàm số ngược $2 + \sqrt{x + 3}$ với $x \ge -3$.

Trên $(-\infty, 2]$ ta giải $(x - 2)^2 = y + 3$ với $x - 2 \le 0$. Điều này cho $x - 2 = -\sqrt{y + 3}$. Vậy thu hẹp trên $(-\infty, 2]$ có hàm số ngược $2 - \sqrt{x + 3}$ với $x \ge -3$. @fig:finv-quad cho thấy cả hai nửa cùng các hàm số ngược của chúng. Kiểm tra: $f(5) = 6$, và $2 + \sqrt{6 + 3} = 5$; $f(-1) = 6$, và $2 - \sqrt{9} = -1$.
:::

::: figure fig:finv-quad {fig=s17-finv-quad width=1}
(a) Nửa bên phải của $y = (x - 2)^2 - 3$ (nét liền) và hàm số ngược $y = 2 + \sqrt{x + 3}$ của nó (nét đứt). (b) Nửa bên trái (nét liền) và hàm số ngược $y = 2 - \sqrt{x + 3}$ của nó (nét đứt). Đỉnh $(2, -3)$ đi tới điểm $(-3, 2)$.
:::

Việc chọn thu hẹp là do ta, nhưng có những lựa chọn tự nhiên. Với hàm bình phương, ta giữ $x \ge 0$, để hàm số ngược là căn bậc hai quen thuộc. Với một hàm số bậc hai, ta giữ một phía của đỉnh. Một khoảng nhỏ hơn bất kỳ ở một phía của đỉnh cũng dùng được, nhưng nó cho một tập xác định nhỏ hơn mà không được lợi gì.

## Thu hẹp trong đời sống hằng ngày

Các mô hình thường thu hẹp tập xác định vì một lí do về ý nghĩa. Một quả bóng rơi từ độ cao 45 m. Sau $t$ giây, độ cao của nó khoảng $h(t) = 45 - 5t^2$ mét. Công thức có nghĩa với mọi số thực $t$, nhưng mô hình chỉ đúng khi quả bóng đang rơi, với $0 \le t \le 3$. Trên $[0, 3]$ hàm số $h$ nghịch biến, nên nó là đơn ánh. Hàm số ngược của nó cho thời điểm quả bóng có độ cao $h$: từ $5t^2 = 45 - h$ và $t \ge 0$ ta được $t = \sqrt{\frac{45 - h}{5}}$, với $0 \le h \le 45$. Chẳng hạn, quả bóng đi qua độ cao 25 m sau $\sqrt 4 = 2$ giây.

::: pitfall pit:finv-forget-restriction (Hãy giữ thu hẹp)
Công thức $2 + \sqrt{x + 3}$ thuộc về nửa bên phải của parabol trong @ex:finv-quadratic. Nói rằng nó là hàm số ngược của $x^2 - 4x + 1$ trên toàn bộ $\mathbb{R}$ là sai: hàm số đó không có hàm số ngược. Hãy luôn nêu tập xác định của thu hẹp, và kiểm tra đáp số trên đó. Chẳng hạn, $2 + \sqrt{f(0) + 3} = 2 + 2 = 4$, không phải 0, vì 0 không thuộc $[2, \infty)$.
:::

::: check chk:finv-restrict
1. Tìm hàm số ngược của thu hẹp của $f(x) = (x + 1)^2$ trên $[-1, \infty)$, cùng tập xác định của nó.
2. Tìm hàm số ngược của thu hẹp của $f(x) = x^2 + 6x + 5$ trên $(-\infty, -3]$.
3. Thu hẹp của $|x|$ trên khoảng nào có hàm số ngược $x \mapsto -x$ trên $[0, \infty)$?
:::
