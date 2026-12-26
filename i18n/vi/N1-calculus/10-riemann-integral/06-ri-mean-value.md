---
title: Định lý giá trị trung bình của tích phân
source: content/N1-calculus/10-riemann-integral/06-ri-mean-value.md
source_hash: "39bdec3d"
translator: agent
reviewed_by: ""
---

Trung bình của $n$ số $y_1, \dots, y_n$ là tổng của chúng chia cho $n$. Một tổng Riemann với các đoạn con bằng nhau, $\frac{b - a}{n} \sum f(x_k)$, chia cho $b - a$, là trung bình của $n$ giá trị của $f$. Khi các đoạn con mịn dần, các trung bình này dần tới $\frac{1}{b - a} \int_a^b f$. Vì vậy, với $f$ khả tích trên $[a, b]$, ta gọi
$$ \mu = \frac{1}{b - a} \int_a^b f $$
là giá trị trung bình của $f$ trên $[a, b]$. Theo ngôn ngữ diện tích, $\mu$ là chiều cao của hình chữ nhật trên $[a, b]$ có cùng diện tích với miền dưới đồ thị, như ở @fig:ri-mean-value-integral. Nếu nhiệt độ trong một căn phòng tại thời điểm $t$ là $f(t)$, thì nhiệt độ trung bình trong một ngày là $\mu$.

::: figure fig:ri-mean-value-integral {fig=n1-mean-value-integral width=0.8}
Hàm $f(x) = 1 + x - 0.3x^2$ trên $[0, 3]$ có tích phân $4.8$, nên giá trị trung bình của nó là $\mu = 1.6$. Hình chữ nhật nét đứt có chiều cao $\mu$ trên $[0, 3]$ có cùng diện tích với miền được tô. Đồ thị gặp độ cao $\mu$ tại $c_1 \approx 0.785$ và $c_2 \approx 2.549$.
:::

Theo @eq:ri-integral-bounds, giá trị trung bình nằm giữa cận dưới đúng và cận trên đúng của $f$. Với một hàm liên tục, cả hai đều là giá trị của hàm, và định lý giá trị trung gian lấp đầy khoảng giữa.

::: proposition prop:mean-value-integral (Định lý giá trị trung bình của tích phân)
Cho $f$ liên tục trên $[a, b]$. Khi đó có một điểm $c \in [a, b]$ với
$$ \int_a^b f = f(c) \, (b - a) . $$
:::

::: proof
Theo @thm:continuous-integrable, $f$ khả tích. Theo định lý giá trị lớn nhất nhỏ nhất (@thm:extreme-value), có các điểm $s, t \in [a, b]$ với $f(s) \le f(x) \le f(t)$ với mọi $x \in [a, b]$. Theo @eq:ri-integral-bounds,
$$ f(s) \le \mu = \frac{1}{b - a} \int_a^b f \le f(t) . $$
Theo định lý giá trị trung gian (@thm:intermediate-value) trên khoảng đóng nằm giữa $s$ và $t$, có một điểm $c$ nằm giữa chúng với $f(c) = \mu$. Nếu $s = t$, lấy $c = s$. Khi đó $\int_a^b f = \mu (b - a) = f(c)(b - a)$.
:::

::: lean prop:mean-value-integral
:::

::: example ex:ri-mean-numbers (Các số trong hình)
Với $f(x) = 1 + x - 0.3x^2$ trên $[0, 3]$, tính tuyến tính và các tích phân $\int_0^3 1 \, dx = 3$, $\int_0^3 x \, dx = \tfrac92$ và $\int_0^3 x^2 \, dx = 9$ (@exr:ri-integral-x) cho
$$ \int_0^3 f = 3 + \frac92 - 0.3 \cdot 9 = 4.8 , \qquad \mu = 1.6 . $$
Phương trình $1 + c - 0.3c^2 = 1.6$, tức là $0.3c^2 - c + 0.6 = 0$, có các nghiệm $c = (1 \pm \sqrt{0.28})/0.6$, xấp xỉ $0.785$ và $2.549$. Cả hai đều nằm trong $[0, 3]$, nên điểm trong định lý không nhất thiết duy nhất.
:::

Với $x^2$ trên $[0, 1]$, giá trị trung bình là $\tfrac13$, và điểm cần tìm là $c = 1/\sqrt3 \approx 0.577$. Điểm này không phải là trung điểm $\tfrac12$: đồ thị dốc hơn ở bên phải, và các giá trị lớn ở đó kéo trung bình lên.

