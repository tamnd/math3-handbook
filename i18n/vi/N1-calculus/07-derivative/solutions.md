---
title: Lời giải
source: content/N1-calculus/07-derivative/solutions.md
source_hash: "a361b92f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:der-definition
1. Tỉ sai phân là $\big((2 + h)^2 - 3(2 + h) - (4 - 6)\big)/h = (h + h^2)/h = 1 + h$, dần tới 1. Vậy $f'(2) = 1$.
2. Đạo hàm của $1/x$ tại 2 là $-\tfrac14$, nên tiếp tuyến là $y = \tfrac12 - \tfrac14(x - 2) = 1 - \tfrac x4$.
3. Ở đây $f(1) = 1$ và $f(1 + h) = |h| + 1 + h$, nên tỉ sai phân là $(|h| + h)/h$. Nó bằng 2 khi $h > 0$ và bằng 0 khi $h < 0$. Vậy $f'_+(1) = 2$ và $f'_-(1) = 0$.
:::

::: answer chk:der-linear
1. Tiếp tuyến của $1/x$ tại 1 cho $1/(1 + h) \approx 1 - h$, nên $1/1.02 \approx 0.98$. Sai số là $h^2/(1 + h) = 0.0004/1.02 < 0.0004$. Thật ra $1/1.02 = 0.98039\dots$.
2. $(1 + h)^2 = 1 + 2h + h \cdot h$, nên $\varepsilon(h) = h$.
3. Giả sử $|h| = Lh + h\,\varepsilon(h)$. Với $h > 0$, chia cho $h$ ta được $1 = L + \varepsilon(h)$, nên $L = 1$ khi lấy giới hạn $h \to 0^+$. Với $h < 0$, ta được $-1 = L + \varepsilon(h)$, nên $L = -1$. Hai điều này không thể cùng đúng.
:::

::: answer chk:der-continuity
1. Với $x > 2$ gần 2, $f(x) = x^2 - 4$, và tỉ sai phân là $(4h + h^2)/h \to 4$. Với $x < 2$ gần 2, $f(x) = 4 - x^2$, và tỉ sai phân là $(-4h - h^2)/h \to -4$. Vậy $f'_+(2) = 4$ và $f'_-(2) = -4$, và $f$ không khả vi tại 2.
2. $f(1) = 1$. Từ bên phải, tỉ sai phân là $\big(2(1 + h) - 1 - 1\big)/h = 2$, và từ bên trái, nó là $\big((1 + h)^2 - 1\big)/h = 2 + h \to 2$. Vậy $f'(1) = 2$.
3. Có. Tỉ sai phân là $h|h|/h = |h|$, dần tới 0. Vậy đạo hàm tại 0 bằng 0.
:::

::: answer chk:der-rules
1. Theo quy tắc thương, đạo hàm là
$$ \frac{(3x^2 - 2)(x^2 + 1) - (x^3 - 2x) \cdot 2x}{(x^2 + 1)^2} = \frac{x^4 + 5x^2 - 2}{(x^2 + 1)^2} . $$
2. $\big((2x + 1)^5\big)' = 5(2x + 1)^4 \cdot 2 = 10(2x + 1)^4$, với hệ số của $x^4$ là $10 \cdot 2^4 = 160$. Khai triển của $(2x + 1)^5$ bắt đầu bằng $32x^5$, có đạo hàm $160x^4$, và các số hạng bậc thấp hơn không cho số hạng nào chứa $x^4$.
3. Quy tắc dây chuyền cho $(2x - 2)/\big(2\sqrt{x^2 - 2x + 5}\big) = (x - 1)/\sqrt{x^2 - 2x + 5}$. Vì $x^2 - 2x + 5 = (x - 1)^2 + 4 \ge 4$, căn bậc hai chỉ được lấy tại các số dương, nơi nó khả vi.
:::

::: answer chk:der-inverse
1. $f$ tăng ngặt vì là tổng của các hàm tăng ngặt. $f(1) = 2$ và $f'(x) = 5x^4 + 2$, nên $g'(2) = 1/f'(1) = \tfrac17$.
2. $(x^{2/3})' = \tfrac23 x^{-1/3}$. Theo quy tắc dây chuyền, $\big((x^2 + 1)^{1/3}\big)' = \tfrac13 (x^2 + 1)^{-2/3} \cdot 2x = \dfrac{2x}{3(x^2 + 1)^{2/3}}$.
3. $x^2$ không đơn điệu trên $(-1, 1)$: $f(-\tfrac12) = f(\tfrac12)$. Vậy nó không có hàm ngược trên khoảng này.
:::

