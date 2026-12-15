---
title: Bài tập
source: content/N1-calculus/07-derivative/exercises.md
source_hash: "7b2a7c11"
translator: agent
reviewed_by: ""
---

::: exercise exr:der-definition-practice {level=1}
Tính $f'(a)$ từ @def:derivative, không dùng các quy tắc của @sec:der-rules.

1. $f(x) = x^2 + 3x$ tại mọi $a$.
2. $f(x) = 1/(x + 1)$ tại mọi $a \ne -1$.
3. $f(x) = 1/\sqrt x$ tại mọi $a > 0$.
4. $f(x) = x^4$ tại mọi $a$.
:::

::: exercise exr:der-tangent-lines {level=1}
1. Tìm tiếp tuyến của đồ thị $x^3 - x$ tại $(1, 0)$, và tìm điểm còn lại mà tiếp tuyến đó cắt đồ thị.
2. Tìm các điểm trên đồ thị $x^2$ mà tiếp tuyến tại đó đi qua điểm $(0, -1)$, và viết các tiếp tuyến này.
:::

::: exercise exr:der-rules-practice {level=1}
Tính đạo hàm của mỗi hàm sau trên tập mà hàm xác định, và nói rõ bạn đã dùng những quy tắc nào.

1. $(x^2 + 1)(x^3 - x)$.
2. $\dfrac{1 - x}{1 + x}$.
3. $x^2 \sqrt{1 - x}$ trên $(-\infty, 1)$.
4. $\Big(\dfrac{x + 1}{x - 1}\Big)^3$.
:::

::: exercise exr:der-one-sided {level=1}
1. Cho $f(x) = |x^2 - 1|$. Hàm $f$ khả vi tại những điểm nào? Tính các đạo hàm một phía tại $1$ và tại $-1$.
2. Cho $g(x) = x^2$ khi $x \le 1$ và $g(x) = ax + b$ khi $x > 1$. Tìm các số $a$ và $b$ để $g$ khả vi tại 1.
:::

::: exercise exr:der-higher-practice {level=1}
1. Tính $f''$ với $f(x) = \sqrt{1 + x^2}$.
2. Tính $f^{(n)}$ với $f(x) = 1/(2x + 1)$ trên $(-\tfrac12, \infty)$.
3. Tìm đa thức $p(x) = ax^2 + bx + c$ có $p(1) = 2$, $p'(1) = 3$ và $p''(1) = 4$.
:::

::: exercise exr:der-integer-powers {level=2}
Cho $m \ge 1$ là một số nguyên. Chứng minh $(x^{-m})' = -m x^{-m - 1}$ với $x \ne 0$ theo hai cách.

1. Bằng quy tắc thương và @prop:power-rule.
2. Từ @def:derivative, với hằng đẳng thức $u^m - v^m = (u - v)(u^{m - 1} + u^{m - 2} v + \dots + v^{m - 1})$.

Suy ra $(x^n)' = n x^{n - 1}$ với mọi số nguyên $n$, tại mọi $x \ne 0$.
:::

::: exercise exr:der-x2-sin {level=2}
Cho $k(x) = x^2 \sin(1/x)$ với $x \ne 0$ và $k(0) = 0$. Chương 16 định nghĩa $\sin$ và $\cos$ và chứng minh $\sin' = \cos$; hãy dùng điều này và $|\sin t| \le 1$.

1. Tính $k'(x)$ với $x \ne 0$. @sec:der-continuity đã chỉ ra rằng $k'(0) = 0$.
2. Chứng minh rằng $k'$ không có giới hạn tại 0. Hãy dùng các điểm $1/(2\pi n)$ và $1/(2\pi n + \pi)$.
3. Suy ra $k$ khả vi trên $\mathbb{R}$ nhưng không thuộc lớp $C^1$.
4. Chứng minh rằng $x^3 \sin(1/x)$, với giá trị 0 tại 0, thuộc lớp $C^1$ trên $\mathbb{R}$.
:::

::: exercise exr:der-quotient-compute {level=2 compute=true}
Viết một chương trình tính, trong `float64`, tỉ sai phân $q(h) = \big(f(1 + h) - f(1)\big)/h$ với $f(x) = x^3$ và $h = 10^{-1}, 10^{-2}, \dots, 10^{-16}$, và in ra sai số $|q(h) - 3|$.

1. Với $h$ nào thì sai số nhỏ nhất? Giải thích vì sao sai số lúc đầu giảm rồi sau đó tăng. Sai số làm tròn tương đối của một phép toán trong `float64` không vượt quá khoảng $1.1 \cdot 10^{-16}$.
2. Chứng minh rằng sai số của tỉ sai phân chính xác là $3h + h^2$, và việc làm tròn $f(1 + h) - f(1)$ thêm vào một sai số cỡ $10^{-16}/h$. Với $h$ nào thì tổng của $3h$ và $10^{-16}/h$ nhỏ nhất?
3. Làm lại với tỉ sai phân đối xứng $\big(f(1 + h) - f(1 - h)\big)/(2h)$. Chứng minh rằng sai số chính xác của nó là $h^2$, và tìm $h$ tốt nhất trong trường hợp này.
:::

::: exercise exr:der-even-odd {level=2}
1. Cho $f$ khả vi trên $\mathbb{R}$ và chẵn: $f(-x) = f(x)$ với mọi $x$. Chứng minh rằng $f'$ là hàm lẻ. Chứng minh rằng đạo hàm của một hàm lẻ là hàm chẵn.
2. Cho $f$ khả vi trên $\mathbb{R}$ với $f(x + p) = f(x)$ với mọi $x$. Chứng minh rằng $f'(x + p) = f'(x)$ với mọi $x$.
3. Cho ví dụ một hàm $f$ trên $\mathbb{R}$ có đạo hàm là hàm chẵn nhưng bản thân $f$ không phải hàm lẻ.
:::

