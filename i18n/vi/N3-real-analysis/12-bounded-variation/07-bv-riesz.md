---
title: Định lý biểu diễn Riesz
source: content/N3-real-analysis/12-bounded-variation/07-bv-riesz.md
source_hash: "4a5e6677"
translator: agent
reviewed_by: ""
---

Theo @eq:bv-functional, mỗi $\alpha \in BV[a, b]$ cho một phiếm hàm tuyến tính bị chặn $\Lambda_\alpha(f) = \int_a^b f \, d\alpha$ trên $C[a, b]$, với $\lVert \Lambda_\alpha \rVert \le V_a^b(\alpha)$. Năm 1909, Frigyes Riesz đã chứng minh rằng không có phiếm hàm tuyến tính bị chặn nào khác [@riesz1909]. Mục này chứng minh định lý của ông. Một phiếm hàm tuyến tính là một ánh xạ tuyến tính từ $C[a, b]$ vào $\mathbb{R}$, và nó bị chặn theo nghĩa của @def:nsp-bounded-operator.

## Hai ví dụ

Phép lấy giá trị $\Lambda(f) = f(c)$ tại một điểm $c \in (a, b)$ là tuyến tính, và $|f(c)| \le \lVert f \rVert_\infty$. Hàm tích phân theo dạng bậc thang $\alpha = \mathbb{1}_{[c, b]}$ có một bước nhảy, độ lớn $1$ tại $c$, nên @prop:bv-step-integrator cho $\int_a^b f \, d\alpha = f(c)$. Phiếm hàm lấy tích phân với một trọng số liên tục $g$, $\Lambda(f) = \int_a^b f g \, dx$, đến từ hàm tích phân theo $\alpha(t) = \int_a^t g \, dx$, theo @prop:bv-smooth-integrator. Trong cả hai trường hợp, ta có thể tìm $\alpha$ từ $\Lambda$: giá trị $\alpha(t)$ là giá trị của $\Lambda$ trên hàm chỉ tiêu của $[a, t]$. Hàm chỉ tiêu này không liên tục, nên chứng minh dưới đây xấp xỉ nó từ phía trên bằng các hàm liên tục.

## Phiếm hàm dương

Một phiếm hàm tuyến tính $\Lambda$ trên $C[a, b]$ là một [phiếm hàm dương]{.idx} nếu $\Lambda(f) \ge 0$ với mọi $f \ge 0$. Khi đó $f \le g$ kéo theo $\Lambda(f) \le \Lambda(g)$. Vì $-\lVert f \rVert_\infty \le f \le \lVert f \rVert_\infty$, ta được $|\Lambda(f)| \le \Lambda(1) \lVert f \rVert_\infty$, nên $\Lambda$ bị chặn với $\lVert \Lambda \rVert = \Lambda(1)$.

