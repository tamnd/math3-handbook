---
title: "Gradient của Clarke"
source: content/C17-convex-analysis/06-variational-analysis/02-vrnl-clarke.md
source_hash: "2df357ab"
translator: agent
reviewed_by: ""
---

Với một hàm lồi, tỉ sai phân $(f(x + t v) - f(x))/t$ giảm khi $t \downarrow 0$, và giới hạn của nó là một hàm dưới tuyến tính của $v$. Với $f(x) = -\lvert x \rvert$ tại $0$, giới hạn là $-\lvert v \rvert$, và hàm này không dưới tuyến tính. Ý tưởng của Clarke là cho cả điểm cơ sở di chuyển và lấy giới hạn trên. Kết quả luôn dưới tuyến tính, và khi đó định lý Hahn-Banach cho một tập các độ dốc.

Trong mục này, $X$ là một không gian Banach thực. Một hàm $f$ là Lipschitz trên một tập mở $U$ với hằng số $L$ nếu $\lvert f(u) - f(u') \rvert \le L \lVert u - u' \rVert$ với $u, u' \in U$. Nó Lipschitz địa phương nếu mỗi điểm có một lân cận mở mà trên đó nó Lipschitz.

## Đạo hàm theo hướng suy rộng

::: definition def:vrnl-clarke-derivative (Đạo hàm theo hướng suy rộng) {lean="none: Mathlib không có đạo hàm theo hướng suy rộng của Clarke"}
Cho $f$ Lipschitz trên một lân cận mở của $x \in X$. Với $v \in X$,
$$ f^\circ(x; v) = \limsup_{y \to x, \ t \downarrow 0} \frac{f(y + t v) - f(y)}{t} . $$
:::

Số $f^\circ(x; v)$ là **đạo hàm theo hướng suy rộng** của $f$ tại $x$ theo hướng $v$. Dưới vi phân mà ta xây dựng từ số này do F. H. Clarke đưa ra trong luận án năm 1973 của ông, và nó được in lần đầu vào năm 1975 [@clarke1975; @ioffe2016]. Ta viết $q(y, t; v)$ cho tỉ số trong định nghĩa.

::: definition def:vrnl-clarke-subdifferential (Dưới vi phân Clarke) {lean="none: Mathlib không có dưới vi phân Clarke"}
Cho $f$ Lipschitz trên một lân cận mở của $x \in X$. Tập
$$ \partial_C f(x) = \{ \xi \in X^* : \langle v, \xi \rangle \le f^\circ(x; v) \text{ với mọi } v \in X \} $$
là **dưới vi phân Clarke** của $f$ tại $x$.
:::

::: proposition prop:vrnl-clarke-properties (Các tính chất của dưới vi phân Clarke) {lean="none: Mathlib không có dưới vi phân Clarke"}
Cho $f$ Lipschitz với hằng số $L$ trên một tập mở $U \subseteq X$, và cho $x \in U$.

1. Hàm $f^\circ(x; \cdot)$ hữu hạn, thuần nhất dương và dưới cộng tính, $\lvert f^\circ(x; v) \rvert \le L \lVert v \rVert$, và $\lvert f^\circ(x; v) - f^\circ(x; w) \rvert \le L \lVert v - w \rVert$.
2. Ánh xạ $(x, v) \mapsto f^\circ(x; v)$ nửa liên tục trên trên $U \times X$.
3. Tập $\partial_C f(x)$ khác rỗng, lồi, compact yếu-sao, và nằm trong hình cầu bán kính $L$ của $X^*$. Với mỗi $v$, $f^\circ(x; v) = \max_{\xi \in \partial_C f(x)} \langle v, \xi \rangle$.
4. Cho $(x_\alpha)$ là một lưới trong $U$ với $x_\alpha \to x$ theo chuẩn, và cho $\xi_\alpha \in \partial_C f(x_\alpha)$ với $\xi_\alpha \to \xi$ yếu-sao. Khi đó $\xi \in \partial_C f(x)$.
5. Nếu $x$ là một điểm cực tiểu địa phương hoặc một điểm cực đại địa phương của $f$, thì $0 \in \partial_C f(x)$.
6. Nếu $U$ lồi và $f$ lồi trên $U$, thì $f^\circ(x; v) = f'(x; v)$ với mọi $v$. Trong trường hợp này, $\partial_C f(x)$ là dưới vi phân tại $x$ của hàm bằng $f$ trên $U$ và bằng $+\infty$ ngoài $U$.
7. Nếu $f$ [[strict-derivative|khả vi ngặt]] tại $x$ với đạo hàm $A \in X^*$, thì $\partial_C f(x) = \{ A \}$.
:::

::: proof
1. Với $y$ gần $x$ và $t > 0$ nhỏ, các điểm $y$ và $y + t v$ thuộc $U$, nên $\lvert q(y, t; v) \rvert \le L \lVert v \rVert$. Vậy $f^\circ(x; v)$ hữu hạn với $\lvert f^\circ(x; v) \rvert \le L \lVert v \rVert$. Với $\lambda > 0$, $q(y, t; \lambda v) = \lambda \, q(y, \lambda t; v)$, và $\lambda t \downarrow 0$ cùng với $t$, nên $f^\circ(x; \lambda v) = \lambda f^\circ(x; v)$. Để có tính dưới cộng tính, ta dùng
$$ q(y, t; v + w) = q(y + t w, t; v) + q(y, t; w) , $$
và $y + t w \to x$ khi $y \to x$ và $t \downarrow 0$. Giới hạn trên của một tổng không vượt quá tổng của các giới hạn trên, nên $f^\circ(x; v + w) \le f^\circ(x; v) + f^\circ(x; w)$. Cuối cùng, $\lvert q(y, t; v) - q(y, t; w) \rvert = \lvert f(y + t v) - f(y + t w) \rvert / t \le L \lVert v - w \rVert$.

2. Không gian $U \times X$ là không gian mêtric, nên chỉ cần xét các dãy. Cho $(x_k, v_k) \to (x, v)$ trong $U \times X$. Chọn $y_k$ và $t_k$ với $\lVert y_k - x_k \rVert < 1/k$, $0 < t_k < 1/k$ và $q(y_k, t_k; v_k) \ge f^\circ(x_k; v_k) - 1/k$. Theo cận Lipschitz của phần 1, $q(y_k, t_k; v) \ge q(y_k, t_k; v_k) - L \lVert v_k - v \rVert$ với $k$ lớn. Vì $y_k \to x$ và $t_k \downarrow 0$, giới hạn trên của vế trái không vượt quá $f^\circ(x; v)$. Vậy $\limsup_k f^\circ(x_k; v_k) \le f^\circ(x; v)$.

3. Đặt $p = f^\circ(x; \cdot)$. Nếu một phiếm hàm tuyến tính $\xi$ có $\xi \le p$, thì $\pm \xi(v) \le p(\pm v) \le L \lVert v \rVert$, nên $\xi \in X^*$ với $\lVert \xi \rVert \le L$. Cố định $v$, và trên $M = \mathbb{R} v$ đặt $\varphi(s v) = s \, p(v)$. Với $s \ge 0$, $\varphi(s v) = p(s v)$. Với $s < 0$, $\varphi(s v) \le p(s v) = \lvert s \rvert p(-v)$, vì $0 = p(0) \le p(v) + p(-v)$. Theo @thm:hahn-dominated, có một ánh xạ tuyến tính $F \le p$ mở rộng $\varphi$. Khi đó $F \in \partial_C f(x)$ và $F(v) = p(v)$, nên giá trị lớn nhất tồn tại và bằng $p(v)$. Tập $\partial_C f(x)$ lồi, và nó đóng yếu-sao vì là giao của các nửa không gian đóng yếu-sao $\{ \xi : \langle v, \xi \rangle \le p(v) \}$. Nó nằm trong hình cầu bán kính $L$, và hình cầu này compact yếu-sao theo @thm:wtop-alaoglu, nên nó compact yếu-sao.

4. Cố định $v$ và $\varepsilon > 0$. Theo phần 2, có một lân cận $W$ của $x$ với $f^\circ(x'; v) < f^\circ(x; v) + \varepsilon$ khi $x' \in W$, và $x_\alpha \in W$ với $\alpha$ lớn. Khi đó $\langle v, \xi \rangle = \lim_\alpha \langle v, \xi_\alpha \rangle \le f^\circ(x; v) + \varepsilon$. Vì $\varepsilon$ tùy ý, $\xi \in \partial_C f(x)$.

5. Tại một điểm cực tiểu địa phương, $q(x, t; v) \ge 0$ với $t$ nhỏ, nên $f^\circ(x; v) \ge 0 = \langle v, 0 \rangle$. Tại một điểm cực đại địa phương, lấy $y = x - t v$. Khi đó $q(x - t v, t; v) = (f(x) - f(x - t v))/t \ge 0$, và ta lại có $f^\circ(x; v) \ge 0$.

6. Với $y \in U$, tỉ số $q(y, t; v)$ không giảm theo $t$ chừng nào $y + t v \in U$, theo tính lồi. Cố định $s > 0$ với $x + 2 s v \in U$. Với $y$ gần $x$ và $t < s$ ta được $q(y, t; v) \le q(y, s; v)$, và $q(y, s; v) \to q(x, s; v)$ khi $y \to x$, vì $f$ liên tục trên $U$. Vậy $f^\circ(x; v) \le q(x, s; v)$ với mọi $s$ nhỏ, và $f^\circ(x; v) \le f'(x; v)$. Cách chọn $y = x$ cho bất đẳng thức ngược lại. Cho $\tilde f$ bằng $f$ trên $U$ và bằng $+\infty$ ngoài $U$. Nếu $\langle v, \xi \rangle \le f'(x; v)$ với mọi $v$, thì với $x + v \in U$ tính đơn điệu của tỉ số cho $f(x + v) - f(x) \ge f'(x; v) \ge \langle v, \xi \rangle$, nên $\xi \in \partial \tilde f(x)$. Nếu $\xi \in \partial \tilde f(x)$, thì $q(x, t; v) \ge \langle v, \xi \rangle$ với $t$ nhỏ, nên $f'(x; v) \ge \langle v, \xi \rangle$.

7. Theo @eq:bder-strict, $f(y + t v) - f(y) - t \langle v, A \rangle = o(t)$ khi $y \to x$ và $t \downarrow 0$, với $v$ cố định. Vậy $f^\circ(x; v) = \langle v, A \rangle$. Khi đó $\langle v, \xi \rangle \le \langle v, A \rangle$ với mọi $v$, và cả với $-v$ thay cho $v$, cho $\xi = A$.
:::

Một hàm lớp $C^1$ khả vi ngặt (@prop:bder-c1-strict), nên phần 7 đúng cho nó. Với hàm ở đầu chương $f(x) = \lvert x_1 \rvert - \lvert x_2 \rvert$ tại $0$, tỉ số tại $y = (0, -t v_2)$ là $\lvert v_1 \rvert + \lvert v_2 \rvert$. Mọi tỉ số đều không vượt quá $\lvert v_1 \rvert + \lvert v_2 \rvert$, theo bất đẳng thức tam giác trong mỗi tọa độ. Vậy $f^\circ(0; v) = \lvert v_1 \rvert + \lvert v_2 \rvert$, và $\partial_C f(0) = [-1, 1]^2$, đúng như @sec:vrnl-opening đã nói.

## Một hàm khả vi có dưới vi phân lớn

Cho $f(x) = x^2 \sin(1/x)$ với $x \ne 0$ và $f(0) = 0$. Khi đó $f'(0) = 0$ và $f'(x) = 2 x \sin(1/x) - \cos(1/x)$ với $x \ne 0$. Trên $[-1, 1]$, $\lvert f' \rvert \le 3$, nên $f$ Lipschitz trên đó. Theo định lý giá trị trung bình, $q(y, t; \pm 1) = \pm f'(c)$ với một điểm $c$ nằm giữa $y$ và $y \pm t$, và $\lvert f'(c) \rvert \le 1 + 2 \lvert c \rvert$. Vậy $f^\circ(0; \pm 1) \le 1$.

Tại $x_n = 1/((2n + 1)\pi)$ ta có $f'(x_n) = 1$, và tại $x_n' = 1/(2 n \pi)$ ta có $f'(x_n') = -1$. Vì $f'$ liên tục tại các điểm này, ta có thể chọn $t_n \in (0, 1/n)$ với $q(x_n, t_n; 1) > 1 - 1/n$ và $q(x_n', t_n; -1) > 1 - 1/n$. Vậy $f^\circ(0; v) = \lvert v \rvert$ và
$$ \partial_C f(0) = [-1, 1] , $$
mặc dù $f'(0) = 0$. Theo phần 7, $f$ không khả vi ngặt tại $0$. Vậy trong phần 7 không thể thay tính khả vi ngặt bằng tính khả vi.