::: example ex:ri-mean-fails (Một bước nhảy làm định lý không còn đúng)
Cho $f = 0$ trên $[0, 1)$ và $f = 1$ trên $[1, 2]$. Theo tính cộng tính và @exr:ri-change-one-point, $\int_0^2 f = 0 + 1 = 1$, nên giá trị trung bình là $\tfrac12$. Hàm không bao giờ nhận giá trị $\tfrac12$, nên không có điểm $c$ nào. Tính liên tục là cần thiết.
:::

Dạng thứ hai đặt một hàm trọng vào trong tích phân. Chương 13 dùng dạng này cho các cận sai số của tích phân số.

::: proposition prop:ri-weighted-mean-value (Định lý giá trị trung bình có trọng)
Cho $f$ và $g$ liên tục trên $[a, b]$, với $g(x) \ge 0$ với mọi $x$. Khi đó có một điểm $c \in [a, b]$ với
$$ \int_a^b f g = f(c) \int_a^b g . $$
:::

::: proof
Tích $fg$ liên tục, nên nó khả tích. Gọi $f(s)$ và $f(t)$ là giá trị nhỏ nhất và giá trị lớn nhất của $f$. Vì $g \ge 0$, ta có $f(s) g(x) \le f(x) g(x) \le f(t) g(x)$ với mọi $x$, và quy tắc thứ tự cùng với tính tuyến tính cho
$$ f(s) \int_a^b g \le \int_a^b fg \le f(t) \int_a^b g . $$
Nếu $\int_a^b g = 0$, hai vế ngoài bằng 0, nên $\int fg = 0$, và mọi $c$ đều dùng được. Nếu không, $\int g > 0$, và thương $\int fg / \int g$ nằm trong $[f(s), f(t)]$. Theo @thm:intermediate-value, thương này bằng $f(c)$ với một $c$ nào đó nằm giữa $s$ và $t$.
:::

::: lean prop:ri-weighted-mean-value
:::

Với $g = 1$, đây chính là @prop:mean-value-integral. Nếu bỏ điều kiện về dấu của $g$, kết quả không còn đúng: trên $[-1, 1]$ với $f(x) = g(x) = x$, ta có $\int fg = \tfrac23$ theo @exr:ri-integral-x, nhưng $\int g = 0$.

Chứng minh của sự kiện tiếp theo dùng tính liên tục theo một cách khác. Nó nói rằng một hàm liên tục dương tại một điểm có tích phân dương.

::: proposition prop:ri-positive-integral (Một giá trị dương cho tích phân dương)
Cho $f$ liên tục trên $[a, b]$ với $f(x) \ge 0$ với mọi $x$, và $f(x_0) > 0$ tại một điểm $x_0 \in [a, b]$. Khi đó $\int_a^b f > 0$.
:::

::: proof
Theo @prop:cont-sign, có một $\delta > 0$ với $f(x) > f(x_0)/2$ với mọi $x \in [a, b]$ thỏa mãn $|x - x_0| < \delta$. Gọi $[p, q]$ là giao của $[a, b]$ với $[x_0 - \delta/2, x_0 + \delta/2]$; khi đó $p < q$, và $f(x) > f(x_0)/2$ trên $[p, q]$. Đặt $h = f(x_0)/2$ trên $[p, q]$ và $h = 0$ tại các điểm khác của $[a, b]$. Khi đó $f \ge h$. Theo tính cộng tính, $\int_a^b h = 0 + h \cdot (q - p) + 0 > 0$, trong đó @exr:ri-change-one-point xử lý các giá trị tại $p$ và $q$. Quy tắc thứ tự cho $\int f \ge \int h > 0$.
:::

::: lean prop:ri-positive-integral
:::

Vậy một hàm liên tục $f \ge 0$ với $\int_a^b f = 0$ là hàm không. @exr:ri-positive chỉ ra rằng tính liên tục là cần thiết cho điều này.

::: check chk:ri-mean-value
1. Tìm giá trị trung bình của $f(x) = x$ trên $[a, b]$, và điểm $c$ của @prop:mean-value-integral.
2. Tìm mọi điểm $c$ của @prop:mean-value-integral với $f(x) = x^2$ trên $[-1, 1]$.
3. Dùng @prop:ri-weighted-mean-value với $g(x) = x$ để chứng tỏ rằng $\int_0^1 x f(x) \, dx = \tfrac12 f(c)$ với một $c \in [0, 1]$ nào đó, với mọi hàm liên tục $f$.
:::