Với $t \in [a, b]$ và $n \ge 1$, đặt
$$ h_{t, n}(x) = \min\big(1, \max(0, 1 - n (x - t))\big) , \qquad x \in [a, b] . $$ {#eq:bv-riesz-ramp}
Hàm này bằng $1$ trên $[a, t]$, bằng $0$ với $x \ge t + 1/n$, và tuyến tính ở giữa. Nó giảm theo $n$, tăng theo $t$, và hội tụ tới hàm chỉ tiêu của $[a, t]$ khi $n \to \infty$.

::: proposition prop:bv-riesz-positive (Phiếm hàm dương)
Cho $\Lambda$ là một phiếm hàm tuyến tính dương trên $C[a, b]$. Đặt $\alpha(a) = 0$, $\alpha(b) = \Lambda(1)$, và
$$ \alpha(t) = \lim_{n \to \infty} \Lambda(h_{t, n}) , \qquad a < t < b . $$
Khi đó $\alpha$ tăng, $V_a^b(\alpha) = \Lambda(1) = \lVert \Lambda \rVert$, và $\Lambda(f) = \int_a^b f \, d\alpha$ với mọi $f \in C[a, b]$.
:::

::: proof
Các số $\Lambda(h_{t, n})$ giảm theo $n$ và nằm trong $[0, \Lambda(1)]$, nên giới hạn tồn tại và nằm trong $[0, \Lambda(1)]$. Với $s < t$ ta có $h_{s, n} \le h_{t, n}$, nên $\alpha(s) \le \alpha(t)$. Với $\alpha(a) = 0$ và $\alpha(b) = \Lambda(1)$, hàm $\alpha$ tăng trên $[a, b]$, và $V_a^b(\alpha) = \alpha(b) - \alpha(a) = \Lambda(1)$.

Cho $f \in C[a, b]$, và đặt $\omega(\delta) = \sup \{ |f(x) - f(y)| : |x - y| \le \delta \}$. Theo @thm:mcont-heine-cantor, $\omega(\delta) \to 0$ khi $\delta \to 0$. Lấy một phân hoạch $P = \{x_0, \dots, x_m\}$ của $[a, b]$ có đường kính $\delta$ với các điểm đánh dấu $t_i \in [x_{i-1}, x_i]$. Cố định $n$ với $1/n \le \delta$, và đặt $H_0 = 0$, $H_m = 1$ và $H_i = h_{x_i, n}$ với $0 < i < m$. Các hàm $\varphi_i = H_i - H_{i-1}$ với $i = 1, \dots, m$ liên tục và không âm, và tổng của chúng là $H_m - H_0 = 1$. Với $i > 1$, cả $H_i$ và $H_{i-1}$ đều bằng $1$ trên $[a, x_{i-1}]$, và với $i < m$, cả hai đều bằng $0$ trên $[x_i + 1/n, b]$. Vậy $\varphi_i(x) = 0$ với $x$ nằm ngoài $[x_{i-1}, x_i + 1/n]$, và mỗi điểm của khoảng này cách $t_i$ không quá $2 \delta$. Do đó $|f(x) - f(t_i)| \le \omega(2 \delta)$ tại những chỗ $\varphi_i(x) > 0$, và
$$ \Big| f - \sum_{i = 1}^{m} f(t_i) \varphi_i \Big| = \Big| \sum_{i = 1}^{m} \big( f - f(t_i) \big) \varphi_i \Big| \le \omega(2 \delta) \sum_{i = 1}^{m} \varphi_i = \omega(2 \delta) . $$
Áp dụng phiếm hàm dương $\Lambda$ cho hai hàm ở hai bên của cận này:
$$ \Big| \Lambda(f) - \sum_{i = 1}^{m} f(t_i) \big( \Lambda(H_i) - \Lambda(H_{i-1}) \big) \Big| \le \omega(2 \delta) \Lambda(1) . $$
Bây giờ cho $n \to \infty$ với $P$ và các điểm đánh dấu cố định. Khi đó $\Lambda(H_i) \to \alpha(x_i)$ với $0 < i < m$, và $\Lambda(H_0) = 0 = \alpha(a)$ và $\Lambda(H_m) = \Lambda(1) = \alpha(b)$. Vậy $|\Lambda(f) - S(f, \alpha, P, t)| \le \omega(2 \delta) \Lambda(1)$. Tích phân $\int_a^b f \, d\alpha$ tồn tại theo @thm:bv-rs-exists, và các tổng dần tới nó khi $\delta \to 0$. Cận dần tới $0$, nên $\Lambda(f) = \int_a^b f \, d\alpha$.
:::

Với phép lấy giá trị tại $c \in (a, b)$, mệnh đề cho $\alpha(t) = \lim_n h_{t, n}(c)$, bằng $1$ với $t \ge c$ và bằng $0$ với $t < c$. Đây là hàm tích phân theo $\mathbb{1}_{[c, b]}$ của ví dụ đầu tiên.

## Trường hợp tổng quát

Một phiếm hàm bị chặn không nhất thiết dương. Định lý Riesz tách nó thành hiệu của hai phiếm hàm dương, giống như @thm:bv-jordan tách một hàm có biến phân bị chặn.

::: theorem thm:bv-riesz (Định lý biểu diễn Riesz)
Cho $\Lambda$ là một phiếm hàm tuyến tính bị chặn trên $C[a, b]$. Khi đó có $\alpha \in BV[a, b]$ với $V_a^b(\alpha) = \lVert \Lambda \rVert$ và
$$ \Lambda(f) = \int_a^b f \, d\alpha \qquad \text{với mọi } f \in C[a, b] . $$ {#eq:bv-riesz}
:::

::: proof
Với $f \ge 0$, đặt $\Lambda^+(f) = \sup \{ \Lambda(g) : g \in C[a, b], \ 0 \le g \le f \}$. Lựa chọn $g = 0$ và cận $\Lambda(g) \le \lVert \Lambda \rVert \lVert f \rVert_\infty$ cho $0 \le \Lambda^+(f) \le \lVert \Lambda \rVert \lVert f \rVert_\infty$, và $\Lambda^+(f) \ge \Lambda(f)$. Ngoài ra $\Lambda^+(c f) = c \Lambda^+(f)$ với $c \ge 0$.

Ta chứng minh rằng $\Lambda^+(f_1 + f_2) = \Lambda^+(f_1) + \Lambda^+(f_2)$ với $f_1, f_2 \ge 0$. Nếu $0 \le g_1 \le f_1$ và $0 \le g_2 \le f_2$, thì $0 \le g_1 + g_2 \le f_1 + f_2$, và điều này cho bất đẳng thức $\ge$. Với bất đẳng thức $\le$, cho $0 \le g \le f_1 + f_2$, và đặt $g_1 = \min(g, f_1)$ và $g_2 = g - g_1$. Cả hai đều liên tục, $0 \le g_1 \le f_1$ và $0 \le g_2 \le f_2$. Vậy $\Lambda(g) = \Lambda(g_1) + \Lambda(g_2) \le \Lambda^+(f_1) + \Lambda^+(f_2)$.

Với một $f \in C[a, b]$ tổng quát, chọn một hằng số $c$ với $f + c \ge 0$, và đặt $\Lambda^+(f) = \Lambda^+(f + c) - c \Lambda^+(1)$. Tính cộng tính cho thấy giá trị này không phụ thuộc vào $c$, và $\Lambda^+$ là một phiếm hàm tuyến tính. Nó dương. Phiếm hàm $\Lambda^- = \Lambda^+ - \Lambda$ cũng vậy, vì $\Lambda^+(f) \ge \Lambda(f)$ với $f \ge 0$.

Theo @prop:bv-riesz-positive, có các hàm tăng $\alpha^+$ và $\alpha^-$ biểu diễn $\Lambda^+$ và $\Lambda^-$. Khi đó $\alpha = \alpha^+ - \alpha^-$ thỏa mãn @eq:bv-riesz, nhờ tính tuyến tính của tích phân theo hàm tích phân theo. Biến phân của nó nhiều nhất là $\Lambda^+(1) + \Lambda^-(1) = 2 \Lambda^+(1) - \Lambda(1)$. Với $0 \le g \le 1$ ta có $\lVert 2 g - 1 \rVert_\infty \le 1$, nên
$$ 2 \Lambda^+(1) - \Lambda(1) = \sup_{0 \le g \le 1} \Lambda(2 g - 1) \le \lVert \Lambda \rVert . $$
Vậy $V_a^b(\alpha) \le \lVert \Lambda \rVert$. Bất đẳng thức ngược lại là phần 1 của @prop:bv-rs-bound.
:::

Các phiếm hàm tuyến tính bị chặn trên $C[a, b]$ lập thành một không gian định chuẩn với chuẩn của @def:nsp-operator-norm, gọi là [không gian đối ngẫu]{.idx} của $C[a, b]$. Định lý đồng nhất nó với $BV[a, b]$ cùng chuẩn cho bởi biến phân, một khi ta cố định các lựa chọn tự do trong $\alpha$. Tích phân không nhận ra một hằng số cộng vào $\alpha$, và cũng không nhận ra giá trị của $\alpha$ tại một bước nhảy nằm bên trong. @exr:bv-riesz cho thấy $\alpha$ là duy nhất nếu ta đòi $\alpha(a) = 0$ và $\alpha$ liên tục bên phải trên $(a, b)$.

::: check chk:bv-riesz
1. Tìm một hàm tích phân theo cho phiếm hàm $\Lambda(f) = f(0) - 2 f(1) + \int_0^2 f \, dx$ trên $C[0, 2]$, và tính $\lVert \Lambda \rVert$.
2. Cho $\Lambda(f) = f(a)$. Tính $\alpha$ theo @prop:bv-riesz-positive.
3. Chứng minh rằng $\Lambda(f) = f'(0)$ tuyến tính trên các hàm khả vi liên tục trên $[-1, 1]$, nhưng không bị chặn đối với chuẩn max.
:::
