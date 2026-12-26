---
title: Các quy tắc tính đạo hàm
source: content/N1-calculus/07-derivative/04-der-rules.md
source_hash: "39e82218"
translator: agent
reviewed_by: ""
---

Định nghĩa cho ta đạo hàm của một vài hàm. Các quy tắc trong mục này cho đạo hàm của mọi hàm được xây dựng từ các hàm đó bằng tổng, tích, thương và phép hợp, mà không cần tính một giới hạn mới cho mỗi hàm.

::: theorem thm:derivative-rules (Quy tắc tổng, tích và thương)
Cho $f$ và $g$ khả vi tại $a$, và cho $c$ là một số. Khi đó $f + g$, $cf$ và $fg$ khả vi tại $a$, với
$$ (f + g)'(a) = f'(a) + g'(a) , \qquad (cf)'(a) = c f'(a) , \qquad (fg)'(a) = f'(a) g(a) + f(a) g'(a) . $$
Nếu thêm điều kiện $g(a) \ne 0$, thì $f/g$ xác định gần $a$ và khả vi tại $a$, với
$$ \Big( \frac fg \Big)'(a) = \frac{f'(a) g(a) - f(a) g'(a)}{g(a)^2} . $$
:::

::: proof
Tỉ sai phân của $f + g$ là tổng các tỉ sai phân của $f$ và $g$, và tỉ sai phân của $cf$ bằng $c$ lần tỉ sai phân của $f$. Vậy hai quy tắc đầu suy ra từ @prop:cont-limit-algebra. Với tích, ta cộng và trừ $f(a) g(a + h)$ ở tử số:
$$ \frac{f(a + h) g(a + h) - f(a) g(a)}{h} = \frac{f(a + h) - f(a)}{h} \, g(a + h) + f(a) \, \frac{g(a + h) - g(a)}{h} . $$
Khi $h \to 0$, hai tỉ sai phân dần tới $f'(a)$ và $g'(a)$, và $g(a + h) \to g(a)$ vì $g$ liên tục tại $a$ theo @thm:differentiable-continuous. Các quy tắc tính giới hạn cho ta $f'(a) g(a) + f(a) g'(a)$.

