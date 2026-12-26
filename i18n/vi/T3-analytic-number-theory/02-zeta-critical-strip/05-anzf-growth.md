---
title: "Độ tăng trong dải"
source: content/T3-analytic-number-theory/02-zeta-critical-strip/05-anzf-growth.md
source_hash: "763958f9"
translator: agent
reviewed_by: ""
---

Hơi về bên phải của dải, tại $\sigma = 1 + \delta$, hàm $\zeta$ bị chặn. Hơi về bên trái, tại $\sigma = -\delta$, nó có độ lớn $|t|^{1/2 + \delta}$ theo @eq:anzf-factor và @prop:anzf-factor-size. Các số mũ của $|t|$ vào khoảng $0$ và $\frac12$. Vậy có thể đoán rằng số mũ tại $\sigma = \frac12$ không vượt quá trung bình của chúng, là $\frac14$. Công cụ cho một phỏng đoán như vậy là nguyên lý cực đại. Nhưng một dải thì không bị chặn, và nguyên lý này cần thêm một giả thiết ở vô cực.

::: example ex:anzf-pl-failure (Bị chặn trên các cạnh, lớn ở bên trong)
Cho $f(s) = e^{\cos s}$ trong dải $-\frac\pi2 \le \sigma \le \frac\pi2$. Vì $\operatorname{Re} \cos(\sigma + it) = \cos \sigma \cosh t$, trên cả hai cạnh $|f(s)| = 1$. Trên đường chính giữa, $f(it) = e^{\cosh t}$. Giá trị này là $43$ tại $t = 2$ và $7.2 \cdot 10^{11}$ tại $t = 4$.
:::

Hàm trong ví dụ tăng như $e^{\frac12 e^{|t|}}$. Định lý tiếp theo nói rằng một hàm vi phạm nguyên lý cực đại trong dải này phải tăng nhanh cỡ như vậy.

