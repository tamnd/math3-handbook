---
title: "Tính làm trơn và chiều của thời gian"
source: content/N9-partial-differential-equations/05-heat-equation/08-pht-smoothing.md
source_hash: "b4d45711"
translator: agent
reviewed_by: ""
---

## Các nghiệm đều trơn

Theo @thm:pht-cauchy, nghiệm $K_t * g$ trơn khi $t > 0$, ngay cả khi $g$ có bước nhảy. Còn hơn thế: mọi nghiệm trong một miền nhỏ của không gian và thời gian đều trơn, bất kể điều gì xảy ra bên ngoài.

::: definition def:pht-smoothing (Hiệu ứng làm trơn) {lean="none: an informal name for the smoothness of solutions for t > 0, not a definition to state"}
Một phương trình tiến hóa có **hiệu ứng làm trơn** nếu các nghiệm của nó có đạo hàm mọi cấp tại mỗi thời điểm $t > 0$. Điều này đúng kể cả khi dữ kiện của chúng tại $t = 0$ không trơn.
:::

Phương trình vận chuyển không có hiệu ứng như vậy: nó di chuyển một điểm gãy và giữ lại điểm gãy đó.

::: proposition prop:pht-interior (Tính trơn bên trong) {lean="none: Mathlib has no interior regularity for the heat equation with a cutoff and a heat kernel representation"}
Cho $U \subset \mathbb{R}^n$ mở, và cho $u$ có các đạo hàm liên tục $u_t$, $u_{x_i}$, $u_{x_i x_j}$ trên $U \times (0, T]$ với $u_t = \Delta u$ ở đó.

1. Hàm $u$ có các đạo hàm riêng liên tục mọi cấp trên $U \times (0, T]$.
2. Với mỗi $t \in (0, T]$, hàm $x \mapsto u(x, t)$ giải tích trên $U$: gần mỗi điểm, nó bằng tổng chuỗi Taylor của nó.
:::

::: proof
Kế hoạch như sau. Bước 1 nhân $u$ với một hàm cắt và viết tích dưới dạng một tích phân của nhân nhiệt. Bước 2 nhận thấy rằng điểm kỳ dị của nhân không bao giờ gặp phải, nên ta được lấy đạo hàm. Bước 3 cho $x$ trở thành phức và dùng các ước lượng Cauchy.

