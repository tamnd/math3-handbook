---
title: Các hệ điều khiển và nghiệm của chúng
source: content/C24-control-theory/01-feedback/02-fbck-systems.md
source_hash: "cadcd183"
translator: agent
reviewed_by: ""
---

Một chiếc xe trên đường ray tuân theo $p'' = u$, trong đó $u(t)$ là lực trên một đơn vị khối lượng mà ta chọn. Với trạng thái $x = (p, p')$, phương trình này thành $x_1' = x_2$, $x_2' = u$. Cho lực bằng $1$ trên $[0, 1)$ và bằng $-1$ trên $[1, 2]$. Khi đó vận tốc $x_2$ có một điểm gãy tại $t = 1$, và phương trình không đúng tại đó. Ta cho phép những điều khiển nào, và $x$ là nghiệm của phương trình theo nghĩa nào?

## Hệ, điều khiển và nghiệm

Ta viết $|\cdot|$ cho chuẩn Euclid trên $\mathbb{R}^n$, $\lVert M \rVert$ cho [[operator-norm|chuẩn toán tử]] của một ma trận, và $\overline{B}(\xi, \rho)$ cho hình cầu đóng. Thời gian là liên tục, và mọi số đều là số thực cho đến Mục 1.6.

::: definition def:fbck-control-system (Hệ điều khiển) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $n, m \ge 1$, cho $X \subseteq \mathbb{R}^n$ mở và khác rỗng, và cho $U \subseteq \mathbb{R}^m$ khác rỗng. Cho $f : X \times \mathbb{R}^m \to \mathbb{R}^n$ liên tục, có đạo hàm $D_x f$ theo $x$ liên tục trên $X \times \mathbb{R}^m$. **Hệ điều khiển** $x' = f(x, u)$ có các trạng thái $x(t) \in X$ và các giá trị điều khiển $u(t) \in U$.
:::

Tập $U$ chỉ hạn chế các điều khiển, nên các định lý dưới đây đúng với mọi $U$, kể cả một $U$ chỉ có một điểm.

::: definition def:fbck-admissible (Điều khiển chấp nhận được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $J \subseteq \mathbb{R}$ là một khoảng có nhiều hơn một điểm. Một **điều khiển chấp nhận được** trên $J$ là một [[measurable-function|hàm đo được]] Lebesgue $u : J \to \mathbb{R}^m$ sao cho $u(t) \in U$ với mọi $t \in J$, sao cho [[essential-supremum|cận trên cốt yếu]] $\operatorname{ess\,sup}_I |u|$ hữu hạn trên mọi khoảng bị chặn $I \subseteq J$.
:::

Cho $x : I \to X$ liên tục trên một khoảng $I \subseteq J$. Khi đó $t \mapsto f(x(t), u(t))$ đo được. Thật vậy, nghịch ảnh của một hộp mở qua $t \mapsto (x(t), u(t))$ là giao của các nghịch ảnh qua các tọa độ, và các hộp mở sinh ra các tập Borel. Vậy ánh xạ này đo được theo @prop:mfn-test-sets, và @prop:mfn-composition cho khẳng định. Nếu $I = [a, b]$ và $|u| \le r$ hầu khắp nơi trên $I$, thì với hầu hết mọi $t$, $|f(x(t), u(t))|$ không vượt quá giá trị lớn nhất của $|f|$ trên tập compact $x(I) \times \overline{B}(0, r)$. Vậy hàm này khả tích trên $I$.

::: definition def:fbck-solution (Nghiệm Carathéodory) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $u$ là một điều khiển chấp nhận được trên $J$, cho $t_0 \in J$ và $x^0 \in X$, và cho $I \subseteq J$ là một khoảng với $t_0 \in I$. Một **nghiệm Carathéodory** trên $I$ với $x(t_0) = x^0$ là một hàm $x : I \to X$ với $x(t_0) = x^0$, [[absolutely-continuous-function|liên tục tuyệt đối]] trên mọi khoảng compact trong $I$ và thỏa $x'(t) = f(x(t), u(t))$ với hầu hết mọi $t \in I$.
:::

Để ngắn gọn, ta nói “nghiệm”. Theo @thm:ldiff-ftc, áp dụng cho từng tọa độ trên mỗi khoảng compact, một hàm liên tục $x : I \to X$ là một nghiệm với $x(t_0) = x^0$ khi và chỉ khi
$$ x(t) = x^0 + \int_{t_0}^t f(x(s), u(s)) \, ds \qquad \text{với mọi } t \in I . $$ {#eq:fbck-integral-form}
Phần 2 của @thm:ldiff-ftc cho một chiều. Với chiều kia, hàm dưới dấu tích phân khả tích, phần 1 cho đạo hàm hầu khắp nơi, và phần 2 cho tính liên tục tuyệt đối. Thay đổi $u$ trên một tập có độ đo không không làm thay đổi nghiệm nào.

## Sự tồn tại và tính duy nhất

::: theorem thm:fbck-caratheodory (Sự tồn tại và tính duy nhất với các điều khiển đo được) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $x' = f(x, u)$ là một hệ điều khiển, cho $u$ là một điều khiển chấp nhận được trên một khoảng $J$, và cho $t_0 \in J$ và $x^0 \in X$.

1. Hai nghiệm với $x(t_0) = x^0$ trùng nhau trên giao của các khoảng của chúng.
2. Có một nghiệm với $x(t_0) = x^0$ trên một khoảng $J_{\max} \subseteq J$ chứa khoảng của mọi nghiệm như vậy. Đó là nghiệm cực đại. Khoảng $J_{\max}$ mở tương đối trong $J$.
3. Cho $t^+ = \sup J_{\max}$ thuộc $J$ nhưng không thuộc $J_{\max}$. Khi đó nghiệm rời khỏi mọi tập compact $K \subseteq X$ và không quay trở lại: có một $s < t^+$ với $x(t) \notin K$ với mọi $t \in (s, t^+)$. Điều tương tự đúng tại đầu mút trái của $J_{\max}$.
:::

Vậy thời gian sống của một nghiệm chỉ có thể kết thúc trước khi điều khiển kết thúc, và khi đó là do nghiệm thoát ra. Các định lý của N4, Chương 3, có dữ liệu liên tục, nên ta chứng minh lại cả ba phần.

Chứng minh có bốn bước. Bước 1 chặn $f$ và hằng số Lipschitz của nó theo $x$ gần một tập compact, với $|u| \le r$. Bước 2 tìm một nghiệm gần mỗi điểm xuất phát bằng định lý điểm bất động Banach, trên một khoảng có độ dài chỉ phụ thuộc vào các cận này. Bước 3 chứng minh tính duy nhất. Bước 4 ghép các nghiệm lại, và dùng độ dài của Bước 2 tại cuối thời gian sống.

::: proof
*Bước 1.* Cho $[a, b] \subseteq J$ compact, cho $r \ge \operatorname{ess\,sup}_{[a, b]} |u|$, và cho $K \subseteq X$ compact. Nếu $X = \mathbb{R}^n$, lấy $\rho = 1$. Nếu không, khoảng cách tới $\mathbb{R}^n \setminus X$ liên tục và dương trên $K$. Vậy có một $\rho > 0$ với $K_\rho = \{ y : \operatorname{dist}(y, K) \le \rho \} \subseteq X$. Tập $K_\rho$ đóng và bị chặn, nên nó compact. Đặt
$$ \begin{aligned} M &= 1 + \max \{ |f(y, v)| : y \in K_\rho , \ |v| \le r \} , \\ L &= 1 + \max \{ \lVert D_x f(y, v) \rVert : y \in K_\rho , \ |v| \le r \} . \end{aligned} $$
Cho $\xi \in K$, $y, z \in \overline{B}(\xi, \rho)$ và $|v| \le r$. Hình cầu lồi $\overline{B}(\xi, \rho)$ nằm trong $K_\rho$, nên @thm:bder-mean-value cho $y \mapsto f(y, v)$ cho
$$ |f(y, v) - f(z, v)| \le L |y - z| . $$ {#eq:fbck-lipschitz}

*Bước 2.* Cho $h = \min(\rho / M, 1 / (2L))$, cho $\xi \in K$ và $s \in [a, b]$, và đặt $I = [s - h, s + h] \cap [a, b]$. Tập $\mathcal{Y}$ các hàm liên tục $y : I \to \overline{B}(\xi, \rho)$ đóng trong không gian Banach $C(I; \mathbb{R}^n)$ với chuẩn max, nên nó đầy đủ. Với $y \in \mathcal{Y}$, đặt
$$ (\Gamma y)(t) = \xi + \int_s^t f(y(\sigma), u(\sigma)) \, d\sigma \qquad (t \in I) . $$
Hàm dưới dấu tích phân đo được và bị chặn bởi $M$ hầu khắp nơi. Vậy $\Gamma y$ liên tục với $|\Gamma y(t) - \xi| \le M h \le \rho$, và $\Gamma$ biến $\mathcal{Y}$ vào chính nó. Theo @eq:fbck-lipschitz với $v = u(\sigma)$, $\lVert \Gamma y - \Gamma z \rVert \le L h \lVert y - z \rVert \le \frac12 \lVert y - z \rVert$. Theo @thm:cmap-banach, $\Gamma$ có một điểm bất động, và theo @eq:fbck-integral-form điểm bất động đó là một nghiệm trên $I$ với $y(s) = \xi$.

*Bước 3.* Cho $x$ và $y$ là các nghiệm với $x(t_0) = y(t_0) = x^0$ trên các khoảng $I_1$ và $I_2$, và cho $I = I_1 \cap I_2$. Cho $t^*$ là cận trên đúng của các $t \in I$ với $t \ge t_0$ và $x = y$ trên $[t_0, t]$. Giả sử $t^* < \sup I$. Khi đó $t^* \in I$, và $x(t^*) = y(t^*)$ do tính liên tục. Lấy $b \in I$ với $b > t^*$, và áp dụng Bước 1 trên $[t^*, b]$ với $K = \{ x(t^*) \}$. Do tính liên tục, có một $\eta \in (0, b - t^*]$ với $L \eta < 1$ sao cho $x(t), y(t) \in \overline{B}(x(t^*), \rho)$ với $t \in [t^*, t^* + \eta]$. Cho $w$ là giá trị lớn nhất của $|x - y|$ trên khoảng này. Theo @eq:fbck-integral-form từ $t^*$ và theo @eq:fbck-lipschitz, $|x(t) - y(t)| \le \int_{t^*}^t L |x - y| \le L \eta w$. Vậy $w \le L \eta w$ và $w = 0$, trái với cách chọn $t^*$. Do đó $x = y$ trên $I \cap [t_0, \infty)$, và cùng lập luận đó áp dụng được ở bên trái $t_0$.

*Bước 4.* Cho $J_{\max}$ là hợp các khoảng của mọi nghiệm với $x(t_0) = x^0$. Theo Bước 3, các nghiệm đó xác định một hàm $x$ trên $J_{\max}$. Mỗi $[c, d] \subseteq J_{\max}$ nằm trong hợp của hai khoảng như vậy, và cả hai khoảng đều chứa $t_0$. Vậy $x$ liên tục tuyệt đối trên $[c, d]$, và $x$ là một nghiệm. Bước 2 với $K = \{ x^0 \}$ và $s = t_0$ cho một nghiệm trên một lân cận của $t_0$ trong $J$. Cho $t^+ = \sup J_{\max}$ thuộc $J_{\max}$ với $t^+ < \sup J$. Bước 2 với $s = t^+$ và $\xi = x(t^+)$ cho một nghiệm $y$ trên một khoảng $[t^+, t^+ + h']$ nào đó. Khi đó $x$ nối tiếp bởi $y$ thỏa @eq:fbck-integral-form trên một khoảng lớn hơn, điều này không thể xảy ra. Đầu mút trái cũng vậy. Điều này chứng minh phần 1 và phần 2.

Với phần 3, cho $K \subseteq X$ compact, và giả sử có các $t_k \in J_{\max}$ với $t_k \to t^+$ và $x(t_k) \in K$. Áp dụng Bước 1 trên $[t_0, t^+]$ với tập $K$ này, và lấy $k$ với $t_k > t^+ - h$. Bước 2 với $s = t_k$ và $\xi = x(t_k)$ cho một nghiệm $y$ trên một khoảng chứa $[t_k, t^+]$. Theo Bước 3 từ thời điểm đầu $t_k$, $y = x$ trên $[t_k, t^+)$. Vậy $x$ thác triển được lên $J_{\max} \cup \{ t^+ \}$, trái với $t^+ \notin J_{\max}$.
:::

::: corollary cor:fbck-linear-growth (Tăng trưởng tuyến tính) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $X = \mathbb{R}^n$, và với mỗi $r > 0$ giả sử có một $c_r$ với $|f(x, v)| \le c_r (1 + |x|)$ với mọi $x$ và mọi $|v| \le r$. Khi đó với mọi điều khiển chấp nhận được trên $J$ và mọi điểm xuất phát, nghiệm cực đại sống trên toàn bộ $J$.
:::

::: proof
Cho $t^+ = \sup J_{\max}$ thuộc $J$ nhưng không thuộc $J_{\max}$, và cho $|u| \le r$ hầu khắp nơi trên $[t_0, t^+]$. Với $t \in [t_0, t^+)$, @eq:fbck-integral-form cho $1 + |x(t)| \le 1 + |x^0| + \int_{t_0}^t c_r (1 + |x|)$. Cận của @thm:dep-gronwall với các hằng số $\alpha = 1 + |x^0|$ và $\beta = c_r$ cho $1 + |x(t)| \le \alpha e^{c_r (t - t_0)}$. Vậy $x$ ở lại trong một hình cầu compact gần $t^+$, trái với phần 3 của @thm:fbck-caratheodory. Đầu mút trái cũng vậy.
:::

## Phương trình tuyến tính với hệ số khả tích

Phương trình tuyến tính trở lại trong mọi chương, với các hệ số chỉ khả tích. Định lý trên không bao gồm chúng, vì $A(t)$ không nhất thiết bị chặn.

::: proposition prop:fbck-linear (Phương trình tuyến tính với dữ liệu khả tích) {lean="none: chưa có kế hoạch gắn với Lean"}
Cho $J$ là một khoảng, và cho $A : J \to \mathbb{R}^{n \times n}$ và $b : J \to \mathbb{R}^n$ khả tích trên mọi khoảng compact trong $J$.

1. Với mọi $t_0 \in J$ và $x^0 \in \mathbb{R}^n$, phương trình $x' = A(t) x + b(t)$ có đúng một nghiệm trên $J$ với $x(t_0) = x^0$, theo nghĩa của @def:fbck-solution.
2. Với $s \in J$, cho $\Phi(\cdot, s)$ là nghiệm của $\partial_t \Phi(t, s) = A(t) \Phi(t, s)$ với $\Phi(s, s) = I$, từng cột một. [[principal-matrix-solution|Ma trận nghiệm chính]] này liên tục trên $J \times J$, và với mọi $t, s, r \in J$
$$ \Phi(t, s) \Phi(s, r) = \Phi(t, r) , \qquad \Phi(t, s)^{-1} = \Phi(s, t) . $$
Với mọi $t \in J$, $\partial_s \Phi(t, s) = -\Phi(t, s) A(s)$ với hầu hết mọi $s \in J$.
3. Nghiệm của phần 1 được cho bởi công thức [[variation-of-constants|biến thiên hằng số]]
$$ x(t) = \Phi(t, t_0) x^0 + \int_{t_0}^t \Phi(t, s) b(s) \, ds . $$ {#eq:fbck-variation}
:::

::: proof
*Phần 1.* Cho $[c, d] \subseteq J$ chứa $t_0$. Hàm $\alpha = \lVert A \rVert$ khả tích trên $[c, d]$, và $t \mapsto \int_c^t \alpha$ liên tục đều. Vậy có các điểm $c = \tau_0 < \tau_1 < \dots < \tau_N = d$ với $\int_{\tau_{i-1}}^{\tau_i} \alpha \le \frac12$. Trên một đoạn $P = [\tau_{i-1}, \tau_i]$, với $\sigma \in P$ và $\xi \in \mathbb{R}^n$, ánh xạ $(\Gamma y)(t) = \xi + \int_\sigma^t (A y + b)$ trên $C(P; \mathbb{R}^n)$ thỏa $\lVert \Gamma y - \Gamma z \rVert \le \frac12 \lVert y - z \rVert$. Như với @eq:fbck-integral-form, các điểm bất động của nó là các nghiệm trên $P$ với $y(\sigma) = \xi$, và theo @thm:cmap-banach có đúng một điểm như vậy. Bắt đầu trên đoạn chứa $t_0$, với $\sigma = t_0$, rồi đi từ đoạn này sang đoạn kia theo cả hai chiều, với $\sigma$ là đầu mút chung. Cách này cho đúng một nghiệm trên $[c, d]$, và các nghiệm này trùng nhau trên các phần chung.

*Phần 2.* Cố định $s, r \in J$. Cả $t \mapsto \Phi(t, s) \Phi(s, r)$ lẫn $t \mapsto \Phi(t, r)$ đều là nghiệm của $Y' = A(t) Y$ và bằng $\Phi(s, r)$ tại $t = s$. Theo phần 1 chúng bằng nhau, và $r = t$ cho $\Phi(t, s) \Phi(s, t) = I$. Cố định $t_0$ và đặt $\Psi(t) = \Phi(t, t_0)$, nên $\Phi(t, s) = \Psi(t) \Psi(s)^{-1}$. Theo quy tắc Cramer, $\Psi^{-1}$ liên tục, nên $\Phi$ liên tục. Trên một khoảng compact, cho $C$ là giá trị lớn nhất của $\lVert \Psi^{-1} \rVert$. Đồng nhất thức
$$ \Psi(s')^{-1} - \Psi(s)^{-1} = -\Psi(s')^{-1} ( \Psi(s') - \Psi(s) ) \Psi(s)^{-1} $$ {#eq:fbck-inverse-difference}
cho $\lVert \Psi(s')^{-1} - \Psi(s)^{-1} \rVert \le C^2 \lVert \Psi(s') - \Psi(s) \rVert$, nên $\Psi^{-1}$ liên tục tuyệt đối. Tại mỗi $s$ với $\Psi'(s) = A(s) \Psi(s)$, chia @eq:fbck-inverse-difference cho $s' - s$ ta được $(\Psi^{-1})'(s) = -\Psi(s)^{-1} A(s)$. Nhân bên trái với $\Psi(t)$.

*Phần 3.* Đặt $c(t) = x^0 + \int_{t_0}^t \Psi(s)^{-1} b(s) \, ds$. Hàm này liên tục tuyệt đối với $c' = \Psi^{-1} b$ hầu khắp nơi. Tích của các hàm liên tục tuyệt đối trên một khoảng compact là liên tục tuyệt đối, nên $x = \Psi c$ cũng vậy, và $x' = \Psi' c + \Psi c' = A x + b$ hầu khắp nơi, với $x(t_0) = x^0$. Vậy $x$ là nghiệm của phần 1, và $\Psi(t) \Psi(s)^{-1} = \Phi(t, s)$ biến $x = \Psi c$ thành @eq:fbck-variation.
:::

Nếu thời gian có mặt trong $f$ thì nó trở thành một tọa độ. Với $x' = f(t, x, u)$, thêm trạng thái $x_{n+1}$ với $x_{n+1}' = 1$ và $x_{n+1}(t_0) = t_0$. Vế phải mới $(f(x_{n+1}, x, u), 1)$ thỏa @def:fbck-control-system khi $f$ và các đạo hàm của $f$ theo $t$ và theo $x$ liên tục.

## Ví dụ

Cho $f(x, u) = u x$ trên $X = \mathbb{R}$, với $u = 1$ trên $[0, 1)$, $u = -1$ trên $[1, 2]$ và $x(0) = 1$. Theo @prop:fbck-linear với $\Phi(t, s) = e^{\int_s^t u}$, nghiệm là $x(t) = e^t$ trên $[0, 1]$ và $x(t) = e^{2 - t}$ trên $[1, 2]$. Nghiệm này không có đạo hàm tại $t = 1$. Vì $|u x| \le r (1 + |x|)$ với $|u| \le r$, theo @cor:fbck-linear-growth mỗi nghiệm sống lâu bằng điều khiển của nó.

Phương trình $x' = x^2 + u$ với $u = 0$ trên $J = [0, 2]$ và $x(0) = 1$ có nghiệm $x(t) = 1/(1 - t)$. Ở đây $J_{\max} = [0, 1)$ và $t^+ = 1 \in J$, và nghiệm rời khỏi mọi tập compact và không quay trở lại.

Khi không có đạo hàm liên tục theo $x$, tính duy nhất không còn đúng. Trường $f(x, u) = 2 \sqrt{|x|}$ liên tục, và $x(0) = 0$ có các nghiệm $x = 0$ và $x(t) = t^2$ trên $[0, \infty)$. Trong Bước 1, không có hằng số Lipschitz $L$ nào tồn tại gần $0$.

::: check chk:fbck-systems
1. Giải $x' = -x + u$ với $x(0) = 0$, $u = 1$ trên $[0, 1)$ và $u = 0$ trên $[1, \infty)$. Tại thời điểm nào $x$ không có đạo hàm?
2. Hàm $f(x, u) = x u^2$ có thỏa giả thiết của @cor:fbck-linear-growth không?
3. Nghiệm của $x' = 1 + x^2 + u$ với $u = 0$ và $x(0) = 0$ là $\tan t$. Tìm $J_{\max}$ với $J = [0, 2]$.
:::
