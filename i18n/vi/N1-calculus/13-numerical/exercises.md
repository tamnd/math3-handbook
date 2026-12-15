---
title: Bài tập
source: content/N1-calculus/13-numerical/exercises.md
source_hash: "b9b2164b"
translator: agent
reviewed_by: ""
---

::: exercise exr:num-float-facts {level=1}
1. Khoảng cách giữa hai số dấu phẩy động kề nhau trong $[1024, 2048)$ là bao nhiêu?
2. Số nào trong các số $0.375$, $0.2$, $10^{20}$ và $2^{-1050}$ là số dấu phẩy động theo nghĩa của @def:num-float?
:::

::: exercise exr:num-contraction-check {level=1}
Xác định xem $g$ có phải là một ánh xạ co trên $I$ không. Nếu có, hãy đưa ra một hằng số $L$ và điểm bất động.

1. $g(x) = x/2 + 1/x$ trên $I = [1, 2]$.
2. $g(x) = x^2$ trên $I = [0, \tfrac13]$.
3. $g(x) = 1 + 1/x$ trên $I = [\tfrac32, 2]$.
4. $g(x) = x - x^3$ trên $I = [-\tfrac12, \tfrac12]$.
:::

::: exercise exr:num-trapezoid-hand {level=1}
Tích phân $\int_0^1 dx/(1 + x^2)$ bằng $\pi/4 = 0.785398\ldots$; Chương 16 chứng minh điều này.

1. Tính $T_2$, $T_4$ và $S_4$ dưới dạng phân số và dạng thập phân.
2. So sánh các sai số với các chặn của @thm:trapezoidal-error và @thm:simpson-error. Dùng $\lvert f'' \rvert \le 2$ và $\lvert f^{(4)} \rvert \le 24$ trên $[0, 1]$.
:::

::: exercise exr:num-panels {level=1}
@thm:trapezoidal-error đòi hỏi bao nhiêu đoạn con để tính $\ln 3 = \int_1^3 dx/x$ với sai số không quá $10^{-8}$? @thm:simpson-error đòi hỏi bao nhiêu?
:::

::: exercise exr:num-heron-newton {level=2}
Các máy tính thời đầu không có phép chia. Bài tập này tính $1/a$ với $a > 0$ chỉ bằng phép cộng và phép nhân.

1. Chứng minh rằng phương pháp Newton cho $f(x) = 1/x - a$ là $x_{n+1} = x_n (2 - a x_n)$.
2. Chứng minh rằng $1 - a x_{n+1} = (1 - a x_n)^2$. Suy ra rằng phép lặp hội tụ về $1/a$ khi và chỉ khi $0 < x_0 < 2/a$, và sự hội tụ là bậc hai.
:::

::: exercise exr:num-exactness {level=2}
1. Chứng minh @eq:num-simpson-panel: nếu $q$ là một đa thức bậc không quá 2 thì $\int_{c-h}^{c+h} q = \tfrac{h}{3} (q(c - h) + 4 q(c) + q(c + h))$. Đưa về trường hợp $c = 0$ và kiểm tra công thức với $1$, $t$ và $t^2$.
2. Chứng minh rằng công thức đúng với $t^3$ nhưng sai với $t^4$.
:::

::: exercise exr:num-cube-root {level=2}
1. Chứng minh rằng phương pháp Newton cho $x^3 - 2$ là $x_{n+1} = \tfrac13 (2 x_n + 2/x_n^2)$.
2. Tính $x_1$, $x_2$, $x_3$ dưới dạng phân số, xuất phát từ $x_0 = 1$, cùng các sai số của chúng.
3. Dùng @prop:num-newton-convex để chứng minh rằng phép lặp hội tụ về $\sqrt[3]{2}$ từ mọi $x_0 > 0$.
:::

::: exercise exr:num-richardson-difference {level=2}
Sai phân trung tâm $D(h) = (f(x + h) - f(x - h))/(2h)$ xấp xỉ $f'(x)$.

1. Dùng @thm:taylor-lagrange để chứng minh $D(h) = f'(x) + c h^2 + O(h^4)$ với một hàm có năm đạo hàm bị chặn, với $c = f'''(x)/6$.
2. Với $f(x) = 1/x$ tại $x = 1$, tính $D(0.1)$, $D(0.05)$ và giá trị Richardson @eq:num-richardson với $p = 2$. So sánh với $f'(1) = -1$.
:::

::: exercise exr:num-compute {level=2 compute=true}
Dùng các chương trình của chương này hoặc chương trình của riêng bạn.

1. Ví dụ của chính Newton: giải $x^3 - 2x - 5 = 0$ bằng phương pháp Newton xuất phát từ $x_0 = 2$. Bao nhiêu bước cho đủ 16 chữ số? Phương pháp chia đôi trên $[2, 3]$ cần bao nhiêu bước?
2. Tính $\int_0^1 4/(1 + x^2)\,dx = \pi$ bằng $T_n$, $S_n$ và phương pháp Romberg. Với mỗi cách, tìm $n$ nhỏ nhất, hoặc số dòng nhỏ nhất, cho 10 chữ số đúng.
:::

