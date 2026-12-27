---
title: Nguyên hàm và dạng thứ hai
source: content/N1-calculus/11-fundamental-theorem-calculus/03-ftc-second.md
source_hash: "7e48adff"
translator: agent
reviewed_by: ""
---

Dạng thứ nhất tạo ra một hàm có đạo hàm cho trước. Những hàm như vậy có một tên gọi.

::: definition def:antiderivative (Nguyên hàm)
Cho $f$ là một hàm trên một khoảng $I$. Một hàm $G$ trên $I$ là một **nguyên hàm** của $f$ trên $I$ khi $G$ khả vi trên $I$ và $G'(x) = f(x)$ với mọi $x \in I$. Nếu $I$ chứa một đầu mút, đạo hàm tại đó là đạo hàm một phía, như trong @def:differentiable-on.
:::

::: lean def:antiderivative
:::

Chẳng hạn, $x^3/3$ và $x^3/3 + 7$ là các nguyên hàm của $x^2$ trên $\mathbb{R}$, theo quy tắc lũy thừa (@prop:power-rule). Dạng thứ nhất cho nguyên hàm của mỗi hàm liên tục.

::: corollary cor:ftc-antiderivative-exists (Hàm liên tục có nguyên hàm)
Mỗi hàm liên tục $f$ trên $[a, b]$ có một nguyên hàm trên $[a, b]$, cụ thể là hàm tích phân $F(x) = \int_a^x f$ của nó.
:::

::: proof
Đây là @cor:ftc-continuous.
:::

::: lean cor:ftc-antiderivative-exists
:::

## Hai nguyên hàm sai khác một hằng số

Nếu $G$ là một nguyên hàm của $f$, thì $G + C$ cũng vậy với mỗi hằng số $C$, vì hằng số có đạo hàm bằng 0. @fig:ftc-antiderivative-family cho thấy một họ như vậy. Trên một khoảng không có nguyên hàm nào khác.

::: figure fig:ftc-antiderivative-family {fig=n1-antiderivative-family width=0.8}
Các nguyên hàm $F(x) + C$ của $f(x) = x^2 - 1$ trên $[-2, 2]$, với $F(x) = x^3/3 - x$ và $C = -1, -0.5, 0, 0.5, 1$. Mỗi đường cong là một phép tịnh tiến theo phương đứng của $F$. Tại $x_0 = 1.5$, năm tiếp tuyến song song với nhau, với hệ số góc $f(1.5) = 1.25$.
:::

::: proposition prop:antiderivatives-differ-by-constant (Các nguyên hàm sai khác một hằng số)
Cho $G$ và $H$ là hai nguyên hàm của cùng một hàm $f$ trên một khoảng $I$. Khi đó có một hằng số $C$ sao cho $G(x) = H(x) + C$ với mọi $x \in I$.
:::

::: proof
Đặt $D = G - H$. Khi đó $D$ khả vi trên $I$, với $D' = f - f = 0$ (@thm:derivative-rules). Cho $x < y$ là hai điểm của $I$. Hàm $D$ liên tục trên $[x, y]$, vì một hàm khả vi thì liên tục (@thm:differentiable-continuous), và trường hợp một phía tại đầu mút có cùng chứng minh. Ngoài ra $D$ khả vi trên $(x, y)$. Định lý giá trị trung bình (@thm:mean-value) cho một điểm $c$ trong $(x, y)$ với
$$ D(y) - D(x) = D'(c) (y - x) = 0 . $$
Vậy $D$ nhận cùng một giá trị $C$ tại mọi điểm của $I$. Đây là @prop:zero-derivative-constant áp dụng cho hàm $D$.
:::

::: lean prop:antiderivatives-differ-by-constant
:::

::: pitfall pit:ftc-not-an-interval
Mệnh đề cần một khoảng. Hàm $D(x) = 0$ khi $x < 0$ và $D(x) = 1$ khi $x > 0$ có đạo hàm bằng 0 tại mỗi điểm của miền xác định $\mathbb{R} \setminus \{0\}$, nhưng nó không phải hàm hằng. Vậy trên một miền có chỗ hở, hai nguyên hàm có thể sai khác một hằng số ở một phía của chỗ hở và một hằng số khác ở phía bên kia. Với $1/x^2$ trên $\mathbb{R} \setminus \{0\}$, mỗi hàm bằng $-1/x + C_1$ khi $x < 0$ và bằng $-1/x + C_2$ khi $x > 0$ là một nguyên hàm.
:::

