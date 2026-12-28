---
title: "Công thức Itô-Tanaka"
source: content/P6-stochastic-calculus/09-local-time/03-ltim-ito-tanaka.md
source_hash: "964f054e"
translator: agent
reviewed_by: ""
---

Cho $f$ là một hàm lồi trên $\mathbb{R}$. Các tỉ sai phân của nó tăng, nên nó có đạo hàm trái $f'_-$ và đạo hàm phải $f'_+$ tại mọi điểm, cả hai đều tăng, $f'_-$ liên tục trái và $f'_- \le f'_+$. Hơn nữa, $f(y) - f(x) = \int_x^y f'_-(u) \, du$. Đạo hàm bậc hai của $f$ là độ đo $\mu = f''$ trên $\mathbb{R}$ thỏa mãn
$$ \mu([x, y)) = f'_-(y) - f'_-(x) \qquad (x < y) , $$
và độ đo này hữu hạn trên các tập compact. Với $f \in C^2$, $\mu(da) = f''(a) \, da$. Với $f(x) = \lvert x - b \rvert$, $f'_-(x) = \operatorname{sgn}(x - b)$ theo quy ước của ta tại $0$, và $\mu = 2 \delta_b$. Nếu $f = f_1 - f_2$ là hiệu của hai hàm lồi thì $f'_-$ và $\mu = \mu_1 - \mu_2$ được định nghĩa bằng phép trừ, và $\mu$ là một độ đo có dấu, hữu hạn trên các tập compact. @fig:ltim-convex cho thấy $f(x) = \lvert x \rvert + x^2/2$, có $f'_-(x) = \operatorname{sgn}(x) + x$ và $\mu = 2 \delta_0 + da$.

::: figure fig:ltim-convex {fig=p6-ltim-convex width=0.95 panels=2}
(a) Hàm lồi $f(x) = \lvert x \rvert + x^2/2$ và hai tiếp tuyến một phía $y = x$ và $y = -x$ của nó tại $0$ (nét đứt). (b) Đạo hàm trái $f'_-(x) = \operatorname{sgn}(x) + x$ của nó, có giá trị $-1$ tại $0$ (chấm đặc). Bước nhảy có độ cao $2$ tại $0$ là khối lượng $\mu(\{0\})$, và hệ số góc $1$ ở các chỗ khác là mật độ của $\mu$.
:::

Công thức của mục này lấy tích phân các thời gian địa phương $L^a_t$ theo $\mu(da)$. Muốn vậy, $a \mapsto L^a_t$ phải đo được, trong khi @thm:ltim-tanaka chỉ xác định mỗi $L^a$ sai khác một tập có độ đo không, và tập này phụ thuộc vào $a$. Bổ đề sau đây chọn các phiên bản cùng một lúc. Như trong chứng minh của @thm:ltim-tanaka, đặt
$$ L^{a,n}_t = \int_0^t \rho_n(X_s - a) \, d\langle X \rangle_s . $$
Với $K > 0$, đặt $\Omega_K = \{\lvert X_0 \rvert < K\}$, một biến cố của $\mathcal{F}_0$, và gọi $T_K$ là thời điểm đầu tiên mà $\lvert X \rvert$, $\langle M \rangle$ hoặc $\lvert A \rvert$ đạt tới $K$. Vậy $T_K = 0$ ở ngoài $\Omega_K$, và trên $\Omega_K$ cả ba quá trình không quá $K$ trên $[0, T_K]$.

