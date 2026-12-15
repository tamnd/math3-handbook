---
title: Lời giải
source: content/N1-calculus/08-mean-value/solutions.md
source_hash: "3476f361"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mvt-fermat
1. $f'(x) = 3x^2 - 3$, với điểm tới hạn 1 trong $(0, 2)$. Các giá trị là $f(0) = 0$, $f(1) = -2$ và $f(2) = 2$. Giá trị lớn nhất là 2, đạt tại 2, và giá trị nhỏ nhất là $-2$, đạt tại 1.
2. $f'(x) = 4x^3 - 4x = 4x(x - 1)(x + 1)$, với các điểm tới hạn $-1$, 0 và 1. Vì $f(x) + 1 = (x^2 - 1)^2 \ge 0$, hàm đạt cực tiểu, thậm chí là cực tiểu toàn cục, tại $-1$ và tại 1, với giá trị $-1$. Với $|x| < \sqrt2$, ta có $f(x) = x^2(x^2 - 2) \le 0 = f(0)$, nên 0 là một cực đại địa phương.
3. Quy tắc Fermat cần một khoảng mở quanh $c$ nằm trong miền xác định, mà 1 là một đầu mút của $[0, 1]$. Chứng minh dùng các điểm ở cả hai phía của $c$.
:::

::: answer chk:mvt-rolle
1. Đa thức liên tục và khả vi, và $f(0) = 0 = f(2)$. Khi đó $f'(x) = 2x - 2$ chỉ bằng 0 tại $c = 1$.
2. Đặt $f(x) = x^3 + 2x + 1$. Khi đó $f(-1) = -2 < 0 < 1 = f(0)$, nên @thm:intermediate-value cho một nghiệm trong $(-1, 0)$. Vì $f'(x) = 3x^2 + 2 > 0$, định lý Rolle chỉ cho phép nhiều nhất một nghiệm.
3. Với $x \ne 0$, $f'(x) = -\tfrac23 x^{-1/3} \ne 0$. Tại 0, thương là $-h^{2/3}/h = -h^{-1/3}$, không bị chặn, nên $f'(0)$ không tồn tại. Vậy không có $c$ nào; giả thiết không thỏa mãn là tính khả vi trên $(-1, 1)$.
:::

::: answer chk:mvt-mean-value
1. Hệ số góc của dây cung là $(27 - 0)/3 = 9$, và $3c^2 = 9$ cho $c = \sqrt3$, nghiệm duy nhất trong $(0, 3)$.
2. Với $x > 0$, định lý áp dụng cho $\sqrt{1 + t}$ trên $[0, x]$ cho $\sqrt{1 + x} - 1 = x/\big(2\sqrt{1 + c}\big)$ với $0 < c < x$. Vì $\sqrt{1 + c} > 1$, biểu thức này nhỏ hơn $x/2$.
3. Gọi $f(t)$ là quãng đường tính bằng kilômét sau $t$ giờ, trên $[0, \tfrac76]$. Vận tốc trung bình là $100/\tfrac76 = \tfrac{600}7 > 85.7$. Theo định lý giá trị trung bình, $f'(c) = \tfrac{600}7$ tại một thời điểm $c$ nào đó.
:::

::: answer chk:mvt-consequences
1. Đạo hàm $3x^2 + 1$ dương, nên hàm tăng ngặt theo @prop:derivative-sign-monotone.
2. $f'(x) = 3x^2 - 12 = 3(x - 2)(x + 2)$. Hàm tăng trên $(-\infty, -2]$ và trên $[2, \infty)$, và giảm trên $[-2, 2]$. Hàm có cực đại địa phương $f(-2) = 16$ và cực tiểu địa phương $f(2) = -16$.
3. $(x^2 + x)' = 2x + 1$, nên theo @cor:mvt-same-derivative, $f(x) = x^2 + x + C$, và $f(0) = 3$ cho $f(x) = x^2 + x + 3$.
:::

