---
title: Các luồng
source: content/P6-stochastic-calculus/05-strong-solutions/04-ssde-flows.md
source_hash: "b4eae9cb"
translator: agent
reviewed_by: ""
---

Với mỗi điểm xuất phát $x$, @thm:ssde-existence cho một nghiệm $X^x$, duy nhất nếu không kể một tập có độ đo không, và tập này phụ thuộc vào $x$. Mục này tìm một phiên bản liên tục theo cả hai biến, bằng định lý Kolmogorov-Chentsov.

Cho $p \ge 2$, cho $0 \le s < t$, và cho $H$ là một quá trình đo được lũy tiến trong $\mathbb{R}^{d \times m}$ với $\mathbb{E} \int_s^t \lvert H_r \rvert^p \, dr < \infty$. Quá trình $M_u = \int_0^u \mathbf{1}_{(s, t]}(r) H_r \, dB_r$ có các thành phần $M^i$ với $\langle M^i \rangle_t \le \int_s^t \lvert H_r \rvert^2 \, dr$. Áp dụng @thm:bdg-bdg cho mỗi $M^i$, rồi dùng $\lvert M \rvert^p \le d^{p/2 - 1} \sum_i \lvert M^i \rvert^p$ và bất đẳng thức Hölder $(\int_s^t \lvert H \rvert^2 \, dr)^{p/2} \le (t - s)^{p/2 - 1} \int_s^t \lvert H \rvert^p \, dr$, ta được
$$ \mathbb{E} \sup_{s \le u \le t} \Big\lvert \int_s^u H_r \, dB_r \Big\rvert^p \le C_p d^{p/2} (t - s)^{p/2 - 1} \, \mathbb{E} \int_s^t \lvert H_r \rvert^p \, dr , $$ {#eq:ssde-bdg-holder}
với hằng số $C_p$ của @thm:bdg-bdg. Với độ trôi, bất đẳng thức Hölder cho $\lvert \int_s^u b_r \, dr \rvert^p \le (t - s)^{p - 1} \int_s^t \lvert b_r \rvert^p \, dr$.

::: proposition prop:ssde-moments (Các mômen của nghiệm)
Cho $b$ và $\sigma$ thỏa mãn @eq:ssde-lipschitz, và cho $p \ge 2$ và $T > 0$. Có một hằng số $C$, phụ thuộc vào $p$, $T$, $K$, $d$ và $m$, sao cho với mọi $x, y \in \mathbb{R}^d$ và $0 \le s \le t \le T$:

1. $\mathbb{E} \sup_{u \le T} \lvert X^x_u \rvert^p \le C (1 + \lvert x \rvert^p)$;
2. $\mathbb{E} \sup_{u \le T} \lvert X^x_u - X^y_u \rvert^p \le C \lvert x - y \rvert^p$;
3. $\mathbb{E} \lvert X^x_t - X^x_s \rvert^p \le C (1 + \lvert x \rvert^p) (t - s)^{p/2}$.

Vậy với $\lvert x \rvert, \lvert y \rvert \le R$ có một hằng số $C_R$ sao cho
$$ \mathbb{E} \lvert X^x_t - X^y_s \rvert^p \le C_R \big( \lvert x - y \rvert^p + \lvert t - s \rvert^{p/2} \big) . $$ {#eq:ssde-moments}
:::

::: proof
Dưới đây, $A$ chỉ phụ thuộc vào $p$, $T$, $K$, $d$ và $m$, và có thể thay đổi từ dòng này sang dòng khác. Nhắc lại rằng $(a + b + c)^p \le 3^{p - 1} (a^p + b^p + c^p)$ và $(1 + \lvert y \rvert)^p \le 2^{p - 1} (1 + \lvert y \rvert^p)$.

1. Cho $N > \lvert x \rvert$, đặt $\tau = \inf \{ t : \lvert X^x_t \rvert \ge N \}$, và đặt $f(t) = \mathbb{E} \sup_{u \le t} \lvert X^x_{u \wedge \tau} \rvert^p$, một hàm bị chặn bởi $N^p$. Tách $X^x_{u \wedge \tau}$ thành $x$, tích phân của độ trôi và tích phân ngẫu nhiên của $\mathbf{1}_{r \le \tau} \sigma(r, X^x_r)$. Các cận ở trên cùng với cận tăng trưởng trong @eq:ssde-lipschitz cho
$$ f(t) \le 3^{p - 1} \lvert x \rvert^p + A \int_0^t \big( 1 + f(r) \big) \, dr \le 3^{p - 1} \lvert x \rvert^p + A T + A \int_0^t f(r) \, dr . $$
Theo @lem:ssde-gronwall, $f(T) \le (3^{p - 1} \lvert x \rvert^p + A T) e^{A T}$. Khi $N \to \infty$, $\tau \to \infty$, và định lý hội tụ đơn điệu cho phần 1.
2. Hiệu $X^x - X^y$ là $x - y$ cộng với các tích phân của $b(r, X^x_r) - b(r, X^y_r)$ và của $\sigma(r, X^x_r) - \sigma(r, X^y_r)$, và hai hiệu này bị chặn bởi $K \lvert X^x_r - X^y_r \rvert$. Hàm $g(t) = \mathbb{E} \sup_{u \le t} \lvert X^x_u - X^y_u \rvert^p$ bị chặn theo phần 1, và $g(t) \le 3^{p - 1} \lvert x - y \rvert^p + A \int_0^t g(r) \, dr$. @lem:ssde-gronwall cho phần 2.
3. Bây giờ $X^x_t - X^x_s = \int_s^t b(r, X^x_r) \, dr + \int_s^t \sigma(r, X^x_r) \, dB_r$. Với $(t - s)^{p - 1} \le T^{p/2} (t - s)^{p/2 - 1}$, hai cận cho
$$ \mathbb{E} \lvert X^x_t - X^x_s \rvert^p \le A (t - s)^{p/2 - 1} \int_s^t \big( 1 + \mathbb{E} \lvert X^x_r \rvert^p \big) \, dr \le A (1 + \lvert x \rvert^p) (t - s)^{p/2} , $$
theo phần 1.

Để có @eq:ssde-moments, tách $X^x_t - X^y_s = (X^x_t - X^y_t) + (X^y_t - X^y_s)$ và dùng các phần 2 và 3 với $\lvert y \rvert \le R$.
:::

::: theorem thm:ssde-flow (Một luồng liên tục)
Cho $b$ và $\sigma$ thỏa mãn @eq:ssde-lipschitz. Có một ánh xạ $(t, x, \omega) \mapsto Y_t(x, \omega)$ sao cho $(t, x) \mapsto Y_t(x, \omega)$ liên tục trên $[0, \infty) \times \mathbb{R}^d$ với mọi $\omega$, và $Y(x)$ không phân biệt được với $X^x$ với mọi $x$. Ánh xạ này liên tục Hölder địa phương với mọi bậc nhỏ hơn $\frac12$.
:::

::: proof
Cố định $n$, đặt $Q_n = [0, n] \times [-n, n]^d$, và cho $z = (t, x)$ và $z' = (s, y)$ là các điểm của $Q_n$. Vì $\lvert x - y \rvert \le 2 n \sqrt d$ và $\lvert t - s \rvert \le n$, @eq:ssde-moments với $R = n \sqrt d$ cho
$$ \mathbb{E} \lvert X^x_t - X^y_s \rvert^p \le C' \lvert z - z' \rvert^{p/2} $$
với một hằng số $C'$. Chọn $p > 2(d + 1)$, sao cho $p/2 = (d + 1) + \beta$ với $\beta > 0$. Một ánh xạ affine đưa $[0, 1]^{d + 1}$ lên $Q_n$ và thay đổi các khoảng cách theo một hệ số bị chặn. Áp dụng @thm:bmc-chentsov-fields với $\alpha = p$ cho mỗi thành phần của họ $(X^x_t)_{(t, x) \in Q_n}$. Định lý đó cho một phiên bản $Y^{(n)}$ trên $Q_n$, liên tục Hölder với mọi bậc nhỏ hơn $\beta/p$.

Các trường $Y^{(n)}$ và $Y^{(n + 1)}$ trùng nhau hầu chắc chắn tại mỗi điểm của $Q_n$, do đó đồng thời tại mọi điểm của $Q_n$ có tọa độ hữu tỉ, và do tính liên tục, trên toàn bộ $Q_n$. Ở ngoài hợp của họ đếm được các tập có độ đo không này, đặt $Y = Y^{(n)}$ trên $Q_n$, và đặt $Y = 0$ trên hợp đó. Trường $Y$ này liên tục trên $[0, \infty) \times \mathbb{R}^d$ với mọi $\omega$. Với $x$ cố định, các quá trình $Y(x)$ và $X^x$ liên tục theo $t$ và trùng nhau hầu chắc chắn tại mỗi $t$ hữu tỉ, nên chúng không phân biệt được. Khi $p \to \infty$, các bậc $\beta/p = \frac12 - (d + 1)/p$ dần tới $\frac12$.
:::

Ánh xạ $Y$ là **luồng ngẫu nhiên** của phương trình: với mỗi $\omega$, nó đưa mỗi điểm xuất phát $x$ đi dọc theo quỹ đạo riêng của điểm đó. Từ đây, $X^x_t$ là $Y_t(x)$, xác định đồng thời với mọi $x$. Với các hệ số không phụ thuộc vào $t$, Kunita đã chứng minh một kết quả mạnh hơn, được phát biểu ở đây mà không kèm chứng minh. Với mỗi $t$, hầu chắc chắn, $x \mapsto X^x_t$ là một phép đồng phôi của $\mathbb{R}^d$, và là một vi phôi nếu $b$ và $\sigma$ trơn với các đạo hàm bị chặn [@kunita1990]. Trong trường hợp một chiều, hai nghiệm đã gặp nhau thì trùng nhau từ đó trở đi. Cho $\tau$ là thời điểm đầu tiên mà $X^x = X^y$, một thời điểm dừng theo @prop:ctm-hitting-times, và đặt $Z = X^x$ trên $[0, \tau)$ và $Z = X^y$ trên $[\tau, \infty)$. Khi đó $Z$ liên tục và thích nghi, và nó giải @eq:ssde-integral với điểm xuất phát $x$, vì cả hai tích phân đều tách được tại $\tau$ (@prop:itoi-stopping). Vậy $Z = X^x$ theo tính duy nhất theo quỹ đạo trong @thm:ssde-existence, và thứ tự của các điểm xuất phát được giữ nguyên (@fig:ssde-flow).

::: figure fig:ssde-flow {fig=p6-ssde-flow width=0.95}
Luồng của $dX = \sin X \, dt + (0.5 + 0.25 \cos X) \, dB$ với $13$ điểm xuất phát $-3, -2.5, \dots, 3$, ứng với một quỹ đạo Brown trên $[0, 5]$. Độ trôi đẩy các điểm xuất phát trong $(0, 3]$ về phía $\pi$ và các điểm xuất phát trong $[-3, 0)$ về phía $-\pi$ (các mức vẽ nét đứt), và các đường cong giữ nguyên thứ tự của chúng.
:::

::: check chk:ssde-flows
1. Vì sao phần 3 của @prop:ssde-moments có lũy thừa $(t - s)^{p/2}$, chứ không phải $(t - s)^p$ như với một hàm có đạo hàm bị chặn?
2. Với $d = 1$, chứng minh của @thm:ssde-flow dùng được với các mômen bậc $p$ nào?
:::