::: lemma lem:ltim-measurable (Các thời gian địa phương đo được theo mức)
Cho $X$ là một semimartingale liên tục. Với mọi $a \in \mathbb{R}$ và $t \ge 0$, $L^{a, k^2}_t \to L^a_t$ hầu chắc chắn khi $k \to \infty$. Vậy $\mathcal{L}^a_t = \liminf_k L^{a, k^2}_t$ đo được theo $(a, \omega)$ với mỗi $t$, tăng theo $t$, và $\mathcal{L}^a_t = L^a_t$ hầu chắc chắn với mỗi $a$ và $t$. Hơn nữa, đặt $C_K = 3K + \sqrt K$ và gọi $c$ là cận dưới của $\rho$ trên $[\frac14, \frac34]$, ta có
$$ \mathbb{E}\big[ \mathbf{1}_{\Omega_K} \lvert L^{a,n}_{t \wedge T_K} - L^a_{t \wedge T_K} \rvert \big] \le \frac2n + \Big( \frac{8 C_K}{c n} \Big)^{1/2} + 2 \, \mathbb{E}\Big[ \mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mathbf{1}\{0 < X_r - a < 1/n\} \, d\lvert A \rvert_r \Big] . $$ {#eq:ltim-error}
:::

::: proof
Lấy @eq:ltim-smooth viết cho $X - a$ trừ đi @eq:ltim-tanaka. Với $H_r = f_n'(X_r - a) - \operatorname{sgn}(X_r - a)$,
$$ L^{a,n}_s - L^a_s = \big[ f_n(X_s - a) - \lvert X_s - a \rvert \big] - \big[ f_n(X_0 - a) - \lvert X_0 - a \rvert \big] - \int_0^s H_r \, dM_r - \int_0^s H_r \, dA_r . $$
Mỗi dấu ngoặc vuông có giá trị tuyệt đối không quá $1/n$. Ta có $\lvert H \rvert \le 2$, và $H_r = 0$ trừ khi $0 < X_r - a < 1/n$, theo các tính chất của $f_n'$; do đó số hạng cuối bị chặn bởi số hạng cuối của @eq:ltim-error.

Với số hạng martingale, trước hết ta tìm một cận cho mọi mức $b$ và mọi $m$. Vì $f_m$ là $1$-Lipschitz, trên $\Omega_K$ tại $s = t \wedge T_K$, @eq:ltim-smooth cho
$$ L^{b,m}_s \le \lvert X_s - X_0 \rvert + \Big\lvert \int_0^s f_m'(X - b) \, dM \Big\rvert + \lvert A \rvert_s \le 3K + \Big\lvert \int_0^s f_m'(X - b) \, dM \Big\rvert . $$
Vì $\Omega_K \in \mathcal{F}_0$, có thể đưa $\mathbf{1}_{\Omega_K}$ vào trong hàm dưới dấu tích phân, và phép đẳng cự (@cor:itoi-isometry) chặn trung bình của số hạng cuối trên $\Omega_K$ bởi $(\mathbb{E}[\mathbf{1}_{\Omega_K} \langle M \rangle_{T_K}])^{1/2} \le \sqrt K$. Vậy $\mathbb{E}[\mathbf{1}_{\Omega_K} L^{b,m}_{t \wedge T_K}] \le C_K$. Tiếp theo, $\rho_{2n} \ge 2nc$ trên $[\frac{1}{8n}, \frac{3}{8n}]$, một khoảng có độ dài $\frac{1}{4n}$. Bốn bản tịnh tiến của nó, dịch đi $b_j = \frac{2j - 1}{8n}$ với $j = 0, 1, 2, 3$, phủ $(0, 1/n)$, nên
$$ \mathbf{1}\{0 < y < 1/n\} \le \frac{1}{2nc} \sum_{j=0}^{3} \rho_{2n}(y - b_j) , \qquad \mathbb{E}\Big[ \mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mathbf{1}\{0 < X_r - a < 1/n\} \, d\langle M \rangle_r \Big] \le \frac{4 C_K}{2nc} . $$
Vì $H^2 \le 4 \cdot \mathbf{1}\{0 < X - a < 1/n\}$, phép đẳng cự cho $\mathbb{E}[\mathbf{1}_{\Omega_K} (\int_0^{t \wedge T_K} H \, dM)^2] \le 8 C_K/(cn)$. Bất đẳng thức Cauchy-Schwarz cho @eq:ltim-error.

Bây giờ cho $n = k^2$. Theo bất đẳng thức Chebyshev, số hạng martingale vượt quá $\delta$ trên $\Omega_K$ với xác suất không quá $8 C_K/(c \delta^2 k^2)$, và các số này có tổng hữu hạn, nên theo bổ đề Borel-Cantelli số hạng đó dần tới $0$ hầu chắc chắn trên $\Omega_K$. Các dấu ngoặc vuông dần tới $0$, và tích phân theo $d\lvert A \rvert$ cũng vậy, trên từng quỹ đạo, theo hội tụ bị trội: $\mathbf{1}\{0 < x < 1/n\} \to 0$ với mọi $x$. Vậy $L^{a,k^2}_t \to L^a_t$ hầu chắc chắn trên $\Omega_K \cap \{T_K > t\}$, và các biến cố này tăng tới $\Omega$ khi $K \to \infty$. Cuối cùng, $a \mapsto L^{a,n}_t$ liên tục, theo hội tụ bị trội, vì $\rho_n$ bị chặn và liên tục. Một hàm liên tục theo $a$ và đo được theo $\omega$ thì đo được theo $(a, \omega)$, và $\liminf$ của các hàm đo được là đo được. Mỗi $L^{a,n}_t$ tăng theo $t$, và $\mathcal{L}^a_t$ cũng vậy.
:::

Từ đây trở đi, ký hiệu $L^a_t$ dùng để chỉ phiên bản $\mathcal{L}^a_t$ của @lem:ltim-measurable, cho đến khi Mục 9.5 thay nó bằng một phiên bản liên tục trong trường hợp chuyển động Brown.

::: theorem thm:ltim-ito-tanaka (Công thức Itô-Tanaka)
Cho $f$ là hiệu của hai hàm lồi, có đạo hàm trái $f'_-$ và đạo hàm bậc hai $\mu$, và cho $X$ là một semimartingale liên tục. Hầu chắc chắn, với mọi $t \ge 0$,
$$ f(X_t) = f(X_0) + \int_0^t f'_-(X_s) \, dX_s + \frac12 \int_{\mathbb{R}} L^a_t \, \mu(da) . $$ {#eq:ltim-ito-tanaka}
:::

Ta gọi @eq:ltim-ito-tanaka là **công thức Itô-Tanaka**. Với $f(x) = \lvert x - b \rvert$, đó là công thức Tanaka @eq:ltim-tanaka, vì $\mu = 2\delta_b$. Với $f \in C^2$, nó phải khớp với công thức Itô, và Mục 9.4 rút ra hệ quả của điều này.

::: proof
Cả hai vế tuyến tính theo $f$, nên có thể cho $f$ lồi và $\mu \ge 0$. Đặt $f_n(x) = \int f(x - y) \rho_n(y) \, dy$, một hàm thuộc $C^\infty$, vì các đạo hàm của nó tác động lên $\rho_n$. Viết $f(x - y) = f(x_0 - y) + \int_{x_0}^x f'_-(u - y) \, du$ và dùng định lý Fubini, ta được $f_n'(x) = \int f'_-(x - y) \rho_n(y) \, dy$. Khi $n \to \infty$, $f_n(x) \to f(x)$, và $f_n'(x) \to f'_-(x)$, vì $\rho_n$ tập trung trên $(0, 1/n)$ và $f'_-$ liên tục trái. Với $x < x'$, định lý Fubini cho
$$ \begin{aligned} f_n'(x') - f_n'(x) &= \int \rho_n(y) \, \mu([x - y, x' - y)) \, dy = \int \mu(da) \int_x^{x'} \rho_n(z - a) \, dz \\ &= \int_x^{x'} \Big( \int \rho_n(z - a) \, \mu(da) \Big) dz , \end{aligned} $$
nên $f_n''(x) = \int \rho_n(x - a) \, \mu(da)$. Từ công thức Itô cho $f_n$ và định lý Fubini, dùng thêm một lần nữa, ta được
$$ f_n(X_t) = f_n(X_0) + \int_0^t f_n'(X_s) \, dX_s + \frac12 \int_{\mathbb{R}} L^{a,n}_t \, \mu(da) . $$