Phần 1 cần cận Lipschitz. Với $f(x) = \sqrt{\lvert x \rvert}$ trên $\mathbb{R}$, $q(0, t; 1) = t^{-1/2} \to \infty$, nên $f^\circ(0; 1) = +\infty$, và định nghĩa không cho tập phiếm hàm nào mà $f^\circ$ chặn được.

## Quy tắc tổng và định lý giá trị trung bình

::: proposition prop:vrnl-clarke-sum (Quy tắc tổng cho dưới vi phân Clarke) {lean="none: Mathlib không có dưới vi phân Clarke"}
Cho $f$ và $g$ Lipschitz trên một lân cận mở của $x \in X$. Khi đó $(f + g)^\circ(x; v) \le f^\circ(x; v) + g^\circ(x; v)$ với mọi $v$, và
$$ \partial_C (f + g)(x) \subseteq \partial_C f(x) + \partial_C g(x) . $$
:::

::: proof
Tỉ số của $f + g$ là tổng của hai tỉ số, và giới hạn trên của một tổng không vượt quá tổng của các giới hạn trên. Tập $K = \partial_C f(x) + \partial_C g(x)$ là ảnh của tích hai tập lồi compact yếu-sao qua phép cộng, nên nó lồi và compact yếu-sao. Cho $\xi \notin K$. Theo @thm:csep-dual-pair, đối ngẫu của $(X^*, \text{yếu-sao})$ là $X$, nên phần 2 của @thm:csep-separation cho $v \in X$ với
$$ \langle v, \xi \rangle > \max_{\eta \in K} \langle v, \eta \rangle = f^\circ(x; v) + g^\circ(x; v) \ge (f + g)^\circ(x; v) , $$
theo phần 3 của @prop:vrnl-clarke-properties. Vậy $\xi \notin \partial_C (f + g)(x)$.
:::

