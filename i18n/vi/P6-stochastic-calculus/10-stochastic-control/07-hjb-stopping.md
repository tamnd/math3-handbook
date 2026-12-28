---
title: "Dừng tối ưu"
source: content/P6-stochastic-calculus/10-stochastic-control/07-hjb-stopping.md
source_hash: "8d2b207d"
translator: agent
reviewed_by: ""
---

Trong một bài toán dừng, điều khiển duy nhất là việc chọn một thời điểm. Người giữ một quyền chọn bán kiểu Mỹ có thể bán một cổ phiếu với giá $K$ tại một thời điểm bất kỳ do mình chọn. Nếu bán khi giá là $x < K$, người đó được lợi $K - x$. Nên bán khi nào?

Cho $I \subseteq \mathbb{R}$ là một khoảng mở, và cho $b$ và $\sigma$ thỏa mãn @eq:ssde-lipschitz trên $\mathbb{R}$. Với $x \in I$, gọi $X = X^x$ là nghiệm của $dX = b(X) \, dt + \sigma(X) \, dB$ thỏa mãn $X_0 = x$ (@thm:ssde-existence), và giả sử mọi quỹ đạo của $X$ ở lại trong $I$. Toán tử sinh là $\mathcal{L} \varphi = b \varphi' + \frac12 \sigma^2 \varphi''$. Cho $r > 0$ là một suất chiết khấu.