Với thương, $g$ liên tục tại $a$ và $g(a) \ne 0$, nên theo @prop:cont-sign có một $\delta > 0$ sao cho $g(x) \ne 0$ với $|x - a| < \delta$. Trên khoảng này $1/g$ xác định, và với $0 < |h| < \delta$
$$ \frac1h \Big( \frac{1}{g(a + h)} - \frac{1}{g(a)} \Big) = - \frac{g(a + h) - g(a)}{h} \cdot \frac{1}{g(a + h) \, g(a)} . $$
Biểu thức này dần tới $-g'(a)/g(a)^2$. Vậy $(1/g)'(a) = -g'(a)/g(a)^2$. Khi đó quy tắc tích cho $f \cdot (1/g)$ cho ta
$$ \Big( \frac fg \Big)'(a) = \frac{f'(a)}{g(a)} - \frac{f(a) g'(a)}{g(a)^2} = \frac{f'(a) g(a) - f(a) g'(a)}{g(a)^2} . $$
:::

::: lean thm:derivative-rules
:::

Quy tắc tích có một hình ảnh. Cho $f$ và $g$ dương, và hãy xem $f(x) g(x)$ là diện tích của một hình chữ nhật có các cạnh $f(x)$ và $g(x)$. Khi $x$ tăng thêm $h$, các cạnh tăng thêm $\Delta f = f(a + h) - f(a)$ và $\Delta g = g(a + h) - g(a)$, và @fig:der-product-rule-area vẽ diện tích mới. Phần diện tích tăng thêm là $\Delta f \, g(a) + f(a) \, \Delta g + \Delta f \, \Delta g$. Chia cho $h$, hai số hạng đầu cho quy tắc tích, còn phần góc $\Delta f \, \Delta g / h$ dần tới 0.

::: figure fig:der-product-rule-area {fig=n1-product-rule-area width=0.7}
Tích $f(a) g(a)$ là diện tích của một hình chữ nhật. Khi $x$ tăng từ $a$ đến $a + h$, diện tích tăng thêm hai dải $\Delta f \, g(a)$ và $f(a) \, \Delta g$ và một góc nhỏ $\Delta f \, \Delta g$. Mỗi dải có cỡ $h$, còn góc có cỡ $h^2$.
:::

::: proposition prop:power-rule (Quy tắc lũy thừa)
Với mỗi số nguyên $n \ge 1$, hàm $x^n$ khả vi trên $\mathbb{R}$, với $(x^n)' = n x^{n - 1}$.
:::

::: proof
Quy nạp theo $n$. Với $n = 1$, $(x)' = 1 = 1 \cdot x^0$ theo @ex:der-from-definition. Giả sử $(x^n)' = n x^{n - 1}$. Vì $x^{n + 1} = x \cdot x^n$, quy tắc tích cho
$$ (x^{n + 1})' = 1 \cdot x^n + x \cdot n x^{n - 1} = (n + 1) x^n . $$
:::

::: lean prop:power-rule
:::

Cùng với quy tắc tổng, mỗi đa thức khả vi trên $\mathbb{R}$, và đạo hàm của nó lại là một đa thức: với $p(x) = \sum_{k=0}^{n} c_k x^k$, ta có $p'(x) = \sum_{k=1}^{n} k c_k x^{k - 1}$. Cùng với quy tắc thương, mỗi hàm hữu tỉ $p/q$ khả vi tại mọi điểm mà $q \ne 0$. @exr:der-integer-powers mở rộng quy tắc lũy thừa cho mọi số nguyên $n$.

::: example ex:der-rules (Áp dụng các quy tắc)
1. $p(x) = 3x^4 - 5x^2 + 7$ có $p'(x) = 12x^3 - 10x$.
2. Với $x \ne 1$,
$$ \Big( \frac{x^2 + 1}{x - 1} \Big)' = \frac{2x(x - 1) - (x^2 + 1) \cdot 1}{(x - 1)^2} = \frac{x^2 - 2x - 1}{(x - 1)^2} . $$
3. Với $x > 0$, quy tắc tích cho $(x \sqrt x)' = \sqrt x + x \cdot \frac{1}{2\sqrt x} = \frac32 \sqrt x$. Vậy quy tắc lũy thừa cũng đúng cho $x^{3/2}$; @sec:der-inverse chứng minh nó cho mọi lũy thừa hữu tỉ.
:::

Quy tắc hữu ích nhất là quy tắc cho hàm hợp. Với $h(x) = (1 + x^2)^{10}$, ta có thể khai triển lũy thừa thành một đa thức bậc 20, nhưng **quy tắc dây chuyền** cho đạo hàm ngay lập tức. Ý tưởng của nó nằm trong @fig:der-chain-rule-gears: gần $a$, hàm $g$ kéo giãn các độ dài nhỏ theo hệ số xấp xỉ $g'(a)$, và gần $g(a)$, hàm $f$ kéo giãn chúng theo hệ số xấp xỉ $f'(g(a))$. Vậy $f \circ g$ kéo giãn chúng theo hệ số xấp xỉ bằng tích của hai hệ số.

::: figure fig:der-chain-rule-gears {fig=n1-chain-rule-gears width=0.9}
Quy tắc dây chuyền cho $g(x) = x^2$ tại $a = 1$ và $f(u) = u^{3/2}$ tại $b = g(1) = 1$, với $g'(1) = 2$ và $f'(1) = \tfrac32$. Khoảng $[1, 1.1]$ có độ dài $0.1$ được $g$ biến thành $[1, 1.21]$, có độ dài xấp xỉ $2 \cdot 0.1$, rồi được $f$ biến thành $[1, 1.331]$, có độ dài xấp xỉ $\tfrac32 \cdot 2 \cdot 0.1 = 0.3$. Hàm hợp là $x^3$, có đạo hàm bằng 3 tại 1.
:::

::: theorem thm:chain-rule (Quy tắc dây chuyền)
Cho $g$ xác định trên một khoảng mở chứa $a$ và khả vi tại $a$. Cho $f$ xác định trên một khoảng mở $J$ chứa $b = g(a)$ và khả vi tại $b$. Khi đó $f \circ g$ xác định trên một khoảng mở chứa $a$, khả vi tại $a$, và
$$ (f \circ g)'(a) = f'(g(a)) \, g'(a) . $$
:::

::: proof
Hàm $g$ liên tục tại $a$ theo @thm:differentiable-continuous, và $J$ chứa một khoảng $(b - r, b + r)$ với $r > 0$. Vậy có một $\delta > 0$ sao cho $|g(x) - b| < r$ với $|x - a| < \delta$, và $f \circ g$ xác định trên $(a - \delta, a + \delta)$.

Theo @prop:linear-approximation, có một hàm $\varepsilon$ sao cho
$$ f(b + k) = f(b) + f'(b) k + k \, \varepsilon(k) , $$
trong đó $\varepsilon$ liên tục tại 0 và $\varepsilon(0) = 0$. Với $|h| < \delta$, đặt $k(h) = g(a + h) - g(a)$. Khi đó $g(a + h) = b + k(h)$, và
$$ f(g(a + h)) - f(g(a)) = f'(b) \, k(h) + k(h) \, \varepsilon(k(h)) = \big( f'(b) + \varepsilon(k(h)) \big) \, k(h) . $$
Với $h \ne 0$, ta chia cho $h$:
$$ \frac{f(g(a + h)) - f(g(a))}{h} = \big( f'(b) + \varepsilon(k(h)) \big) \, \frac{g(a + h) - g(a)}{h} . $$
Khi $h \to 0$, tỉ sai phân cuối cùng dần tới $g'(a)$. Hàm $h \mapsto k(h)$ liên tục tại 0 với $k(0) = 0$, và $\varepsilon$ liên tục tại 0, nên theo @thm:composition-continuous, $\varepsilon(k(h)) \to \varepsilon(0) = 0$. Các quy tắc tính giới hạn cho giới hạn $f'(b) \, g'(a)$.
:::

::: lean thm:chain-rule
:::

Theo ký hiệu của Leibniz, với $y = f(u)$ và $u = g(x)$, quy tắc dây chuyền có dạng
$$ \frac{dy}{dx} = \frac{dy}{du} \cdot \frac{du}{dx} , $$
trông giống như việc giản ước $du$. Vẻ ngoài này là một cách ghi nhớ tốt, nhưng chứng minh cần nhiều hơn thế, như mục “Lỗi hay gặp” dưới đây cho thấy.

::: pitfall pit:der-chain-false-proof
Một chứng minh ngắn của quy tắc dây chuyền nhân và chia cho $g(a + h) - g(a)$:
$$ \frac{f(g(a + h)) - f(g(a))}{h} = \frac{f(g(a + h)) - f(g(a))}{g(a + h) - g(a)} \cdot \frac{g(a + h) - g(a)}{h} . $$
Chứng minh này hỏng khi $g(a + h) = g(a)$ với những bước $h$ gần 0 tùy ý. Điều đó xảy ra với một hàm hằng $g$, và cả với $g(x) = x^2 \sin(1/x)$ tại 0, hàm này bằng 0 tại mỗi $x = 1/(n\pi)$. Chứng minh ở trên không bao giờ chia cho $k(h)$, nên nó đúng trong mọi trường hợp.
:::

::: example ex:der-chain (Áp dụng quy tắc dây chuyền)
1. $\big((1 + x^2)^{10}\big)' = 10 (1 + x^2)^9 \cdot 2x = 20x(1 + x^2)^9$, với $f(u) = u^{10}$ và $g(x) = 1 + x^2$.
2. $\big(\sqrt{1 + x^2}\big)' = \dfrac{1}{2\sqrt{1 + x^2}} \cdot 2x = \dfrac{x}{\sqrt{1 + x^2}}$, với $f(u) = \sqrt u$, hàm này khả vi khi $u > 0$.
3. $\Big(\dfrac{1}{(1 + x^2)^3}\Big)' = -\dfrac{1}{(1 + x^2)^6} \cdot 3(1 + x^2)^2 \cdot 2x = -\dfrac{6x}{(1 + x^2)^4}$, với $f(u) = 1/u$ và $g(x) = (1 + x^2)^3$, và dùng quy tắc dây chuyền một lần nữa cho $g$.
4. Chương 16 chứng minh rằng $\sin' = \cos$. Với điều này, $\big(\sin(x^2)\big)' = 2x \cos(x^2)$.
:::

::: check chk:der-rules
1. Tính đạo hàm của $\dfrac{x^3 - 2x}{x^2 + 1}$.
2. Tính đạo hàm của $(2x + 1)^5$ bằng quy tắc dây chuyền, và kiểm tra hệ số của $x^4$ trong đạo hàm bằng khai triển của $(2x + 1)^5$.
3. Tính đạo hàm của $\sqrt{x^2 - 2x + 5}$, và giải thích vì sao hàm này khả vi trên toàn $\mathbb{R}$.
:::
