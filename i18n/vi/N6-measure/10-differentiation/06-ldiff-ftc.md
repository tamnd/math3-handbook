---
title: "Định lý cơ bản của giải tích"
source: content/N6-measure/10-differentiation/06-ldiff-ftc.md
source_hash: "197dfa63"
translator: agent
reviewed_by: ""
---

Với một hàm liên tục $f$, định lý cơ bản của giải tích nói hai điều: $F(x) = \int_a^x f$ có $F' = f$, và $\int_a^b F' = F(b) - F(a)$ khi $F'$ liên tục. Với tích phân Lebesgue điều thứ nhất đúng hầu khắp nơi. Điều thứ hai cần một điều kiện trên $F$ mạnh hơn tính liên tục.

::: definition def:ldiff-absolutely-continuous (Hàm liên tục tuyệt đối)
Cho $F : [a, b] \to \mathbb{R}$ là một hàm trên một khoảng đóng bị chặn. Nó là một **hàm liên tục tuyệt đối** nếu với mọi $\varepsilon > 0$ có $\delta > 0$ sao cho
$$ \sum_{i=1}^{k} |F(b_i) - F(a_i)| < \varepsilon $$
với mọi họ hữu hạn các khoảng rời nhau $(a_i, b_i) \subseteq [a, b]$ có $\sum_i (b_i - a_i) < \delta$.
:::

Với $k = 1$, một hàm liên tục tuyệt đối là liên tục đều. Một hàm Lipschitz với $|F(x) - F(y)| \le L |x - y|$ là liên tục tuyệt đối, với $\delta = \varepsilon / L$. Với $f \in L^1[a, b]$ hàm $F(x) = \int_a^x f$ liên tục tuyệt đối: lấy $\delta$ từ @thm:lint-absolute-continuity cho $|f|$ và hợp của các khoảng. Tổng và bội của các hàm liên tục tuyệt đối là liên tục tuyệt đối.

::: proposition prop:ldiff-cantor (Hàm Cantor)
Hàm Cantor $c$ liên tục và tăng trên $[0, 1]$, và $c' = 0$ hầu khắp nơi. Nó không liên tục tuyệt đối, và
$$ \int_0^1 c'(x) \, dx = 0 < 1 = c(1) - c(0) . $$
:::

::: proof
Mỗi $x \in [0, 1] \setminus C$ nằm trong một khoảng mở bị bỏ khỏi $[0, 1]$ ở một bước nào đó, và $c$ là hằng số ở đó (@prop:bv-cantor-function), nên $c'(x) = 0$. Tập Cantor $C$ có độ đo không (@ex:leb-cantor-null). Tập $C_j$ ở bước thứ $j$ là hợp của $2^j$ khoảng đóng rời nhau $[s_i, t_i]$ có tổng độ dài $(2/3)^j$. Vì $c$ là hằng số trên các khe giữa chúng, $\sum_i (c(t_i) - c(s_i)) = c(1) - c(0) = 1$. Tổng độ dài dần tới $0$ trong khi tổng vẫn là $1$, nên không có $\delta$ nào dùng được với $\varepsilon = 1$ (@fig:ldiff-cantor).
:::

::: figure fig:ldiff-cantor {fig=n6-ldiff-cantor width=0.95}
Bên trái: hàm Cantor $c$ (màu mực), với các khoảng của $C_3$ trên trục (màu nhấn). Hàm $c$ chỉ tăng trên các khoảng này. Bên phải: với $j = 0, \dots, 8$, tổng độ dài $(2/3)^j$ của các khoảng của $C_j$ (màu nhấn) và tổng độ tăng $1$ của $c$ trên chúng (màu mực).
:::

::: theorem thm:ldiff-ftc (Định lý cơ bản của giải tích cho tích phân Lebesgue)
Cho $a < b$.

1. Nếu $f \in L^1[a, b]$ và $F(x) = \int_a^x f$, thì $F'(x) = f(x)$ tại mọi điểm Lebesgue $x \in (a, b)$ của $f$, nên hầu khắp nơi.
2. Một hàm $F : [a, b] \to \mathbb{R}$ liên tục tuyệt đối khi và chỉ khi nó khả vi hầu khắp nơi, $F' \in L^1[a, b]$, và
$$ F(x) = F(a) + \int_a^x F'(t) \, dt \qquad \text{với mọi } x \in [a, b] . $$ {#eq:ldiff-ftc}
:::

::: proof
Với phần 1, đặt $f = 0$ ở ngoài $[a, b]$. Với $h > 0$,
$$ \Big| \frac{F(x + h) - F(x)}{h} - f(x) \Big| = \Big| \frac1h \int_x^{x + h} (f(y) - f(x)) \, dy \Big| \le \frac{1}{h} \int_{x - h}^{x + h} |f(y) - f(x)| \, dy , $$
vế phải bằng hai lần trung bình trên $B(x, h)$ và dần tới $0$. Trường hợp $h < 0$ cũng vậy.

