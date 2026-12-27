---
title: Định lý của Cameron và Martin
source: content/P6-stochastic-calculus/07-girsanov/05-girs-cameron-martin.md
source_hash: "7fbf169c"
translator: agent
reviewed_by: ""
---

Một độ trôi tất định là một phép tịnh tiến cả quỹ đạo. Nếu $B$ là một chuyển động Brown trên $[0, 1]$ và $h$ là một hàm cố định, khi nào phân phối của $B + h$ và của $B$ tương đương? Câu trả lời chỉ phụ thuộc vào $h$. Trong mục này $\mathbb{W}$ là độ đo Wiener trên $C[0, 1]$, tức phân phối của $(B_t)_{t \le 1}$, và $\mathbb{W}_h$ là phân phối của $B + h$.

::: definition def:girs-cameron-martin-space (Không gian Cameron-Martin)
Không gian Cameron-Martin $H$ là tập các hàm liên tục tuyệt đối $h \colon [0, 1] \to \mathbb{R}$ với $h(0) = 0$ và $h' \in L^2[0, 1]$, có chuẩn $\lVert h \rVert_H = (\int_0^1 h'(s)^2 \, ds)^{1/2}$.
:::

Đây là **không gian Cameron-Martin**. Ánh xạ $h \mapsto h'$ là một phép đẳng cự lên $L^2[0, 1]$, nên $H$ là một không gian Hilbert. Mọi $h \in H$ đều liên tục Hölder với số mũ $\frac12$, vì $\lvert h(t) - h(s) \rvert \le \lVert h \rVert_H \lvert t - s \rvert^{1/2}$ theo bất đẳng thức Cauchy-Schwarz. Một quỹ đạo Brown không có biến phân hữu hạn, nên $\mathbb{W}(H) = 0$: các hướng mà ta có thể tịnh tiến $\mathbb{W}$ lập thành một tập mà $\mathbb{W}$ không nhìn thấy.

Với $h \in H$, đặt $I_h = \int_0^1 h'(s) \, dB_s$, một tích phân Wiener, có phân phối chuẩn với trung bình $0$ và phương sai $\lVert h \rVert_H^2$ theo @prop:itoi-wiener-gaussian. Đây là một hàm của quỹ đạo: chọn các hàm bậc thang $g_k \to h'$ trong $L^2[0, 1]$ (@thm:lsp-dense), sao cho mỗi $\int g_k \, dB$ là một tổng hữu hạn các số gia của quỹ đạo. Theo phép đẳng cự, chúng dần tới $I_h$ trong $L^2$, và một dãy con hội tụ hầu chắc chắn (@prop:lsp-riesz-subsequence). Lấy giới hạn trên dọc theo dãy con này ở nơi nó hữu hạn, và lấy $0$ ở nơi khác, ta được một hàm Borel $I_h(x)$ của $x \in C[0, 1]$ với $I_h(B) = \int_0^1 h' \, dB$ hầu chắc chắn.

