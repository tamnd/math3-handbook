---
title: Sự tồn tại và các tính chất
source: content/N3-real-analysis/12-bounded-variation/05-bv-existence.md
source_hash: "a3447ad3"
translator: agent
reviewed_by: ""
---

Một hàm tích phân theo là hàm bậc thang đòi $f$ liên tục tại các bước nhảy của nó, và một hàm tích phân theo là hàm trơn dùng được với mỗi hàm $f$ khả tích Riemann. Với một hàm tích phân theo tổng quát, ta đòi hỏi ít hơn ở $\alpha$ và nhiều hơn ở $f$: $\alpha$ có biến phân bị chặn và $f$ liên tục. Cặp điều kiện này là bối cảnh của phần còn lại của chương.

## Sự tồn tại

::: theorem thm:bv-rs-exists (Sự tồn tại của tích phân)
Cho $f$ liên tục trên $[a, b]$, và cho $\alpha \in BV[a, b]$. Khi đó $\int_a^b f \, d\alpha$ tồn tại.
:::

::: proof
Trước hết cho $\alpha$ tăng. Gọi $\omega(\delta)$ là cận trên đúng của $|f(u) - f(v)|$ theo $|u - v| \le \delta$, số này dần tới $0$ cùng với $\delta$ theo @thm:mcont-heine-cantor. Trên một mảnh có độ dài nhiều nhất $\delta$, ta có $M_i - m_i \le \omega(\delta)$, nên
$$ U(f, \alpha, P) - L(f, \alpha, P) = \sum_i (M_i - m_i) \Delta \alpha_i \le \omega(\operatorname{mesh}(P)) \big( \alpha(b) - \alpha(a) \big) . $$
Đại lượng này dần tới $0$ cùng với đường kính, và @prop:bv-darboux-criterion cho tích phân. Với $\alpha \in BV[a, b]$, @thm:bv-jordan viết $\alpha = \alpha(a) + p - n$ với $p$ và $n$ tăng. Các tích phân theo $p$ và theo $n$ tồn tại, một hàm tích phân theo là hằng số cho $0$, và các tổng tuyến tính theo hàm tích phân theo. Vậy $\int f \, d\alpha = \int f \, dp - \int f \, dn$ tồn tại.
:::

Với một $\alpha$ tăng, chứng minh cho nhiều hơn thế: các tổng tiến gần tích phân trong phạm vi $\omega(\operatorname{mesh}(P)) (\alpha(b) - \alpha(a))$, dù các điểm đánh dấu là gì.

## Các cận và tích phân như một phiếm hàm

::: proposition prop:bv-rs-bound (Các cận của tích phân)
Cho $f$ và $g$ liên tục trên $[a, b]$, và cho $\alpha \in BV[a, b]$.

1. $\big| \int_a^b f \, d\alpha \big| \le \lVert f \rVert_\infty \, V_a^b(\alpha)$.
2. Nếu $\alpha$ tăng và $f \le g$, thì $\int_a^b f \, d\alpha \le \int_a^b g \, d\alpha$.
3. Nếu $\alpha$ tăng, có $\xi \in [a, b]$ với $\int_a^b f \, d\alpha = f(\xi) \big( \alpha(b) - \alpha(a) \big)$.
:::

::: proof
1. Mỗi tổng thỏa $|S(f, \alpha, P, t)| \le \sum |f(t_i)| \, |\Delta \alpha_i| \le \lVert f \rVert_\infty V(\alpha, P) \le \lVert f \rVert_\infty V_a^b(\alpha)$, và giới hạn cũng vậy.
2. Các tổng của $g - f \ge 0$ theo một $\alpha$ tăng đều không âm, và giới hạn của chúng cũng vậy.
3. Gọi $m$ và $M$ là giá trị nhỏ nhất và giá trị lớn nhất của $f$. Theo phần 2, $\int f \, d\alpha$ nằm giữa $m (\alpha(b) - \alpha(a))$ và $M (\alpha(b) - \alpha(a))$. Nếu $\alpha(b) = \alpha(a)$, mọi $\xi$ đều được. Ngược lại, thương $\int f \, d\alpha / (\alpha(b) - \alpha(a))$ nằm trong $[m, M]$, và định lý giá trị trung gian cho $\xi$.
:::

