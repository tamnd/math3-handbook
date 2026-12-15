---
title: Quy tắc L'Hôpital
source: content/N1-calculus/08-mean-value/06-mvt-lhopital.md
source_hash: "d5514cd6"
translator: agent
reviewed_by: ""
---

Chương 5 tính những giới hạn như $\lim_{x \to 0} \big(\sqrt{1 + x} - 1\big)/x = \tfrac12$ bằng biến đổi đại số: nhân với $\sqrt{1 + x} + 1$. Khi cả tử số và mẫu số cùng dần tới 0, giới hạn phụ thuộc vào việc chúng dần tới 0 nhanh đến mức nào, và các đạo hàm đo điều đó. Gần 0, tử số xấp xỉ $\tfrac12 x$ và mẫu số là $x$, nên thương xấp xỉ $\tfrac12$. Định lý giá trị trung bình Cauchy làm cho điều này trở nên chính xác.

::: theorem thm:lhopital (Quy tắc L'Hôpital)
Cho $f$ và $g$ khả vi trên $(a, b)$, với $g'(x) \ne 0$ với mọi $x \in (a, b)$. Giả sử $f(x) \to 0$ và $g(x) \to 0$ khi $x \to a^+$, và
$$ \frac{f'(x)}{g'(x)} \to L \quad \text{khi } x \to a^+ . $$
Khi đó $g(x) \ne 0$ với $x \in (a, b)$, và $f(x)/g(x) \to L$ khi $x \to a^+$. Điều tương tự đúng khi $x \to b^-$, cho giới hạn hai phía tại một điểm trong, và khi $L = \infty$ hoặc $L = -\infty$.
:::

::: proof
Đặt $f(a) = g(a) = 0$. Khi đó $f$ và $g$ liên tục trên $[a, x]$ với mỗi $x \in (a, b)$, và khả vi trên $(a, x)$, với $g' \ne 0$ trên đó. Theo @thm:cauchy-mean-value, $g(x) = g(x) - g(a) \ne 0$, và có một $c_x \in (a, x)$ với
$$ \frac{f(x)}{g(x)} = \frac{f(x) - f(a)}{g(x) - g(a)} = \frac{f'(c_x)}{g'(c_x)} . $$
Cho $\varepsilon > 0$, và lấy $\delta > 0$ sao cho $|f'(t)/g'(t) - L| < \varepsilon$ khi $a < t < a + \delta$. Với $a < x < a + \delta$, điểm $c_x$ nằm trong $(a, a + \delta)$, nên $|f(x)/g(x) - L| < \varepsilon$. Khi $x \to b^-$, chứng minh giống hệt với $[x, b]$, và một giới hạn hai phía là hai giới hạn một phía (@prop:cont-two-sides). Khi $L = \infty$, thay điều kiện theo $\varepsilon$ bằng $f'(t)/g'(t) > M$.
:::

::: lean thm:lhopital
:::

@fig:mvt-lhopital minh họa quy tắc cho $f(x) = \sqrt{1 + x} - 1$ và $g(x) = x$ gần 0.

::: figure fig:mvt-lhopital {fig=n1-lhopital width=1}
(a) Các hàm $f(x) = \sqrt{1 + x} - 1$ và $g(x) = x$ gần 0. Cả hai cùng dần tới 0, và gần 0, đồ thị của $f$ ở gần đường thẳng $\tfrac12 x$, được vẽ bằng nét đứt. (b) Thương $f(x)/g(x)$, không có giá trị tại 0, và thương của các đạo hàm $f'(x)/g'(x) = 1/\big(2\sqrt{1 + x}\big)$, được vẽ bằng màu. Cả hai cùng dần tới $\tfrac12$ khi $x \to 0$.
:::

::: example ex:mvt-lhopital (Tính giới hạn bằng quy tắc L'Hôpital)
1. $\displaystyle\lim_{x \to 1} \frac{x^5 - 1}{x^3 - 1} = \lim_{x \to 1} \frac{5x^4}{3x^2} = \frac53$. Quy tắc áp dụng được trên các khoảng gần 1 không chứa 0, nơi $g'(x) = 3x^2 \ne 0$.
2. Với $\displaystyle\lim_{x \to 0} \frac{\sqrt{1 + x} - 1 - x/2}{x^2}$, quy tắc cho thương $\dfrac{\frac12 (1 + x)^{-1/2} - \frac12}{2x}$, và thương này lại có dạng $0/0$. Áp dụng quy tắc cho nó thêm một lần: thương của các đạo hàm là $-\tfrac14 (1 + x)^{-3/2} / 2$, dần tới $-\tfrac18$. Vậy thương thứ hai dần tới $-\tfrac18$, và theo quy tắc, thương thứ nhất cũng vậy.
3. Với các đạo hàm $\sin' = \cos$ và $\cos' = -\sin$ của Chương 16, và giới hạn $\sin x / x \to 1$ cũng của chương đó, $\displaystyle\lim_{x \to 0} \frac{1 - \cos x}{x^2} = \lim_{x \to 0} \frac{\sin x}{2x} = \frac12$.
:::

Trong ví dụ thứ hai, quy tắc được dùng hai lần. Mỗi bước cần đủ các giả thiết của nó: cả hai hàm dần tới 0, và đạo hàm của mẫu số khác 0 gần điểm đang xét. Khi đó quy tắc đi ngược lại: giới hạn của thương cuối cùng cho giới hạn của thương ngay trước nó.

Quy tắc còn có những dạng khác. Khi $x \to \infty$, đặt $F(t) = f(1/t)$ và $G(t) = g(1/t)$ với $t > 0$ nhỏ. Theo @thm:chain-rule, $F'(t)/G'(t) = f'(1/t)/g'(1/t)$, nên quy tắc tại $0^+$ cho $F$ và $G$ cho ta quy tắc tại $\infty$ cho $f$ và $g$. Quy tắc cũng đúng khi $|g(x)| \to \infty$ thay cho $f(x), g(x) \to 0$, với cùng ý tưởng chứng minh nhưng cần cẩn thận hơn; @exr:mvt-lhopital-infinity chứng minh dạng này. Với dạng này và các đạo hàm của Chương 16, ta thấy rằng $\ln x / x^{r} \to 0$ khi $x \to \infty$ với mọi $r > 0$.

::: pitfall pit:mvt-lhopital-hypotheses
Quy tắc cần dạng $0/0$ (hoặc $\infty/\infty$). Với $\lim_{x \to 1} (x^2 + 1)/(x + 1)$, thương của các đạo hàm là $2x/1 \to 2$, nhưng giới hạn là $2/2 = 1$, theo tính liên tục. Ngoài ra, quy tắc không cho thông tin gì khi $f'/g'$ không có giới hạn. Với $f(x) = x^2 \sin(1/x)$ và $g(x) = x$, thương $f(x)/g(x) = x \sin(1/x)$ dần tới 0, nhưng $f'(x)/g'(x) = 2x \sin(1/x) - \cos(1/x)$ không có giới hạn tại 0 (Chương 16).
:::

::: check chk:mvt-lhopital
1. Tính $\lim_{x \to 0} \big((1 + x)^{1/3} - 1\big)/x$.
2. Tính $\lim_{x \to 2} (x^4 - 16)/(x^3 - 8)$.
3. Tính $\lim_{x \to 0} \big((1 + x)^{1/2} - 1 - x/2 + x^2/8\big)/x^3$ bằng cách dùng quy tắc ba lần.
:::
