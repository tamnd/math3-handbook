---
title: "Giả thuyết Riemann cho ta điều gì"
source: content/T3-analytic-number-theory/07-explicit-formula/08-anxf-riemann.md
source_hash: "45662fa8"
translator: agent
reviewed_by: ""
---

Nếu mọi không điểm đều có $\beta_\rho = \frac12$, thì mỗi sóng có độ lớn $\frac{\sqrt x}{|\rho|}$. Tính đến tháng 12 năm 2026, [[riemann-hypothesis|giả thuyết Riemann]] chưa có chứng minh nào đã được bình duyệt. Một bản thảo của OpenAI, đề ngày 11 tháng 12 năm 2026, tuyên bố một chứng minh [@openai2026da]. Vào lúc viết sách, bản này chưa được bình duyệt, và chương này không dùng đến nó. Nhưng ta có thể chứng minh nó mạnh đến mức nào: giả thuyết này tương đương với một phát biểu về các số nguyên tố.

::: theorem thm:anxf-rh-error (Giả thuyết Riemann và số hạng sai số)
Các phát biểu sau đây tương đương với nhau.

1. Giả thuyết Riemann.
2. $\psi(x) = x + O(\sqrt x \log^2 x)$ với $x \ge 2$.
3. Với mọi $\varepsilon > 0$, ta có $\psi(x) = x + O_\varepsilon(x^{1/2 + \varepsilon})$ với $x \ge 2$.

Nếu chúng đúng, thì $\pi(x) = \operatorname{li}(x) + O(\sqrt x \log x)$ với $x \ge 2$.
:::

::: proof
*Từ 1 suy ra 2.* Ta lấy $T = x$ và $\eta = \frac12$ trong phần 1 của @prop:anxf-region-to-error. Phát biểu cho $\pi(x)$ suy ra từ @prop:anpt-transfer với $E(x) = \sqrt x \log^2 x$, vì $\int_2^x \frac{dt}{\sqrt t} \le 2 \sqrt x$. Phát biểu 2 kéo theo phát biểu 3, vì $\log^2 x = O_\varepsilon(x^\varepsilon)$.

