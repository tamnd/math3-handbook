---
title: "Vết nhiệt"
source: content/N12-spectral-theory/11-trace-ideals-weyl-law/06-trid-heat-trace.md
source_hash: "03c68d1a"
translator: agent
reviewed_by: ""
---

Cho $U \subset \mathbb{R}^n$ là một tập mở có $|U| < \infty$, không nhất thiết bị chặn hay có biên chính quy. Khi $-\Delta_U$ có giải thức compact, các trị riêng $0 < \lambda_1 \le \lambda_2 \le \cdots$ của nó được đếm bởi $N(\lambda) = \#\{k : \lambda_k < \lambda\}$, và **vết nhiệt** là
$$ \operatorname{tr} e^{t\Delta_U} = \sum_{k} e^{-t\lambda_k} = \int_0^\infty e^{-t\lambda} \, dN(\lambda) , \qquad t > 0 . $$ {#eq:trid-heat-trace}

::: proposition prop:trid-heat-upper (Cận trên cho vết nhiệt)
Với $t > 0$, $e^{t\Delta_U}$ thuộc lớp vết với $\operatorname{tr} e^{t\Delta_U} \le (4\pi t)^{-n/2} |U|$. Do đó $-\Delta_U$ có giải thức compact.
:::

::: proof
Đặt $T = e^{t\Delta_U/2}$, nên $T = T^*$ và $T^2 = e^{t\Delta_U}$. Vì $K_s * K_s = K_{2s}$ và $K_s$ là hàm chẵn nên $\lVert K_{t/2} \rVert_2^2 = K_t(0) = (4\pi t)^{-n/2}$. Cho $(e_j)$ là một cơ sở trực chuẩn của $L^2(U)$ và cố định $N$. Với $c \in \mathbb{C}^N$ có $|c| \le 1$ và $f = \sum_{j \le N} c_j e_j$, @prop:qfrm-domination và bất đẳng thức Cauchy-Schwarz cho $|\sum_{j \le N} c_j \, T e_j(x)| \le (K_{t/2} * |f|)(x) \le \lVert K_{t/2} \rVert_2 \lVert f \rVert_2 \le (4\pi t)^{-n/4}$ với hầu khắp $x$. Ngoài một tập có độ đo không, điều này đúng với mọi $c$ có phần thực và phần ảo hữu tỉ, nên đúng với mọi $c$ có $|c| \le 1$, và khi đó $\sum_{j \le N} |T e_j(x)|^2 \le (4\pi t)^{-n/2}$. Lấy tích phân trên $U$ và cho $N \to \infty$: $\lVert T \rVert_{\mathcal{S}_2}^2 \le (4\pi t)^{-n/2} |U|$. Vậy $e^{t\Delta_U} = T^* T$ thuộc lớp vết với vết $\lVert T \rVert_{\mathcal{S}_2}^2$ (@prop:trid-trace).

Trên ảnh của phép chiếu phổ của $-\Delta_U$ ứng với $(-\infty, \lambda)$, $\lVert e^{t\Delta_U} u \rVert \ge e^{-t\lambda} \lVert u \rVert$. Một toán tử compact chỉ có thể bị chặn dưới như thế trên một không gian con hữu hạn chiều, nên ảnh này hữu hạn chiều, $\sigma_{ess}(-\Delta_U) = \emptyset$, và @cor:essp-compact-resolvent áp dụng được.
:::

Để có một cận dưới, ta cần nhân nhiệt của một hình lập phương. Trên $I = (-r, r)$, các hàm riêng là $\varphi_k(x) = r^{-1/2} \sin(k\pi (x + r)/(2r))$ với các trị riêng $\lambda_k = (k\pi/(2r))^2$, và như trong @ex:spub-heat-interval, $e^{t\Delta_I}$ có nhân liên tục $p_I(t, x, y) = \sum_k e^{-t\lambda_k} \varphi_k(x) \varphi_k(y)$. Trên hình lập phương $Q = I^n$, các tích $\Phi_k = \varphi_{k_1}(x_1) \cdots \varphi_{k_n}(x_n)$ trơn trên $\overline{Q}$ và $-\Delta \Phi_k = (\lambda_{k_1} + \cdots + \lambda_{k_n}) \Phi_k$. Chúng là giới hạn trong $H^1$ của các tích của những hàm thử trên $I$, vì $\varphi_k \in Q_I$. Vậy chúng thuộc miền xác định của dạng của $-\Delta_Q$ và là các hàm riêng theo @eq:qfrm-dirichlet-domain. Chúng trực chuẩn theo định lý Fubini (@thm:fub-fubini, @thm:fub-complete). Chúng cũng đầy đủ. Với $n = 1$, đây là @ex:spub-dirichlet-interval sau một phép đổi tỉ lệ. Cho $f \in L^2(Q)$ trực giao với tất cả các tích này, và cho $\Psi$ là một tích theo $n - 1$ biến cuối. Theo định lý Tonelli (@thm:fub-tonelli) và bất đẳng thức Cauchy-Schwarz, hàm $g(x_1) = \langle f(x_1, \cdot), \Psi \rangle$ thuộc $L^2(I)$. Theo định lý Fubini, hàm này trực giao với mọi $\varphi_k$, nên $g(x_1) = 0$ với hầu khắp $x_1$. Tập các $\Psi$ như vậy đếm được, nên với hầu khắp $x_1$, hàm $f(x_1, \cdot)$ trực giao với tất cả chúng. Bằng quy nạp theo $n$, hàm này bằng không, và do đó $f = 0$. Theo @thm:spub-compact-resolvent, $e^{t\Delta_Q} u = \sum_k e^{-t(\lambda_{k_1} + \cdots + \lambda_{k_n})} \langle u, \Phi_k \rangle \Phi_k$. Vì $|\varphi_k| \le r^{-1/2}$ và $\sum_k e^{-t\lambda_k} < \infty$, chuỗi nhân $\sum_k e^{-t(\lambda_{k_1} + \cdots + \lambda_{k_n})} \Phi_k(x) \Phi_k(y)$ hội tụ tuyệt đối và đều. Đó là nhân của $e^{t\Delta_Q}$, và nó tách thành $p_Q(t, x, y) = \prod_i p_I(t, x_i, y_i)$.

::: lemma lem:trid-interval-kernel (Nhân tại tâm của một hình lập phương)
Ta có $p_I(t, 0, 0) = (4\pi t)^{-1/2} \sum_{j \in \mathbb{Z}} (-1)^j e^{-j^2 r^2/t}$, và $p_Q(t, 0, 0) \ge (4\pi t)^{-n/2} (1 - 2n e^{-r^2/t})$.
:::

::: proof
Vì $\varphi_k(0)^2$ bằng $1/r$ khi $k$ lẻ và bằng $0$ khi $k$ chẵn nên $p_I(t, 0, 0) = \frac{1}{2r} \sum_{k \text{ lẻ}} e^{-ak^2}$ với $a = \pi^2 t/(4r^2)$, tổng lấy trên mọi số lẻ $k \in \mathbb{Z}$. Tổng này là $\vartheta(a/\pi) - \vartheta(4a/\pi)$ với $\vartheta(s) = \sum_{m \in \mathbb{Z}} e^{-\pi m^2 s}$. Áp dụng @thm:psum-theta cho cả hai số hạng. Vì $\pi^2/a = 4r^2/t$ nên
$$ \sum_{k \text{ lẻ}} e^{-ak^2} = \sqrt{\frac{\pi}{a}} \Big( \sum_{m} e^{-4m^2 r^2/t} - \frac12 \sum_{j} e^{-j^2 r^2/t} \Big) = \frac{r}{\sqrt{\pi t}} \sum_{j} (-1)^j e^{-j^2 r^2/t} , $$
bởi vì tổng thứ nhất là phần của tổng thứ hai ứng với $j$ chẵn. Đây là công thức cần chứng minh. Tổng này là $1 - 2e^{-r^2/t} + 2(e^{-4r^2/t} - e^{-9r^2/t}) + \cdots$ với các số hạng giảm dần, nên nó ít nhất bằng $1 - 2e^{-r^2/t}$. Bất đẳng thức Bernoulli $(1 - s)^n \ge 1 - ns$ với $s \le 1$ chặn dưới $p_Q(t, 0, 0) = p_I(t, 0, 0)^n$; với $s > 1$, cận này âm nên vẫn đúng.
:::

Số hạng thứ $j$ là nhân tự do $K_t$ của một nguồn ảnh đặt tại $2rj$ với dấu $(-1)^j$, và các dấu này làm cho tổng triệt tiêu tại $\pm r$ (@fig:trid-images).

::: figure fig:trid-images {fig=n12-trid-images width=0.95}
(a) Nhân $p_I(t, x, 0)$ trên $I = (-1, 1)$ với $t = 0.1$ (nét liền) là tổng của các hàm Gauss có dấu đặt tại $2j$ (nét đứt). (b) Đại lượng $(4\pi t)^{1/2} p_I(t, 0, 0)$ (nét liền) và cận $1 - 2e^{-1/t}$ (nét đứt).
:::

Cho $d(x)$ là khoảng cách từ $x \in U$ tới $\mathbb{R}^n \setminus U$.

::: theorem thm:trid-heat-trace (Vết nhiệt tới bậc một)
Cho $U \subset \mathbb{R}^n$ là một tập mở có $|U| < \infty$, và cho $M, \rho_0 > 0$ với $|\{x \in U : d(x) < \rho\}| \le M\rho$ khi $0 < \rho \le \rho_0$. Khi đó với $t > 0$,
$$ |U| - nM\sqrt{\pi n t} - 2n |U| e^{-\rho_0^2/(nt)} \le (4\pi t)^{n/2} \operatorname{tr} e^{t\Delta_U} \le |U| . $$ {#eq:trid-heat-trace-bounds}
Vậy $\operatorname{tr} e^{t\Delta_U} = (4\pi t)^{-n/2} (|U| + O(\sqrt t))$ khi $t \to 0$.
:::

::: proof
*Nhân.* Theo chứng minh của @prop:trid-heat-upper, $T = e^{t\Delta_U/2}$ là một toán tử Hilbert-Schmidt, nên nó có một nhân $k \in L^2(U \times U)$, thực và đối xứng vì $T$ tự liên hợp và thực. Đặt $p_U(x) = \int_U k(x, z)^2 \, dz$. Khi đó $\operatorname{tr} e^{t\Delta_U} = \lVert T \rVert_{\mathcal{S}_2}^2 = \int_U p_U(x) \, dx$.

*So sánh với một hình lập phương.* Cho $Q \subset U$ là một hình lập phương và $k_Q$ là nhân của $e^{t\Delta_Q/2}$. Theo @prop:qfrm-domination, $0 \le e^{t\Delta_Q/2} f \le T f$ với $f \ge 0$ có giá trong $Q$. Thử với $f = \mathbf{1}_A$ và $\mathbf{1}_B$ cho các hình hộp $A, B \subset Q$, ta được $0 \le k_Q \le k$ hầu khắp nơi trên $Q \times Q$. Vậy với hầu khắp $x \in Q$, $p_U(x) \ge \int_Q k_Q(x, z)^2 \, dz = p_Q(t, x, x)$, trong đó dấu bằng là đẳng thức Parseval cho khai triển của $k_Q(x, \cdot)$ theo các hàm riêng của $Q$. Xét đồng thời mọi hình lập phương có tâm và cạnh hữu tỉ. Vì $p_Q(t, x, x)$ liên tục theo tâm và cạnh của $Q$ nên với hầu khắp $x \in U$, bất đẳng thức đúng với mọi hình lập phương $Q$ có $x \in Q \subset U$.

*Hình lập phương tại $x$.* Hình lập phương có tâm $x$ và nửa cạnh $r = d(x)/\sqrt n$ có nửa đường chéo $d(x)$, nên nó nằm trong $U$ (@fig:trid-cubes). Theo @lem:trid-interval-kernel, tịnh tiến tới $x$, $p_U(x) \ge (4\pi t)^{-n/2} (1 - 2n e^{-d(x)^2/(nt)})$.

*Lấy tích phân.* Theo định lý Tonelli,
$$ \int_U e^{-d^2/(nt)} \, dx = \int_0^\infty |\{d < \rho\}| \, \frac{2\rho}{nt} e^{-\rho^2/(nt)} \, d\rho \le \frac{M\sqrt{\pi n t}}{2} + |U| e^{-\rho_0^2/(nt)} , $$
nhờ $|\{d < \rho\}| \le M\rho$ khi $\rho \le \rho_0$, $|\{d < \rho\}| \le |U|$ khi $\rho > \rho_0$, và $\int_0^\infty \rho^2 e^{-\rho^2/(nt)} \, d\rho = \sqrt{\pi} (nt)^{3/2}/4$. Lấy tích phân cận của $p_U$ cho vế trái của @eq:trid-heat-trace-bounds, còn vế phải là @prop:trid-heat-upper.
:::

::: figure fig:trid-cubes {fig=n12-trid-cubes width=0.8}
Một hình elip và, tại một số điểm $x$, hình vuông có tâm $x$ và nửa đường chéo $d(x)$. Đường nét đứt cách biên một khoảng $\sqrt{2t}$, với $t = 0.03$. Bên ngoài đường ấy, tức là trên một dải có độ đo khoảng $|\partial U| \sqrt{2t}$, cận của @lem:trid-interval-kernel rất yếu.
:::

Với một miền phẳng có biên trơn từng khúc, $M$ xấp xỉ $|\partial U|$, và sai số có cùng bậc với số hạng thứ hai thực sự $-|\partial U| / (8\sqrt{\pi t})$.

::: check chk:trid-heat-trace
1. Với khoảng $(0, L)$, chứng minh rằng vết nhiệt không quá $L/\sqrt{4\pi t}$ với mọi $t > 0$.
2. Vì sao $p_U(x) \le (4\pi t)^{-n/2}$ với hầu khắp $x$?
:::