## Dạng thứ hai

Dạng thứ hai tính một tích phân từ một nguyên hàm bất kỳ. Nó không cần hàm tích phân, và không cần $f$ liên tục.

::: theorem thm:ftc-second (Định lý cơ bản của giải tích, dạng thứ hai)
Cho $G$ khả vi trên $[a, b]$, và cho đạo hàm $G'$ của nó khả tích trên $[a, b]$. Khi đó
$$ \int_a^b G'(x) \, dx = G(b) - G(a) . $$ {#eq:ftc-second}
:::

::: proof
Cho $P = \{x_0, \dots, x_n\}$ là một phân hoạch của $[a, b]$. Trên mỗi đoạn con $[x_{k-1}, x_k]$, hàm $G$ liên tục và khả vi trên $(x_{k-1}, x_k)$. Theo định lý giá trị trung bình (@thm:mean-value), có một điểm $c_k$ trong $(x_{k-1}, x_k)$ với
$$ G(x_k) - G(x_{k-1}) = G'(c_k) \, \Delta x_k . $$
Giá trị $G'(c_k)$ nằm giữa cận dưới đúng $m_k$ và cận trên đúng $M_k$ của $G'$ trên đoạn con đó. Ta nhân với $\Delta x_k > 0$ và cộng theo $k$. Tổng ở giữa là một tổng rút gọn:
$$ L(G', P) \le \sum_{k=1}^{n} \big( G(x_k) - G(x_{k-1}) \big) = G(b) - G(a) \le U(G', P) . $$
Vậy số $G(b) - G(a)$ nằm giữa tổng dưới và tổng trên của $G'$ với mỗi phân hoạch $P$. Vì $G'$ khả tích, tích phân của nó là số duy nhất có tính chất này (@def:riemann-integral). Vậy $\int_a^b G' = G(b) - G(a)$.
:::

::: lean thm:ftc-second
:::

Chứng minh không dùng giới hạn nào của các tổng. Với mỗi phân hoạch, định lý giá trị trung bình chọn một điểm đánh dấu trong mỗi đoạn con sao cho tổng Riemann (@def:riemann-sum) bằng đúng $G(b) - G(a)$. Hiệu $G(b) - G(a)$ là tổng của các thay đổi nhỏ, và mỗi thay đổi nhỏ là một hệ số góc nhân với một bề rộng.

Ta viết
$$ [G]_a^b = G(b) - G(a) . $$
Với hàm dưới dấu tích phân liên tục, dạng thứ hai cũng suy ra được từ dạng thứ nhất, như nhận xét sau cho thấy.

::: remark rem:ftc-second-from-first
Cho $f$ liên tục trên $[a, b]$ và cho $G$ là một nguyên hàm của $f$ trên $[a, b]$. Hàm tích phân $F$ cũng là một nguyên hàm (@cor:ftc-antiderivative-exists), nên $G = F + C$ theo @prop:antiderivatives-differ-by-constant. Khi đó
$$ [G]_a^b = \big( F(b) + C \big) - \big( F(a) + C \big) = F(b) - F(a) = \int_a^b f . $$
Chứng minh này cần $f$ liên tục. Chứng minh của @thm:ftc-second chỉ cần $G'$ khả tích.
:::

## Tính tích phân

Dạng thứ hai biến việc tính một tích phân thành việc tìm một nguyên hàm.

::: example ex:ftc-powers (Lũy thừa)
Với mỗi số nguyên $n \ge 0$, quy tắc lũy thừa (@prop:power-rule) cho $(x^{n+1})' = (n + 1) x^n$. Vậy $x^{n+1}/(n+1)$ là một nguyên hàm của $x^n$ trên $\mathbb{R}$, và với mọi số thực $a$ và $b$
$$ \int_a^b x^n \, dx = \frac{b^{n+1} - a^{n+1}}{n + 1} . $$
Với $n = 1$ và $n = 2$, đây là @exr:ri-integral-x, bài tập cần đến tổng các bình phương khi bạn dùng định nghĩa. Cùng với tính tuyến tính, mỗi đa thức có một nguyên hàm là đa thức. Tích phân của $f(x) = 0.6 + 1.2x - 0.35x^2$ trên $[0, 3]$ ở @fig:ri-riemann-sum-tags là
$$ \int_0^3 f = \Big[ 0.6x + 0.6x^2 - \frac{0.35}{3} x^3 \Big]_0^3 = 1.8 + 5.4 - 3.15 = 4.05 . $$
:::