Cho $n \to \infty$ và giữ $t$ cố định. Vế trái dần tới $f(X_t)$, và $f_n(X_0) \to f(X_0)$. Các hàm dưới dấu tích phân $f_n'(X_s)$ dần tới $f'_-(X_s)$ và bị chặn bởi $h(X^*_s)$, trong đó $X^*_s = \sup_{r \le s} \lvert X_r \rvert$ và $h(r) = \sup \{ \lvert f'_-(u) \rvert : \lvert u \rvert \le r + 1 \}$. Cận này là một hàm Borel của một quá trình liên tục và thích nghi, nên nó đo được lũy tiến và bị chặn địa phương, và @thm:itoi-dominated cho $\int_0^t f_n'(X) \, dX \to \int_0^t f'_-(X) \, dX$ theo xác suất.

Với số hạng cuối, đặt $G_K = \Omega_K \cap \{T_K > t\}$ và $I = [-K - 1, K]$. Trên $G_K$, quỹ đạo ở trong $[-K, K]$ cho đến $t$, nên $L^{a,n}_t = 0$ và $L^a_t = 0$ hầu chắc chắn khi $a \notin I$. Khi $a \in I$, @eq:ltim-error cho một cận của $\mathbb{E}[\mathbf{1}_{G_K} \lvert L^{a,n}_t - L^a_t \rvert]$. Lấy tích phân theo $a$ bằng định lý Fubini. Số hạng cuối của @eq:ltim-error trở thành $2 \, \mathbb{E}[\mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mu((X_r - 1/n, X_r)) \, d\lvert A \rvert_r]$, và
$$ \mathbb{E}\Big[ \mathbf{1}_{G_K} \int_{\mathbb{R}} \lvert L^{a,n}_t - L^a_t \rvert \, \mu(da) \Big] \le \mu(I) \Big( \frac2n + \Big( \frac{8 C_K}{c n} \Big)^{1/2} \Big) + 2 \, \mathbb{E}\Big[ \mathbf{1}_{\Omega_K} \int_0^{t \wedge T_K} \mu((X_r - \tfrac1n, X_r)) \, d\lvert A \rvert_r \Big] . $$
Các khoảng $(x - 1/n, x)$ giảm tới tập rỗng, nên $\mu((x - 1/n, x)) \to 0$ với mọi $x$. Đại lượng này bị chặn bởi $\mu(I)$, và $\mathbb{E}[\mathbf{1}_{\Omega_K} \lvert A \rvert_{T_K}] \le K$, nên số hạng cuối dần tới $0$ theo hội tụ bị trội. Vì $\mathbb{P}(G_K) \to 1$ khi $K \to \infty$, $\int L^{a,n}_t \, \mu(da) \to \int L^a_t \, \mu(da)$ theo xác suất.

Vậy @eq:ltim-ito-tanaka đúng hầu chắc chắn tại mỗi $t$ cố định, và do đó tại mọi $t$ hữu tỉ cùng một lúc. Quá trình $f(X_t) - f(X_0) - \int_0^t f'_-(X_s) \, dX_s$ liên tục theo $t$, còn $\int L^a_t \, \mu(da)$ tăng theo $t$. Một hàm tăng trùng với một hàm liên tục tại các điểm hữu tỉ thì trùng với nó tại mọi điểm, nên @eq:ltim-ito-tanaka đúng với mọi $t$.
:::

Với hàm $f(x) = \lvert x \rvert + x^2/2$ của @fig:ltim-convex, công thức cho
$$ f(B_t) = \int_0^t (\operatorname{sgn}(B_s) + B_s) \, dB_s + L^0_t + \frac12 \int_{\mathbb{R}} L^a_t \, da . $$
Nguyên tử của $\mu$ sinh ra thời gian địa phương tại $0$. Phần có mật độ sinh ra $\frac12 \int L^a_t \, da$, bằng $t/2$ theo mục sau: đó là số hạng hiệu chỉnh của công thức Itô cho $x^2/2$.

::: check chk:ltim-ito-tanaka
1. Tìm $f'_-$ và $\mu$ của $f(x) = \max(x, 0)$, và viết @eq:ltim-ito-tanaka cho hàm này. Bạn được công thức nào của Mục 9.2?
2. Với một hàm lồi $f$, vì sao $\int L^a_t \, \mu(da)$ hữu hạn hầu chắc chắn, dù $\mu(\mathbb{R})$ có thể vô hạn?
:::
