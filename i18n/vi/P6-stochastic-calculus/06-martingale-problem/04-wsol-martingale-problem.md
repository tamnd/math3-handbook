---
title: Bài toán martingale
source: content/P6-stochastic-calculus/06-martingale-problem/04-wsol-martingale-problem.md
source_hash: "1031d7a4"
translator: agent
reviewed_by: ""
---

Cho $(X, B)$ là một nghiệm yếu và đặt $a = \sigma \sigma^{\mathsf T}$, một ma trận đối xứng cỡ $d \times d$ với $a \ge 0$. Khi đó $\langle X^i, X^j \rangle_t = \int_0^t a_{ij}(X_s) \, ds$, và công thức Itô biến $f(X_t)$ thành một tích phân ngẫu nhiên cộng với tích phân của
$$ \mathcal{L} f(x) = \sum_{i=1}^d b_i(x) \, \partial_i f(x) + \frac12 \sum_{i, j = 1}^d a_{ij}(x) \, \partial_{ij} f(x) . $$ {#eq:wsol-generator}
Với $f \in C_c^\infty$, tích phân ngẫu nhiên là một martingale, và nó là phần duy nhất có mặt $B$. Phần còn lại là một phát biểu chỉ liên quan đến phân phối của $X$.

Trong mục này, $b$ và $\sigma$ bị chặn trên các tập compact, nên $\mathcal{L} f$ bị chặn với $f \in C_c^\infty(\mathbb{R}^d)$. Trên $C^d$ với quá trình tọa độ $X$, đặt
$$ M^f_t = f(X_t) - f(X_0) - \int_0^t \mathcal{L} f(X_s) \, ds , $$ {#eq:wsol-mf}
một quá trình liên tục với $\lvert M^f_t \rvert \le 2 \sup \lvert f \rvert + t \sup \lvert \mathcal{L} f \rvert$.

::: definition def:wsol-martingale-problem (Bài toán martingale)
Một phân phối $\mathbb{P}$ trên $(C^d, \mathcal{C})$ giải bài toán martingale cho $(a, b)$ xuất phát từ $x \in \mathbb{R}^d$ nếu $\mathbb{P}(X_0 = x) = 1$ và $M^f$ là một martingale đối với $(\mathcal{C}_t)$ dưới $\mathbb{P}$ với mọi $f \in C_c^\infty(\mathbb{R}^d)$. Bài toán martingale là đặt chỉnh nếu có đúng một nghiệm $\mathbb{P}_x$ cho mỗi điểm xuất phát $x$.
:::

Đây là **bài toán martingale** của @eq:wsol-sde. Nó chỉ liên quan đến $a$, $b$ và một phân phối trên các quỹ đạo. Dưới một nghiệm $\mathbb{P}$, ta có thể dùng bộ lọc $(\mathcal{C}_t)$ sau khi đầy đủ hóa và làm cho liên tục phải: với $A \in \mathcal{C}_{s+}$ và $\varepsilon > 0$, ta có $\mathbb{E}[(M^f_t - M^f_{s + \varepsilon}) \mathbf{1}_A] = 0$, rồi cho $\varepsilon \downarrow 0$ theo định lý hội tụ bị chặn. Vậy $M^f$ vẫn là một martingale, và các điều kiện thông thường được thỏa mãn.

::: theorem thm:wsol-equivalence (Nghiệm yếu và bài toán martingale)
Cho $b$ và $\sigma$ là các hàm Borel bị chặn trên các tập compact, $a = \sigma \sigma^{\mathsf T}$, và $x \in \mathbb{R}^d$.

1. Nếu $(X, B)$ là một nghiệm yếu xuất phát từ $x$, thì phân phối của $X$ giải bài toán martingale cho $(a, b)$ xuất phát từ $x$.
2. Nếu $\mathbb{P}$ giải bài toán martingale xuất phát từ $x$, thì dưới $\mathbb{P}$ quá trình $M_t = X_t - x - \int_0^t b(X_s) \, ds$ là một martingale địa phương liên tục với $\langle M^i, M^j \rangle_t = \int_0^t a_{ij}(X_s) \, ds$.
3. Nếu thêm nữa $m = d$, $\sigma(y)$ khả nghịch với mỗi $y$ và $\sigma^{-1}$ bị chặn trên các tập compact, thì mỗi nghiệm của bài toán martingale xuất phát từ $x$ là phân phối của một nghiệm yếu xuất phát từ $x$.
:::

::: proof
*Phần 1.* Ta có $X^i = x_i + \int b_i(X) \, ds + \sum_k \int \sigma_{ik}(X) \, dB^k$, nên theo @prop:itoi-stopping và $\langle B^k, B^l \rangle_t = \delta_{kl} t$, biến phân bậc hai chéo là $\langle X^i, X^j \rangle_t = \int_0^t a_{ij}(X_s) \, ds$. Với $f \in C_c^\infty$, công thức Itô (@thm:itof-ito) cho
$$ f(X_t) - f(x) - \int_0^t \mathcal{L} f(X_s) \, ds = \sum_{i, k} \int_0^t \partial_i f(X_s) \, \sigma_{ik}(X_s) \, dB^k_s . $$
Các hàm dưới dấu tích phân triệt tiêu ở ngoài giá của $f$, và trên giá này $\sigma$ bị chặn, nên vế phải là một martingale (@prop:qvs-h2-bracket). Với $A \in \mathcal{C}_s$, biến cố $\{X \in A\}$ thuộc $\mathcal{F}_s$, nên $\mathbb{E}[(M^f_t - M^f_s)(X) \, \mathbf{1}_A(X)] = 0$. Đây là tính chất martingale của $M^f$ dưới phân phối của $X$.

*Phần 2.* Cố định $n > \lvert x \rvert$ và đặt $\tau_n = \inf\{t : \lvert X_t \rvert \ge n\}$, một thời điểm dừng (@prop:ctm-hitting-times) với $\tau_n \to \infty$. Lấy $f, g \in C_c^\infty$ với $f(y) = y_i$ và $g(y) = y_i y_j$ khi $\lvert y \rvert \le n$. Cho tới $\tau_n$, ta có $M^f = M^i$ và $M^g = X^i X^j - x_i x_j - \int (b_i X^j + b_j X^i + a_{ij})(X_s) \, ds$, và các martingale được dừng là martingale (@thm:ctm-optional-stopping). Vậy $M^i$ và $N = X^i X^j - \int (b_i X^j + b_j X^i + a_{ij})(X_s) \, ds$ là các martingale địa phương liên tục. Mặt khác, $X^i = x_i + M^i + \int b_i(X) \, ds$ là một semimartingale liên tục, và quy tắc tích (@thm:itof-product) cho $X^i_t X^j_t = x_i x_j + \int_0^t X^i \, dX^j + \int_0^t X^j \, dX^i + \langle M^i, M^j \rangle_t$. Lấy $N$ trừ đi đẳng thức này:
$$ x_i x_j + \int_0^t X^i_s \, dM^j_s + \int_0^t X^j_s \, dM^i_s - N_t = \int_0^t a_{ij}(X_s) \, ds - \langle M^i, M^j \rangle_t . $$
Vế trái là một martingale địa phương liên tục và vế phải có biến phân hữu hạn, cả hai đều bằng $0$ tại $t = 0$. Theo @thm:qvs-fv-constant, cả hai đều triệt tiêu.

*Phần 3.* Quá trình $\sigma^{-1}(X)$ đo được lũy tiến và bị chặn cho tới mỗi $\tau_n$, nên $B = \int \sigma^{-1}(X) \, dM$ là một martingale địa phương liên tục trong $\mathbb{R}^d$. Theo phần 2 và @prop:itoi-stopping,
$$ \langle B^k, B^l \rangle_t = \int_0^t \bigl( \sigma^{-1} a \, (\sigma^{-1})^{\mathsf T} \bigr)_{kl}(X_s) \, ds = \delta_{kl} \, t , $$
vì $\sigma^{-1} \sigma \sigma^{\mathsf T} (\sigma^{\mathsf T})^{-1} = I$. Theo @thm:bdg-levy, $B$ là một chuyển động Brown đối với bộ lọc. Theo @eq:itoi-associativity, $\int \sigma(X) \, dB = \int \sigma \sigma^{-1}(X) \, dM = M$, nên $X_t = x + \int_0^t b(X_s) \, ds + \int_0^t \sigma(X_s) \, dB_s$. Do đó $(X, B)$ trên $(C^d, \mathcal{C}, \mathbb{P})$ là một nghiệm yếu xuất phát từ $x$, và phân phối của $X$ là $\mathbb{P}$.
:::

Phần 3 vẫn đúng khi bỏ giả thiết $\sigma$ khả nghịch và với mọi $m$, nhưng khi đó phải dựng $B$ trên một không gian lớn hơn. Không gian đó mang một chuyển động Brown độc lập với $X$ để lấp các hướng mà $\sigma$ suy biến [@karatzasshreve1991, Section 5.4], [@ikedawatanabe1989, Chapter IV]. Ta chỉ dùng dạng tổng quát này như một kết quả được phát biểu mà không chứng minh. Với dạng này, tính duy nhất theo phân phối với các nghiệm xuất phát từ $x$ có nghĩa là bài toán martingale có nhiều nhất một nghiệm xuất phát từ $x$.

::: example ex:wsol-drift-mp (Chuyển động Brown có độ trôi)
Cho $d = m = 1$, $b = \mu$ và $\sigma = 1$, nên $\mathcal{L} f = \mu f' + \frac12 f''$. Giả sử $\mathbb{P}$ giải bài toán martingale xuất phát từ $x$. Trong phần 2, các hàm thử $y$ và $y^2$, được cắt ở ngoài $[-n, n]$, cho thấy $M_t = X_t - x - \mu t$ là một martingale địa phương liên tục với $\langle M \rangle_t = t$. Theo @thm:bdg-levy, $M$ là một chuyển động Brown, nên $\mathbb{P}$ là phân phối của $x + \mu t + W_t$ với $W$ là một chuyển động Brown. Theo phần 1, phân phối này giải bài toán, nên bài toán là đặt chỉnh. Ở đây $f(y) = y$ cho độ trôi và $f(y) = y^2$ cho móc.
:::

::: example ex:wsol-generator-sample (Bài toán martingale qua mô phỏng)
Lấy phương trình Ornstein-Uhlenbeck $dX_t = -X_t \, dt + dB_t$ xuất phát từ $1$, với $\mathcal{L} f(y) = -y f'(y) + \frac12 f''(y)$. Hàm `Generator` của `examples/P6/weaksolutions` chạy lược đồ với bước $1/256$ trên $[0, 1]$ và trả về, trên mỗi quỹ đạo, dạng tổng trái của $M^f_1$. Với $20000$ quỹ đạo và hạt giống $65$, các trung bình mẫu của $M^f_1$ là $0.0100$ với $f(y) = y^2$ (sai số chuẩn $0.0119$), $0.0053$ với $f(y) = y$ (sai số chuẩn $0.0071$) và $-0.0070$ với $f(y) = \cos y$ (sai số chuẩn $0.0047$). Các hàm $y$ và $y^2$ không thuộc $C_c^\infty$, nhưng ở đây $M^f$ vẫn là một martingale, theo @prop:qvs-h2-bracket. Với $f(y) = y$, các tổng trái cho đúng tổng của các bước Brown, tức là $B_1$, nên trung bình mẫu đó có phân phối $N(0, 1/20000)$. @fig:wsol-generator vẽ trường hợp $f(y) = y^2$.
:::

::: figure fig:wsol-generator {fig=p6-wsol-generator width=0.95 panels=2}
(a) $30$ quỹ đạo xuất phát từ $1$ của quá trình Ornstein-Uhlenbeck trong @ex:wsol-generator-sample. (b) Các quá trình $f(X_t) - \int_0^t \mathcal{L} f(X_s) \, ds$ với $f(y) = y^2$ trên cùng các quỹ đạo đó, và trung bình của chúng trên $20000$ quỹ đạo (nét đậm), luôn ở gần $f(1) = 1$ và kết thúc tại $1.0100$.
:::

::: check chk:wsol-martingale-problem
1. Tính $\mathcal{L} f$ cho chuyển động Brown hình học $dX_t = \mu X_t \, dt + \nu X_t \, dB_t$, với các hằng số $\mu$ và $\nu$.
2. Trong phần 3 của @thm:wsol-equivalence, ta được chuyển động Brown nào khi $b = 0$ và $\sigma = 1$?
:::
