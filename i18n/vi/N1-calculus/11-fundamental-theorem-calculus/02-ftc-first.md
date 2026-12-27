---
title: Dạng thứ nhất của định lý cơ bản
source: content/N1-calculus/11-fundamental-theorem-calculus/02-ftc-first.md
source_hash: "6eaa2f83"
translator: agent
reviewed_by: ""
---

@fig:ftc-strip cho thấy vì sao $F' = f$. Khi $x$ dời đến $x + h$, hàm tích phân có thêm dải
$$ F(x + h) - F(x) = \int_x^{x + h} f(t) \, dt . $$
Nếu $f$ liên tục tại $x$ và $h$ nhỏ, thì $f(t)$ gần $f(x)$ trên dải đó. Khi đó dải gần với một hình chữ nhật có bề rộng $h$ và chiều cao $f(x)$, và tỉ sai phân $\big( F(x + h) - F(x) \big)/h$ gần $f(x)$.

::: figure fig:ftc-strip {fig=n1-ftc-strip width=0.8}
Dải dưới $f(t) = 0.6 + 0.8t - 0.15t^2$ từ $x = 1.4$ đến $x + h = 2.1$, với $h = 0.7$ đủ lớn để thấy rõ các phần. Dải có diện tích $F(x + h) - F(x) = 1.07415$, còn hình chữ nhật nét đứt có chiều cao $f(x) = 1.426$ có diện tích $f(x) h = 0.9982$. Hiệu của chúng là miền mỏng phía trên hình chữ nhật, và nó trở nên nhỏ so với $h$ khi $h \to 0$.
:::

::: theorem thm:ftc-first (Định lý cơ bản của giải tích, dạng thứ nhất)
Cho $f$ khả tích trên $[a, b]$, và cho $F(x) = \int_a^x f$ là hàm tích phân của nó. Nếu $f$ liên tục tại một điểm $c \in [a, b]$, thì $F$ khả vi tại $c$ và
$$ F'(c) = f(c) . $$
Tại $c = a$ và $c = b$, đạo hàm là đạo hàm một phía của @def:differentiable-on.
:::

