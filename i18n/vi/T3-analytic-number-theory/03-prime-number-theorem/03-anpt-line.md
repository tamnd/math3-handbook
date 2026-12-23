---
title: "Một đường thẳng không có không điểm"
source: content/T3-analytic-number-theory/03-prime-number-theorem/03-anpt-line.md
source_hash: "bc0e75e2"
translator: agent
reviewed_by: ""
---

Với $\sigma > 1$, chuỗi $\sum \Lambda(n) n^{-s}$ là $-\frac{\zeta'(s)}{\zeta(s)}$, theo @eq:ands-mu-lambda. Câu hỏi của mục này là hàm đó thác triển sang trái được bao xa. Hàm $\zeta'$ không gây khó khăn gì, nhưng mỗi không điểm của $\zeta$ là một cực điểm của thương.

## Thác triển

Theo @thm:gz-zeta-continuation, hàm $h(s) = \zeta(s) - \frac{1}{s - 1}$ chỉnh hình với $\sigma > 0$. Ta cần giá trị của nó tại 1. Công thức @eq:gz-zeta-minus-pole tại $s = 1$ cho ta
$$ h(1) = \sum_{n = 1}^\infty \int_n^{n + 1} \Big( \frac1n - \frac1x \Big)\, dx = \lim_{N \to \infty} \Big( \sum_{n = 1}^N \frac1n - \log(N + 1) \Big) = \gamma , $$ {#eq:anpt-zeta-gamma}
theo @cor:euler-constant. Chẳng hạn $\zeta(1.01) = 100.5779\ldots$, còn $100 + \gamma = 100.5772\ldots$

::: lemma lem:anpt-log-derivative (Đạo hàm lôgarit trên đường thẳng)
Có một tập mở $U$ chứa mọi $s$ với $\sigma \ge 1$ sao cho $\frac{\zeta'(s)}{\zeta(s)} + \frac{1}{s - 1}$ chỉnh hình trên $U$. Giá trị của hàm này tại $s = 1$ là $\gamma$. Vậy $-\frac{\zeta'(s)}{\zeta(s)} - \zeta(s)$ cũng chỉnh hình trên $U$, và giá trị của nó tại $s = 1$ là $-2\gamma$.
:::

::: proof
Đặt $g(s) = (s - 1)\, \zeta(s) = 1 + (s - 1)\, h(s)$. Hàm này chỉnh hình với $\sigma > 0$. Ta có $g(1) = 1$. Với $\sigma > 1$, tích Euler cho ta $\zeta(s) \ne 0$ (@prop:ands-first-series), và với $\sigma = 1$, $t \ne 0$ ta có $\zeta(1 + it) \ne 0$ theo @thm:gz-no-zeros-line. Vậy $g$ không có không điểm nào với $\sigma \ge 1$. Gọi $U$ là tập mọi $s$ với $\sigma > 0$ và $g(s) \ne 0$. Tập này mở, vì $g$ liên tục.

Trên $U$, hàm $\frac{g'(s)}{g(s)}$ chỉnh hình, và với $s \ne 1$ nó bằng $\frac{1}{s - 1} + \frac{\zeta'(s)}{\zeta(s)}$. Tại $s = 1$ nó bằng $g'(1) = h(1) = \gamma$. Từ đó ta được khẳng định cuối, vì $-\frac{\zeta'(s)}{\zeta(s)} - \zeta(s) = -\frac{g'(s)}{g(s)} - h(s)$.
:::

Chứng minh không cho ta bề rộng nào cho phần của $U$ ở bên trái đường thẳng. Khi $\lvert t \rvert$ tăng, các không điểm của $\zeta(s)$ có thể đến ngày càng gần đường thẳng, như trong @fig:anpt-line. Chương 6 cho một bề rộng phụ thuộc vào $t$, và Chương 7 biến nó thành một số hạng sai số cho $\psi(x)$.

::: figure fig:anpt-line {fig=t3-anpt-line width=0.66}
Hàm $\frac{\zeta'(s)}{\zeta(s)}$ có các cực điểm tại các dấu chéo. Với $\sigma > 1$ (phần đậm), chuỗi cho ta hàm này. Bổ đề thác triển nó qua đường $\sigma = 1$ (nét dày) tới một tập mở (phần nhạt), và biên trái của tập này (nét đứt) chỉ được vẽ phác. Dấu chéo trên đường thẳng là cực điểm tại $s = 1$, còn các dấu chéo khác là các không điểm của $\zeta(s)$.
:::

## Một không điểm sẽ gây ra dao động

Bổ đề dùng việc $\zeta(1 + it) \ne 0$. Bản thân định lý số nguyên tố cũng không cho phép có không điểm trên đường này.

::: proposition prop:anpt-converse (Mệnh đề đảo)
Giả sử $\psi(x) \sim x$. Khi đó $\zeta(1 + it) \ne 0$ với mọi số thực $t \ne 0$.
:::

::: proof
Ở đây ta không dùng @thm:gz-no-zeros-line. Theo @prop:ands-integral-formula, $-\frac{\zeta'(s)}{\zeta(s)} = s \int_1^\infty \psi(x)\, x^{-s - 1}\, dx$ với $\sigma > 1$. Ta cũng có $s \int_1^\infty x \cdot x^{-s - 1}\, dx = \frac{s}{s - 1}$. Trừ hai đẳng thức:
$$ \Phi(s) = -\frac{\zeta'(s)}{\zeta(s)} - \frac{s}{s - 1} = s \int_1^\infty \frac{\psi(x) - x}{x^{s + 1}}\, dx . $$ {#eq:anpt-phi}
Lấy $\varepsilon > 0$, và chọn $X \ge 1$ sao cho $\lvert \psi(x) - x \rvert \le \varepsilon x$ với $x \ge X$. Với $\sigma > 1$, phần của tích phân tới $X$ có giá trị tuyệt đối không vượt quá $C_X = \int_1^X \lvert \psi(x) - x \rvert\, x^{-2}\, dx$. Phần còn lại không vượt quá $\varepsilon \int_X^\infty x^{-\sigma}\, dx \le \frac{\varepsilon}{\sigma - 1}$. Vậy
$$ (\sigma - 1)\, \lvert \Phi(\sigma + it) \rvert \le \lvert \sigma + it \rvert\, \big( (\sigma - 1)\, C_X + \varepsilon \big) . $$
Giữ $t$ cố định và cho $\sigma \to 1$. Giới hạn trên của vế trái không vượt quá $\varepsilon \lvert 1 + it \rvert$ với mọi $\varepsilon > 0$, nên $(\sigma - 1)\, \Phi(\sigma + it) \to 0$.

Bây giờ lấy $t \ne 0$, và gọi $m \ge 0$ là bội của không điểm $1 + it$ của $\zeta$. Nếu $1 + it$ không là không điểm, ta lấy $m = 0$. Ở gần $1 + it$, hàm $\frac{\zeta'(s)}{\zeta(s)}$ bằng $\frac{m}{s - 1 - it}$ cộng với một hàm chỉnh hình, và $\frac{s}{s - 1}$ bị chặn. Vậy $(\sigma - 1)\, \Phi(\sigma + it) \to -m$. Hai giới hạn bằng nhau, nên $m = 0$.
:::

Nếu $1 + i\tau$ là một không điểm thì các số nguyên tố sẽ trông như thế nào? Khi đó $1 - i\tau$ cũng là một không điểm, vì $\zeta(\bar s) = \overline{\zeta(s)}$. Với các không điểm đơn, hàm $-\frac{\zeta'(s)}{\zeta(s)}$ sẽ có các cực điểm $\frac{1}{s - 1}$, $\frac{-1}{s - 1 - i\tau}$ và $\frac{-1}{s - 1 + i\tau}$. Công thức $s \int_1^\infty \frac{x^{1 + i\tau}}{1 + i\tau}\, x^{-s - 1}\, dx = \frac{s}{(1 + i\tau)(s - 1 - i\tau)}$ cho biết hàm nào của $x$ có một cực điểm như vậy với thặng dư 1. Vậy ta dự đoán
$$ \frac{\psi(x)}{x} \approx 1 - \frac{x^{i\tau}}{1 + i\tau} - \frac{x^{-i\tau}}{1 - i\tau} = 1 - 2 \operatorname{Re} \frac{x^{i\tau}}{1 + i\tau} . $$ {#eq:anpt-swing}
Vế phải có chu kỳ $\frac{2\pi}{\tau}$ theo biến $\log x$, và nó không bao giờ ổn định (@fig:anpt-swing).

::: figure fig:anpt-swing {fig=t3-anpt-swing width=0.95}
Hàm của @eq:anpt-swing với $\tau = 5$ (nét dày) và $\frac{\psi(x)}{x}$ thật (nét mảnh), với $1 \le x \le 10^4$. Sóng có biên độ $\frac{2}{\sqrt{26}} = 0.392$ với mọi $x$. Trục ngang theo thang lôgarit.
:::

::: check chk:anpt-line
1. Thặng dư của $-\frac{\zeta'(s)}{\zeta(s)}$ tại $s = 1$ là gì, và tại một không điểm bội $m$ thì là gì?
2. Trong chứng minh của @prop:anpt-converse, điều kiện $t \ne 0$ được dùng ở đâu? Với $t = 0$, lập luận cho ta điều gì?
3. Giả sử chỉ có $\lvert \psi(x) - x \rvert \le \frac{x}{10}$ với $x$ lớn. Khi đó chứng minh nói gì về một không điểm tại $1 + it$ với $\lvert t \rvert < 9$?
:::
