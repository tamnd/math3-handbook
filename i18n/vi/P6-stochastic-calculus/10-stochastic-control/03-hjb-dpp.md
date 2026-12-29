---
title: "Quy hoạch động"
source: content/P6-stochastic-calculus/10-stochastic-control/03-hjb-dpp.md
source_hash: "0607d350"
translator: agent
reviewed_by: ""
---

Ý tưởng của Bellman là cắt một bài toán tại một thời điểm trung gian $t + h$. Dù người điều khiển đã làm gì trước $t + h$, kể từ đó người đó đứng trước bài toán xuất phát từ $(t + h, X_{t + h})$, với chi phí nhỏ nhất là $v(t + h, X_{t + h})$. Vậy cách tốt nhất là làm nhỏ nhất tổng của chi phí cho đến $t + h$ và giá trị này. @fig:hjb-dpp cho thấy phép cắt.

::: figure fig:hjb-dpp {fig=p6-hjb-dpp width=0.95 panels=2}
Phép cắt của nguyên lý quy hoạch động cho bộ điều chỉnh với $a = 0$, $b = q = r = 1$, $\sigma = 0.5$, $T = 1$, $g_T = 0$ của Mục 10.5, trong đó $v(s, y) = \tanh(1 - s) \, y^2 + 0.25 \log \cosh(1 - s)$. (a) Năm quỹ đạo xuất phát từ $(0, 1)$ dưới phản hồi tối ưu, nét đậm cho đến nhát cắt tại $s = 0.4$ (đường thẳng đứng) và nét mảnh sau đó. (b) Giá trị $y \mapsto v(0.4, y)$, với các chấm tại năm trạng thái ở nhát cắt.
:::

Trong mục này ta giả sử nhiều hơn @eq:hjb-lipschitz:

