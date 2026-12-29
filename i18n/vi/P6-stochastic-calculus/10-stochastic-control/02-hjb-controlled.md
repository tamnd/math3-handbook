---
title: "Các quá trình khuếch tán có điều khiển"
source: content/P6-stochastic-calculus/10-stochastic-control/02-hjb-controlled.md
source_hash: "58125558"
translator: agent
reviewed_by: ""
---

Điều khiển nhận giá trị trong một tập đóng $U \subseteq \mathbb{R}^k$, gọi là tập điều khiển. Các hệ số $b : \mathbb{R}^n \times U \to \mathbb{R}^n$ và $\sigma : \mathbb{R}^n \times U \to \mathbb{R}^{n \times m}$ liên tục. Với mọi $M > 0$ có một hằng số $K_M$ sao cho với mọi $x, y \in \mathbb{R}^n$ và mọi $u \in U$ thỏa mãn $\lvert u \rvert \le M$
$$ \lvert b(x, u) - b(y, u) \rvert + \lvert \sigma(x, u) - \sigma(y, u) \rvert \le K_M \lvert x - y \rvert , \qquad \lvert b(x, u) \rvert + \lvert \sigma(x, u) \rvert \le K_M (1 + \lvert x \rvert) . $$ {#eq:hjb-lipschitz}
Đây là @eq:ssde-lipschitz trên mỗi phần bị chặn của $U$. Phương trình tài sản @eq:hjb-wealth có $b(x, \pi) = x (r + \pi(\mu - r))$ và $\sigma(x, \pi) = x \pi \sigma$, và nó thỏa mãn @eq:hjb-lipschitz với $U = \mathbb{R}$, dù không có một hằng số duy nhất nào dùng được cho mọi $\pi$.

::: definition def:hjb-controlled-diffusion (Quá trình khuếch tán có điều khiển)
Cho $0 \le t < T$ và $x \in \mathbb{R}^n$. Một *điều khiển* trên $[t, T]$ là một quá trình đo được lũy tiến $u = (u_s)_{t \le s \le T}$ nhận giá trị trong $U$. **Quá trình khuếch tán có điều khiển** xuất phát từ $(t, x)$ là nghiệm của
$$ X_s = x + \int_t^s b(X_r, u_r) \, dr + \int_t^s \sigma(X_r, u_r) \, dB_r \qquad (t \le s \le T) . $$ {#eq:hjb-state}
Điều khiển là *chấp nhận được* từ $(t, x)$ nếu @eq:hjb-state có một nghiệm mạnh $X = X^{t, x, u}$, duy nhất theo nghĩa hai nghiệm như vậy không phân biệt được, và nghiệm đó thỏa mãn $\mathbb{E} \sup_{t \le s \le T} \lvert X_s \rvert^p < \infty$ cho mọi $p \ge 1$. Một *điều khiển Markov* là một hàm Borel $\alpha : [0, T] \times \mathbb{R}^n \to U$. Nó tác động bằng phản hồi $u_s = \alpha(s, X_s)$, trong đó $X$ là nghiệm của @eq:hjb-state khi thay $u_r$ bằng $\alpha(r, X_r)$.
:::

Một điều khiển Markov chỉ nhìn vào trạng thái hiện tại. Một điều khiển tổng quát có thể dùng toàn bộ quá khứ của $B$. Nhà đầu tư của Mục 10.1 đã dùng điều khiển Markov hằng số $\alpha = 0.75$.

Các chi phí là hai hàm liên tục $f : \mathbb{R}^n \times U \to \mathbb{R}$, gọi là chi phí tức thời, và $g : \mathbb{R}^n \to \mathbb{R}$, gọi là chi phí cuối. Với một điều khiển $u$ chấp nhận được từ $(t, x)$ và thỏa mãn $\mathbb{E} \int_t^T \lvert f(X_s, u_s) \rvert \, ds + \mathbb{E} \lvert g(X_T) \rvert < \infty$, gọi là điều khiển *có chi phí hữu hạn*, đặt
$$ J(t, x; u) = \mathbb{E} \Big[ \int_t^T f(X_s, u_s) \, ds + g(X_T) \Big] , \qquad X = X^{t, x, u} . $$ {#eq:hjb-cost}

::: definition def:hjb-value-function (Hàm giá trị)
**Hàm giá trị** của bài toán là
$$ v(t, x) = \inf \{ J(t, x; u) : u \text{ chấp nhận được từ } (t, x) \text{ và có chi phí hữu hạn} \} \qquad (0 \le t < T), $$
và $v(T, x) = g(x)$. Một điều khiển thỏa mãn $J(t, x; u) = v(t, x)$ được gọi là *tối ưu* từ $(t, x)$.
:::

Giá trị có thể là $-\infty$, và có thể không có điều khiển tối ưu nào. Trong các ví dụ của chương này, giá trị hữu hạn và có một điều khiển Markov tối ưu. @fig:hjb-controlled cho thấy một phương trình dưới hai điều khiển.

::: figure fig:hjb-controlled {fig=p6-hjb-controlled width=0.75}
Phương trình có điều khiển $dX = u \, dt + 0.5 \, dB$ xuất phát từ $X_0 = 1$ trên $[0, 2]$, được dẫn động bởi ba quỹ đạo Brown. Ứng với mỗi quỹ đạo Brown, nghiệm được vẽ dưới điều khiển hằng số $u = 0.5$ (nét liền) và dưới điều khiển Markov $\alpha(s, x) = -x$ (nét đứt), với cùng một nhiễu. Điều khiển hằng số đẩy trạng thái lên. Điều khiển Markov kéo trạng thái về $0$.
:::

Kết quả tiếp theo cho các điều khiển chấp nhận được mà ta dùng.

::: proposition prop:hjb-state (Phương trình trạng thái)
Giả sử @eq:hjb-lipschitz, và cho $0 \le t < T$ và $x \in \mathbb{R}^n$.

1. Một điều khiển bị chặn thì chấp nhận được từ $(t, x)$. Với $p \ge 2$ và $M > 0$ có một hằng số $C$ sao cho $\mathbb{E} \sup_{t \le s \le T} \lvert X^{t, x, u}_s \rvert^p \le C (1 + \lvert x \rvert^p)$ với mọi điều khiển thỏa mãn $\lvert u \rvert \le M$.
2. Cho $\alpha$ là một điều khiển Markov sao cho các hệ số $(s, y) \mapsto b(y, \alpha(s, y))$ và $(s, y) \mapsto \sigma(y, \alpha(s, y))$ thỏa mãn @eq:ssde-lipschitz. Khi đó phương trình phản hồi có một nghiệm mạnh xuất phát từ $(t, x)$, duy nhất theo nghĩa hai nghiệm như vậy không phân biệt được, và nghiệm đó thỏa mãn $\mathbb{E} \sup_{t \le s \le T} \lvert X_s \rvert^p < \infty$ cho mọi $p$. Vậy điều khiển $u_s = \alpha(s, X_s)$ chấp nhận được.
:::

::: proof
Quá trình $B'_r = B_{t + r} - B_t$ là một chuyển động Brown đối với bộ lọc $(\mathcal{F}_{t + r})_{r \ge 0}$, và bộ lọc này thỏa mãn các điều kiện thông thường. Với $X'_r = X_{t + r}$ và $u'_r = u_{t + r}$, @eq:hjb-state trở thành một phương trình trên $[0, T - t]$ bắt đầu tại thời điểm $0$. Vậy ta có thể lấy $t = 0$. Với $1 \le p < 2$, các mômen suy ra từ các mômen với $p \ge 2$ nhờ bất đẳng thức Jensen (@prop:lsp-jensen).

(2) Các hệ số của phương trình phản hồi là tất định, Borel và thỏa mãn @eq:ssde-lipschitz. Vậy @thm:ssde-existence cho nghiệm mạnh và tính duy nhất theo quỹ đạo, và @prop:ssde-moments (1) cho các mômen.

(1) Cho $\lvert u \rvert \le M$ và $K = K_M$. Đặt $\beta(s, \omega, y) = b(y, u_s(\omega))$ và $\Sigma(s, \omega, y) = \sigma(y, u_s(\omega))$. Với một quá trình liên tục và thích nghi $Y$, các quá trình $\beta(s, Y_s) = b(Y_s, u_s)$ và $\Sigma(s, Y_s)$ đo được lũy tiến, vì $(Y, u)$ đo được lũy tiến và $b$, $\sigma$ liên tục. Với mọi $s$ và $\omega$, @eq:hjb-lipschitz cho
$$ \lvert \beta(s, y) - \beta(s, y') \rvert + \lvert \Sigma(s, y) - \Sigma(s, y') \rvert \le K \lvert y - y' \rvert , \qquad \lvert \beta(s, y) \rvert + \lvert \Sigma(s, y) \rvert \le K (1 + \lvert y \rvert) . $$
Bây giờ hãy đọc lại các chứng minh của @thm:ssde-existence và @prop:ssde-moments (1), với $\beta$ và $\Sigma$ ở vị trí của $b$ và $\sigma$. Các chứng minh đó chỉ dùng các hệ số qua hai cận này, tại một thời điểm cố định và một $\omega$ cố định bên trong các tích phân, và qua tính đo được lũy tiến của các hàm dưới dấu tích phân. Điều này đúng cho ước lượng co @eq:ssde-contraction (theo bất đẳng thức Cauchy-Schwarz, bất đẳng thức Doob @eq:ctm-doob-lp và phép đẳng cự @cor:itoi-isometry), cho các phần tử lặp Picard, và cho bổ đề Grönwall (@lem:ssde-gronwall). Vậy các bước đó cũng cho một nghiệm mạnh duy nhất với cận của (1), trong đó hằng số chỉ phụ thuộc vào $p$, $T$, $K$, $n$ và $m$.
:::

Khi có cận của (1), nếu chi phí tức thời và chi phí cuối tăng trưởng đa thức, tức là $\lvert f(x, u) \rvert + \lvert g(x) \rvert \le C (1 + \lvert x \rvert^\ell)$ với $\lvert u \rvert \le M$, thì mọi điều khiển bị chặn đều có chi phí hữu hạn.

::: check chk:hjb-controlled
1. Với $dX = u \, dt + dB$ xuất phát từ $(0, 0)$ và điều khiển hằng số $u = 1$, tìm $J(0, 0; u)$ khi $f = x^2 + u^2$, $g = 0$ và $T = 1$.
2. Phần (2) của @prop:hjb-state có áp dụng được cho điều khiển Markov $\alpha(s, x) = \operatorname{sgn}(x)$ khi $b(x, u) = u$ và $\sigma = 1$ không? Vì sao?
:::