::: theorem thm:anzf-phragmen-lindelof (Định lý Phragmén-Lindelöf cho một dải)
Cho $a < b$. Cho $f$ liên tục với $a \le \sigma \le b$ và chỉnh hình với $a < \sigma < b$. Giả sử có các hằng số $C > 0$ và $0 < c < \frac{\pi}{b - a}$ với
$$ |f(\sigma + it)| \le \exp\big( C e^{c|t|} \big) \qquad \text{trong dải.} $$ {#eq:anzf-pl-growth}
Nếu $|f(s)| \le M$ trên cả hai đường $\sigma = a$ và $\sigma = b$, thì $|f(s)| \le M$ trong toàn dải.

Điều tương tự đúng cho nửa dải $a \le \sigma \le b$, $t \ge t_0$, nếu $|f(s)| \le M$ trên toàn bộ biên của nó.
:::

Đây là **định lý Phragmén-Lindelöf cho một dải**. Trong ví dụ, $b - a = \pi$ và $c = 1$, nên không thể làm yếu điều kiện về $c$.

::: proof
Ta nhân $f$ với một hàm gần $1$ và tiến tới $0$ nhanh hơn mức mà $f$ có thể tăng. Có thể giả sử $M > 0$. Đặt $m = \frac{a + b}{2}$, chọn $d$ với $c < d < \frac{\pi}{b - a}$, và cho $\varepsilon > 0$. Đặt $g(s) = f(s) \exp\big( -\varepsilon \cos(d(s - m)) \big)$. Với $s$ trong dải, $|d(\sigma - m)| \le \frac{d(b - a)}{2} < \frac\pi2$. Với $\kappa = \cos\frac{d(b - a)}{2} > 0$ ta được $\operatorname{Re} \cos(d(s - m)) = \cos(d(\sigma - m)) \cosh(dt) \ge \kappa \cosh(dt) > 0$. Vậy $|g| \le |f|$, và $|g(s)| \le \exp\big( C e^{c|t|} - \frac12 \varepsilon \kappa e^{d|t|} \big)$. Vì $d > c$, vế phải tiến tới $0$ khi $|t| \to \infty$. Chọn $T$ với $|g(s)| \le M$ khi $|t| \ge T$. Trên biên của hình chữ nhật $a \le \sigma \le b$, $|t| \le T$ ta có $|g| \le M$, và theo @cor:cif-maximum-boundary điều này cũng đúng ở bên trong. Vậy $|g(s)| \le M$ trong toàn dải. Với $s$ cố định, cho $\varepsilon \to 0$. Khi đó $g(s) \to f(s)$, và $|f(s)| \le M$. Trong một nửa dải, dùng hình chữ nhật $t_0 \le t \le T$.
:::

## Cận theo tính lồi

Với $\zeta$ có hai trở ngại. Trở ngại thứ nhất là cực điểm tại $1$. Có thể khử nó bằng thừa số $s - 1$, hoặc tránh nó bằng một nửa dải $t \ge 1$, như ta làm ở đây. Trở ngại thứ hai là $\zeta$ không bị chặn trên cạnh trái. Vậy ta chia nó cho một hàm chỉnh hình có độ lớn đúng như dự đoán.

::: theorem thm:anzf-convexity (Cận theo tính lồi)
Cho $\varepsilon > 0$. Với $0 \le \sigma \le 1$ và $|t| \ge 1$,
$$ \zeta(\sigma + it) = O_\varepsilon\big( |t|^{\frac{1 - \sigma}{2} + \varepsilon} \big) . $$ {#eq:anzf-convexity}
Nói riêng, $\zeta(\frac12 + it) = O_\varepsilon(|t|^{1/4 + \varepsilon})$.
:::

::: proof
Vì $\zeta(\bar s) = \overline{\zeta(s)}$, ta cho $t \ge 1$. Có thể giả sử $\varepsilon \le \frac12$, và ta đặt $\delta = 2\varepsilon$. Trong nửa dải $H$ cho bởi $-\delta \le \sigma \le 1 + \delta$, $t \ge 1$, số $-is = t - i\sigma$ có phần thực dương. Vậy $G(s) = \zeta(s) \exp\big( -\frac12 (1 + \delta - s) \log(-is) \big)$ chỉnh hình trong $H$. Phần thực của $(1 + \delta - s) \log(-is)$ là $(1 + \delta - \sigma) \log|s| + t \arg(-is)$, và $|t \arg(-is)| = |t \arctan\frac\sigma t| \le |\sigma| \le 2$. Vậy
$$ |G(s)| = |\zeta(s)| \cdot |s|^{-\frac{1 + \delta - \sigma}{2}} \cdot e^{\eta} \qquad \text{với } |\eta| \le 1 . $$ {#eq:anzf-convexity-weight}
Ta kiểm tra biên của $H$. Với $\sigma = 1 + \delta$, lũy thừa bằng $1$ và $|\zeta(s)| \le \zeta(1 + \delta)$. Với $\sigma = -\delta$, $|\zeta(s)| = |X(s)| \, |\zeta(1 + \delta - it)| = O_\delta(t^{1/2 + \delta})$ theo @prop:anzf-factor-size, và lũy thừa trong @eq:anzf-convexity-weight có số mũ $-\frac12 - \delta$. Đoạn thẳng tại $t = 1$ là compact. Vậy $|G| \le M$ trên biên, và $M$ chỉ phụ thuộc vào $\delta$. Theo @cor:anzf-polynomial-growth, trong $H$ hàm $\zeta$ tăng không nhanh hơn một lũy thừa của $t$, nên @eq:anzf-pl-growth đúng với mỗi $c > 0$. Theo định lý Phragmén-Lindelöf, $|G| \le M$ trong $H$. Vì $|s| \le 3t$, điều này cho $\zeta(s) = O_\delta(t^{(1 + \delta - \sigma)/2})$, và $\frac\delta2 = \varepsilon$.
:::

Số mũ $\frac14$ trên đường tới hạn được gọi là **cận theo tính lồi**, vì các số mũ nằm trên một đoạn thẳng nối hai cạnh (@fig:anzf-growth). Các con số gợi ý rằng số mũ đúng nhỏ hơn. Giá trị lớn nhất của $|\zeta(\frac12 + it)|$ với $1 \le t \le T$ là $1.55$ khi $T = 10$, $4.48$ khi $T = 100$ và $9.41$ khi $T = 1000$.

::: figure fig:anzf-growth {fig=t3-anzf-growth width=0.75}
Các số mũ $a$ với $\zeta(\sigma + it) = O_\varepsilon(|t|^{a + \varepsilon})$. Với $\sigma \ge 1$ và $\sigma \le 0$, số mũ đã biết (nét liền). Ở giữa, cận theo tính lồi là đoạn thẳng (nét đứt). Giả thuyết Lindelöf cho đường cong thấp nhất có thể (chấm chấm). Điểm tại $\sigma = \frac12$ là giá trị $\frac{13}{84}$.
:::

Sau đây là ba sự kiện được nêu không kèm chứng minh. Số mũ $\frac16$ trên đường tới hạn là của Hardy, Littlewood và Weyl [@titchmarsh1986, Chương 5]. Số mũ tốt nhất đã biết vào năm 2026 là $\frac{13}{84} = 0.1547\ldots$ [@bourgain2017]. Giả thuyết Lindelöf nói rằng số mũ là $0$, tức là $\zeta(\frac12 + it) = O_\varepsilon(|t|^\varepsilon)$ [@lindelof1908]. Tính đến tháng 12 năm 2026, giả thuyết này chưa có chứng minh nào đã được bình duyệt. Chương 12 cho thấy nó được suy ra từ giả thuyết Riemann. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố giả thuyết Riemann [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Giá trị lớn nhất của $|\zeta(\frac12 + it)|$ với $1 \le t \le T$ thì không bị chặn khi $T$ tăng, theo @exr:anzf-unbounded.

## Gần đường thẳng 1

Chương 3 và 6 xét các điểm gần đường $\sigma = 1$. Ở đó một lôgarit thay chỗ cho lũy thừa.

::: proposition prop:anzf-near-one (Các cận gần đường thẳng 1)
Cho $A > 0$. Với $|t| \ge 2$, $\sigma \ge \frac12$ và $\sigma \ge 1 - \frac{A}{\log|t|}$,
$$ \zeta(\sigma + it) = O_A(\log |t|) , \qquad \zeta'(\sigma + it) = O_A(\log^2 |t|) . $$ {#eq:anzf-near-one}
:::

::: proof
Với $\sigma \ge 2$, cả hai hàm đều bị chặn bởi các giá trị của chúng tại $2$. Ta chứng minh cận thứ nhất cho $\sigma \le 2$ trong một miền rộng hơn, với $\sigma \ge \frac18$ và $|t| \ge \frac32$. Lấy $x = |t|$ trong @lem:anzf-approximation. Với $n \le |t|$ ta có $n^{-\sigma} \le n^{-1} n^{A/\log|t|} \le \frac{e^A}{n}$, nên tổng không vượt quá $e^A (1 + \log|t|)$. Số hạng tiếp theo không vượt quá $\frac{|t|^{1 - \sigma}}{|t|} \le 1$, và sai số là $O(1)$.

Với đạo hàm, cho $\sigma \le 2$ và $r = \frac{1}{4 \log|t|} \le 0.37$. Một điểm $s' = \sigma' + it'$ với $|s' - s| = r$ có $\sigma' \ge \frac18$ và $|t'| \ge \frac32$. Hơn nữa $\log|t'| \le 2 \log|t|$, nên $\sigma' \ge 1 - \frac{A + 1}{\log|t|} \ge 1 - \frac{2A + 2}{\log|t'|}$. Vậy cận thứ nhất đúng tại $s'$ với $2A + 2$ thay cho $A$. Ước lượng Cauchy @eq:cif-estimates trên đường tròn này cho $|\zeta'(s)| \le \frac1r O_A(\log|t|) = O_A(\log^2|t|)$.
:::

::: check chk:anzf-growth
1. @thm:anzf-convexity cho điều gì về $\zeta(\frac34 + it)$?
2. Một hàm $f$ chỉnh hình và có giá trị tuyệt đối không vượt quá $e^{|t|}$ trong dải $0 \le \sigma \le 1$, và không vượt quá $5$ trên cả hai cạnh. Ở bên trong nó có thể lớn đến đâu?
3. Vì sao ta không thể dùng @thm:anzf-phragmen-lindelof cho chính $\zeta$ trong dải $-1 \le \sigma \le 2$?
:::