::: exercise exr:der-tangent-pair {level=2}
1. Tìm hai đường thẳng đi qua điểm $(1, -3)$ và tiếp xúc với đồ thị $x^2$.
2. Chứng minh rằng mỗi tiếp tuyến của đồ thị $1/x$ với $x > 0$ tạo với hai trục tọa độ một tam giác, và mỗi tam giác như vậy có diện tích bằng 2.
:::

::: exercise exr:der-inverse-practice {level=2}
Cho $f(x) = x^3 + 3x + 1$.

1. Chứng minh rằng $f$ tăng ngặt trên $\mathbb{R}$, và gọi $g$ là hàm ngược của nó. Tính $g'(5)$ và $g'(1)$.
2. Cho $f$ khả vi hai lần với $f' \ne 0$, và cho $g = f^{-1}$. Chứng minh rằng $g''(b) = -f''(a)/f'(a)^3$ với $a = g(b)$. Tính $g''(5)$.
:::

::: exercise exr:der-caratheodory {level=3}
1. Chứng minh rằng $f$ khả vi tại $a$ khi và chỉ khi có một hàm $\varphi$, liên tục tại $a$, sao cho $f(x) - f(a) = \varphi(x)(x - a)$ với mọi $x$ gần $a$. Chứng minh rằng khi đó $\varphi(a) = f'(a)$.
2. Chứng minh @thm:chain-rule bằng dạng này. Với $f \circ g$, hãy viết $f(u) - f(b) = \psi(u)(u - b)$ và $g(x) - g(a) = \varphi(x)(x - a)$.
3. Chứng minh quy tắc tích bằng dạng này.
:::

::: exercise exr:der-leibniz {level=3}
1. Cho $f$ và $g$ khả vi $n$ lần trên một khoảng mở. Chứng minh quy tắc Leibniz
$$ (fg)^{(n)} = \sum_{k=0}^{n} \binom nk f^{(k)} g^{(n - k)} $$
bằng quy nạp theo $n$. Hãy dùng $\binom nk + \binom n{k-1} = \binom{n+1}k$.
2. Tính đạo hàm cấp $n$ của $x^2/(1 - x)$ trên $(-\infty, 1)$ với $n \ge 3$.
:::

::: exercise exr:der-symmetric {level=3}
Cho $f$ khả vi tại $a$.

1. Chứng minh rằng $\big(f(a + h) - f(a - h)\big)/(2h) \to f'(a)$ khi $h \to 0$. Dùng $|x|$ để chỉ ra rằng giới hạn này có thể tồn tại tại một điểm mà $f$ không khả vi.
2. Cho $x_n < a < y_n$ với $x_n \to a$ và $y_n \to a$. Chứng minh rằng $\big(f(y_n) - f(x_n)\big)/(y_n - x_n) \to f'(a)$. Hãy viết thương này thành trung bình có trọng số của hai tỉ sai phân tại $a$.
3. Chỉ ra rằng phần 2 có thể sai khi $a < x_n < y_n$. Hãy dùng $f(x) = x^2 \sin(1/x)$ với $f(0) = 0$ và $\sin$ của Chương 16, tại những điểm thích hợp gần 0.
:::

::: exercise exr:der-only-at-zero {level=3}
1. Cho $|f(x)| \le x^2$ với mọi $x$ gần 0. Chứng minh rằng $f$ khả vi tại 0 với $f'(0) = 0$.
2. Cho $f(x) = x^2$ với $x$ hữu tỉ và $f(x) = 0$ với $x$ vô tỉ. Chứng minh rằng $f$ khả vi tại 0 và không khả vi tại bất kỳ điểm nào khác.
3. Cho ví dụ một hàm khả vi tại đúng hai điểm $0$ và $1$.
:::

::: exercise exr:der-double-root {level=3}
Cho $p$ là một đa thức và $a$ là một số.

1. Chứng minh rằng $p(a) = p'(a) = 0$ khi và chỉ khi $p(x) = (x - a)^2 q(x)$ với một đa thức $q$ nào đó.
2. Suy ra đường thẳng $y = mx + c$ là tiếp tuyến của đồ thị $p$ tại $a$ khi và chỉ khi $(x - a)^2$ chia hết $p(x) - mx - c$.
3. Dùng phần 2 để tìm tiếp tuyến của $x^4 - 2x^3$ tại $x = 1$ mà không dùng đạo hàm, và kiểm tra lại bằng @prop:power-rule. Tìm đường thẳng tiếp xúc với đồ thị $x^4 - 2x^2$ tại hai điểm.
:::

::: exercise exr:der-baire {level=4 source=baire1899}
Cho $f$ khả vi trên một khoảng mở $I$. Đạo hàm $f'$ không nhất thiết liên tục (@exr:der-x2-sin). Chứng minh rằng tập các điểm của $I$ tại đó $f'$ liên tục là trù mật trong $I$: mỗi khoảng mở nằm trong $I$ chứa một điểm như vậy. Hãy dùng sự kiện $f'$ là giới hạn của các hàm liên tục $g_n(x) = n\big(f(x + 1/n) - f(x)\big)$, và tính chất khoảng lồng nhau của Chương 1.
:::