Phần 1 nói rằng với $\alpha \in BV[a, b]$ cố định, ánh xạ
$$ \Lambda_\alpha(f) = \int_a^b f \, d\alpha $$ {#eq:bv-functional}
là một ánh xạ tuyến tính bị chặn từ $C[a, b]$ với chuẩn max vào $\mathbb{R}$, với $\lVert \Lambda_\alpha \rVert \le V_a^b(\alpha)$ theo nghĩa của @def:nsp-operator-norm. Một ánh xạ tuyến tính bị chặn thì liên tục, nên $f_n \to f$ đều cho $\int f_n \, d\alpha \to \int f \, d\alpha$. @sec:bv-riesz chỉ ra rằng mọi phiếm hàm tuyến tính bị chặn trên $C[a, b]$ đều có dạng này.

::: proposition prop:bv-rs-additive (Tính cộng tính theo khoảng)
Cho $f$ liên tục và $\alpha \in BV[a, b]$, và cho $a < c < b$. Khi đó
$$ \int_a^b f \, d\alpha = \int_a^c f \, d\alpha + \int_c^b f \, d\alpha . $$
:::

::: proof
Theo @prop:bv-additive, $\alpha$ có biến phân bị chặn trên $[a, c]$ và trên $[c, b]$, nên ba tích phân tồn tại theo @thm:bv-rs-exists. Lấy các phân hoạch $P$ của $[a, b]$ chứa $c$, với các điểm đánh dấu bất kỳ, và có đường kính dần tới $0$. Mỗi $S(f, \alpha, P, t)$ là tổng của một tổng Riemann-Stieltjes trên $[a, c]$ và một tổng trên $[c, b]$, với cùng cận cho đường kính. Chuyển qua giới hạn.
:::

## Tích phân từng phần

::: theorem thm:bv-parts (Tích phân từng phần)
Cho $f, \alpha \colon [a, b] \to \mathbb{R}$. Nếu $\int_a^b f \, d\alpha$ tồn tại, thì $\int_a^b \alpha \, df$ tồn tại, và
$$ \int_a^b f \, d\alpha + \int_a^b \alpha \, df = f(b) \alpha(b) - f(a) \alpha(a) . $$ {#eq:bv-parts}
:::

::: proof
Cho $P = \{x_0, \dots, x_m\}$ với các điểm đánh dấu $t_i$, và đặt $t_0 = a$ và $t_{m+1} = b$. Ta gom các số hạng của $S(\alpha, f, P, t) = \sum_{i = 1}^{m} \alpha(t_i) \big( f(x_i) - f(x_{i-1}) \big)$ theo các giá trị $f(x_i)$, một phép lấy tổng từng phần:
$$ f(b) \alpha(b) - f(a) \alpha(a) - S(\alpha, f, P, t) = \sum_{i = 0}^{m} f(x_i) \big( \alpha(t_{i+1}) - \alpha(t_i) \big) . $$
Để kiểm tra điều này, lưu ý rằng $f(x_0) = f(a)$ và $f(x_m) = f(b)$, rồi so sánh các hệ số của mỗi $f(x_i)$ ở hai vế. Các điểm $a = t_0 \le t_1 \le \dots \le t_{m+1} = b$ tạo thành một phân hoạch $Q$ của $[a, b]$, sau khi ta bỏ các điểm lặp lại, vốn cho các số hạng bằng không. Điểm $x_i$ nằm trong $[t_i, t_{i+1}]$, nên nó là một điểm đánh dấu, và vế phải là $S(f, \alpha, Q, x)$. Vì $t_{i+1} - t_i \le x_{i+1} - x_{i-1}$ với $1 \le i \le m - 1$, còn $t_1 - t_0 \le x_1 - x_0$ và $t_{m+1} - t_m \le x_m - x_{m-1}$, đường kính của $Q$ nhiều nhất bằng hai lần đường kính của $P$. Khi đường kính của $P$ dần tới $0$, đường kính của $Q$ cũng vậy, và vế phải dần tới $\int f \, d\alpha$. Vậy các tổng $S(\alpha, f, P, t)$ dần tới $f(b) \alpha(b) - f(a) \alpha(a) - \int f \, d\alpha$.
:::

Với $f$ và $\alpha$ tăng và $f(a) = \alpha(a) = 0$, công thức là một phát biểu về diện tích (@fig:bv-parts). Đường cong $t \mapsto (\alpha(t), f(t))$ cắt hình chữ nhật $[0, \alpha(b)] \times [0, f(b)]$ thành hai phần. Phần nằm dưới đường cong có diện tích $\int f \, d\alpha$, và phần nằm bên trái nó có diện tích $\int \alpha \, df$.

::: figure fig:bv-parts {fig=n3-bv-parts width=0.6}
Đường cong $t \mapsto (\alpha(t), f(t))$ với $t \in [0, 2]$, trong đó $\alpha(t) = 2t - t^2/2$ và $f(t) = t^2/2 + t/4$. Miền nằm dưới đường cong có diện tích $\int_0^2 f \, d\alpha = 1$, và miền nằm bên trái nó có diện tích $\int_0^2 \alpha \, df = 4$. Hai miền cùng lấp đầy hình chữ nhật có diện tích $\alpha(2) f(2) = 2 \cdot 2.5 = 5$.
:::

Cùng với @thm:bv-rs-exists, định lý cho một trường hợp tồn tại thứ hai: nếu $f$ có biến phân bị chặn và $\alpha$ liên tục, thì $\int f \, d\alpha$ tồn tại. Với $f$ và $\alpha$ trơn, @prop:bv-smooth-integrator biến @eq:bv-parts thành công thức tích phân từng phần của N1 (@thm:integration-by-parts).

## Đổi biến

::: proposition prop:bv-change-variables (Đổi biến)
Cho $\varphi \colon [c, d] \to [a, b]$ liên tục, tăng ngặt và toàn ánh. Nếu $\int_a^b f \, d\alpha$ tồn tại, thì
$$ \int_c^d (f \circ \varphi) \, d(\alpha \circ \varphi) = \int_a^b f \, d\alpha . $$
:::

::: proof
Một phân hoạch có đánh dấu $s_0 < \dots < s_m$ của $[c, d]$ với các điểm đánh dấu $\tau_i$ được biến thành phân hoạch có đánh dấu $x_i = \varphi(s_i)$ của $[a, b]$ với các điểm đánh dấu $t_i = \varphi(\tau_i)$, và hai tổng Riemann-Stieltjes bằng nhau theo từng số hạng. Vì $\varphi$ liên tục đều, đường kính của ảnh dần tới $0$ khi đường kính của $s$ dần tới $0$. Vậy các tổng trên $[c, d]$ dần tới $\int_a^b f \, d\alpha$.
:::

Một hàm tích phân theo không gắn với một tham số. Chỉ thứ tự của các điểm và các giá trị của $\alpha$ là quan trọng, và một phép đổi biến tăng không thay đổi gì.

::: check chk:bv-existence
1. Dùng @eq:bv-parts để tính $\int_0^3 \lfloor x \rfloor \, dx$ từ @eq:bv-floor-sum.
2. Cho $\alpha$ tăng trên $[0, 1]$ với $\alpha(1) - \alpha(0) = 2$. Chứng minh rằng $\big| \int_0^1 \sin(e^x) \, d\alpha \big| \le 2$.
3. Chứng minh rằng $\int_{-1}^{1} x \, d|x| = 1$ bằng @prop:bv-rs-additive và @prop:bv-smooth-integrator, và kiểm tra đáp số bằng @eq:bv-parts.
:::