::: answer chk:mvt-darboux
1. Không. Trên $[-1, 1]$, ta sẽ có $f'(-1) = 0$ và $f'(1) = 1$, và theo @prop:darboux, giá trị $\tfrac12$ phải được nhận ở giữa. Nhưng nó không được nhận.
2. Với $x > 0$, $f'(x) = 3x^2$, và với $x < 0$, $f'(x) = -3x^2$. Cả hai dần tới 0 khi $x \to 0$, và $f$ liên tục tại 0. Theo @prop:mvt-derivative-limit áp dụng cho từng phía, $f'(0) = 0$.
3. Giá trị 0 nằm ngặt giữa $f'(0) = -1$ và $f'(2) = 3$. Áp dụng @prop:darboux trên $[0, 2]$.
:::

::: answer chk:mvt-lhopital
1. Thương của các đạo hàm là $\tfrac13 (1 + x)^{-2/3}$, dần tới $\tfrac13$.
2. Thương của các đạo hàm là $4x^3/(3x^2)$, dần tới $\tfrac{32}{12} = \tfrac83$.
3. Đặt $f(x) = (1 + x)^{1/2} - 1 - x/2 + x^2/8$ và $g(x) = x^3$. Khi đó $f'(x) = \tfrac12 (1 + x)^{-1/2} - \tfrac12 + \tfrac x4$, $f''(x) = -\tfrac14 (1 + x)^{-3/2} + \tfrac14$ và $f'''(x) = \tfrac38 (1 + x)^{-5/2}$. Các hàm $f$, $f'$, $f''$ dần tới 0 tại 0, và $g' = 3x^2$, $g'' = 6x$ khác 0 khi $x \ne 0$. Thương cuối cùng $f'''/g''' = \tfrac38 (1 + x)^{-5/2}/6$ dần tới $\tfrac1{16}$, và thương ban đầu cũng vậy.
:::

::: answer chk:mvt-convex
1. Có. Đạo hàm cấp hai là $12x^2 \ge 0$, nên hàm lồi theo @prop:convex-second-derivative.
2. Đạo hàm cấp hai là $6x$. Vậy $x^3 - 3x$ lồi trên $(0, \infty)$ và lõm trên $(-\infty, 0)$.
3. Bất đẳng thức Jensen cho $x^2$ với các trọng số $\tfrac13$ cho $\big((a + b + c)/3\big)^2 \le (a^2 + b^2 + c^2)/3$. Nhân với 9.
:::

::: answer chk:mvt-sketch
1. $f'(x) = 4x^3 - 12x^2 = 4x^2(x - 3)$, biểu thức này $\le 0$ khi $x \le 3$ và $> 0$ khi $x > 3$. Vậy $f$ đi xuống trên $(-\infty, 3]$ và đi lên trên $[3, \infty)$, với giá trị nhỏ nhất $f(3) = -27$. Tiếp theo, $f''(x) = 12x^2 - 24x = 12x(x - 2)$. Vậy $f$ lồi trên $(-\infty, 0]$ và trên $[2, \infty)$ và lõm trên $[0, 2]$, với các điểm uốn 0 và 2, tại đó $f(0) = 0$ và $f(2) = -16$. Khi $x \to \pm\infty$, $f(x) \to \infty$.
2. Không. Vì $f(x) = x^3(x - 4)$, ta có $f(x) > 0$ khi $x < 0$ và $f(x) < 0$ khi $0 < x < 4$. Điểm 0 là một điểm uốn có tiếp tuyến nằm ngang.
:::

## Bài tập