Bao hàm thức có thể là ngặt. Với $f = \lvert x \rvert$ và $g = -\lvert x \rvert$ trên $\mathbb{R}$, $\partial_C (f + g)(0) = \{ 0 \}$, trong khi $\partial_C f(0) + \partial_C g(0) = [-2, 2]$.

::: theorem thm:vrnl-lebourg (Định lý giá trị trung bình của Lebourg) {lean="none: Mathlib không có dưới vi phân Clarke"}
Cho $f$ Lipschitz trên một tập mở $U \subseteq X$ chứa đoạn $[x, y]$. Khi đó có một điểm $u$ trong đoạn mở $(x, y)$ và một $\xi \in \partial_C f(u)$ với
$$ f(y) - f(x) = \langle y - x, \xi \rangle . $$
:::

::: proof
Đặt $h = y - x$ và $x_\tau = x + \tau h$. Trên một khoảng mở $I \supseteq [0, 1]$ với $x_\tau \in U$ khi $\tau \in I$, cho
$$ g(\tau) = f(x_\tau) + \tau (f(x) - f(y)) . $$
Khi đó $g$ Lipschitz và $g(0) = f(x) = g(1)$. Vậy $g$ đạt giá trị lớn nhất hoặc giá trị nhỏ nhất của nó trên $[0, 1]$ tại một $\tau \in (0, 1)$ nào đó, và $0 \in \partial_C g(\tau)$ theo phần 5 của @prop:vrnl-clarke-properties. Đặt $g_1(\tau) = f(x_\tau)$. Theo @prop:vrnl-clarke-sum và phần 7, $0 \in \partial_C g_1(\tau) + \{ f(x) - f(y) \}$, nên $c = f(y) - f(x) \in \partial_C g_1(\tau)$.