::: proof
Cho $h \ne 0$ với $c + h \in [a, b]$. Theo tính cộng tính ở dạng @eq:ri-additivity-any-order, $F(c + h) - F(c) = \int_c^{c + h} f$, kể cả khi $h < 0$. Hằng số $f(c)$ có tích phân $\int_c^{c + h} f(c) \, dt = f(c) h$, nên
$$ \frac{F(c + h) - F(c)}{h} - f(c) = \frac1h \int_c^{c + h} \big( f(t) - f(c) \big) \, dt . $$ {#eq:ftc-quotient}
Cho $\varepsilon > 0$. Vì $f$ liên tục tại $c$, có một $\delta > 0$ sao cho $|f(t) - f(c)| < \varepsilon$ với mọi $t \in [a, b]$ thỏa mãn $|t - c| < \delta$. Cho $0 < |h| < \delta$. Mỗi $t$ nằm giữa $c$ và $c + h$ thỏa mãn $|t - c| \le |h| < \delta$, nên trên khoảng đó $-\varepsilon < f(t) - f(c) < \varepsilon$. Khoảng này có độ dài $|h|$, và @eq:ri-integral-bounds cho
$$ \Big| \int_c^{c + h} \big( f(t) - f(c) \big) \, dt \Big| \le \varepsilon |h| . $$
Cùng với @eq:ftc-quotient, tỉ sai phân sai khác $f(c)$ không quá $\varepsilon$. Điều này đúng với mỗi $h$ thỏa mãn $0 < |h| < \delta$, nên giới hạn của tỉ sai phân khi $h \to 0$ là $f(c)$. Tại $c = a$ chỉ có $h > 0$, và tại $c = b$ chỉ có $h < 0$, và ta được các đạo hàm một phía.
:::

::: lean thm:ftc-first
:::

::: corollary cor:ftc-continuous (Hàm dưới dấu tích phân liên tục)
Nếu $f$ liên tục trên $[a, b]$, thì hàm tích phân $F$ của nó khả vi trên $[a, b]$, và $F' = f$.
:::

::: lean cor:ftc-continuous
:::

Vậy lấy tích phân làm cho hàm trơn hơn một bậc. Một hàm khả tích cho một $F$ liên tục (@prop:integral-function-continuous), và một hàm liên tục cho một $F$ khả vi có đạo hàm liên tục. Trên một khoảng mở, một hàm thuộc lớp $C^k$ có các hàm tích phân thuộc lớp $C^{k+1}$ (@def:class-ck).

## Các điểm gián đoạn

Định lý không nói gì tại một điểm mà $f$ không liên tục. @fig:ftc-chain cho thấy điều có thể xảy ra tại một bước nhảy.

::: figure fig:ftc-chain {fig=n1-ftc-chain width=1}
(a) Hàm $f(t) = 0.5 + 0.5t$ khi $t < 2$ và $f(t) = 0.5$ khi $t \ge 2$ trên $[0, 4]$, với một bước nhảy tại 2. (b) Hàm tích phân $F$ của nó, với $F(x) = 0.5x + 0.25x^2$ khi $x \le 2$ và $F(x) = 2 + 0.5(x - 2)$ khi $x \ge 2$. (c) Đạo hàm của $F$, trùng với $f$ trừ tại 2. Tại đó đạo hàm bên trái là $1.5$ và đạo hàm bên phải là $0.5$, nên $F'(2)$ không tồn tại.
:::

Tại bước nhảy, dải của @fig:ftc-strip có chiều cao gần $1.5$ ở bên trái 2 và gần $0.5$ ở bên phải, nên hai tỉ sai phân một phía có giới hạn khác nhau. @exr:ftc-jumps chứng minh điều này trong trường hợp tổng quát. Ngược lại, thay đổi $f$ tại một điểm không làm thay đổi tích phân nào (@exr:ri-change-one-point), nên nó hoàn toàn không làm thay đổi $F$.

::: example ex:ftc-one-point (Một đạo hàm khác hàm dưới dấu tích phân)
Cho $f(0) = 1$ và $f(t) = 0$ khi $t \ne 0$, trên $[-1, 1]$. Khi đó $F(x) = \int_{-1}^x f = 0$ với mọi $x$, nên $F'(0) = 0 \ne f(0)$. Hàm $F$ khả vi tại 0, nhưng đạo hàm của nó tại đó không bằng $f(0)$. Dạng thứ nhất cần tính liên tục tại điểm đang xét.
:::

## Cận phụ thuộc vào $x$

Cùng với quy tắc dây chuyền (@thm:chain-rule), dạng thứ nhất cũng cho đạo hàm của các tích phân có cận là hàm của $x$.

::: example ex:ftc-variable-limit (Cận trên $x^2$)
Cho $G(x) = \int_0^{x^2} \sqrt{1 + t^4} \, dt$ với $x \in \mathbb{R}$. Hàm dưới dấu tích phân liên tục trên $\mathbb{R}$. Vậy $F(u) = \int_0^u \sqrt{1 + t^4} \, dt$ xác định với mọi số thực $u$, và @cor:ftc-continuous trên mỗi khoảng $[-r, r]$ cho $F'(u) = \sqrt{1 + u^4}$. Vì $G(x) = F(x^2)$, quy tắc dây chuyền cho
$$ G'(x) = F'(x^2) \cdot 2x = 2x \sqrt{1 + x^8} . $$
Với cận dưới phụ thuộc vào $x$, trước hết dùng $\int_{u(x)}^{c} f = -\int_c^{u(x)} f$. Chẳng hạn, $H(x) = \int_x^1 \sqrt{1 + t^4} \, dt = -F(x) + F(1)$ có $H'(x) = -\sqrt{1 + x^4}$.
:::

Ta chưa hề tính $F$ trong ví dụ này, và không có công thức nào từ các hàm ở trường phổ thông cho ra nó. Dạng thứ nhất vẫn cho đạo hàm của $F$.

::: pitfall pit:ftc-not-a-formula
Dạng thứ nhất chứng minh rằng một hàm liên tục $f$ có một hàm với đạo hàm là $f$, cụ thể là $F$. Nó không hứa hẹn một công thức của $F$ theo đa thức, căn, $\exp$, $\ln$, $\sin$ và $\cos$. Với $\sqrt{1 + t^4}$ hay với $\exp(-t^2)$ không có công thức như vậy, và đây là một định lý của Liouville từ những năm 1830. Dù vậy hàm $F$ vẫn tồn tại, và các giá trị của nó tính được bằng các tổng.
:::

::: check chk:ftc-first
1. Tìm $F'(x)$ với $F(x) = \int_0^x (1 + t^2)^5 \, dt$, không khai triển lũy thừa.
2. Tìm $G'(x)$ với $G(x) = \int_x^3 \frac{dt}{1 + t^4}$.
3. Cho $f(t) = -1$ khi $t < 0$ và $f(t) = 1$ khi $t \ge 0$, trên $[-1, 1]$. Hàm tích phân $F$ của nó khả vi tại những điểm nào, và $F'$ tại đó bằng bao nhiêu? Dùng @ex:ftc-integral-functions.
:::