::: solution exr:mvt-extrema-practice
1. $f'(x) = 3x^2 - 12x + 9 = 3(x - 1)(x - 3)$. Các giá trị là $f(0) = 0$, $f(1) = 4$, $f(3) = 0$ và $f(4) = 4$. Giá trị lớn nhất là 4, đạt tại 1 và tại 4, và giá trị nhỏ nhất là 0, đạt tại 0 và tại 3.
2. $f'(x) = 1 - 4/x^2$, bằng 0 tại 2. Các giá trị là $f(1) = 5$, $f(2) = 4$ và $f(4) = 5$. Giá trị lớn nhất là 5, đạt tại 1 và tại 4, và giá trị nhỏ nhất là 4, đạt tại 2.
3. Trên $(-1, 1)$, $f'(x) = \sqrt{1 - x^2} - x^2/\sqrt{1 - x^2} = (1 - 2x^2)/\sqrt{1 - x^2}$, bằng 0 tại $\pm 1/\sqrt2$. Các giá trị là $f(\pm 1/\sqrt2) = \pm\tfrac12$ và $f(\pm 1) = 0$. Giá trị lớn nhất là $\tfrac12$, đạt tại $1/\sqrt2$, và giá trị nhỏ nhất là $-\tfrac12$, đạt tại $-1/\sqrt2$.
:::

::: solution exr:mvt-rolle-practice
1. $f(1) = 0 = f(3)$ và $f'(x) = 2x - 4$, nên $c = 2$.
2. Dây cung có hệ số góc $(6 - 0)/2 = 3$, và $3c^2 - 1 = 3$ cho $c = 2/\sqrt3 \approx 1.155$.
3. Dây cung có hệ số góc $(\tfrac13 - 1)/2 = -\tfrac13$, và $-1/c^2 = -\tfrac13$ cho $c = \sqrt3$.
4. Dây cung có hệ số góc $(2 - 1)/3 = \tfrac13$, nhưng $f'$ bằng $-1$ hoặc $1$. Không có $c$ nào. Định lý không áp dụng được, vì $|x|$ không khả vi tại $0 \in (-1, 2)$.
:::

::: solution exr:mvt-bounds
1. Trên $[1, \infty)$, đạo hàm $1/(2\sqrt x)$ không vượt quá $\tfrac12$. Áp dụng @prop:mvt-lipschitz với $M = \tfrac12$.
2. Định lý giá trị trung bình cho $\sqrt[3]{x}$ trên $[27, 28]$ cho $\sqrt[3]{28} - 3 = \tfrac13 c^{-2/3}$ với $27 < c < 28$. Ở đây $9 = 27^{2/3} < c^{2/3} < 28^{2/3} < 64^{2/3} = 16$. Vậy $\tfrac1{48} < \tfrac13 c^{-2/3} < \tfrac1{27}$.
3. Với $x \ne y$, có một $c$ nằm giữa chúng với $|\sin x - \sin y| = |\cos c|\,|x - y| \le |x - y|$.
:::

::: solution exr:mvt-monotone-practice
1. $f'(x) = 3x^2 - 6x - 9 = 3(x - 3)(x + 1)$. Hàm tăng trên $(-\infty, -1]$ và trên $[3, \infty)$ và giảm trên $[-1, 3]$, với cực đại địa phương $f(-1) = 6$ và cực tiểu địa phương $f(3) = -26$.
2. $f'(x) = 4x^3 - 16x = 4x(x - 2)(x + 2)$. Hàm giảm trên $(-\infty, -2]$ và trên $[0, 2]$ và tăng trên $[-2, 0]$ và trên $[2, \infty)$. Hàm có các cực tiểu địa phương $f(\pm 2) = -16$ và một cực đại địa phương $f(0) = 0$.
3. $f'(x) = (4 - x^2)/(x^2 + 4)^2$. Hàm giảm trên $(-\infty, -2]$ và trên $[2, \infty)$ và tăng trên $[-2, 2]$, với cực tiểu địa phương $f(-2) = -\tfrac14$ và cực đại địa phương $f(2) = \tfrac14$.
4. Đạo hàm $5x^4 + 3x^2 + 1 \ge 1$ dương, nên @prop:derivative-sign-monotone áp dụng được.
:::