Quy tắc dây chuyền dọc theo đoạn: với $s \in \mathbb{R}$,
$$ g_1^\circ(\tau; s) = \limsup_{\sigma \to \tau, \ t \downarrow 0} \frac{f(x_\sigma + t s h) - f(x_\sigma)}{t} \le f^\circ(x_\tau; s h) , $$
vì các điểm $x_\sigma$ là một phần của các điểm $y \to x_\tau$ trong @def:vrnl-clarke-derivative. Ánh xạ $\xi \mapsto \langle h, \xi \rangle$ liên tục yếu-sao, nên nó biến $\partial_C f(x_\tau)$ thành một đoạn compact $[\alpha, \beta]$. Theo phần 3, $\beta = f^\circ(x_\tau; h)$ và $-\alpha = f^\circ(x_\tau; -h)$. Bây giờ $c \le g_1^\circ(\tau; 1) \le \beta$ và $-c \le g_1^\circ(\tau; -1) \le -\alpha$. Vậy $c = \langle h, \xi \rangle$ với một $\xi \in \partial_C f(x_\tau)$ nào đó, và ta lấy $u = x_\tau$.
:::

Với $f(x) = \lvert x \rvert$ trên $\mathbb{R}$, $x = -1$ và $y = 2$, định lý đòi hỏi $\xi \in \partial_C f(u)$ với $3 \xi = 1$. Ngoài $0$, tập $\partial_C f(u)$ là $\{ 1 \}$ hoặc $\{ -1 \}$, nên chỉ có $u = 0$ dùng được, với $\xi = \frac13 \in [-1, 1]$.