*Từ 3 suy ra 1.* Với $\sigma > 1$, công thức tích phân @eq:ands-integral-formula cho $\psi(x)$ và $\int_1^\infty x^{-s} dx = \frac{1}{s - 1}$ cho
$$ - \frac{\zeta'(s)}{s \, \zeta(s)} - \frac{1}{s - 1} = \int_1^\infty \big( \psi(x) - x \big) x^{-s - 1} \, dx . $$ {#eq:anxf-difference-integral}
Theo phát biểu 3, tích phân này hội tụ tuyệt đối và đều trên $\sigma \ge \frac12 + 2\varepsilon$ với mỗi $\varepsilon > 0$. Vậy vế phải chỉnh hình với $\sigma > \frac12$ (@prop:cif-integral-holomorphic, @thm:cif-weierstrass). Theo @thm:cif-identity, vế trái không có cực điểm ở đó. Nhưng nó có một cực điểm tại mỗi không điểm của $\zeta(s)$. Vậy $\zeta(s)$ không có không điểm với $\sigma > \frac12$, và do tính đối xứng, cũng không có không điểm với $0 < \sigma < \frac12$.
:::

Nếu giả thuyết này đúng, ta cũng có thể đưa ra các hằng số. Schoenfeld chứng minh rằng nó kéo theo $|\psi(x) - x| \le \frac{1}{8\pi} \sqrt x \log^2 x$ với $x \ge 73.2$ [@schoenfeld1976]. Tại $x = 10^6$, cận này là $7594$, và sai số thật là $413$.

## Sai số không thể nhỏ hơn

Sai số có thể nhỏ hơn $\sqrt x$ không? Không, và điều này không cần giả thuyết nào.

::: theorem thm:anxf-oscillation (Sai số không nhỏ hơn căn bậc hai)
Gọi $\rho_1 = \frac12 + i \gamma_1$ với $\gamma_1 = 14.1347\ldots$ là không điểm đầu tiên, và gọi $m \ge 1$ là cấp của nó. Khi đó
$$ \limsup_{x \to \infty} \frac{\psi(x) - x}{\sqrt x} \ge \frac{m}{|\rho_1|} , \qquad \liminf_{x \to \infty} \frac{\psi(x) - x}{\sqrt x} \le - \frac{m}{|\rho_1|} , \qquad \frac{1}{|\rho_1|} = 0.0707\ldots $$ {#eq:anxf-oscillation}
:::

::: proof
Ta chứng minh khẳng định thứ nhất. Nếu nó sai, thì có các số $c < \frac{m}{|\rho_1|}$ và $x_0$ sao cho $A(x) = c \sqrt x - (\psi(x) - x) \ge 0$ với mọi $x \ge x_0$. Kế hoạch: dùng bổ đề Landau cho $A$ và xét điểm $\rho_1$. Theo @eq:anxf-difference-integral, với $\sigma > 1$,
$$ I(s) = \int_1^\infty A(x) \, x^{-s - 1} \, dx = \frac{c}{s - \frac12} + \frac{\zeta'(s)}{s \, \zeta(s)} + \frac{1}{s - 1} . $$ {#eq:anxf-landau-integral}

*Bước 1: tích phân hội tụ với $\sigma > \frac12$.* Vế phải chỉnh hình tại mọi số thực $s > \frac12$. Tại $s = 1$, hai cực điểm triệt tiêu nhau, và $\zeta(s)$ không có không điểm trên $(\frac12, 1)$ theo @eq:anzf-negative. Theo @cor:ands-landau-integral, hoành độ hội tụ của $I$ phải là một điểm kỳ dị. Vậy nó không vượt quá $\frac12$. Khi đó $I$ chỉnh hình với $\sigma > \frac12$, và @eq:anxf-landau-integral đúng ở đó.

*Bước 2: điểm $\rho_1$.* Vì $A(x) \ge 0$ với $x \ge x_0$, ta có $|I(\sigma + i\gamma_1)| \le I(\sigma) + K$ với $\frac12 < \sigma \le 1$, trong đó $K = 2 \int_1^{x_0} |A(x)| \, x^{-3/2} dx$. Ta nhân với $\sigma - \frac12$ và cho $\sigma \to \frac12$. Ở vế phải, chỉ cực điểm tại $\frac12$ có đóng góp, vì $\zeta(\frac12) \neq 0$, và giới hạn là $c$. Ở vế trái, hàm $\frac{\zeta'}{\zeta}$ có thặng dư $m$ tại $\rho_1$, và giới hạn là $\frac{m}{|\rho_1|}$. Vậy $\frac{m}{|\rho_1|} \le c$, và điều này mâu thuẫn với cách chọn $c$.

Với khẳng định thứ hai, ta dùng $A(x) = c \sqrt x + (\psi(x) - x)$. Hai số hạng cuối của @eq:anxf-landau-integral đổi dấu, và phần còn lại vẫn như vậy.
:::

Nếu giả thuyết Riemann sai, thì ngay bước 1 đã là một mâu thuẫn, vì $I$ sẽ có một cực điểm với $\sigma > \frac12$. Ta cần bước 2 khi giả thuyết đúng.

Với $10 \le x \le 10^6$, thương trong @fig:anxf-oscillation nằm giữa $-0.956$ và $0.711$. Tại các số nguyên từ $10$ đến $1100$, độ lớn lớn nhất của nó là $0.7049$, tại $x = 222$. Đây không phải là một cận cho mọi $x$. Năm 1914, Littlewood chứng minh rằng có các số $x$ lớn tùy ý với $\psi(x) - x > c \sqrt x \log\log\log x$, và cũng có các số $x$ như vậy với $\psi(x) - x < -c \sqrt x \log\log\log x$, trong đó $c > 0$ là một hằng số [@littlewood1914], [@ingham1932, Chương 5]. Ta không chứng minh điều này.

::: figure fig:anxf-oscillation {fig=t3-anxf-oscillation width=0.95}
Thương $\frac{\psi(x) - x}{\sqrt x}$ với $10 \le x \le 10^6$ trên một trục lôgarit. Các đường thẳng nét đứt nằm ở $\pm \frac{1}{|\rho_1|} = \pm 0.0707$. Theo định lý, ở cả hai phía, đường cong mãi mãi quay lại mọi lân cận của các đường thẳng này, hoặc vượt qua chúng.
:::

Với số các số nguyên tố, có thêm một hiệu ứng thứ hai. Tổng $\psi(x)$ cũng tính các bình phương của số nguyên tố, còn $\pi(x)$ thì không. Điều này làm $\pi(x)$ nhỏ đi khoảng $\frac{\sqrt x}{\log x}$ so với $\operatorname{li}(x)$. Các sóng, chia cho $\log x$, có cùng cấp độ lớn, nhưng với $x$ nhỏ thì chúng nhỏ hơn. Vì thế $\pi(x) < \operatorname{li}(x)$ trong mọi bảng kể từ $x = 8$. Định lý Littlewood nói rằng $\pi(x) - \operatorname{li}(x)$ cũng lớn hơn $c \frac{\sqrt x}{\log x} \log\log\log x$ với các số $x$ lớn tùy ý, và nhỏ hơn số đối của đại lượng này với các số $x$ khác cũng lớn tùy ý. Vậy dấu thay đổi vô hạn lần.

## Cấp số cộng

Nếu [[generalized-riemann-hypothesis|giả thuyết Riemann tổng quát]] đúng, thì các số nguyên tố cũng được phân bố đều trong các cấp số cộng, với mọi $q$ cùng một lúc.

::: corollary cor:anxf-grh-progressions (Số nguyên tố trong cấp số cộng dưới giả thuyết tổng quát)
Giả sử giả thuyết Riemann tổng quát đúng (@def:anzr-grh). Khi đó, với $x \ge 2$, $1 \le q \le x$ và $\gcd(a, q) = 1$, ta có công thức sau, trong đó hằng số là tuyệt đối:
$$ \psi(x; q, a) = \frac{x}{\varphi(q)} + O(\sqrt x \log^2 x) . $$ {#eq:anxf-grh-progressions}
:::

::: proof
Tính trực giao của các đặc trưng cho $\psi(x; q, a) = \frac{1}{\varphi(q)} \sum_\chi \overline{\chi(a)} \, \psi(x, \chi)$. Theo phần 3 của @thm:anxf-explicit-l và @thm:anxf-rh-error, đặc trưng $\chi_0$ cho $\frac{1}{\varphi(q)} \big( x + O(\sqrt x \log^2 x) \big)$. Với $\chi \neq \chi_0$, ta lấy $T = x$ trong phần 2 của @thm:anxf-explicit-l. Mọi không điểm đều có $\beta_\rho = \frac12$, nên theo @eq:anxf-unit-interval-l,
$$ |\psi(x, \chi)| \le \sqrt x \sum_{|\gamma_\rho| \le x} \frac{1}{|\rho|} + O(\log^2 qx + \sqrt x \log q) = O(\sqrt x \log^2 qx) . $$
Ở đây $\log qx \le 2 \log x$. Trung bình theo $\varphi(q)$ đặc trưng có cùng cận này.
:::

Số hạng chính chỉ lớn hơn sai số nếu $q$ nhỏ hơn khoảng $\frac{\sqrt x}{\log^2 x}$. Chương 11 chứng minh mà không cần giả thuyết nào rằng số hạng chính lớn hơn sai số với hầu hết các $q$ không vượt quá $\frac{\sqrt x}{\log^B x}$, với một hằng số $B$.

::: check chk:anxf-riemann
1. Giả sử $\psi(x) = x + O(x^{0.6})$. Từ đó suy ra điều gì về các không điểm?
2. Chứng minh của @thm:anxf-oscillation dùng $\zeta(s) \neq 0$ với $\frac12 \le s < 1$ ở chỗ nào?
3. @cor:anxf-grh-progressions nói gì khi $q = x$?
:::