::: solution exr:mvt-lhopital-practice
1. Quy tắc cho $(3x^2 - 3)/(2x - 2)$, lại có dạng $0/0$, và dùng thêm một lần nữa cho $6x/2 \to 3$. Vậy giới hạn bằng 3. Để kiểm tra, thương bằng $(x - 1)^2(x + 2)/(x - 1)^2 = x + 2$.
2. Thương của các đạo hàm là $\tfrac12 (1 + x)^{-1/2} + \tfrac12 (1 - x)^{-1/2}$, dần tới 1.
3. Thương của các đạo hàm là $\tfrac13 x^{-2/3}$, dần tới $\tfrac13 \cdot \tfrac14 = \tfrac1{12}$.
4. Thương của các đạo hàm là $3\cos 3x/(5\cos 5x)$, dần tới $\tfrac35$.
:::

::: solution exr:mvt-poly-roots
1. Với $n = 0$, đa thức là một hằng số khác 0, không có nghiệm. Giả sử khẳng định đúng với $n$, và cho $p$ có bậc $n + 1$. Giả sử $p$ có $n + 2$ nghiệm $r_0 < r_1 < \dots < r_{n+1}$. Theo @thm:rolle trên mỗi $[r_{i-1}, r_i]$, đạo hàm $p'$ có một nghiệm trong mỗi khoảng mở $(r_{i-1}, r_i)$ trong $n + 1$ khoảng đó, và các nghiệm này phân biệt. Nhưng $p'$ có bậc $n$, với hệ số cao nhất $(n + 1)a \ne 0$, trong đó $a$ là hệ số cao nhất của $p$. Điều này mâu thuẫn với khẳng định cho $n$.
2. Đặt $f(x) = x^4 + 4x + c$. Khi đó $f'(x) = 4x^3 + 4 = 4(x + 1)(x^2 - x + 1)$, và $x^2 - x + 1 = (x - \tfrac12)^2 + \tfrac34 > 0$. Vậy $f'$ có nghiệm duy nhất $-1$. Ba nghiệm của $f$ sẽ cho hai nghiệm của $f'$ theo định lý Rolle.
:::

::: solution exr:mvt-exp-unique
1. Hàm $f$ liên tục, nên $|f|$ có giá trị lớn nhất $M$ trên $[0, \tfrac12]$ theo @thm:extreme-value. Với $0 < x \le \tfrac12$, định lý giá trị trung bình cho một $\xi \in (0, x)$ với $f(x) = f(x) - f(0) = f'(\xi) x = f(\xi) x$. Vậy $|f(x)| \le M \cdot \tfrac12$. Lấy giá trị lớn nhất ở vế trái, ta được $M \le M/2$, nên $M = 0$.
2. Giả sử $f = 0$ trên $[0, k/2]$. Trên $[k/2, (k + 1)/2]$, cùng lập luận đó, với $f(k/2) = 0$ thay cho $f(0) = 0$, cho $f = 0$ trên khoảng này. Bằng quy nạp, $f = 0$ trên $[0, \infty)$. Trên $[-\tfrac12, 0]$, định lý cho $|f(x)| = |f(\xi)|\,|x| \le M/2$ theo cùng cách, và quy nạp về bên trái cho $f = 0$ trên $(-\infty, 0]$.
3. Nếu $f' = f$ và $g' = g$ với $f(0) = g(0)$, thì $h = f - g$ thỏa mãn $h' = h$ và $h(0) = 0$. Theo phần 2, $h = 0$.
:::

