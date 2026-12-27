---
title: Hàm đơn điệu và hàm ngược của chúng
source: content/N1-calculus/06-intervals/05-int-inverse.md
source_hash: "051cd977"
translator: agent
reviewed_by: ""
---

Phép lấy căn bậc hai làm ngược lại phép bình phương: với $x \ge 0$, $\sqrt{x^2} = x$ và $(\sqrt x)^2 = x$. Vậy $\sqrt{\phantom{x}}$ là hàm ngược của hàm $x^2$ trên $[0, \infty)$. Chương 1 đã chứng minh căn bậc $n$ tồn tại (@thm:reals-nth-root), và Chương 5 đã chứng minh $\sqrt x$ liên tục bằng một phép tính (@ex:cont-sqrt). Mục này chứng minh cả hai điều đó cho mọi $n$ cùng một lúc, từ hai tính chất của $x^n$ trên $[0, \infty)$: nó liên tục, và nó tăng ngặt.

::: definition def:strictly-monotone (Hàm đơn điệu ngặt)
Cho $f : D \to \mathbb{R}$. Hàm $f$ là **tăng ngặt** trên $D$ khi $x < y$ kéo theo $f(x) < f(y)$ với mọi $x, y \in D$, và là **giảm ngặt** khi $x < y$ kéo theo $f(x) > f(y)$. Hàm $f$ là đơn điệu ngặt khi nó tăng ngặt hoặc giảm ngặt.
:::

::: lean def:strictly-monotone
:::

Một hàm đơn điệu ngặt là đơn ánh: $x \ne y$ kéo theo $f(x) \ne f(y)$. Vì vậy nó có hàm ngược $f^{-1}$, xác định trên ảnh $f(D)$ bởi $f^{-1}(v) = x$ khi $f(x) = v$. Trên đồ thị, hàm ngược đổi chỗ hai tọa độ: điểm $(a, f(a))$ trên đồ thị của $f$ là điểm $(f(a), a)$ trên đồ thị của $f^{-1}$. @fig:int-inverse vẽ ảnh đối xứng này qua đường thẳng $y = x$.

::: figure fig:int-inverse {fig=n1-monotone-inverse width=0.6}
Hàm $f(x) = x^2$ trên $[0, 1.5]$ và hàm ngược $\sqrt x$ của nó trên $[0, 2.25]$. Đồ thị của hàm ngược đối xứng với đồ thị của $f$ qua đường nét đứt $y = x$. Điểm $(a, f(a))$, với $a = 1.2$, biến thành điểm $(f(a), a)$.
:::

Với hàm liên tục trên một khoảng, chiều ngược lại đúng: một hàm đơn ánh thì đơn điệu ngặt. Khi không có tính liên tục thì điều này sai. Hàm trên $[0, 2]$ với $f(x) = x$ khi $x \le 1$ và $f(x) = 5 - x$ khi $x > 1$ là đơn ánh, vì các giá trị trên $(1, 2]$ nằm trong $[3, 4)$, nhưng nó không đơn điệu.

::: proposition prop:int-injective-monotone (Hàm liên tục và đơn ánh thì đơn điệu)
Cho $f$ liên tục và đơn ánh trên một khoảng $I$. Khi đó $f$ đơn điệu ngặt trên $I$.
:::

::: proof
Trước hết, với ba điểm bất kỳ $x < y < z$ của $I$, giá trị $f(y)$ nằm ngặt giữa $f(x)$ và $f(z)$. Giả sử ngược lại rằng $f(y)$ lớn hơn cả hai giá trị kia. Lấy $w$ với $\max(f(x), f(z)) < w < f(y)$. Theo @thm:intermediate-value, có một $s \in (x, y)$ với $f(s) = w$, và một $t \in (y, z)$ với $f(t) = w$. Khi đó $s < t$ và $f(s) = f(t)$, trái với tính đơn ánh. Nếu $f(y)$ nhỏ hơn cả hai giá trị kia, lập luận tương tự.

Bây giờ cố định $a < b$ trong $I$; khi đó $f(a) \ne f(b)$. Nếu $f(a) > f(b)$, thay $f$ bởi $-f$ để có $f(a) < f(b)$. Với $x \in I$, áp dụng bước thứ nhất cho ba điểm theo đúng thứ tự của chúng, ta được: nếu $x < a$ thì $f(x) < f(a)$; nếu $a < x < b$ thì $f(a) < f(x)$; nếu $x > b$ thì $f(x) > f(b) > f(a)$. Kết hợp với $f(b) > f(a)$, điều này cho thấy: với $x \ne a$ trong $I$, $f(x) < f(a)$ khi $x < a$, và $f(x) > f(a)$ khi $x > a$.

Cho $x < y$ trong $I$. Nếu $x \le a \le y$, điều trên cho $f(x) \le f(a) \le f(y)$, với ít nhất một bất đẳng thức ngặt. Nếu $x < y < a$, bước thứ nhất áp dụng cho $x < y < a$ đặt $f(y)$ nằm giữa $f(x)$ và $f(a)$, và $f(x) < f(a)$, nên $f(x) < f(y)$. Nếu $a < x < y$, nó đặt $f(x)$ nằm giữa $f(a)$ và $f(y)$, và $f(a) < f(y)$, nên $f(x) < f(y)$. Vậy $f$ tăng ngặt.
:::

::: lean prop:int-injective-monotone
:::