::: answer chk:der-higher
1. $f(x) = (1 - x)^{-1}$, nên $f'(x) = (1 - x)^{-2}$, $f''(x) = 2(1 - x)^{-3}$, và bằng quy nạp $f^{(n)}(x) = n!/(1 - x)^{n + 1}$.
2. $f'(x) = 3x^2$ khi $x > 0$ và bằng $0$ khi $x < 0$; tại 0, tỉ sai phân là $h^2$ hoặc 0, nên $f'(0) = 0$. Tiếp theo, $f''(x) = 6x$ khi $x > 0$ và bằng $0$ khi $x \le 0$, vì $f'(h)/h$ là $3h$ hoặc 0. Vậy $f''$ liên tục và $f$ thuộc lớp $C^2$. Tại 0, tỉ sai phân $f''(h)/h$ bằng 6 khi $h > 0$ và bằng 0 khi $h < 0$, nên $f'''(0)$ không tồn tại, và $f$ không thuộc lớp $C^3$.
3. Lấy đạo hàm $(fg)'' = f''g + 2f'g' + fg''$ bằng quy tắc tích: $f'''g + f''g' + 2f''g' + 2f'g'' + f'g'' + fg''' = f'''g + 3f''g' + 3f'g'' + fg'''$.
:::

## Bài tập

::: solution exr:der-definition-practice
1. Tỉ sai phân là $\big((a + h)^2 + 3(a + h) - a^2 - 3a\big)/h = 2a + 3 + h$, nên $f'(a) = 2a + 3$.
2. Tỉ sai phân là $\frac1h\big(\frac{1}{a + h + 1} - \frac{1}{a + 1}\big) = \frac{-1}{(a + 1)(a + h + 1)}$, nên $f'(a) = -1/(a + 1)^2$.
3. Tỉ sai phân là $\dfrac{\sqrt a - \sqrt{a + h}}{h \sqrt a \sqrt{a + h}} = \dfrac{-1}{\sqrt a \sqrt{a + h}\,\big(\sqrt a + \sqrt{a + h}\big)}$, nên $f'(a) = -1/(2a\sqrt a)$.
4. Theo định lý nhị thức, tỉ sai phân là $4a^3 + 6a^2 h + 4a h^2 + h^3$, nên $f'(a) = 4a^3$.
:::

::: solution exr:der-tangent-lines
1. $f'(x) = 3x^2 - 1$, nên $f'(1) = 2$ và tiếp tuyến là $y = 2x - 2$. Khi đó $x^3 - x - (2x - 2) = x^3 - 3x + 2 = (x - 1)^2 (x + 2)$, nên đường thẳng cắt đồ thị thêm một lần tại $(-2, -6)$.
2. Tiếp tuyến tại $(t, t^2)$ là $y = t^2 + 2t(x - t) = 2tx - t^2$. Nó đi qua $(0, -1)$ khi $t^2 = 1$. Vậy các điểm là $(1, 1)$ và $(-1, 1)$, và các tiếp tuyến là $y = 2x - 1$ và $y = -2x - 1$.
:::

::: solution exr:der-rules-practice
1. Theo quy tắc tích, $2x(x^3 - x) + (x^2 + 1)(3x^2 - 1) = 5x^4 - 1$. Để kiểm tra, tích bằng $x^5 - x$.
2. Theo quy tắc thương, $\dfrac{-(1 + x) - (1 - x)}{(1 + x)^2} = \dfrac{-2}{(1 + x)^2}$ với $x \ne -1$.
3. Theo quy tắc tích và quy tắc dây chuyền, $2x\sqrt{1 - x} - \dfrac{x^2}{2\sqrt{1 - x}} = \dfrac{4x - 5x^2}{2\sqrt{1 - x}}$ với $x < 1$.
4. Theo quy tắc dây chuyền, quy tắc lũy thừa và quy tắc thương, $3\Big(\dfrac{x + 1}{x - 1}\Big)^2 \cdot \dfrac{-2}{(x - 1)^2} = \dfrac{-6(x + 1)^2}{(x - 1)^4}$ với $x \ne 1$.
:::

::: solution exr:der-one-sided
1. $f(x) = x^2 - 1$ khi $|x| \ge 1$ và $f(x) = 1 - x^2$ khi $|x| < 1$. Gần mỗi $x \ne \pm 1$, hàm trùng với một trong hai đa thức này, nên nó khả vi tại đó. Tại 1, tỉ sai phân bên phải là $(2h + h^2)/h \to 2$ và tỉ sai phân bên trái là $(-2h - h^2)/h \to -2$. Tại $-1$, tỉ sai phân bên phải là $(2h - h^2)/h \to 2$ và tỉ sai phân bên trái là $(-2h + h^2)/h \to -2$. Vậy $f$ khả vi tại mọi điểm trừ $\pm 1$.
2. Theo @thm:differentiable-continuous, $g$ phải liên tục tại 1, nên $a + b = 1$. Khi đó tỉ sai phân bên phải là $\big(a(1 + h) + b - 1\big)/h = a$ và tỉ sai phân bên trái dần tới 2. Vậy $a = 2$ và $b = -1$.
:::