::: exercise exr:num-simpson-sharp {level=2}
Lấy $f(x) = x^4$ trên $[-1, 1]$ và $n = 2$. Tính $S_2(f)$ và sai số của nó, và chứng minh rằng sai số bằng chặn của @thm:simpson-error. Vậy không thể làm hằng số $\tfrac1{180}$ nhỏ hơn.
:::

::: exercise exr:num-double-root {level=3}
Cho $f(x) = (x - p)^2 q(x)$, trong đó $q$ khả vi hai lần với $q(p) \ne 0$.

1. Chứng minh rằng gần $p$, phương pháp Newton chỉ hội tụ tuyến tính, với $e_{n+1}/e_n \to \tfrac12$.
2. Chứng minh rằng phép lặp đã sửa đổi $x_{n+1} = x_n - 2 f(x_n)/f'(x_n)$ hội tụ bậc hai gần $p$.
3. Vì sao phương pháp chia đôi không tìm được $p$? Với sai số làm tròn $\eta$ trong các giá trị của $f$, một phương pháp bất kỳ có thể tới gần $p$ đến mức nào? So sánh với $\eta/\mu$ của @prop:num-bisection-rounding.
:::

::: exercise exr:num-midpoint {level=3}
Công thức trung điểm là $M_n(f) = h \sum_{k=1}^n f(a + (k - \tfrac12) h)$.

1. Chứng minh $\lvert M_n(f) - \int_a^b f \rvert \le (b - a) h^2 M_2/24$.
2. Chứng minh rằng $M_n(f) \le \int_a^b f$ khi $f'' \ge 0$, nên công thức trung điểm và công thức hình thang kẹp tích phân của một hàm lồi.
3. Chứng minh rằng $(T_n + 2 M_n)/3 = S_{2n}$.
:::

::: exercise exr:num-secant {level=3}
Phương pháp cát tuyến thay tiếp tuyến bằng đường thẳng đi qua hai điểm cuối:
$$ x_{n+1} = x_n - f(x_n) \frac{x_n - x_{n-1}}{f(x_n) - f(x_{n-1})} . $$

1. Chạy bốn bước cho $x^3 - x - 1$ xuất phát từ $x_0 = 1$ và $x_1 = 2$.
2. Chứng minh rằng gần một nghiệm đơn, $e_{n+1} \approx C e_n e_{n-1}$ với $C = f''(p)/(2 f'(p))$.
3. Với $d_n = -\log_{10} \lvert e_n \rvert$, suy ra $d_{n+1} \approx d_n + d_{n-1}$, và chứng minh rằng bậc hội tụ là tỉ lệ vàng $(1 + \sqrt 5)/2 \approx 1.618$.
:::

::: exercise exr:num-kantorovich {level=4 source=ortega2000}
Định lý Kantorovich chỉ cần thông tin tại điểm xuất phát. Cho $f$ khả vi trên một khoảng $J$, với $\lvert f'(x) - f'(y) \rvert \le \gamma \lvert x - y \rvert$ với $x, y \in J$. Cho $x_0 \in J$ với $f'(x_0) \ne 0$, và đặt $\beta = 1/\lvert f'(x_0) \rvert$, $\eta = \lvert f(x_0)/f'(x_0) \rvert$ và $\kappa = \beta \gamma \eta$. Giả sử $\kappa \le \tfrac12$ và $J$ chứa $[x_0 - t^*, x_0 + t^*]$ với $t^* = (1 - \sqrt{1 - 2\kappa})/(\beta \gamma)$.

1. Đặt $t_0 = 0$ và gọi $t_n$ là các bước lặp Newton cho đa thức bậc hai $\phi(t) = \tfrac12 \beta\gamma t^2 - t + \eta$ xuất phát từ $t_0$. Chứng minh rằng $t_n$ tăng tới nghiệm nhỏ hơn $t^*$ của $\phi$.
2. Chứng minh bằng quy nạp rằng $\lvert x_{n+1} - x_n \rvert \le t_{n+1} - t_n$. Dùng chặn $\lvert f(x_{n+1}) \rvert \le \tfrac{\gamma}{2} \lvert x_{n+1} - x_n \rvert^2$ và một chặn dưới của $\lvert f'(x_{n+1}) \rvert$.
3. Suy ra rằng $x_n$ hội tụ về một nghiệm $p$ của $f$ với $\lvert p - x_0 \rvert \le t^*$.
:::

## Cùng trao đổi

- Một người bạn nói: "Phương pháp Newton nhân đôi số chữ số ở mỗi bước, nên nó luôn tốt hơn phương pháp chia đôi." Hãy thảo luận xem khi nào điều này đúng. Tìm ba phương trình mà phương pháp chia đôi là lựa chọn tốt hơn.
- Chặn hậu nghiệm của @thm:contraction-fixed-point và quy tắc dừng của @prop:num-newton-stop đều dùng bước cuối. Hãy thảo luận vì sao với một dãy tổng quát, một bước nhỏ không chứng minh được sai số nhỏ, và trong mỗi trường hợp, sự kiện bổ sung nào làm cho điều đó đúng.
- Một dự án nhỏ: một chương trình Romberg dừng khi hai phần tử kề nhau trên đường chéo trùng nhau. Thử nó với $x^4$, $\sqrt x$ và $\lvert x - \tfrac13 \rvert$, và giải thích quy tắc dừng sai ở đâu.