::: theorem thm:girs-cameron-martin (Định lý Cameron-Martin)
Với $h \in H$, hai phân phối $\mathbb{W}_h$ và $\mathbb{W}$ tương đương, và
$$ \frac{d\mathbb{W}_h}{d\mathbb{W}}(x) = \exp\Big( I_h(x) - \frac12 \int_0^1 h'(s)^2 \, ds \Big) . $$ {#eq:girs-cameron-martin}
:::

::: proof
Đặt $L = \int h' \, dB$ trên $[0, 1]$. Móc $\langle L \rangle_1 = \lVert h \rVert_H^2$ của nó là một hằng số, nên điều kiện Novikov (@thm:girs-novikov) đúng, và $\mathbb{Q} = \mathcal{E}(L)_1 \cdot \mathbb{P}$ là một xác suất với $\mathcal{E}(L)_1 = \exp(I_h(B) - \frac12 \lVert h \rVert_H^2)$. Theo @cor:girs-brownian với $\theta = h'$, quá trình $W_t = B_t - \int_0^t h'(s) \, ds = B_t - h(t)$ là một chuyển động Brown trên $[0, 1]$ dưới $\mathbb{Q}$, trong đó đẳng thức thứ hai đúng do tính liên tục tuyệt đối. Vậy $B = W + h$ có phân phối $\mathbb{W}_h$ dưới $\mathbb{Q}$, và với mỗi tập Borel $A \subseteq C[0, 1]$,
$$ \mathbb{W}_h(A) = \mathbb{Q}(B \in A) = \mathbb{E}\big[ \mathbf{1}_A(B) \, \mathcal{E}(L)_1 \big] = \int_A \exp\Big( I_h(x) - \frac12 \lVert h \rVert_H^2 \Big) \, \mathbb{W}(dx) . $$
Mật độ này dương, nên hai phân phối tương đương.
:::

Đây là **định lý Cameron-Martin**. Với $h(t) = \theta t$, mật độ là $e^{\theta x(1) - \theta^2/2}$, trọng số của Mục 7.1. Với $h \notin H$, hai phân phối $\mathbb{W}_h$ và $\mathbb{W}$ kỳ dị lẫn nhau; phần này của định lý Cameron và Martin được phát biểu ở đây mà không chứng minh [@morters2010, Theorem 1.38]. @fig:girs-cameron-martin cho thấy một quỹ đạo, một hàm tịnh tiến $h \in H$ và quỹ đạo đã tịnh tiến.

::: figure fig:girs-cameron-martin {fig=p6-girs-cameron-martin width=0.95}
(a) Một quỹ đạo Brown $B$ trên $[0, 1]$ (màu xám), hàm $h(t) = \sin(\pi t)$ của $H$ (nét đứt) và quỹ đạo đã tịnh tiến $B + h$ (nét liền). (b) Mật độ @eq:girs-cameron-martin của phép tịnh tiến, $\exp(\pi \int_0^1 \cos(\pi s) \, dB_s - \pi^2/4)$, như một hàm của biến chuẩn $g = \int_0^1 \cos(\pi s) \, dB_s$, với $\lVert h \rVert_H^2 = \pi^2/2$.
:::

Định lý đưa việc tính một số phiếm hàm Gauss về việc giải một phương trình tuyến tính. Một độ trôi phụ thuộc vào quỹ đạo, $\theta = -B$, cho quá trình Ornstein-Uhlenbeck.

::: proposition prop:girs-quadratic-functional (Một phiếm hàm bậc hai)
Với một chuyển động Brown $B$ xuất phát từ $0$,
$$ \mathbb{E} \exp\Big( -\frac12 \int_0^1 B_s^2 \, ds \Big) = (\cosh 1)^{-1/2} = 0.8050 . $$ {#eq:girs-quadratic}
:::

::: proof
Đặt $L = -\int B \, dB$ trên $[0, 1]$, với $\langle L \rangle_1 = \int_0^1 B_s^2 \, ds$. Điều kiện Novikov đúng: áp dụng bất đẳng thức Jensen (@prop:lsp-jensen) với phân phối đều trên $[0, 1]$, ta được $\exp(\frac12 \int_0^1 B_s^2 \, ds) \le \int_0^1 e^{B_s^2/2} \, ds$, và $\mathbb{E} \, e^{B_s^2/2} = (1 - s)^{-1/2}$ với $s < 1$, nên theo định lý Fubini (@thm:fub-fubini) trung bình không vượt quá $\int_0^1 (1 - s)^{-1/2} \, ds = 2$.

Đặt $\mathbb{Q} = \mathcal{E}(L)_1 \cdot \mathbb{P}$. Theo @cor:girs-brownian với $\theta = -B$, quá trình $W_t = B_t + \int_0^{t \wedge 1} B_s \, ds$ là một chuyển động Brown dưới $\mathbb{Q}$. Trên $[0, 1]$, $B$ là nghiệm của $dB_t = -B_t \, dt + dW_t$ xuất phát từ $0$, nên theo @prop:ssde-ou, dưới $\mathbb{Q}$ biến $B_1$ có phân phối chuẩn với trung bình $0$ và phương sai $v = (1 - e^{-2})/2 = 0.4323$. Công thức Itô cho $\int_0^1 B_s \, dB_s = (B_1^2 - 1)/2$, nên
$$ \exp\Big( -\frac12 \int_0^1 B_s^2 \, ds \Big) = \mathcal{E}(L)_1 \, e^{(B_1^2 - 1)/2} . $$
Lấy trung bình, với $\mathbb{E} \, e^{Y^2/2} = (1 - v)^{-1/2}$ khi $Y \sim N(0, v)$, $v < 1$, ta được
$$ \mathbb{E} \exp\Big( -\frac12 \int_0^1 B_s^2 \, ds \Big) = \mathbb{E}_{\mathbb{Q}} \, e^{(B_1^2 - 1)/2} = e^{-1/2} \Big( \frac{1 + e^{-2}}{2} \Big)^{-1/2} = \Big( \frac{e + e^{-1}}{2} \Big)^{-1/2} = (\cosh 1)^{-1/2} . $$
:::

@fig:girs-ou-weight so sánh phân phối của $B_1$ dưới hai độ đo. Cùng phép tính đó với $\theta = -\sqrt{2 \lambda} \, B$ cho $\mathbb{E} \exp(-\lambda \int_0^1 B_s^2 \, ds) = (\cosh \sqrt{2 \lambda})^{-1/2}$ với $\lambda > 0$ (@exr:girs-quadratic-lambda). Cận Jensen trong chứng minh chỉ cho điều kiện Novikov khi $\lambda \le \frac12$, còn tiêu chuẩn Beneš (@exr:girs-benes) bao gồm trường hợp $\lambda > \frac12$. Tại $\lambda = -\frac12$, công thức kéo dài thành $(\cos 1)^{-1/2} = 1.3604$, giá trị chính xác của trung bình mà điều kiện Novikov cần, được phát biểu ở đây mà không chứng minh [@cameronmartin1945].

::: figure fig:girs-ou-weight {fig=p6-girs-ou-weight width=0.95}
(a) Mật độ của $B_1$ dưới $\mathbb{P}$, tức mật độ chuẩn tắc (nét đứt), và dưới $\mathbb{Q}$, tức mật độ của phân phối chuẩn với phương sai $0.4323$ của quá trình Ornstein-Uhlenbeck (nét liền). (b) Thừa số $e^{(y^2 - 1)/2}$ trong chứng minh như một hàm của $y = B_1$: nó nhỏ hơn $1$ với $\lvert y \rvert < 1$ và tăng nhanh ở bên ngoài.
:::

::: example ex:girs-quadratic-sample (Phiếm hàm bậc hai bằng mô phỏng)
Hàm `QuadraticSample` của `examples/P6/girsanov` tính $\int_0^1 B_s^2 \, ds$ bằng công thức hình thang trên $1000$ bước của một quỹ đạo. Trên $10000$ quỹ đạo, trung bình của $\exp(-\frac12 \int_0^1 B_s^2 \, ds)$ là $0.8056$ với sai số chuẩn $0.0017$, so với $(\cosh 1)^{-1/2} = 0.8050$. Trung bình của $\exp(\frac12 \int_0^1 B_s^2 \, ds)$ trên $10000$ quỹ đạo khác là $1.3670$ với sai số chuẩn $0.0070$, so với $(\cos 1)^{-1/2} = 1.3604$.
:::

::: check chk:girs-cameron-martin
1. Hàm $h(t) = \sqrt t$ có thuộc $H$ không? Hàm $h(t) = t^{3/4}$ thì sao?
2. Với $h(t) = t$, hãy tính $\mathbb{W}_h(\{x : x(1) > 1\})$ theo hai cách: tính trực tiếp, và theo @eq:girs-cameron-martin.
:::
