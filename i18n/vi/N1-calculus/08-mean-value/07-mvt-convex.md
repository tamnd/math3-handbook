---
title: Hàm lồi
source: content/N1-calculus/08-mean-value/07-mvt-convex.md
source_hash: "2c4ad033"
translator: agent
reviewed_by: ""
---

Đồ thị của $x^2$ cong lên phía trên: mỗi dây cung nằm phía trên đồ thị. Tính chất này được gọi là tính lồi. Nó có một định nghĩa không dùng đạo hàm, và với một hàm khả vi hai lần, nó có nghĩa là $f'' \ge 0$.

::: definition def:convex-function (Hàm lồi)
Cho $I$ là một khoảng. Hàm $f : I \to \mathbb{R}$ là **lồi** khi
$$ f\big(tx + (1 - t)y\big) \le t f(x) + (1 - t) f(y) $$ {#eq:mvt-convex}
với mọi $x, y \in I$ và mọi $t \in [0, 1]$. Hàm $f$ là **lõm** khi $-f$ lồi. Hàm $f$ là lồi ngặt khi bất đẳng thức là ngặt với $x \ne y$ và $0 < t < 1$.
:::

::: lean def:convex-function
:::

Khi $t$ chạy từ 0 đến 1, điểm $tx + (1 - t)y$ chạy trên đoạn thẳng nối $y$ với $x$. Vế phải của @eq:mvt-convex là độ cao của dây cung nối $(x, f(x))$ với $(y, f(y))$ tại điểm đó. Vậy $f$ lồi khi đồ thị nằm phía dưới mỗi dây cung của nó, như trong @fig:mvt-convex-chord. Một đường thẳng $mx + c$ vừa lồi vừa lõm, với dấu bằng trong @eq:mvt-convex.

::: figure fig:mvt-convex-chord {fig=n1-convex-chord width=0.8}
Một hàm lồi $f(x) = \tfrac14 x^2 - \tfrac12 x + 1$ và dây cung của nó từ $x = 0$ đến $y = 3$. Với $t = \tfrac13$, điểm $z = tx + (1 - t)y = 2$ có giá trị $f(z) = 1$ trên đồ thị, nằm dưới giá trị $t f(x) + (1 - t) f(y) = \tfrac32$ trên dây cung.
:::

Định nghĩa so sánh hệ số góc của các dây cung. Với $x < y$ thuộc $I$, viết $s(x, y) = \big(f(y) - f(x)\big)/(y - x)$ cho hệ số góc của dây cung.

::: lemma lem:mvt-three-chords (Hệ số góc của các dây cung)
Cho $f$ lồi trên $I$, và cho $x < z < y$ là các điểm của $I$. Khi đó
$$ s(x, z) \le s(x, y) \le s(z, y) . $$
Ngược lại, nếu $s(x, z) \le s(z, y)$ với mọi bộ ba điểm như vậy, thì $f$ lồi.
:::

::: proof
Viết $z = tx + (1 - t)y$ với $t = (y - z)/(y - x) \in (0, 1)$. Khi đó $z - x = (1 - t)(y - x)$ và $y - z = t(y - x)$. Tính lồi cho $f(z) \le t f(x) + (1 - t) f(y)$. Trừ hai vế cho $f(x)$: $f(z) - f(x) \le (1 - t)\big(f(y) - f(x)\big)$. Chia cho $z - x = (1 - t)(y - x)$, ta được $s(x, z) \le s(x, y)$. Thay vào đó, lấy $f(y)$ trừ đi hai vế của bất đẳng thức: $f(y) - f(z) \ge t\big(f(y) - f(x)\big)$. Chia cho $y - z = t(y - x)$, ta được $s(x, y) \le s(z, y)$. Với chiều ngược lại, sau khi nhân với $t(1 - t)(y - x)$, bất đẳng thức $s(x, z) \le s(z, y)$ trở thành $t\big(f(z) - f(x)\big) \le (1 - t)\big(f(y) - f(z)\big)$, và đây chính là $f(z) \le t f(x) + (1 - t) f(y)$.
:::

::: lean lem:mvt-three-chords
:::

::: proposition prop:convex-second-derivative (Tính lồi và đạo hàm)
Cho $f$ khả vi trên một khoảng mở $I$.

1. $f$ lồi trên $I$ khi và chỉ khi $f'$ tăng trên $I$.
2. Nếu $f$ khả vi hai lần trên $I$, thì $f$ lồi trên $I$ khi và chỉ khi $f''(x) \ge 0$ với mọi $x \in I$.
3. Nếu $f$ lồi trên $I$, thì $f(x) \ge f(c) + f'(c)(x - c)$ với mọi $x, c \in I$: đồ thị nằm phía trên mỗi tiếp tuyến.
:::

::: proof
1. Cho $f$ lồi và $x < y$ thuộc $I$. Theo @lem:mvt-three-chords, $s(x, z) \le s(x, y)$ với $x < z < y$. Khi $z \to x^+$, vế trái dần tới $f'(x)$, nên $f'(x) \le s(x, y)$, vì giới hạn bảo toàn bất đẳng thức không ngặt. Tương tự, $s(x, y) \le s(z, y)$ và $z \to y^-$ cho $s(x, y) \le f'(y)$. Vậy $f'(x) \le f'(y)$. Ngược lại, cho $f'$ tăng và $x < z < y$. Theo @thm:mean-value, $s(x, z) = f'(\xi_1)$ và $s(z, y) = f'(\xi_2)$ với $\xi_1 < z < \xi_2$. Vậy $s(x, z) \le s(z, y)$, và $f$ lồi theo @lem:mvt-three-chords.
2. Theo @prop:derivative-sign-monotone áp dụng cho $f'$, đạo hàm $f'$ tăng trên $I$ khi và chỉ khi $f'' \ge 0$ trên $I$. Sau đó dùng phần 1.
3. Với $x > c$, chứng minh của phần 1 cho $f'(c) \le s(c, x)$; nhân với $x - c > 0$. Với $x < c$, nó cho $s(x, c) \le f'(c)$; nhân với $x - c < 0$, và bất đẳng thức đổi chiều. Trong cả hai trường hợp, $f(x) - f(c) \ge f'(c)(x - c)$.
:::

::: lean prop:convex-second-derivative
:::

Phần 3 nói rằng một đồ thị lồi nằm phía trên các tiếp tuyến của nó, như trong @fig:mvt-convex-tangent.

::: figure fig:mvt-convex-tangent {fig=n1-convex-tangent width=0.8}
Hàm lồi của @fig:mvt-convex-chord cùng với các tiếp tuyến của nó tại $-1$, $1$ và $3$, được vẽ bằng màu. Mỗi tiếp tuyến nằm phía dưới đồ thị và chạm đồ thị tại một điểm.
:::

Phần 2 giúp xác định tính lồi của nhiều hàm. Các hàm $x^2$ và $x^4$ lồi trên $\mathbb{R}$, vì $2 \ge 0$ và $12x^2 \ge 0$. Hàm $1/x$ lồi trên $(0, \infty)$, với $(1/x)'' = 2/x^3 > 0$, và lõm trên $(-\infty, 0)$. Hàm $\sqrt x$ lõm trên $(0, \infty)$, với $(\sqrt x)'' = -\tfrac14 x^{-3/2} < 0$. Hàm $|x|$ lồi, theo bất đẳng thức tam giác, nhưng nó không có đạo hàm tại 0. Vậy @def:convex-function tổng quát hơn cách kiểm tra này.

Tính lồi mở rộng từ hai điểm sang nhiều điểm. Một tổng $t_1 x_1 + \dots + t_n x_n$ với $t_i \ge 0$ và $t_1 + \dots + t_n = 1$ là một trung bình có trọng số của các số $x_i$. Nó nằm giữa số nhỏ nhất và số lớn nhất trong các $x_i$, nên nó thuộc mọi khoảng chứa tất cả các $x_i$.

::: proposition prop:jensen-finite (Bất đẳng thức Jensen)
Cho $f$ lồi trên một khoảng $I$. Cho $x_1, \dots, x_n \in I$, và cho $t_1, \dots, t_n \ge 0$ với $t_1 + \dots + t_n = 1$. Khi đó
$$ f\Big(\sum_{i=1}^{n} t_i x_i\Big) \le \sum_{i=1}^{n} t_i f(x_i) . $$
:::

::: proof
Quy nạp theo $n$. Với $n = 1$, cả hai vế đều bằng $f(x_1)$. Cho $n \ge 2$, và giả sử khẳng định đúng với $n - 1$ điểm. Nếu $t_n = 1$, các trọng số còn lại bằng 0 và cả hai vế đều bằng $f(x_n)$. Trong trường hợp ngược lại, $s = 1 - t_n > 0$. Đặt $y = \sum_{i < n} (t_i/s) x_i$, một trung bình có trọng số của $x_1, \dots, x_{n-1}$, nên $y \in I$. Khi đó $\sum_i t_i x_i = s y + t_n x_n$ với $s + t_n = 1$. Theo @def:convex-function, rồi theo khẳng định với $n - 1$ điểm,
$$ f(s y + t_n x_n) \le s f(y) + t_n f(x_n) \le s \sum_{i < n} \frac{t_i}{s} f(x_i) + t_n f(x_n) = \sum_{i=1}^{n} t_i f(x_i) . $$
:::

::: lean prop:jensen-finite
:::

::: example ex:mvt-jensen (Các giá trị trung bình từ bất đẳng thức Jensen)
Lấy mọi trọng số $t_i = 1/n$.

1. Với $f(x) = x^2$, bất đẳng thức Jensen cho $\big(\tfrac1n \sum x_i\big)^2 \le \tfrac1n \sum x_i^2$: bình phương của trung bình không vượt quá trung bình của các bình phương.
2. Với $f(x) = 1/x$ trên $(0, \infty)$ và các số dương $x_i$, nó cho $n / \sum x_i \le \tfrac1n \sum 1/x_i$. Đảo lại, bất đẳng thức này là $n / \sum (1/x_i) \le \tfrac1n \sum x_i$. Vế trái là trung bình điều hòa, nên trung bình điều hòa không vượt quá trung bình cộng.
:::

Với hàm lõm $\ln$ của Chương 16, cùng ý tưởng này cho bất đẳng thức giữa trung bình cộng và trung bình nhân; @exr:mvt-jensen-amgm thực hiện điều đó.

::: check chk:mvt-convex
1. Hàm $x^4 - x$ có lồi trên $\mathbb{R}$ không?
2. Hàm $x^3 - 3x$ lồi trên những khoảng nào, và lõm trên những khoảng nào?
3. Chứng minh rằng $(a + b + c)^2 \le 3(a^2 + b^2 + c^2)$ với mọi số thực $a, b, c$.
:::
