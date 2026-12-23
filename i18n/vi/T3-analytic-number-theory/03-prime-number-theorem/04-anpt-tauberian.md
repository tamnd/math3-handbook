---
title: "Một định lý Tauber và chứng minh"
source: content/T3-analytic-number-theory/03-prime-number-theorem/04-anpt-tauberian.md
source_hash: "93ef2ada"
translator: agent
reviewed_by: ""
---

Ta biết hàm $-\frac{\zeta'(s)}{\zeta(s)}$ ở gần mọi điểm của đường $\sigma = 1$, và ta muốn biết các tổng $\psi(x)$. Một định lý đi ngược từ một hàm về các hệ số của nó được gọi là một định lý Tauber.

Một ví dụ nhỏ cho thấy chỗ khó. Lấy $f(t) = \cos t$ với $t \ge 0$. Với $\operatorname{Re} z > 0$ ta có $\int_0^\infty f(t) e^{-zt}\, dt = \frac{z}{z^2 + 1}$, và hàm này có giá trị 0 tại $z = 0$. Nhưng tích phân $\int_0^T \cos t\, dt = \sin T$ không có giới hạn. Bản thân hàm này báo trước điều đó: nó có các cực điểm tại $\pm i$ trên đường $\operatorname{Re} z = 0$. Định lý Newman nói rằng nếu không có các điểm kỳ dị như vậy thì tích phân hội tụ.

::: theorem thm:anpt-newman (Định lý giải tích của Newman)
Cho $f \colon [0, \infty) \to \mathbb{C}$ bị chặn, và khả tích Riemann trên mỗi khoảng bị chặn. Với $\operatorname{Re} z > 0$, đặt $g(z) = \int_0^\infty f(t)\, e^{-zt}\, dt$. Giả sử $g$ thác triển được thành một hàm chỉnh hình trên một tập mở $U$ chứa mọi $z$ với $\operatorname{Re} z \ge 0$. Khi đó tích phân $\int_0^\infty f(t)\, dt$ hội tụ, và giá trị của nó là $g(0)$.
:::

Đây là **định lý Tauber của Newman**. Kế hoạch là viết $g(0) - \int_0^T f(t)\, dt$ thành một tích phân chu tuyến quanh 0 (@fig:anpt-contour). Một thừa số khéo chọn trong hàm dưới dấu tích phân làm cho các phần ở xa 0 trở nên nhỏ, còn phần ở bên trái đường thẳng chứa $e^{zT}$ với $\operatorname{Re} z < 0$, và thừa số này tiến tới 0 khi $T \to \infty$.

::: figure fig:anpt-contour {fig=t3-anpt-contour width=0.62}
Chu tuyến của Newman. $C_+$ là nửa đường tròn ở bên phải. $C_-$ gồm đoạn thẳng trên $\operatorname{Re} z = -\delta$ và hai cung ngắn, và nó nằm trong tập $U$ (phần tô, với biên chấm chấm). Với hàm nguyên $g_T$, ta có thể dùng nửa đường tròn nét đứt $C_-'$ thay cho $C_-$.
:::

::: proof
Giả sử $\lvert f(t) \rvert \le B$ với mọi $t$. Với $T > 0$, đặt $g_T(z) = \int_0^T f(t)\, e^{-zt}\, dt$. Với mỗi $z$, chuỗi $e^{-zt} = \sum_k \frac{(-zt)^k}{k!}$ hội tụ đều với $0 \le t \le T$, nên $g_T(z) = \sum_k \frac{(-z)^k}{k!} \int_0^T f(t)\, t^k\, dt$ theo @prop:nsp-integral-limit. Chuỗi lũy thừa này hội tụ với mọi $z$, nên $g_T$ chỉnh hình trên $\mathbb{C}$. Ta phải chứng tỏ $g_T(0) \to g(0)$ khi $T \to \infty$.

*Chu tuyến.* Cố định $R > 0$. Đoạn thẳng từ $-iR$ đến $iR$ là một tập con compact của tập mở $U$. Vậy có một $\delta$ với $0 < \delta \le \frac R2$ sao cho hình chữ nhật $-\delta \le \operatorname{Re} z \le 0$, $\lvert \operatorname{Im} z \rvert \le R$ nằm trong $U$. Số $\delta$ này phụ thuộc vào $R$. Gọi $C$ là biên của tập mọi $z$ với $\lvert z \rvert \le R$ và $\operatorname{Re} z \ge -\delta$, theo hướng dương. Cả $C$ và phần trong của nó đều nằm trong $U$. Gọi $C_+$ là phần của $C$ với $\operatorname{Re} z \ge 0$ và $C_-$ là phần còn lại, như trong @fig:anpt-contour.

Hàm $(g(z) - g_T(z))\, e^{zT} \big( 1 + \frac{z^2}{R^2} \big) \frac1z$ chỉnh hình trên $U$ trừ điểm $z = 0$, và thặng dư của nó tại đó là $g(0) - g_T(0)$. Theo định lý thặng dư (@thm:res-residue-theorem),
$$ g(0) - g_T(0) = \frac{1}{2\pi i} \oint_C \big( g(z) - g_T(z) \big)\, e^{zT} \Big( 1 + \frac{z^2}{R^2} \Big) \frac{dz}{z} . $$ {#eq:anpt-newman-contour}
Viết $z = x + iy$. Trên đường tròn $\lvert z \rvert = R$ ta có $\frac1z = \frac{\bar z}{R^2}$, nên
$$ \Big( 1 + \frac{z^2}{R^2} \Big) \frac1z = \frac{\bar z + z}{R^2} = \frac{2x}{R^2} . $$ {#eq:anpt-newman-factor}

*Tích phân trên $C_+$.* Với $x > 0$
$$ \lvert g(z) - g_T(z) \rvert = \Big\lvert \int_T^\infty f(t)\, e^{-zt}\, dt \Big\rvert \le B \int_T^\infty e^{-xt}\, dt = \frac{B e^{-xT}}{x} . $$
Ta có $\lvert e^{zT} \rvert = e^{xT}$. Cùng với @eq:anpt-newman-factor, hàm dưới dấu tích phân có giá trị tuyệt đối không vượt quá $\frac{B e^{-xT}}{x} \cdot e^{xT} \cdot \frac{2x}{R^2} = \frac{2B}{R^2}$. Do tính liên tục, điều này đúng tại hai đầu mút, nơi $x = 0$. Độ dài của $C_+$ là $\pi R$. Vậy phần đóng góp vào @eq:anpt-newman-contour không vượt quá $\frac{1}{2\pi} \cdot \frac{2B}{R^2} \cdot \pi R = \frac BR$.

*Tích phân của phần có $g_T$ trên $C_-$.* Hàm $g_T$ chỉnh hình trên $\mathbb{C}$. Vậy ta có thể thay $C_-$ bằng nửa đường tròn $C_-'$ với $\lvert z \rvert = R$, $x \le 0$, vì điểm 0 không nằm giữa hai đường cong. Với $x < 0$ ta có $\lvert g_T(z) \rvert \le B \int_0^T e^{-xt}\, dt \le \frac{B e^{-xT}}{\lvert x \rvert}$. Như trên, hàm dưới dấu tích phân không vượt quá $\frac{2B}{R^2}$, và phần đóng góp không vượt quá $\frac BR$.

*Tích phân của phần có $g$ trên $C_-$.* Ở đây không có gì phụ thuộc vào $T$ ngoài thừa số $e^{zT}$. Gọi $M$ là giá trị lớn nhất của $\big\lvert g(z) \big( 1 + \frac{z^2}{R^2} \big) \frac1z \big\rvert$ trên đường cong compact $C_-$, đường này không đi qua 0. Số $M$ phụ thuộc vào $R$ và $\delta$. Trên đoạn thẳng, $\lvert e^{zT} \rvert = e^{-\delta T}$, và độ dài của đoạn này không vượt quá $2R$. Trên mỗi cung trong hai cung, $\lvert x \rvert \le \delta \le \frac R2$. Với $z = R e^{i\varphi}$ ta có $\lvert \sin \varphi \rvert = \sqrt{1 - \frac{x^2}{R^2}} \ge \frac12$, nên một bước nhỏ trên cung có độ dài $\lvert dz \rvert = \frac{\lvert dx \rvert}{\lvert \sin \varphi \rvert} \le 2 \lvert dx \rvert$. Vậy phần đóng góp không vượt quá
$$ \frac{M}{2\pi} \Big( 2R\, e^{-\delta T} + 2 \int_{-\delta}^0 e^{xT} \cdot 2\, dx \Big) \le \frac{M}{2\pi} \Big( 2R\, e^{-\delta T} + \frac4T \Big) . $$
Với $R$, $\delta$ và $M$ cố định, cận này tiến tới 0 khi $T \to \infty$.

*Kết thúc.* Ba cận trên cho ta $\limsup_{T \to \infty} \lvert g(0) - g_T(0) \rvert \le \frac{2B}{R}$. Vế trái không phụ thuộc vào $R$, và $R$ là một số dương tùy ý. Vậy giới hạn trên bằng 0.
:::

::: pitfall pit:anpt-order
Thứ tự của các lựa chọn là quan trọng. Trước hết $R$ được cố định, sau đó là $\delta$ và $M$, rồi $T$ mới tiến tới vô cực. Bạn không thể cho $R$ và $T$ cùng tăng: khi $R$ tăng, bề rộng $\delta$ có thể co về 0 và $M$ có thể tăng, và ta không biết gì về tốc độ của chúng. Vì thế định lý chỉ cho một giới hạn mà không cho số hạng sai số.
:::

## Từ tích phân đến tổng

::: theorem thm:anpt-tauberian (Định lý Tauber cho chuỗi Dirichlet)
Cho $a_1, a_2, \dots$ là các số phức mà các tổng $A(x) = \sum_{n \le x} a_n$ thỏa mãn $A(x) = O(x)$ với $x \ge 1$. Khi đó $F(s) = \sum a_n n^{-s}$ hội tụ với $\sigma > 1$. Giả sử có một hằng số $c$ sao cho $F(s) - \frac{c}{s - 1}$ thác triển được thành một hàm chỉnh hình trên một tập mở chứa mọi $s$ với $\sigma \ge 1$.

(a) Tích phân $\int_1^\infty \frac{A(x) - cx}{x^2}\, dx$ hội tụ.

(b) Nếu $a_n \ge 0$ với mọi $n$ thì $\frac{A(x)}{x} \to c$ khi $x \to \infty$. Vậy $A(x) \sim cx$ nếu $c \ne 0$.
:::

::: proof
(a) Phép lấy tổng từng phần cho thấy $F(s)$ hội tụ với $\sigma > 1$, và $F(s) = s \int_1^\infty A(x)\, x^{-s - 1}\, dx$ (@prop:ands-integral-formula). Đặt $f(t) = A(e^t)\, e^{-t} - c$ với $t \ge 0$. Hàm này bị chặn, vì $A(x) = O(x)$. Trên mỗi khoảng bị chặn, nó có hữu hạn bước nhảy, nên nó khả tích Riemann ở đó. Với $\operatorname{Re} z > 0$, phép đổi biến $x = e^t$ cho ta
$$ \int_0^\infty f(t)\, e^{-zt}\, dt = \int_1^\infty \frac{A(x)}{x^{z + 2}}\, dx - \frac cz = \frac{F(z + 1)}{z + 1} - \frac cz = \frac{1}{z + 1} \Big( F(z + 1) - \frac cz - c \Big) . $$ {#eq:anpt-shift}
Theo giả thiết, hàm cuối thác triển được tới một tập mở chứa mọi $z$ với $\operatorname{Re} z \ge 0$. Theo @thm:anpt-newman, tích phân $\int_0^\infty f(t)\, dt$ hội tụ. Với $x = e^t$, đây là $\int_1^\infty \frac{A(x) - cx}{x^2}\, dx$.

(b) Bây giờ $a_n \ge 0$, nên $A$ không giảm. Ta cũng có $c = \lim_{\sigma \to 1} (\sigma - 1) F(\sigma) \ge 0$. Vì tích phân trong (a) hội tụ, tích phân của $\frac{A(t) - ct}{t^2}$ trên $[u, v]$ nhỏ tùy ý với mọi $v > u$, khi $u$ lớn.

Giả sử $\limsup \frac{A(x)}{x} > c$. Khi đó có $c' > c$ với $A(x) \ge c'x$ tại những $x$ lớn tùy ý. Chọn $\kappa > 1$ với $c\kappa \le c'$. Với một $x$ như vậy và $x \le t \le \kappa x$, ta có $A(t) \ge A(x) \ge c'x$. Với $t = xv$
$$ \int_x^{\kappa x} \frac{A(t) - ct}{t^2}\, dt \ge \int_x^{\kappa x} \frac{c'x - ct}{t^2}\, dt = \int_1^\kappa \frac{c' - cv}{v^2}\, dv . $$
Tích phân cuối không phụ thuộc vào $x$. Nó dương, vì $cv < c\kappa \le c'$ khi $v < \kappa$ nếu $c > 0$, và $c' > 0$ nếu $c = 0$. Đây là một mâu thuẫn, vì $x$ có thể lớn tùy ý.

Giả sử $\liminf \frac{A(x)}{x} < c$. Khi đó $c > 0$, vì $A(x) \ge 0$. Có $c'$ với $0 < c' < c$ và $A(x) \le c'x$ tại những $x$ lớn tùy ý. Đặt $\kappa = \frac{c'}{c} < 1$. Với $\kappa x \le t \le x$ ta có $A(t) \le A(x) \le c'x$, nên
$$ \int_{\kappa x}^x \frac{A(t) - ct}{t^2}\, dt \le \int_\kappa^1 \frac{c' - cv}{v^2}\, dv < 0 , $$
vì $cv > c\kappa = c'$ khi $v > \kappa$. Cận này cũng không phụ thuộc vào $x$, và $\kappa x$ có thể lớn tùy ý, nên ta lại có mâu thuẫn. Vậy cả hai giới hạn đều bằng $c$.
:::

::: theorem thm:anpt-prime-number (Định lý số nguyên tố)
Khi $x \to \infty$, ta có $\psi(x) \sim x$, $\theta(x) \sim x$, $\pi(x) \sim \frac{x}{\log x}$ và $\pi(x) \sim \operatorname{li}(x)$. Số nguyên tố thứ $n$ thỏa mãn $p_n \sim n \log n$ khi $n \to \infty$.
:::

::: proof
Lấy $a_n = \Lambda(n) \ge 0$ trong @thm:anpt-tauberian. Các tổng là $\psi(x)$, và $\psi(x) \le 4x$ theo @eq:anpt-psi-bound, một hệ quả của các cận Chebyshev (@thm:cheb-bounds). Hàm là $F(s) = -\frac{\zeta'(s)}{\zeta(s)}$. Theo @lem:anpt-log-derivative, hàm $F(s) - \frac{1}{s - 1}$ chỉnh hình trên một tập mở chứa mọi $s$ với $\sigma \ge 1$. Vậy $c = 1$ và $\psi(x) \sim x$. Các phát biểu khác suy ra từ @prop:anpt-equivalents và @prop:anpt-li-expansion.
:::

Số 1 trong $\psi(x) \sim x$ là thặng dư của $-\frac{\zeta'(s)}{\zeta(s)}$ tại $s = 1$, tức là cấp của cực điểm của $\zeta(s)$. Chứng minh không cho số hạng sai số: tại $10^6$, hiệu là $\psi(x) - x = -413.40$, và định lý chỉ nói rằng hiệu này là $o(x)$.

::: check chk:anpt-tauberian
1. Thừa số $1 + \frac{z^2}{R^2}$ cần cho bước nào trong chứng minh của @thm:anpt-newman? Nếu không có nó, bạn được cận nào trên $C_+$?
2. Lấy $f(t) = e^{-t}$ trong @thm:anpt-newman. Khi đó $g$ là hàm nào, và $g(0) - g_T(0)$ tiến tới 0 nhanh đến đâu?
3. Lấy $a_n = 1$ nếu $n$ là một lũy thừa của 2, và $a_n = 0$ trong các trường hợp khác. Hãy tìm $F(s)$, $c$ và giới hạn của $\frac{A(x)}{x}$. Giả thiết về tập mở có đúng không?
:::