::: definition def:hjb-optimal-stopping (Dừng tối ưu)
Cho $g : I \to \mathbb{R}$ là một hàm liên tục và bị chặn, gọi là phần thưởng. Với một thời điểm dừng $\tau$ có giá trị trong $[0, \infty]$, phần thưởng khi dừng tại $\tau$ là $\mathbb{E} \big[ e^{-r \tau} g(X^x_\tau) \mathbf{1}_{\tau < \infty} \big]$. Bài toán **dừng tối ưu** là tìm
$$ V(x) = \sup_{\tau} \mathbb{E} \big[ e^{-r \tau} g(X^x_\tau) \mathbf{1}_{\tau < \infty} \big] , $$ {#eq:hjb-stopping-value}
trong đó cận trên đúng lấy trên mọi thời điểm dừng, và tìm một thời điểm dừng đạt cận đó.
:::

Trên $\{\tau = \infty\}$, người giữ không bao giờ dừng và không được gì. Dừng ngay lập tức cho $V \ge g$. Chờ một khoảng thời gian ngắn $h$ cho $V \ge \mathbb{E} [e^{-r h} V(X_h)]$, theo một nguyên lý quy hoạch động; với $V$ trơn, điều này có nghĩa là $\mathcal{L} V - r V \le 0$, với dấu bằng ở nơi mà việc chờ là tối ưu. Định lý kiểm chứng dưới đây không dùng lập luận trực giác này.

::: definition def:hjb-variational-inequality (Bất đẳng thức biến phân)
Cho $c_1 < \dots < c_k$ là các điểm của $I$. Một hàm $w : I \to \mathbb{R}$ được gọi là *thuộc $C^2$ từng khúc với các điểm gãy $c_i$* nếu $w \in C^1(I)$ và hạn chế của $w$ lên bao đóng trong $I$ của mỗi khoảng của $I \setminus \{c_1, \dots, c_k\}$ thuộc $C^2$ cho đến tận các đầu mút. Một hàm $w$ như vậy là nghiệm của *bất đẳng thức biến phân* của bài toán nếu
$$ w \ge g \text{ trên } I , \qquad \mathcal{L} w - r w \le 0 \text{ trên } I \setminus \{c_i\} , \qquad (\mathcal{L} w - r w)(w - g) = 0 \text{ trên } I \setminus \{c_i\} . $$ {#eq:hjb-variational}
:::

Tập các điểm mà $w > g$ là miền tiếp tục, và phần bù của nó là miền dừng. Nói chung, một nghiệm không thuộc $C^2$ tại biên giữa hai miền, nên trước hết ta mở rộng công thức Itô cho các hàm có điểm gãy.

::: lemma lem:hjb-ito-c1 (Công thức Itô khi có điểm gãy)
Cho $x \in I$, và cho $X = x + \int_0^\cdot \beta_s \, ds + \int_0^\cdot \varsigma_s \, dB_s$, trong đó $\beta$ và $\varsigma$ đo được lũy tiến và bị chặn địa phương, là một semimartingale liên tục có các quỹ đạo ở lại trong $I$. Vậy $d\langle X \rangle_s = \varsigma_s^2 \, ds$.

1. Với mọi $c \in I$, hầu chắc chắn $\int_0^t \mathbf{1}_{X_s = c} \, \varsigma_s^2 \, ds = 0$ với mọi $t$.
2. Cho $w$ thuộc $C^2$ từng khúc với các điểm gãy $c_i$, và gán cho $w''(c_i)$ các giá trị bất kỳ. Khi đó, hầu chắc chắn, với mọi $t \ge 0$,
$$ w(X_t) = w(X_0) + \int_0^t w'(X_s) \, dX_s + \frac12 \int_0^t w''(X_s) \, \varsigma_s^2 \, ds . $$
:::

::: proof
(1) Với $\varepsilon > 0$ nhỏ, cho $h_\varepsilon$ là một hàm liên tục thỏa mãn $0 \le h_\varepsilon \le 1$, $h_\varepsilon = 1$ trên $[c - \varepsilon, c + \varepsilon]$ và $h_\varepsilon = 0$ ngoài $[c - 2 \varepsilon, c + 2 \varepsilon]$. Đặt $\psi_\varepsilon(x) = \int_c^x \int_c^y h_\varepsilon(z) \, dz \, dy$. Khi đó $\psi_\varepsilon \in C^2(\mathbb{R})$, $\lvert \psi_\varepsilon' \rvert \le 4 \varepsilon$ và $\lvert \psi_\varepsilon(x) \rvert \le 4 \varepsilon \lvert x - c \rvert$. Công thức Itô (@thm:itof-ito) cho
$$ \frac12 \int_0^t h_\varepsilon(X_s) \, \varsigma_s^2 \, ds = \psi_\varepsilon(X_t) - \psi_\varepsilon(x) - \int_0^t \psi_\varepsilon'(X_s) \, dX_s . $$
Khi $\varepsilon \to 0$, hai số hạng đầu ở vế phải dần tới $0$ với mọi quỹ đạo, và số hạng cuối dần tới $0$ theo xác suất nhờ @thm:itoi-dominated (với cận $\lvert \psi_\varepsilon' \rvert \le 1$), do đó hầu chắc chắn dọc theo một dãy con. Vế trái ít nhất bằng $\frac12 \int_0^t \mathbf{1}_{X_s = c} \varsigma_s^2 \, ds \ge 0$. Vậy tích phân này hầu chắc chắn bằng $0$ với mỗi $t$, và khi đó với mọi $t$, vì nó tăng theo $t$.

(2) Đặt $k = w''$ ngoài các điểm gãy; hàm này liên tục trên mỗi khúc đóng và có thể có bước nhảy tại các $c_i$. Cố định một điểm $x_0 \in I$. Với $\varepsilon > 0$ đủ nhỏ, sao cho các khoảng đóng có bán kính này quanh các điểm gãy rời nhau và nằm trong khoảng đang xét, gọi $k_\varepsilon$ là hàm liên tục trên $I$ bằng $k$ ngoài các khoảng $(c_i - \varepsilon, c_i + \varepsilon)$ và tuyến tính trên mỗi khoảng đó. Gọi $w_\varepsilon \in C^2(I)$ là nghiệm của $w_\varepsilon'' = k_\varepsilon$ thỏa mãn $w_\varepsilon(x_0) = w(x_0)$ và $w_\varepsilon'(x_0) = w'(x_0)$. Trên mỗi đoạn compact $[\alpha, \beta] \subset I$, các hàm $k_\varepsilon$ bị chặn đều và dần tới $k$ ngoài các điểm gãy. Vì $w'(x) = w'(x_0) + \int_{x_0}^x k$, ta có $w_\varepsilon' \to w'$ và $w_\varepsilon \to w$ đều trên $[\alpha, \beta]$. Công thức Itô (@thm:itof-ito, với $U = I$) đúng cho $w_\varepsilon$:
$$ w_\varepsilon(X_t) = w_\varepsilon(x) + \int_0^t w_\varepsilon'(X_s) \, dX_s + \frac12 \int_0^t k_\varepsilon(X_s) \, \varsigma_s^2 \, ds . $$
Lấy các đoạn compact $[\alpha_m, \beta_m] \subset I$ tăng tới $I$ và chứa $x$ ở bên trong, và gọi $\tau_m$ là thời điểm đầu tiên mà $X$ rời $(\alpha_m, \beta_m)$. Trên $[0, t]$, mỗi quỹ đạo ở lại trong một tập con compact của $I$, nên $\tau_m > t$ với $m$ lớn. Cố định $m$ và thay $t$ bằng $t \wedge \tau_m$. Vế trái dần tới $w(X_{t \wedge \tau_m})$. Tích phân ngẫu nhiên là $\int_0^t \mathbf{1}_{s \le \tau_m} w_\varepsilon'(X_s) \, dX_s$ (@prop:itoi-stopping (3)), có hàm dưới dấu tích phân bị chặn bởi $\sup_\varepsilon \max_{[\alpha_m, \beta_m]} \lvert w_\varepsilon' \rvert < \infty$, nên nó dần tới $\int_0^{t \wedge \tau_m} w'(X_s) \, dX_s$ theo xác suất nhờ @thm:itoi-dominated. Tích phân cuối dần tới $\frac12 \int_0^{t \wedge \tau_m} k(X_s) \varsigma_s^2 \, ds$ với hầu hết mọi quỹ đạo, theo hội tụ bị trội (@thm:mct-dominated), vì theo (1) các thời điểm mà $X_s$ là một điểm gãy có độ đo $0$ đối với $\varsigma_s^2 \, ds$. Cũng vì lý do đó, các giá trị $w''(c_i)$ không có ảnh hưởng gì. Cả hai vế liên tục theo $t$, nên đồng nhất thức tại $t \wedge \tau_m$ đúng đồng thời với mọi $t$, và cho $m \to \infty$ ta được khẳng định.
:::

::: theorem thm:hjb-stopping-verification (Kiểm chứng cho bài toán dừng tối ưu)
Cho $w$ bị chặn và thuộc $C^2$ từng khúc với các điểm gãy $c_i$, trong đó $\sigma(c_i) \ne 0$ với mọi $i$.

1. Nếu $w \ge g$ trên $I$ và $\mathcal{L} w - r w \le 0$ trên $I \setminus \{c_i\}$, thì $w \ge V$.
2. Nếu thêm vào đó $\mathcal{L} w - r w = 0$ trên $D \setminus \{c_i\}$, trong đó $D = \{x \in I : w(x) > g(x)\}$, thì $w = V$, và thời điểm thoát đầu tiên khỏi $D$, tức là $\tau_D = \inf\{t \ge 0 : X_t \notin D\}$, là tối ưu.
:::

::: proof
Cố định $x \in I$ và một thời điểm dừng $\tau$. Cho $\alpha_m \downarrow \inf I$ và $\beta_m \uparrow \sup I$ với $x \in (\alpha_m, \beta_m)$, và gọi $\tau_m$ là thời điểm đầu tiên mà $X$ rời $(\alpha_m, \beta_m)$, hoặc là $m$ nếu thời điểm đó muộn hơn. Trên mỗi đoạn $[0, t]$, một quỹ đạo ở lại trong một tập con compact của $I$, nên $\tau_m \to \infty$.

Theo @lem:hjb-ito-c1 (2) và quy tắc tích Itô (@thm:itof-product) với quá trình $e^{-r t}$ có biến phân hữu hạn, ta có
$$ e^{-r t} w(X_t) = w(x) + \int_0^t e^{-r s} (\mathcal{L} w - r w)(X_s) \, ds + \int_0^t e^{-r s} w'(X_s) \sigma(X_s) \, dB_s . $$ {#eq:hjb-stopping-ito}
Hàm dưới dấu tích phân của số hạng độ trôi được xác định, trừ tại các thời điểm mà $X_s = c_i$. Theo @lem:hjb-ito-c1 (1), tập các thời điểm này có độ đo $0$ đối với $\sigma(c_i)^2 \, ds$, và $\sigma(c_i) \ne 0$, nên nó có độ đo Lebesgue $0$. Cho đến $\tau_m$, hàm dưới dấu tích phân của tích phân ngẫu nhiên bị chặn, nên tích phân được dừng tại $\tau \wedge \tau_m$ có trung bình $0$ (@thm:itoi-integral, @prop:itoi-stopping (3)). Dưới các giả thiết của phần 1, ta có
$$ \mathbb{E} \big[ e^{-r (\tau \wedge \tau_m)} w(X_{\tau \wedge \tau_m}) \big] \le w(x) . $$
Cho $m \to \infty$. Trên $\{\tau < \infty\}$, biến bên trong dần tới $e^{-r \tau} w(X_\tau)$. Trên $\{\tau = \infty\}$, nó dần tới $0$, vì $w$ bị chặn và $r > 0$. Theo hội tụ bị trội, $\mathbb{E} [e^{-r \tau} w(X_\tau) \mathbf{1}_{\tau < \infty}] \le w(x)$, và $w \ge g$ cho $\mathbb{E} [e^{-r \tau} g(X_\tau) \mathbf{1}_{\tau < \infty}] \le w(x)$. Vậy $V \le w$.

Với phần 2, lấy $\tau = \tau_D$. Với $s < \tau_D$, trạng thái nằm trong $D$, nơi mà $\mathcal{L} w - r w = 0$ ngoài các điểm gãy, nên tích phân độ trôi trong @eq:hjb-stopping-ito triệt tiêu cho đến $\tau_D$, và bất đẳng thức trên trở thành đẳng thức. Qua giới hạn, $\mathbb{E} [e^{-r \tau_D} w(X_{\tau_D}) \mathbf{1}_{\tau_D < \infty}] = w(x)$. Tập $D$ mở, vì $w$ và $g$ liên tục, nên trên $\{\tau_D < \infty\}$ trạng thái $X_{\tau_D}$ không thuộc $D$, và $w(X_{\tau_D}) = g(X_{\tau_D})$. Vậy phần thưởng của $\tau_D$ là $w(x)$, và cùng với phần 1, $w(x) = V(x)$.
:::

Quyền chọn bán được viết trên giá $dX = r X \, dt + \sigma X \, dB$ của một cổ phiếu có mức sinh lời trung bình bằng lãi suất $r$, tức là giá dưới độ đo định giá của Chương 11. Ở đây $I = (0, \infty)$ và các quỹ đạo ở lại trong $I$ theo @prop:ssde-gbm. Phần thưởng là $g(x) = (K - x)^+$, một hàm liên tục và bị chặn trên $I$.

::: proposition prop:hjb-perpetual-put (Quyền chọn bán kiểu Mỹ vĩnh viễn)
Cho $r > 0$, $\sigma > 0$, $K > 0$, và đặt $\gamma = 2 r / \sigma^2$ và $x^* = \gamma K / (1 + \gamma)$. Giá trị của quyền chọn bán kiểu Mỹ vĩnh viễn là
$$ V(x) = \begin{cases} K - x , & 0 < x \le x^* , \\ (K - x^*) (x / x^*)^{-\gamma} , & x > x^* , \end{cases} $$ {#eq:hjb-put-value}
và việc bán tại thời điểm đầu tiên mà giá không quá $x^*$ là tối ưu.
:::

::: proof
Gọi $w$ là vế phải của @eq:hjb-put-value. Nó thuộc $C^2$ trên $(0, x^*]$ và trên $[x^*, \infty)$, và $0 \le w \le K$.

*Khớp trơn.* Cả hai khúc đều bằng $K - x^*$ tại $x^*$. Đạo hàm bên trái là $-1$, và đạo hàm bên phải là $-\gamma (K - x^*)/x^*$. Hai đạo hàm này bằng nhau khi và chỉ khi $\gamma (K - x^*) = x^*$, tức là khi $x^* = \gamma K/(1 + \gamma)$. Vậy $w \in C^1(0, \infty)$, và $w$ thuộc $C^2$ từng khúc với điểm gãy $x^*$, tại đó $\sigma x^* \ne 0$.

*Phương trình.* Với một lũy thừa $x^p$, $\mathcal{L} x^p - r x^p = (r p + \frac12 \sigma^2 p (p - 1) - r) x^p$. Thừa số này là $(p - 1)(\frac12 \sigma^2 p + r)$, và nó triệt tiêu tại $p = -\gamma$. Vậy $\mathcal{L} w - r w = 0$ trên $(x^*, \infty)$. Trên $(0, x^*)$, $\mathcal{L} w - r w = -r x - r (K - x) = -r K < 0$.

*Vật cản.* Trên $(0, x^*]$, $w(x) = K - x = g(x)$, vì $x \le x^* < K$. Trên $[x^*, \infty)$, đặt $h(x) = w(x) - (K - x)$. Khi đó $h(x^*) = 0$, $h'(x^*) = 0$ theo khớp trơn, và $h'' = w'' > 0$, nên $h > 0$ trên $(x^*, \infty)$. Ngoài ra $w > 0$ ở đó. Vậy $w \ge g$, với $D = \{w > g\} = (x^*, \infty)$.

@thm:hjb-stopping-verification cho $w = V$, và $\tau_D = \inf\{t : X_t \le x^*\}$ là tối ưu.
:::

Điều kiện $w$ thuộc $C^1$ tại biên của miền dừng là nguyên lý *khớp trơn*. Nó chọn ra mức $x^*$ trong tất cả các mức mà công thức có nghĩa; @exr:hjb-put-convex chứng minh rằng mọi mức khác đều cho giá trị nhỏ hơn. @fig:hjb-put vẽ hàm giá trị.

::: example ex:hjb-put (Một quyền chọn bán có mức 71.43)
Cho $r = 0.05$, $\sigma = 0.2$ và $K = 100$. Khi đó $\gamma = 0.1/0.04 = 2.5$ và $x^* = 250/3.5 = 71.43$. Với giá $x = 100$, @eq:hjb-put-value cho $V(100) = (100 - 71.43)(100/71.43)^{-2.5} = 28.571 \cdot 1.4^{-2.5} = 12.32$. Người giữ quyền chọn chờ cho đến khi giá giảm xuống $71.43$ rồi mới bán. Các hàm `PutBoundary` và `PutValue` của `examples/P6/control` trả về $71.4286$ và $12.3200$.
:::

::: figure fig:hjb-put {fig=p6-hjb-put width=0.75}
Quyền chọn bán kiểu Mỹ vĩnh viễn với $r = 0.05$, $\sigma = 0.2$, $K = 100$. Hình vẽ hàm giá trị $V$ (nét đậm) và khoản chi trả $(K - x)^+$ (nét mảnh) theo giá $x$. Hai đồ thị gặp nhau tại mức $x^* = 71.43$ (đường nét đứt) với cùng một độ dốc $-1$. Bên trên $x^*$, giá trị lớn hơn khoản chi trả, và người giữ quyền chọn nên chờ.
:::

Với một mức $\ell \le x$, thời điểm đầu tiên $\tau_\ell$ mà giá chạm $\ell$ thỏa mãn $\mathbb{E} \, e^{-r \tau_\ell} = (x/\ell)^{-\gamma}$, nên việc dừng tại $\tau_\ell$ cho $(K - \ell)(x/\ell)^{-\gamma}$ (@exr:hjb-put-convex). Hàm `PutStopSim` của `examples/P6/control` ước lượng khoản chi trả này bằng mô phỏng cho đến một thời hạn hữu hạn, và @exr:hjb-compute so sánh hai kết quả.

::: check chk:hjb-stopping
1. Tìm $x^*$ và $V(x^*)$ với $r = 0.08$, $\sigma = 0.4$ và $K = 1$.
2. Trong @thm:hjb-stopping-verification, chứng minh dùng các giả thiết $r > 0$ và $w$ bị chặn ở chỗ nào?
:::