::: solution exr:der-higher-practice
1. $f'(x) = x(1 + x^2)^{-1/2}$ và $f''(x) = (1 + x^2)^{-1/2} - x^2 (1 + x^2)^{-3/2} = (1 + x^2)^{-3/2}$.
2. $f'(x) = -2(2x + 1)^{-2}$, $f''(x) = 2 \cdot 2^2 (2x + 1)^{-3}$, và bằng quy nạp $f^{(n)}(x) = (-1)^n \, n! \, 2^n / (2x + 1)^{n + 1}$.
3. $p''(1) = 2a = 4$ cho $a = 2$, $p'(1) = 2a + b = 3$ cho $b = -1$, và $p(1) = a + b + c = 2$ cho $c = 1$. Vậy $p(x) = 2x^2 - x + 1$.
:::

::: solution exr:der-integer-powers
1. $(1/x^m)' = -m x^{m - 1}/x^{2m} = -m x^{-m - 1}$.
2. Cho $a \ne 0$ và $0 < |h| < |a|$, để $u = a + h$ cùng dấu với $a$. Với $v = a$,
$$ \frac1h \Big( \frac{1}{u^m} - \frac{1}{v^m} \Big) = \frac{v^m - u^m}{h \, u^m v^m} = - \frac{u^{m - 1} + u^{m - 2} v + \dots + v^{m - 1}}{u^m v^m} , $$
vì $u - v = h$. Khi $h \to 0$, ta có $u \to a$, tử số dần tới $m a^{m - 1}$ và mẫu số dần tới $a^{2m}$. Giới hạn là $-m a^{-m - 1}$.

Với $n \ge 1$, quy tắc chính là @prop:power-rule, với $n = 0$ cả hai vế đều bằng 0, và với $n = -m < 0$ nó là kết quả ở trên.
:::

::: solution exr:der-x2-sin
1. Với $x \ne 0$, quy tắc tích và quy tắc dây chuyền cùng với $(1/x)' = -1/x^2$ cho $k'(x) = 2x \sin(1/x) + x^2 \cos(1/x) \cdot (-1/x^2) = 2x \sin(1/x) - \cos(1/x)$.
2. Tại $x_n = 1/(2\pi n)$ ta có $k'(x_n) = 0 - 1 = -1$, và tại $y_n = 1/(2\pi n + \pi)$ ta có $k'(y_n) = 0 + 1 = 1$. Cả hai dãy đều dần tới 0, nên theo @thm:sequential-criterion, $k'$ không có giới hạn tại 0.
3. $k'$ tồn tại tại mọi điểm, theo phần 1 và $k'(0) = 0$. Nó không liên tục tại 0, vì nó không có giới hạn tại đó. Vậy $k$ không thuộc lớp $C^1$.
4. Cho $m(x) = x^3 \sin(1/x)$ với $m(0) = 0$. Tại 0, tỉ sai phân là $h^2 \sin(1/h)$, với $|h^2 \sin(1/h)| \le h^2$, nên $m'(0) = 0$. Với $x \ne 0$, $m'(x) = 3x^2 \sin(1/x) - x\cos(1/x)$, và $|m'(x)| \le 3x^2 + |x| \to 0$. Vậy $m'$ liên tục tại 0, và tại các điểm khác theo các quy tắc về tính liên tục.
:::