Trong phần 2, hàm @eq:ldiff-ftc liên tục tuyệt đối, như ta đã thấy. Bây giờ cho $F$ liên tục tuyệt đối. Nó có biến phân bị chặn (@exr:ldiff-ac-bv), nên hàm biến phân $v(x) = V_a^x(F)$ của nó được xác định. Lấy các khoảng rời nhau $(a_i, b_i)$ có tổng độ dài nhỏ hơn $\delta$, và một phân hoạch $P_i$ của mỗi $[a_i, b_i]$. Gộp lại, các mảnh của mọi $P_i$ lại là các khoảng rời nhau có tổng độ dài nhỏ hơn $\delta$, nên $\sum_i V(F, P_i) < \varepsilon$. Lấy cận trên đúng, $\sum_i (v(b_i) - v(a_i)) \le \varepsilon$. Vậy $v$ liên tục tuyệt đối, và các hàm tăng $F_+$ và $F_-$ của @thm:bv-jordan cũng vậy, với $F = F(a) + F_+ - F_-$.

Cho $G$ tăng và liên tục tuyệt đối trên $[a, b]$. Đặt $G = G(a)$ bên trái $a$ và $G = G(b)$ bên phải $b$, và cho $\mu_G$ là độ đo Lebesgue-Stieltjes của nó (@thm:omeas-stieltjes). Vì $G$ liên tục, $\mu_G((s, t)) = G(t) - G(s)$. Cho $m(A) = 0$, và lấy $\delta$ ứng với $\varepsilon$. Có các khoảng mở $I_1, I_2, \dots$ phủ $A$ với tổng độ dài nhỏ hơn $\delta$ (@def:omeas-lebesgue-outer). Với mỗi $k$, $I_1 \cup \dots \cup I_k$ là một hợp rời nhau của các khoảng mở $(c_j, d_j)$ có tổng độ dài nhỏ hơn $\delta$. Thu hẹp chúng vào $[a, b]$ không làm thay đổi các độ tăng $G(d_j) - G(c_j)$, nên $\mu_G(I_1 \cup \dots \cup I_k) < \varepsilon$. Khi $k \to \infty$, $\mu_G(A) \le \varepsilon$. Vậy $\mu_G \ll m$, và @thm:radn-radon-nikodym cho $g \ge 0$ với $\mu_G = g \cdot m$. Khi đó $G(x) - G(a) = \mu_G((a, x]) = \int_a^x g$, với $\int_a^b g = G(b) - G(a)$.

Áp dụng điều này cho $F_+$ và $F_-$, với các mật độ $g_+$ và $g_-$. Khi đó $F(x) = F(a) + \int_a^x f$ với $f = g_+ - g_- \in L^1[a, b]$. Theo phần 1, $F' = f$ hầu khắp nơi, và @eq:ldiff-ftc được suy ra.
:::

Vậy một hàm liên tục tuyệt đối là tích phân của đạo hàm của nó, và hàm Cantor cho thấy tính liên tục cùng với $F' = 0$ hầu khắp nơi là chưa đủ. Chương 1 đã hỏi về tích phân của một đạo hàm bị chặn.

::: corollary cor:ldiff-bounded-derivative (Đạo hàm bị chặn)
Cho $F$ khả vi tại mọi điểm của $[a, b]$, với các đạo hàm một phía tại $a$ và $b$, và cho $|F'| \le L$. Khi đó $F'$ khả tích và $\int_a^b F' = F(b) - F(a)$.
:::

::: proof
Theo định lý giá trị trung bình $|F(x) - F(y)| \le L |x - y|$, nên $F$ là hàm Lipschitz, do đó liên tục tuyệt đối. Phần 2 của @thm:ldiff-ftc cho kết quả. Đạo hàm đo được: trên $[a, b)$ nó là giới hạn của các hàm liên tục $k (F(x + \frac1k) - F(x))$, với $F = F(b)$ bên phải $b$, và một điểm không làm thay đổi tính đo được.
:::

Ở đây gọi hàm Volterra của @rem:riem-volterra là $W$. Nó có đạo hàm bị chặn trên $[0, 1]$, nên $\int_0^1 W' = W(1) - W(0)$ với tích phân Lebesgue, trong khi tích phân Riemann của $W'$ không tồn tại.

::: check chk:ldiff-ftc
1. Cho $f = \mathbf{1}_{[0, 1/2]}$ trên $[0, 1]$ và $F(x) = \int_0^x f$. Tại những điểm nào thì $F' = f$?
2. Vì sao một hàm có bước nhảy không liên tục tuyệt đối?
3. Hàm Cantor có phải là hàm Lipschitz không?
:::