::: solution exr:mvt-inequalities
1. Đặt $g(x) = 1 + \tfrac x2 - \sqrt{1 + x}$. Khi đó $g(0) = 0$ và $g'(x) = \tfrac12 - \tfrac1{2\sqrt{1 + x}} \ge 0$ với $x \ge 0$, nên $g \ge 0$ trên $[0, \infty)$. Đặt $h(x) = \sqrt{1 + x} - 1 - \tfrac x2 + \tfrac{x^2}8$. Khi đó $h(0) = 0$, $h'(x) = \tfrac1{2\sqrt{1 + x}} - \tfrac12 + \tfrac x4$ với $h'(0) = 0$, và $h''(x) = \tfrac14 - \tfrac14 (1 + x)^{-3/2} \ge 0$ với $x \ge 0$. Vậy $h'$ tăng và $h' \ge 0$, rồi $h$ tăng và $h \ge 0$.
2. Định lý giá trị trung bình cho $\sqrt x$ trên $[a, b]$ cho $\sqrt b - \sqrt a = (b - a)/(2\sqrt c)$ với $a < c < b$, và $\sqrt a < \sqrt c < \sqrt b$.
3. Đặt $g(x) = (1 + x)^r - 1 - rx$ trên $(-1, \infty)$. Theo @cor:der-rational-power và quy tắc dây chuyền, $g'(x) = r\big((1 + x)^{r - 1} - 1\big)$. Với $r = 1$, $g = 0$. Với $r > 1$, hàm $t^{r - 1}$ có đạo hàm $(r - 1)t^{r - 2} > 0$ trên $(0, \infty)$, nên nó tăng ngặt, với giá trị 1 tại 1. Vậy $g' < 0$ trên $(-1, 0)$ và $g' > 0$ trên $(0, \infty)$, và $g(x) \ge g(0) = 0$.
:::

::: solution exr:mvt-cauchy-practice
1. Định lý đòi hỏi $(8 - 1) \cdot 2c = (4 - 1) \cdot 3c^2$, tức là $14c = 9c^2$, nên $c = \tfrac{14}9 \approx 1.556$.
2. Với $f$, $3c_1^2 = 7$ cho $c_1 = \sqrt{7/3} \approx 1.528$. Với $g$, $2c_2 = 3$ cho $c_2 = 1.5$. Chia $f(2) - f(1) = f'(c_1)$ cho $g(2) - g(1) = g'(c_2)$, ta được $\tfrac73 = 3c_1^2/(2c_2)$. Hai điểm khác nhau, và với $c_1 = c_2 = c$, phương trình $3c/2 = \tfrac73$ cho điểm $\tfrac{14}9$ của phần 1, điểm mà không định lý riêng rẽ nào cho.
:::

::: solution exr:mvt-convex-practice
1. $(x^4 - 6x^2)'' = 12x^2 - 12 = 12(x - 1)(x + 1)$. Hàm lồi trên $(-\infty, -1]$ và trên $[1, \infty)$ và lõm trên $[-1, 1]$, với các điểm uốn $\pm 1$. Với $f(x) = 1/(1 + x^2)$, ta có $f'(x) = -2x(1 + x^2)^{-2}$ và
$$ f''(x) = \frac{-2(1 + x^2) + 8x^2}{(1 + x^2)^3} = \frac{6x^2 - 2}{(1 + x^2)^3} . $$
Vậy $f$ lồi khi $|x| \ge 1/\sqrt3$ và lõm trên $[-1/\sqrt3, 1/\sqrt3]$, với các điểm uốn $\pm 1/\sqrt3$.
2. Cộng các bất đẳng thức @eq:mvt-convex cho $f$ và cho $g$, ta được bất đẳng thức cho $f + g$. Đặt $m = \max(f, g)$ và $z = tx + (1 - t)y$. Khi đó $f(z) \le t f(x) + (1 - t) f(y) \le t m(x) + (1 - t) m(y)$, và điều tương tự đúng cho $g(z)$. Vậy $m(z) \le t m(x) + (1 - t) m(y)$.
3. Giả sử $f(x) \ge f(c)$ khi $|x - c| < \delta$, và cho $y \in I$. Với $t \in (0, 1)$ đủ nhỏ, điểm $z = (1 - t)c + t y$ thỏa mãn $|z - c| < \delta$. Khi đó $f(c) \le f(z) \le (1 - t) f(c) + t f(y)$, nên $t f(c) \le t f(y)$, và $f(c) \le f(y)$.
:::