$$ \begin{gathered} U \text{ compact; } b, \sigma, f \text{ bị chặn, liên tục và Lipschitz theo } x \text{ đều theo } u; \\ g \text{ bị chặn và Lipschitz.} \end{gathered} $$ {#eq:hjb-bounded}

Khi đó mọi điều khiển đều bị chặn, nên theo @prop:hjb-state chúng chấp nhận được và có chi phí hữu hạn, và $v$ bị chặn.

::: theorem thm:hjb-dpp (Nguyên lý quy hoạch động, chỉ phát biểu)
Giả sử @eq:hjb-bounded. Khi đó $v$ liên tục trên $[0, T] \times \mathbb{R}^n$, và với $0 \le t < T$, $0 \le h \le T - t$ và $x \in \mathbb{R}^n$
$$ v(t, x) = \inf_u \mathbb{E} \Big[ \int_t^{t + h} f(X_s, u_s) \, ds + v(t + h, X_{t + h}) \Big] , \qquad X = X^{t, x, u} , $$ {#eq:hjb-dpp}
trong đó cận dưới đúng lấy trên mọi điều khiển trên $[t, T]$.
:::

Fleming và Soner [@flemingsoner2006, Chapter IV] và Pham [@pham2009, Chapter 3] chứng minh định lý này. Ta gọi @eq:hjb-dpp là **nguyên lý quy hoạch động** và giải thích chứng minh của nó khó ở đâu. Với chiều "$\ge$", lấy một điều khiển bất kỳ và lấy điều kiện theo $\mathcal{F}_{t + h}$. Khi biết $\mathcal{F}_{t + h}$, chi phí sau $t + h$ là chi phí của một điều khiển xuất phát từ điểm ngẫu nhiên $(t + h, X_{t + h})$, nên nó ít nhất bằng $v(t + h, X_{t + h})$. Để làm cho lập luận này chính xác, ta cần các phân phối có điều kiện chính quy trên không gian quỹ đạo. Với chiều "$\le$", ta chạy một điều khiển cho đến $t + h$ rồi chuyển sang một điều khiển gần tối ưu xuất phát từ $(t + h, X_{t + h})$. Điều khiển này phải được chọn như một hàm của trạng thái ngẫu nhiên $X_{t + h}$, và hàm đó phải đo được, nếu không thì quá trình dán lại không phải là một điều khiển. Một định lý về phép chọn đo được cung cấp một cách chọn như vậy. Dưới @eq:hjb-bounded, cũng có thể dùng một phân hoạch $\mathbb{R}^n$ thành các tập Borel nhỏ cùng với tính liên tục của $v$. Khi phương trình dưới đây có một nghiệm trơn cùng với một điều khiển Markov tối ưu, @exr:hjb-dpp-inequality chứng minh @eq:hjb-dpp mà không cần công cụ nào trong hai công cụ đó.

Nguyên lý trở thành một phương trình khi $h \to 0$. Toán tử trong phương trình là toán tử sinh của quá trình khuếch tán khi điều khiển được giữ cố định tại $u$:
$$ \mathcal{L}^u \varphi(x) = b(x, u) \cdot \nabla \varphi(x) + \frac12 \operatorname{tr} \big( \sigma \sigma^{\top}(x, u) \, D^2 \varphi(x) \big) , $$ {#eq:hjb-generator}
trong đó $\nabla \varphi$ và $D^2 \varphi$ là gradient và ma trận Hesse của $\varphi$ theo $x$. Với một hàm $w(t, x)$, $\mathcal{L}^u w$ tác động theo biến $x$.

::: definition def:hjb-equation (Phương trình Hamilton-Jacobi-Bellman)
**Phương trình Hamilton-Jacobi-Bellman** của bài toán là
$$ \partial_t w(t, x) + \inf_{u \in U} \big( \mathcal{L}^u w(t, x) + f(x, u) \big) = 0 \quad \text{trên } [0, T) \times \mathbb{R}^n , \qquad w(T, x) = g(x) . $$ {#eq:hjb-hjb}
:::

Với một bài toán tìm giá trị lớn nhất, cận dưới đúng trở thành cận trên đúng. Hàm $H(x, p, A) = \inf_{u \in U} \big( b(x, u) \cdot p + \frac12 \operatorname{tr}(\sigma \sigma^{\top}(x, u) A) + f(x, u) \big)$ là hàm Hamilton, và phương trình có dạng $\partial_t w + H(x, \nabla w, D^2 w) = 0$.

::: proposition prop:hjb-derivation (Hàm giá trị là nghiệm của phương trình)
Giả sử @eq:hjb-bounded và nguyên lý @eq:hjb-dpp. Nếu $v \in C^{1, 2}([0, T) \times \mathbb{R}^n)$ và $\partial_t v$, $\nabla v$, $D^2 v$ bị chặn, thì $v$ là nghiệm của @eq:hjb-hjb.
:::

::: proof
Điều kiện cuối $v(T, \cdot) = g$ là một phần của @def:hjb-value-function. Cố định $t < T$ và $x$, và cho $0 < h < T - t$. Với một điều khiển $u$ có trạng thái $X$, công thức Itô (@cor:itof-time, cho các quá trình sau thời điểm $t$) cho
$$ v(t + h, X_{t + h}) = v(t, x) + \int_t^{t + h} \big( \partial_t v + \mathcal{L}^{u_s} v \big)(s, X_s) \, ds + \int_t^{t + h} \nabla v(s, X_s)^{\top} \sigma(X_s, u_s) \, dB_s . $$
Nói chặt chẽ, @cor:itof-time đòi hỏi một hàm trên $\mathbb{R} \times \mathbb{R}^n$. Trên $[0, t + h] \times \mathbb{R}^n$, hàm $v$ trùng với một hàm như vậy. Để có hàm đó, hãy phản xạ $v$ theo thời gian tại $0$ và tại $t + h$, như trong Mục 3.4. Sau đó nhân nó với một hàm trơn của thời gian, bằng $1$ trên $[0, t + h]$ và triệt tiêu gần hai đầu của khoảng lớn hơn. Hàm dưới dấu tích phân của tích phân ngẫu nhiên bị chặn, nên tích phân này có trung bình $0$ (@thm:itoi-integral). Với $\Gamma(s, y, u) = \partial_t v(s, y) + \mathcal{L}^u v(s, y) + f(y, u)$, ta được
$$ \mathbb{E} \Big[ \int_t^{t + h} f(X_s, u_s) \, ds + v(t + h, X_{t + h}) \Big] - v(t, x) = \mathbb{E} \int_t^{t + h} \Gamma(s, X_s, u_s) \, ds . $$ {#eq:hjb-derivation-step}
Hàm $\Gamma$ liên tục và bị chặn trên $[0, t + h] \times \mathbb{R}^n \times U$.

*Cận dưới đúng ít nhất bằng $0$.* Lấy một điều khiển hằng số $u_s = u$. Theo @eq:hjb-dpp, vế trái của @eq:hjb-derivation-step ít nhất bằng $0$. Chia cho $h$ và cho $h \to 0$. Vì $\Gamma(s, X_s, u) \to \Gamma(t, x, u)$ khi $s \downarrow t$ trên mọi quỹ đạo, hội tụ bị trội (@thm:mct-dominated) cho $\Gamma(t, x, u) \ge 0$. Điều này đúng với mọi $u \in U$.

*Cận dưới đúng không quá $0$.* Đặt $G(s, y) = \inf_{u \in U} \Gamma(s, y, u)$. Vì $U$ compact, $\Gamma$ liên tục đều trên $[0, t + h] \times \bar D \times U$ với mỗi hình cầu đóng $\bar D$, nên $G$ liên tục; nó bị chặn bởi $\lVert \Gamma \rVert$. Cho $\varepsilon > 0$. Theo @eq:hjb-dpp có một điều khiển $u^h$ với trạng thái $X^h$ sao cho vế trái tương ứng trong @eq:hjb-derivation-step không quá $\varepsilon h$. Vì $\Gamma \ge G$,
$$ \varepsilon \ge \frac1h \, \mathbb{E} \int_t^{t + h} G(s, X^h_s) \, ds . $$
Gọi $K$ là một cận của $\lvert b \rvert$ và $\lvert \sigma \rvert$. Theo bất đẳng thức Cauchy-Schwarz, bất đẳng thức Doob @eq:ctm-doob-lp và phép đẳng cự @cor:itoi-isometry, $\mathbb{E} \sup_{t \le s \le t + h} \lvert X^h_s - x \rvert^2 \le 2 K^2 h^2 + 8 K^2 h$, bất kể điều khiển là gì. Với $\delta > 0$, gọi $\omega(\delta, h)$ là giá trị lớn nhất của $\lvert G(s, y) - G(t, x) \rvert$ với $t \le s \le t + h$ và $\lvert y - x \rvert \le \delta$. Tách theo biến cố $\{\sup_s \lvert X^h_s - x \rvert > \delta\}$ và dùng bất đẳng thức Chebyshev, ta được
$$ \Big\lvert \frac1h \, \mathbb{E} \int_t^{t + h} G(s, X^h_s) \, ds - G(t, x) \Big\rvert \le \omega(\delta, h) + 2 \lVert \Gamma \rVert \frac{2 K^2 h^2 + 8 K^2 h}{\delta^2} . $$
Cho $h \to 0$ rồi cho $\delta \to 0$. Vế phải dần tới $0$ do tính liên tục của $G$, nên $G(t, x) \le \varepsilon$. Vì $\varepsilon$ tùy ý, $G(t, x) \le 0$.

Hai phần trên cho $G(t, x) = 0$, tức là @eq:hjb-hjb tại $(t, x)$.
:::

Mệnh đề này cần một hàm giá trị trơn, và các hàm giá trị thường không trơn (Mục 10.8). Định lý kiểm chứng của mục sau không dùng @thm:hjb-dpp, và các Mục 10.5 đến 10.7 cũng không dùng.

::: check chk:hjb-dpp
1. Viết @eq:hjb-hjb cho $n = m = 1$, $b(x, u) = u$, $\sigma = 1$, $U = [-1, 1]$, $f = x^2$ và $g = 0$, và tìm giá trị $u$ đạt cực tiểu, biểu diễn qua $\partial_x w$.
2. Trong chứng minh, vì sao phần đầu chỉ dùng các điều khiển hằng số, trong khi phần thứ hai cần một điều khiển phụ thuộc vào $h$?
:::