Bước 1. Cố định $(x_0, t_0)$ với $x_0 \in U$ và $0 < t_0 \le T$. Chọn $r > 0$ sao cho hình cầu đóng $|x - x_0| \le 3r$ nằm trong $U$, và đặt $t_1 = \frac{t_0}{4}$, $t_2 = \frac{t_0}{2}$. Lấy các hàm trơn $\eta(y)$, bằng $1$ khi $|y - x_0| \le 2r$ và bằng $0$ khi $|y - x_0| \ge 3r$, và $\theta(s)$, bằng $0$ khi $s \le t_1$ và bằng $1$ khi $s \ge t_2$. Các hàm này tồn tại. Cho $\varphi$ là một hàm làm trơn (@def:lsp-mollifier). Với $\eta$, lấy $\mathbf{1}_A * \varphi_{r/2}$, trong đó $A$ là hình cầu $|y - x_0| \le \frac52 r$. Với $\theta$, lấy $\mathbf{1}_I * \varphi_{t_0/8}$ trong một chiều, trong đó $I = [\frac38 t_0, 2T]$, và dùng nó khi $s \le T$. Cả hai đều trơn theo đoạn văn sau @prop:lsp-mollify. Đặt $\zeta(y, s) = \eta(y) \theta(s)$ và $v = \zeta u$, với $v = 0$ tại nơi $\zeta = 0$. Khi đó
$$ v_s - \Delta v = \zeta_s u - 2 \nabla\zeta \cdot \nabla u - u \Delta\zeta = F(y, s) , $$ {#eq:pht-cutoff}
vì $u_s = \Delta u$. Hàm $F$ liên tục trên $\mathbb{R}^n \times [0, T]$ và bằng $0$ bên ngoài một tập con compact của $U \times (0, T]$, nên nó bị chặn. Nó cũng bằng $0$ tại nơi $\zeta$ là hằng số, nói riêng khi $|y - x_0| < 2r$ và $s > t_2$.

Cố định $x$ và $0 < t \le T$, và với $0 \le s < t$ đặt $G(s) = \int K_{t-s}(x - y) v(y, s) \, dy$. Tích phân lấy trên hình cầu $|y - x_0| \le 3r$, và hàm dưới dấu tích phân có đạo hàm liên tục theo $s$. Vậy theo @thm:mct-parameter-derivative
$$ G'(s) = \int_{\mathbb{R}^n} \big( -\Delta K_{t-s}(x - y) \, v + K_{t-s}(x - y) \, v_s \big) \, dy = \int_{\mathbb{R}^n} K_{t-s}(x - y) F(y, s) \, dy . $$
Ở bước cuối, ta chuyển toán tử Laplace sang $v$ bằng hai lần tích phân từng phần, không có số hạng biên vì $v = 0$ gần mép hình cầu. Ta có $G(0) = 0$. Khi $s \to t$, chặn @eq:pht-near-far cho hàm bị chặn, liên tục đều $v$ cho $G(s) \to v(x, t)$. Hàm $G'$ bị chặn bởi $\sup |F|$. Vậy
$$ v(x, t) = \int_0^t \int_{\mathbb{R}^n} K_{t-s}(x - y) F(y, s) \, dy \, ds . $$ {#eq:pht-representation}

Bước 2. Đặt $K(z, \tau) = K_\tau(z)$ khi $\tau > 0$ và $K(z, \tau) = 0$ khi $\tau \le 0$. Hàm này trơn trên $\mathbb{R}^n \times \mathbb{R}$ bỏ đi gốc tọa độ. Chỉ các điểm $(z, 0)$ với $z \ne 0$ là cần lý giải. Gần một điểm như vậy, mỗi đạo hàm khi $\tau > 0$ là một tổng hữu hạn các số hạng $q(z) \tau^{-l} e^{-|z|^2/(4\tau)}$ với các đa thức $q$ và các số mũ $l$. Các số hạng này dần tới $0$ khi $\tau \to 0$ (@lem:tay-exp-small).

Bây giờ cho $|x - x_0| < r$ và $\frac34 t_0 < t \le T$. Nếu $F(y, s) \ne 0$ thì $|y - x_0| \ge 2r$ hoặc $s \le t_2$. Vậy
$$ |x - y| \ge r \qquad \text{hoặc} \qquad t - s \ge \tfrac14 t_0 . $$ {#eq:pht-gap}
Điểm $(x - y, t - s)$ nằm trong một tập compact không chứa gốc tọa độ. Ở đó mọi đạo hàm của $K$ đều bị chặn. Vậy ta được lấy đạo hàm $v(x, t) = \int_0^T \int_{\mathbb{R}^n} K(x - y, t - s) F(y, s) \, dy \, ds$ dưới dấu tích phân bao nhiêu lần tùy ý, và các kết quả đều liên tục. Với các $(x, t)$ này ta có $v = u$. Điều này chứng minh phần 1.

Bước 3. Cho $t = t_0$, và thay $x$ bằng một điểm $z = x + ix' \in \mathbb{C}^n$ với $|x - x_0| < r$ và $|x'| < \frac r2$. Trong nhân, ta thay $|x - y|^2$ bằng $\sum_j (z_j - y_j)^2$, có phần thực bằng $|x - y|^2 - |x'|^2$. Theo @eq:pht-gap, có hai trường hợp. Nếu $|x - y| \ge r$ thì phần thực ít nhất bằng $\frac34 r^2$, và với $\tau = t_0 - s$, nhân không vượt quá $(4\pi\tau)^{-n/2} e^{-3r^2/(16\tau)}$, đại lượng bị chặn khi $\tau > 0$. Nếu $\tau \ge \frac14 t_0$ thì nhân không vượt quá $(\pi t_0)^{-n/2} e^{r^2/(4t_0)}$. Vậy tích phân theo $(y, s)$ hội tụ với mọi $z$ này. Nó là một hàm bị chặn $V(z)$, chẳng hạn $|V| \le C$, liên tục theo $z$ và chỉnh hình theo từng $z_j$ (@prop:cif-integral-holomorphic). Với $z$ thực, nó bằng $u(z, t_0)$.

Cho $\rho > 0$ với $\rho\sqrt n < \frac r2$. Với $x$ thực và $|x - x_0| < \frac r2$, mọi $z$ với $|z_j - x_j| \le \rho$ đều được phép. Ước lượng Cauchy (@thm:cif-estimates), dùng lần lượt cho từng biến, cho
$$ |D^\alpha u(x, t_0)| \le C \, \alpha! \, \rho^{-|\alpha|} $$ {#eq:pht-analytic-bound}
với mỗi đa chỉ số $\alpha$. Theo công thức Taylor tại $x_0$ (@thm:taylor-higher-order-rn), phần dư tại $x_0 + h$ sau các số hạng cấp nhỏ hơn $m$ không vượt quá $C\rho^{-m} \sum_{|\alpha| = m} |h^\alpha| \le C\big( \frac{n|h|}{\rho} \big)^m$. Với $|h| < \frac\rho n$, đại lượng này dần tới $0$ khi $m \to \infty$. Đây là phần 2.
:::

Theo $t$, nghiệm trơn nhưng nói chung không giải tích. Trong ví dụ của Tychonoff, hàm $u(0, t) = \varphi(t)$ có chuỗi Taylor bằng $0$ tại $t = 0$, nhưng nó khác $0$ khi $t > 0$.

Với dữ kiện bị chặn, tích phân của $|\partial_{x_i} K_t|$ bằng $\frac{1}{\sqrt{\pi t}}$ (@eq:pht-kernel-gradient), nên nghiệm trong @thm:pht-cauchy thỏa mãn
$$ |u_{x_i}(x, t)| \le \frac{\sup |g|}{\sqrt{\pi t}} . $$ {#eq:pht-gradient}

## Thời gian không chạy ngược

Giả sử ta biết nhiệt độ $h$ tại thời điểm $T$ và hỏi về quá khứ. Ta cần một nghiệm trên $\mathbb{R}^n \times (0, T]$ với $u(\cdot, T) = h$. Theo phần 2 của @prop:pht-interior, $h$ phải giải tích. Vậy nếu $h$ có một điểm gãy, hoặc bằng $0$ trên một tập mở nhưng không đồng nhất bằng không, thì không có quá khứ nào. Điều này đúng trên mọi khoảng thời gian, dù ngắn đến đâu.

Nếu quá khứ tồn tại, một sai số nhỏ trong $h$ có thể gây ra một sai số khổng lồ trong quá khứ đó.

::: example ex:pht-backward (Một sai số ngược thời gian)
Tại thời điểm $t = \frac12$, nhiệt độ thực là $e^{-1/2} \cos x$. Một nhiệt kế chỉ $e^{-1/2} \cos x + 0.001 \cos 4x$. Cả hai hàm đều có quá khứ, vì $e^{-\omega^2 t} \cos \omega x$ là một nghiệm. Hàm thứ nhất đến từ $\cos x$ tại $t = 0$. Hàm thứ hai đến từ $\cos x + 0.001 \, e^{8} \cos 4x = \cos x + 2.98 \cos 4x$. Trong nửa đơn vị thời gian, đi ngược, sai số đã tăng theo thừa số $e^8 = 2981$. @fig:pht-backward cho thấy cả hai.
:::

::: figure fig:pht-backward {fig=n9-pht-backward width=0.95}
(a) Hai nhiệt độ $e^{-1/2} \cos x$ và $e^{-1/2} \cos x + 0.001 \cos 4x$ tại $t = \frac12$. Không thể phân biệt hai đường cong. (b) Các nhiệt độ tại $t = 0$ mà chúng xuất phát từ đó: $\cos x$ (nét mảnh) và $\cos x + 2.98 \cos 4x$ (nét đậm).
:::

Vậy bài toán ngược thời gian không đặt chỉnh trong bất kỳ chuẩn nào chỉ nhìn thấy một số hữu hạn đạo hàm. Khi đi tới, phương trình quên đi các sóng ngắn, và không ai có thể lấy lại chúng từ dữ kiện không chính xác. Phép đổi $t \to -t$ cho một phương trình khác, $u_t = -\Delta u$. Phương trình truyền nhiệt biết chiều của thời gian.

Trên một tập bị chặn với giá trị $0$ tại mép, quá khứ ít nhất là duy nhất khi nó tồn tại. Chương 8 chứng minh điều này bằng một năng lượng, như trong [@evans2010, Section 2.3].

::: check chk:pht-smoothing
1. Có nghiệm nào của $u_t = u_{xx}$ trên $\mathbb{R} \times (0, 1]$ với $u(x, 1) = |x|$ không? Còn với $u(x, 1) = x^2$ thì sao?
2. Trong chứng minh của @prop:pht-interior, tại sao $F(y, s) = 0$ khi $|y - x_0| < 2r$ và $s > t_2$?
3. Một sai số $\varepsilon \cos 10x$ xảy ra tại thời điểm $t = 0.1$. Tại $t = 0$, nó lớn đến mức nào?
:::