::: solution exr:mvt-cancellation
1. Trong Python, với `math.sqrt`, các giá trị của $q(10^{-k})$ với $k = 1, \dots, 10$ xấp xỉ $-0.119115$, $-0.124379$, $-0.124938$, $-0.124994$, $-0.1249997$, $-0.124941$, $-0.119205$, $-0.303874$, $41.37$ và $413.70$. Các giá trị tiến gần $-0.125$ cho đến $k = 5$, rồi sau đó rời xa nó.
2. Giá trị $\sqrt{1 + x}$ tính được có sai số tuyệt đối khoảng $10^{-16}$. Phép trừ hai số gần bằng nhau $\sqrt{1 + x}$ và $1 + x/2$ giữ nguyên sai số này, và phép chia cho $x^2 = 10^{-2k}$ nhân nó lên $10^{2k}$ lần. Vậy sai số của $q$ khoảng $10^{2k - 16}$: khoảng $10^{-4}$ với $k = 6$, $10^{-2}$ với $k = 7$, 1 với $k = 8$, và 100 với $k = 9$, đúng như quan sát được.
3. Đặt $s = \sqrt{1 + x}$, khi đó $s - 1 = x/(s + 1)$. Ta có
$$ s - 1 - \frac x2 = \frac{x}{s + 1} - \frac x2 = \frac{x(1 - s)}{2(s + 1)} = -\frac{x^2}{2(s + 1)^2} . $$
Chia cho $x^2$. Công thức mới không có phép trừ hai số gần bằng nhau, và nó cho $-0.11911518298484527$ với $k = 1$ và $-0.12499999999375$ với $k = 10$, đúng đến mọi chữ số được viết ra.
:::

::: hint exr:mvt-positive-at-point
1. Thương tại 0 là $1 + 2h\sin(1/h)$, và $|2h\sin(1/h)| \le 2|h|$.
2. Với $x \ne 0$, $f'(x) = 1 + 4x\sin(1/x) - 2\cos(1/x)$. Tại $x_n = 1/(2\pi n)$, biểu thức này bằng $1 - 2 = -1$. Hàm $f'$ liên tục gần $x_n \ne 0$, nên $f' < 0$ trên một khoảng quanh $x_n$, nơi $f$ giảm. Và $x_n \to 0$.
:::

::: hint exr:mvt-darboux-monotone
1. Nếu $f'(x) < 0 < f'(y)$ tại hai điểm của $I$, thì @prop:darboux cho một nghiệm của $f'$ nằm giữa chúng. Vậy $f'$ giữ nguyên một dấu trên $I$; dùng @prop:derivative-sign-monotone.
2. Nếu $f'$ nhận cả hai giá trị, @prop:darboux sẽ cho một điểm với $f' = \tfrac12$. Vậy $f' = 0$ trên $I$ hoặc $f' = 1$ trên $I$. Sau đó dùng @cor:mvt-same-derivative.
:::

::: hint exr:mvt-jensen-amgm
1. Vì $\ln'' (x) = -1/x^2 < 0$, hàm $-\ln$ lồi theo @prop:convex-second-derivative, nên $\ln$ lõm. Bất đẳng thức Jensen cho $-\ln$ với các trọng số $1/n$ cho $\ln\big(\tfrac1n \sum x_i\big) \ge \tfrac1n \sum \ln x_i = \ln \sqrt[n]{x_1 \cdots x_n}$. Vì $\ln$ tăng ngặt, ta có điều phải chứng minh.
2. Vì $(-\ln)'$ tăng ngặt, chứng minh của @prop:convex-second-derivative cho các bất đẳng thức ngặt trong @lem:mvt-three-chords. Vậy @eq:mvt-convex cho $-\ln$ là ngặt khi $x \ne y$ và $0 < t < 1$. Làm theo phép quy nạp của @prop:jensen-finite với dạng ngặt này.
:::