Hàm ngược của một hàm liên tục tăng ngặt trên một khoảng cũng liên tục. Một hình vẽ giải thích lý do: đồ thị của hàm ngược là một ảnh đối xứng, và ảnh đối xứng của một đồ thị không có bước nhảy thì cũng không có bước nhảy. Một bước nhảy của $f^{-1}$ sẽ là một khe hở theo chiều đứng trên đồ thị của nó, tức là một khe hở theo chiều ngang trên đồ thị của $f$, mà theo @cor:int-image-interval thì ảnh của $f$ không có khe hở.

::: theorem thm:continuous-inverse (Tính liên tục của hàm ngược)
Cho $f$ liên tục và tăng ngặt trên một khoảng $I$, và đặt $J = f(I)$. Khi đó $J$ là một khoảng, và hàm ngược $f^{-1} : J \to I$ liên tục và tăng ngặt. Khẳng định vẫn đúng khi thay “tăng” bằng “giảm”.
:::

::: proof
$J$ là một khoảng theo @cor:int-image-interval. Đặt $g = f^{-1}$. Nếu $u < v$ trong $J$ và $g(u) \ge g(v)$, thì $u = f(g(u)) \ge f(g(v)) = v$, vì $f$ tăng; điều này sai, nên $g$ tăng ngặt.

Cho $v \in J$, $c = g(v)$ và $\varepsilon > 0$. Trước hết giả sử $c$ không phải là một đầu mút của $I$. Chọn $\eta$ với $0 < \eta \le \varepsilon$ và $c \pm \eta \in I$. Khi đó $f(c - \eta) < v < f(c + \eta)$. Gọi $\delta$ là số nhỏ hơn trong hai số $v - f(c - \eta)$ và $f(c + \eta) - v$. Với $u \in J$ thỏa mãn $|u - v| < \delta$, ta có $f(c - \eta) < u < f(c + \eta)$. Vì $g$ tăng nên $c - \eta < g(u) < c + \eta$, do đó $|g(u) - g(v)| < \varepsilon$. Nếu $c$ là đầu mút trái của $I$ thì $v$ là đầu mút trái của $J$; khi đó chỉ dùng $c + \eta$ và $\delta = f(c + \eta) - v$. Với đầu mút phải, lập luận tương tự. Với $f$ giảm, áp dụng điều này cho $-f$.
:::

::: lean thm:continuous-inverse
:::

::: example ex:int-roots-inverse (Căn và lôgarit)
1. Cho $n \ge 1$. Hàm $x^n$ liên tục và tăng ngặt trên $[0, \infty)$. Ảnh của nó là $[0, \infty)$: với $y \ge 0$, đặt $b = \max(1, y)$; khi đó $0^n \le y \le b \le b^n$, và @thm:intermediate-value cho một $x \in [0, b]$ với $x^n = y$. Vậy căn bậc $n$ của $y$, tức $\sqrt[n]{y}$, tồn tại, đây là một chứng minh thứ hai của @thm:reals-nth-root, và theo @thm:continuous-inverse nó liên tục trên $[0, \infty)$.
2. Với $n$ lẻ, $x^n$ tăng ngặt trên toàn bộ $\mathbb{R}$, với ảnh là $\mathbb{R}$, nên $\sqrt[n]{y}$ xác định và liên tục trên $\mathbb{R}$. Ví dụ $\sqrt[3]{-8} = -2$.
3. Với $\exp$ của Chương 16: $\exp$ liên tục và tăng ngặt trên $\mathbb{R}$, với ảnh là $(0, \infty)$. Vậy hàm ngược $\ln$ của nó liên tục trên $(0, \infty)$. Tương tự, $\sin$ tăng ngặt trên $[-\pi/2, \pi/2]$, và hàm ngược $\arcsin$ của nó liên tục trên $[-1, 1]$.
:::

Định lý cần miền xác định là một khoảng. Cho $D = [0, 1) \cup [2, 3]$, và cho $f(x) = x$ trên $[0, 1)$ và $f(x) = x - 1$ trên $[2, 3]$. Khi đó $f$ liên tục và tăng ngặt trên $D$, và ảnh của nó là khoảng $[0, 2]$. Hàm ngược biến $v < 1$ thành $v$ và $v \ge 1$ thành $v + 1$, nên tại $v = 1$ nó nhảy từ các giá trị gần 1 lên 2, và nó không liên tục tại đó.

::: pitfall pit:int-inverse-notation
Hàm ngược $f^{-1}$ không phải là nghịch đảo $1/f$. Với $f(x) = x^3$ trên $\mathbb{R}$, $f^{-1}(8) = 2$, còn $1/f(8) = 1/512$. Ngoài ra, một hàm không đơn ánh thì không có hàm ngược cho đến khi ta thu hẹp miền xác định của nó: $x^2$ trên $\mathbb{R}$ nhận giá trị 4 hai lần, và $\sqrt{\phantom{x}}$ chỉ là hàm ngược của $x^2$ trên $[0, \infty)$.
:::

::: check chk:int-inverse
1. Chứng minh rằng $f(x) = x^3 + x$ tăng ngặt trên $\mathbb{R}$, và tìm ảnh của nó. Vì sao $f^{-1}$ liên tục?
2. Tìm $f^{-1}(2)$ và $f^{-1}(10)$ với hàm $f$ này.
3. Cho một hàm trên $[0, 1]$ tăng ngặt nhưng không liên tục. Ảnh của nó có phải là một khoảng không?
:::