::: example ex:ftc-roots (Căn và lũy thừa âm)
1. Với $x > 0$, @cor:der-rational-power cho $\big( \tfrac23 x^{3/2} \big)' = x^{1/2}$. Vậy
$$ \int_1^4 \sqrt{x} \, dx = \Big[ \tfrac23 x^{3/2} \Big]_1^4 = \tfrac23 (8 - 1) = \tfrac{14}{3} . $$
2. Trên $[0, 1]$, hàm $G(x) = \tfrac23 x^{3/2}$ cũng có đạo hàm bên phải tại 0:
$$ \lim_{h \to 0^+} \frac{G(h) - G(0)}{h} = \lim_{h \to 0^+} \tfrac23 h^{1/2} = 0 = \sqrt{0} . $$
Vậy $G$ là một nguyên hàm của $\sqrt{x}$ trên $[0, 1]$, và $\int_0^1 \sqrt{x} \, dx = \tfrac23$. Chương 10 đã dùng giá trị này trong một bài tập dự án.
3. Trên $[1, 2]$, $(-1/x)' = 1/x^2$, nên $\int_1^2 dx/x^2 = \big[ -1/x \big]_1^2 = -\tfrac12 + 1 = \tfrac12$.
:::

::: pitfall pit:ftc-unbounded
Phép tính
$$ \int_{-1}^{1} \frac{dx}{x^2} = \Big[ -\frac1x \Big]_{-1}^{1} = -1 - 1 = -2 $$
là sai. Hàm dưới dấu tích phân dương, nên theo tính thứ tự (@thm:integral-properties) không thể có giá trị âm. Hàm $1/x^2$ không xác định tại 0 và không bị chặn gần 0, nên nó không khả tích trên $[-1, 1]$, và $-1/x$ không phải là một nguyên hàm trên $[-1, 1]$. Trước khi dùng dạng thứ hai, hãy kiểm tra rằng $G$ khả vi trên cả khoảng đóng. Chương 12 cho tích phân này một nghĩa như một tích phân suy rộng, và chứng tỏ rằng nó bằng vô cùng.
:::

Dạng thứ hai không cần đạo hàm liên tục. Chương 7 đã xét hàm $G(x) = x^2 \sin(1/x)$ khi $x \ne 0$ với $G(0) = 0$ (@exr:der-x2-sin). Đạo hàm của nó là
$$ G'(x) = 2x \sin(1/x) - \cos(1/x) \quad (x \ne 0) , \qquad G'(0) = 0 , $$
trong đó $\sin$ và $\cos$ là các hàm của Chương 16. Trên $[-1, 1]$, đạo hàm bị chặn bởi 3 và liên tục trừ tại 0, nên nó khả tích (@exr:ri-finitely-many-discontinuities). Dạng thứ hai cho $\int_{-1}^1 G' = G(1) - G(-1) = 2 \sin 1$. Dạng thứ nhất không cho thông tin gì tại 0, vì $G'$ không liên tục tại đó.

::: remark rem:ftc-hypotheses
Không thể bỏ giả thiết $G'$ khả tích. Một đạo hàm có thể không bị chặn trên một khoảng đóng (@exr:ftc-needs-integrable), và khi đó nó không khả tích. Năm 1881, Volterra tìm ra một hàm $G$ có đạo hàm bị chặn trên $[0, 1]$ mà đạo hàm này không khả tích (@exr:ftc-volterra). Với một hàm $G$ như vậy, vế trái của @eq:ftc-second không có nghĩa theo Chương 10. Tích phân Lebesgue của tập sách về độ đo và tích phân gỡ bỏ vấn đề thứ hai nhưng không gỡ bỏ vấn đề thứ nhất.
:::

::: check chk:ftc-second
1. Tính $\int_0^2 (3x^2 - 4x + 1) \, dx$ và $\int_1^9 \frac{dx}{\sqrt{x}}$.
2. Tìm mọi nguyên hàm của $f(x) = 2x$ trên $\mathbb{R}$, và nguyên hàm thỏa mãn $G(1) = 5$.
3. Vì sao bạn không thể dùng dạng thứ hai cho $\int_{-1}^1 x^{-1/3} \, dx$ với nguyên hàm $\tfrac32 x^{2/3}$?
:::