::: hint exr:mvt-lhopital-infinity
1. Cho $\varepsilon > 0$ và lấy $y$ gần $a$ sao cho $|f'(t)/g'(t) - L| < \varepsilon$ khi $a < t < y$. Với $a < x < y$, định lý Cauchy trên $[x, y]$ cho một $c$ với $\big(f(x) - f(y)\big)/\big(g(x) - g(y)\big) = f'(c)/g'(c)$. Viết
$$ \frac{f(x)}{g(x)} = \frac{f(x) - f(y)}{g(x) - g(y)} \Big(1 - \frac{g(y)}{g(x)}\Big) + \frac{f(y)}{g(x)} , $$
và cho $x \to a^+$ với $y$ cố định. Khi đó $g(y)/g(x) \to 0$ và $f(y)/g(x) \to 0$.
2. Viết $x^r \ln x = \ln x / x^{-r}$. Thương của các đạo hàm là $(1/x)/(-r x^{-r-1}) = -x^r/r$, dần tới 0.
:::

::: hint exr:mvt-contraction
1. Nếu $f(u) = u$ và $f(v) = v$, thì $|u - v| = |f(u) - f(v)| \le q|u - v|$ theo @prop:mvt-lipschitz, nên $u = v$.
2. $|x_{n+1} - x_n| = |f(x_n) - f(x_{n-1})| \le q|x_n - x_{n-1}|$. Sau đó dùng @prop:cpl-geometric-steps và @thm:cauchy-criterion. Với giới hạn $p$, tính liên tục của $f$ cho $f(p) = \lim f(x_n) = \lim x_{n+1} = p$.
3. $|f'(x)| = 2|x|/(2 + x^2)^2$, và $(2 + x^2)^2 \ge 4(1 + x^2) \ge 8|x|$, nên lấy $q = \tfrac14$ là được. Các số hạng lặp là $x_1 = 0.5$, $x_2 = 0.4444$, $x_3 = 0.4551$, $x_4 = 0.4531$. Điểm bất động là nghiệm $0.45340$ của $x^3 + 2x - 1$.
:::

::: hint exr:mvt-convex-continuous
1. Với $c < x' < x$, @lem:mvt-three-chords cho $s(c, x') \le s(c, x)$. Với $w < c < x$, bổ đề cho $s(w, c) \le s(c, x)$. Một hàm đơn điệu bị chặn có các giới hạn một phía, như trong @prop:cont-monotone-one-sided. Đạo hàm bên trái là giới hạn của các hệ số góc tăng $s(w, c)$ khi $w \to c^-$, và mỗi hệ số góc này không vượt quá mỗi $s(c, x)$.
2. Nếu cả hai đạo hàm một phía tồn tại tại $c$, thì với $h$ nhỏ, $f(c + h) - f(c)$ bằng $h$ nhân với một thương bị chặn, nên nó dần tới 0.
3. $f(x) = 0$ khi $0 \le x < 1$ và $f(1) = 1$.
:::

::: hint exr:mvt-landau
1. Theo @prop:convex-second-derivative, $f(x) \ge f(c) + f'(c)(x - c)$ với mọi $x$ và $c$. Nếu $f'(c) \ne 0$, vế phải không bị chặn trên.
2. Ở đây $\varphi(0) = \psi(0) = 0$ và $\psi'(t) = 2t \ne 0$ trên $(0, 2h)$. Định lý Cauchy cho một $s \in (0, 2h)$ với $\varphi(2h)/(4h^2) = \big(f'(x + s) - f'(x)\big)/(2s)$, và định lý giá trị trung bình cho $f'$ trên $[x, x + s]$ biến vế phải thành $f''(\xi)/2$.
3. Từ phần 2, $2h|f'(x)| \le |f(x + 2h)| + |f(x)| + 2h^2 M_2 \le 2M_0 + 2h^2 M_2$. Nếu $M_2 > 0$, lấy $h = \sqrt{M_0/M_2}$. Nếu $M_2 = 0$, cho $h \to \infty$.
:::