## Công thức theo các gradient

Trong $\mathbb{R}^n$, một hàm Lipschitz địa phương khả vi tại hầu hết mọi điểm, theo định lý Rademacher, và khi đó các gradient cho dưới vi phân Clarke. Ta viết $D_f$ cho tập các điểm mà tại đó $f$ khả vi.

::: theorem thm:vrnl-gradient-formula (Công thức gradient của Clarke) {lean="none: Mathlib không có dưới vi phân Clarke"}
Cho $f \colon \mathbb{R}^n \to \mathbb{R}$ Lipschitz địa phương, cho $x \in \mathbb{R}^n$, và cho $N \subseteq \mathbb{R}^n$ là một tập có độ đo Lebesgue $0$. Khi đó
$$ \partial_C f(x) = \operatorname{conv} \{ \lim_k \nabla f(x_k) : x_k \to x, \ x_k \in D_f \setminus N, \text{ giới hạn tồn tại} \} . $$
:::

Ta phát biểu định lý này mà không chứng minh. Schönherr và Schuricht phát biểu nó ở dạng này trong Theorem 7.2 của một bản thảo năm 2026, và họ dẫn sách của Clarke cho nó [@schonherrschuricht2026; @clarke1990]. Tập $N$ có thể là một tập có độ đo không bất kỳ, nên công thức không phụ thuộc vào những điểm khả vi mà ta bỏ đi. Với hàm ở đầu chương, công thức cho bao lồi của $(\pm 1, \pm 1)$, tức hình vuông mà ta đã tính bằng tay. Với $x^2 \sin(1/x)$, các giới hạn của $f'(x_k)$ tại $0$ lấp đầy $[-1, 1]$.

::: check chk:vrnl-clarke
1. Tính $f^\circ(0; v)$ và $\partial_C f(0)$ với $f(x) = -\lvert x \rvert$ trên $\mathbb{R}$.
2. Dùng @thm:vrnl-gradient-formula để tìm $\partial_C f(0)$ với $f(x) = \max(x_1, x_2)$ trên $\mathbb{R}^2$.
3. Tìm mọi $u$ và $\xi$ của @thm:vrnl-lebourg với $f(x) = \lvert x \rvert$, $x = -1$ và $y = 1$.
:::