::: solution exr:der-quotient-compute
1. Chạy bằng Go hoặc Python cho các sai số $3.1 \cdot 10^{-1}$, $3.0 \cdot 10^{-2}$, và cứ thế, giảm đi 10 lần ở mỗi bước cho đến khoảng $4 \cdot 10^{-9}$ tại $h = 10^{-8}$. Sau đó chúng tăng lên: khoảng $2.5 \cdot 10^{-7}$ với $h = 10^{-9}$ đến $10^{-11}$, khoảng $2.4 \cdot 10^{-3}$ tại $h = 10^{-13}$, và $3$ tại $h = 10^{-16}$, khi $1 + h$ được làm tròn thành 1 và tỉ sai phân bằng 0. Với $h$ lớn, sai số của tỉ sai phân chính xác chiếm ưu thế. Với $h$ nhỏ, phép trừ $f(1 + h) - f(1)$ làm mất gần hết các chữ số, và phép chia cho $h$ khuếch đại sai số làm tròn.
2. Tỉ sai phân chính xác là $\big((1 + h)^3 - 1\big)/h = 3 + 3h + h^2$, nên sai số của nó là $3h + h^2$. Các số $1 + h$, $f(1 + h)$ và $f(1)$ đều gần 1, và mỗi số mang một sai số làm tròn khoảng $10^{-16}$. Các sai số này không triệt tiêu nhau trong hiệu, và sau phép chia cho $h$, chúng có cỡ $10^{-16}/h$. Tổng $3h + 10^{-16}/h$ nhỏ nhất khi $3h = 10^{-16}/h$, tức là $h \approx 6 \cdot 10^{-9}$, với tổng sai số gần $10^{-8}$. Điều này khớp với phần 1.
3. $(1 + h)^3 - (1 - h)^3 = 6h + 2h^3$, nên tỉ sai phân đối xứng đúng bằng $3 + h^2$, với sai số $h^2$. Tổng $h^2 + 10^{-16}/h$ nhỏ nhất khi $h \approx 4 \cdot 10^{-6}$, với sai số khoảng $10^{-10}$. Chạy chương trình cho các sai số gần $10^{-10}$ với $h$ từ $10^{-5}$ đến $10^{-7}$, tốt hơn một trăm lần so với tỉ sai phân một phía tốt nhất.
:::

::: solution exr:der-even-odd
1. Lấy đạo hàm hai vế của $f(-x) = f(x)$ bằng quy tắc dây chuyền: $-f'(-x) = f'(x)$, nên $f'$ là hàm lẻ. Với $f$ lẻ, $f(-x) = -f(x)$ cho $-f'(-x) = -f'(x)$, nên $f'$ là hàm chẵn.
2. Lấy đạo hàm hai vế của $f(x + p) = f(x)$ bằng quy tắc dây chuyền: $f'(x + p) \cdot 1 = f'(x)$.
3. $f(x) = x + 1$ có đạo hàm 1 là hàm chẵn, và $f(-x) = 1 - x \ne -f(x)$.
:::

::: solution exr:der-tangent-pair
1. Tiếp tuyến tại $(t, t^2)$ là $y = 2tx - t^2$. Nó đi qua $(1, -3)$ khi $-3 = 2t - t^2$, tức là $t^2 - 2t - 3 = (t - 3)(t + 1) = 0$. Vậy $t = 3$ hoặc $t = -1$, và các đường thẳng là $y = 6x - 9$ và $y = -2x - 1$.
2. Tại $(a, 1/a)$ với $a > 0$, tiếp tuyến là $y = 1/a - (x - a)/a^2 = 2/a - x/a^2$. Nó cắt trục $x$ tại $x = 2a$ và cắt trục $y$ tại $y = 2/a$. Tam giác có hai cạnh góc vuông $2a$ và $2/a$, nên diện tích của nó là $\tfrac12 \cdot 2a \cdot 2/a = 2$.
:::

::: solution exr:der-inverse-practice
1. Với $x < y$ ta có $x^3 < y^3$ và $3x < 3y$, nên $f(x) < f(y)$. Khi đó $f(1) = 5$ và $f(0) = 1$, và $f'(x) = 3x^2 + 3$. Vậy $g'(5) = 1/f'(1) = \tfrac16$ và $g'(1) = 1/f'(0) = \tfrac13$.
2. Theo @thm:inverse-derivative, $g'(y) = 1/f'(g(y))$. Quy tắc dây chuyền và quy tắc thương cho $g''(b) = -f''(g(b))\,g'(b)/f'(g(b))^2 = -f''(a)/f'(a)^3$. Ở đây $f''(x) = 6x$, nên $g''(5) = -6/6^3 = -\tfrac1{36}$.
:::

::: hint exr:der-caratheodory
1. Với $x \ne a$, hàm $\varphi$ phải là tỉ sai phân; đặt $\varphi(a) = f'(a)$. Với chiều ngược lại, tỉ sai phân bằng $\varphi(x)$ khi $x \ne a$.
2. $f(g(x)) - f(g(a)) = \psi(g(x))\big(g(x) - g(a)\big) = \psi(g(x))\,\varphi(x)\,(x - a)$. Thừa số $\psi(g(x))\varphi(x)$ liên tục tại $a$ theo @thm:composition-continuous và các quy tắc về tính liên tục, và giá trị của nó tại $a$ là $f'(b)g'(a)$. Không có phép chia nào cho $g(x) - g(a)$.
3. $f(x)g(x) - f(a)g(a) = \big(\varphi_f(x) g(x) + f(a) \varphi_g(x)\big)(x - a)$.
:::

::: hint exr:der-leibniz
1. Ở bước từ $n$ sang $n + 1$, lấy đạo hàm mỗi số hạng $f^{(k)} g^{(n - k)}$ bằng quy tắc tích và gom các số hạng chứa $f^{(k)} g^{(n + 1 - k)}$. Hệ số của chúng là $\binom nk + \binom n{k-1}$.
2. Lấy $f(x) = x^2$ và $g(x) = 1/(1 - x)$ với $g^{(j)}(x) = j!/(1 - x)^{j + 1}$. Chỉ còn lại các số hạng với $k \le 2$, và tổng của chúng là $\dfrac{n!}{(1 - x)^{n + 1}}\big(x^2 + 2x(1 - x) + (1 - x)^2\big) = \dfrac{n!}{(1 - x)^{n + 1}}$.
:::

::: hint exr:der-symmetric
1. Tỉ sai phân đối xứng là trung bình cộng của các tỉ sai phân với bước $h$ và $-h$. Với $|x|$ tại 0, nó bằng 0 với mọi $h$.
2. Với $\lambda_n = (y_n - a)/(y_n - x_n) \in (0, 1)$, thương bằng $\lambda_n Q(y_n - a) + (1 - \lambda_n) Q(x_n - a)$, trong đó $Q$ là tỉ sai phân tại $a$. Hãy trừ đi $f'(a) = \lambda_n f'(a) + (1 - \lambda_n) f'(a)$.
3. Lấy $y_n = 1/(2\pi n + \pi/2)$ và $x_n = 1/(2\pi n + 3\pi/2)$. Khi đó $f(y_n) = y_n^2$ và $f(x_n) = -x_n^2$, và thương dần tới $2/\pi$, trong khi $f'(0) = 0$.
:::

::: hint exr:der-only-at-zero
1. $|f(0)| \le 0$ cho $f(0) = 0$, và $|f(h)/h| \le |h|$.
2. Tại 0, dùng phần 1. Tại $a \ne 0$, các số hữu tỉ và các số vô tỉ dần tới $a$ cho các giá trị $a^2 \ne 0$ và 0, nên $f$ không liên tục tại $a$. Áp dụng @thm:differentiable-continuous.
3. Lấy $x^2(x - 1)^2$ tại các điểm hữu tỉ và 0 tại các điểm vô tỉ.
:::

::: hint exr:der-double-root
1. Khai triển mỗi lũy thừa $x^j = \big((x - a) + a\big)^j$ bằng định lý nhị thức, để $p(x) = \sum_k c_k (x - a)^k$. Khi đó $p(a) = c_0$ và $p'(a) = c_1$.
2. Áp dụng phần 1 cho $p(x) - mx - c$. Giá trị của nó tại $a$ bằng 0 khi đường thẳng đi qua $(a, p(a))$, và đạo hàm của nó tại $a$ bằng 0 khi $m = p'(a)$.
3. $x^4 - 2x^3 + 2x - 1 = (x - 1)^2 (x^2 - 1)$, nên tiếp tuyến tại 1 là $y = -2x + 1$. Với câu hỏi thứ hai, $x^4 - 2x^2 + 1 = (x^2 - 1)^2$, nên $y = -1$ tiếp xúc với đồ thị tại $x = 1$ và tại $x = -1$.
:::

::: hint exr:der-baire
Với $x \in I$, các giá trị $g_n(x)$ dần tới $f'(x)$, vì $1/n$ là một bước $h \to 0$. Cố định $\varepsilon > 0$ và một khoảng đóng $K$ nằm trong khoảng mở đã cho. Các tập $F_N = \{x \in K : |g_m(x) - g_n(x)| \le \varepsilon \text{ với mọi } m, n \ge N\}$ là tập đóng, và hợp của chúng là $K$. Nếu không có $F_N$ nào chứa một khoảng, bạn có thể chọn các khoảng đóng lồng nhau $K_1 \supseteq K_2 \supseteq \dots$ với $K_N$ rời $F_N$; điểm chung của chúng sẽ không thuộc $F_N$ nào. Vậy có một $F_N$ chứa một khoảng $J$, và trên $J$ bất đẳng thức $|f' - g_N| \le \varepsilon$ đúng. Vì $g_N$ liên tục, các giá trị của $f'$ trên một khoảng nhỏ hơn chênh nhau không quá $3\varepsilon$. Lặp lại với $\varepsilon = 1/k$ bên trong khoảng của bước trước, và lấy điểm chung của các khoảng lồng nhau.
:::
