---
title: "Toán tử Laplace Dirichlet"
source: content/N12-spectral-theory/06-quadratic-forms/05-qfrm-dirichlet.md
source_hash: "5e6dd112"
translator: agent
reviewed_by: ""
---

Cho $U \subset \mathbb{R}^n$ là một tập mở khác rỗng. Toán tử $-\Delta$ trên $C_c^\infty(U)$ đối xứng trong $L^2(U)$ với $\langle u, -\Delta u \rangle = \int_U |\nabla u|^2 \ge 0$, nên nó có một mở rộng Friedrichs.

::: definition def:qfrm-dirichlet-laplacian (Toán tử Laplace Dirichlet)
**Toán tử Laplace Dirichlet** $-\Delta_U$ của một tập mở $U \subset \mathbb{R}^n$ là mở rộng Friedrichs của $-\Delta$ trên $C_c^\infty(U)$. Miền xác định của dạng của nó được viết là $Q_U$, và dạng đóng của nó là $q_U$.
:::

<!-- mhb:allow W002 the standard name of the property, not a hedge -->
Với $U = \mathbb{R}^n$, $-\Delta$ trên $C_c^\infty(\mathbb{R}^n)$ là tự liên hợp cốt yếu với bao đóng $-\Delta$ trên $H^2(\mathbb{R}^n)$ (@prop:sadj-laplacian). Vậy theo @prop:sadj-maximal, $-\Delta_{\mathbb{R}^n}$ là bao đóng này, tức là nhân tử $4\pi^2 |\xi|^2$ (@prop:spub-laplacian). Phần 3 của @thm:qfrm-representation cho $Q_{\mathbb{R}^n} = H^1(\mathbb{R}^n)$ với $q(u) = \int 4\pi^2 |\xi|^2 |\hat u|^2 \, d\xi = \int |\nabla u|^2$.

Với $U$ tổng quát, thác triển mỗi $u \in C_c^\infty(U)$ bởi $0$; chuẩn của dạng của nó là chuẩn của dạng ứng với $-\Delta_{\mathbb{R}^n}$. Vậy $Q_U$ là bao đóng của $C_c^\infty(U)$ trong $H^1(\mathbb{R}^n)$ (@def:tdis-sobolev), và $q_U(u) = \int |\nabla u|^2$ trên đó. Các phần tử của nó triệt tiêu hầu khắp nơi ngoài $U$, vì chúng là các giới hạn trong $L^2$ của các hàm có tính chất này. Do đó phép thu hẹp trên $U$ đồng nhất $Q_U$ với một không gian con của $L^2(U)$; ta chuyển tự do giữa hai cách nhìn. Theo phần 3 của @thm:qfrm-friedrichs, với $S^*$ là toán tử $-\Delta$ trên các $v \in L^2(U)$ mà toán tử Laplace, hiểu theo nghĩa phân bố, đưa vào $L^2(U)$,
$$ D(-\Delta_U) = \{ v \in Q_U : \Delta v \in L^2(U) \} , \qquad -\Delta_U v = -\Delta v . $$ {#eq:qfrm-dirichlet-domain}
Vậy “$u = 0$ trên biên” nghĩa là $u$ là một giới hạn theo năng lượng của các hàm có giá compact trong $U$, và không cần tính trơn nào của biên. Trên hình chữ L, miền xác định chứa hàm $v$ của @sec:qfrm-opening (@chk:qfrm-dirichlet).

## Tập bị chặn

::: lemma lem:qfrm-compact-embedding (Phép nhúng compact)
Cho $U$ bị chặn. Khi đó phép bao hàm của $Q_U$, với chuẩn của dạng, vào $L^2(U)$ là compact.
:::

::: proof
Ta kiểm tra @thm:lsp-kolmogorov-riesz với $p = 2$ cho hình cầu đơn vị $\mathcal{F}$ của $Q_U$, xem như các hàm trên $\mathbb{R}^n$. Tập này bị chặn trong $L^2$, và các hàm của nó triệt tiêu ngoài tập bị chặn $U$. Với các tịnh tiến, biến đổi Fourier của $\tau_h u - u$ là $(e^{-2\pi i h \cdot \xi} - 1) \hat u$, và $|e^{-2\pi i h \cdot \xi} - 1| \le 2\pi |h| |\xi|$, nên theo định lý Plancherel
$$ \lVert \tau_h u - u \rVert^2 \le 4\pi^2 |h|^2 \int |\xi|^2 |\hat u|^2 \, d\xi = |h|^2 \int |\nabla u|^2 \le |h|^2 . $$
Vậy $\mathcal{F}$ hoàn toàn bị chặn trong $L^2(\mathbb{R}^n)$, và do đó trong $L^2(U)$.
:::

::: theorem thm:qfrm-dirichlet-compact (Các hàm riêng của một tập bị chặn)
Cho $U$ bị chặn. Khi đó $-\Delta_U$ có giải thức compact. Có một dãy trực chuẩn đầy đủ $(e_k)$ trong $L^2(U)$ với $-\Delta_U e_k = \lambda_k e_k$ và $0 < \lambda_1 \le \lambda_2 \le \cdots \to \infty$, và
$$ \lambda_1 = \min \Big\{ \int |\nabla u|^2 : u \in Q_U , \ \lVert u \rVert = 1 \Big\} , $$
đạt tại $u = e_1$. Nếu $U$ nằm giữa hai siêu phẳng song song cách nhau $a$, thì $\lambda_1 \ge \pi^2 / a^2$.
:::

::: proof
Giải thức $G = (1 - \Delta_U)^{-1}$ là $G$ trong chứng minh của @thm:qfrm-representation, với $\lVert G f \rVert_q \le \lVert f \rVert$, nên theo @lem:qfrm-compact-embedding nó compact. @thm:spub-compact-resolvent cho các vectơ riêng, và phần 1 của @thm:qfrm-representation cho công thức của $\lambda_1$, với $q_U(e_1) = \langle e_1, -\Delta_U e_1 \rangle = \lambda_1$.

Dời $U$ vào $\{ 0 < x_1 < a \}$. Với $u \in C_c^\infty(U)$ và $x' = (x_2, \ldots, x_n)$ cố định, @ex:qfrm-friedrichs-interval, sau khi đổi tỉ lệ, cho $\int_0^a |\partial_1 u|^2 \, dx_1 \ge \frac{\pi^2}{a^2} \int_0^a |u|^2 \, dx_1$. Lấy tích phân theo $x'$ thì được $q_U(u) \ge \frac{\pi^2}{a^2} \lVert u \rVert^2$ trên lõi của dạng $C_c^\infty(U)$, nên $\lambda_1 \ge \pi^2 / a^2$. Một tập bị chặn $U$ nằm giữa hai siêu phẳng như vậy, nên $\lambda_1 > 0$.
:::

::: proposition prop:qfrm-domain-inclusion (Tính đơn điệu theo miền)
Cho $U \subset V$ là các tập mở. Phép thác triển bởi $0$ đưa $Q_U$ vào $Q_V$, với $q_V(u) = q_U(u)$, và $\inf \sigma(-\Delta_V) \le \inf \sigma(-\Delta_U)$.
:::

Chứng minh là @exr:qfrm-domain-inclusion. Chương 9 mở rộng bất đẳng thức này cho mọi trị riêng bằng nguyên lý min-max.

::: example ex:qfrm-box (Một hình hộp)
Cho $R = (0, a_1) \times \cdots \times (0, a_n)$ và, với $k = (k_1, \ldots, k_n)$ trong đó $k_j \ge 1$,
$$ e_k(x) = \prod_{j=1}^n \sqrt{2 / a_j} \, \sin(k_j \pi x_j / a_j) , \qquad \lambda_k = \pi^2 \sum_{j=1}^n \frac{k_j^2}{a_j^2} . $$
Mỗi nhân tử là một giới hạn trong $H^1$ của các hàm $\varphi_{j, m} \in C_c^\infty(0, a_j)$ (@ex:qfrm-friedrichs-interval), và các tích $\prod_j \varphi_{j, m}(x_j) \in C_c^\infty(R)$ hội tụ tới $e_k$ trong $H^1$. Vậy $e_k \in Q_R$, và $e_k \in D(-\Delta_R)$ theo @eq:qfrm-dirichlet-domain. Các $e_k$ lập thành một hệ đầy đủ. Nếu $f \perp e_k$ với mọi $k$, thì theo định lý Fubini, $x_1 \mapsto \int f(x_1, x') \prod_{j \ge 2} \sin(k_j \pi x_j / a_j) \, dx'$ trực giao với mọi $\sin(k_1 \pi x_1 / a_1)$. Vậy hàm này triệt tiêu theo tính đầy đủ của hệ các hàm sin (@ex:spub-dirichlet-interval, đổi tỉ lệ sang $(0, a_1)$), và quy nạp theo $n$ cho $f = 0$. Với hình vuông đơn vị, các trị riêng là $\pi^2 (j^2 + k^2)$ (@fig:qfrm-dirichlet-square).
:::

::: figure fig:qfrm-dirichlet-square {fig=n12-qfrm-dirichlet-square width=0.95}
Sáu hàm riêng Dirichlet đầu tiên $\sin j\pi x \sin k\pi y$ của hình vuông đơn vị, với $(j, k) = (1, 1), (1, 2), (2, 1), (2, 2), (1, 3), (3, 1)$. Dưới mỗi hình vuông là trị riêng $\pi^2 (j^2 + k^2)$, các dấu được tô bằng hai màu và các đường nút có màu đen.
:::

::: example ex:qfrm-disk (Hình tròn, chỉ nêu tên)
Với hình tròn đơn vị, phương pháp tách biến cho các hàm riêng $J_m(j_{m,k} r) \cos m\theta$ và $J_m(j_{m,k} r) \sin m\theta$. Ở đây $j_{m,k}$ là không điểm dương thứ $k$ của hàm Bessel $J_m$, và các trị riêng là $j_{m,k}^2$; ta không chứng minh điều này. Trị riêng đầu tiên là $j_{0,1}^2 \approx 5.7832$, nhỏ hơn giá trị $2\pi$ của hình vuông có cùng diện tích. Theo bất đẳng thức Faber-Krahn, hình tròn có trị riêng đầu tiên nhỏ nhất trong các miền có cùng diện tích.
:::

::: example ex:qfrm-punctured (Không gian bỏ đi một điểm)
Cho $U = \mathbb{R}^n \setminus \{0\}$ với $n \ge 2$, nên $L^2(U) = L^2(\mathbb{R}^n)$. Chọn $\eta_\varepsilon \in C_c^\infty(\mathbb{R}^n)$ với $0 \le \eta_\varepsilon \le 1$, $\eta_\varepsilon = 1$ gần $0$, giá nằm trong hình cầu bán kính $\varepsilon$, và $\int |\nabla \eta_\varepsilon|^2 \to 0$. Với $n \ge 3$, cố định một hàm trơn $\eta$ có giá trong hình cầu đơn vị, $0 \le \eta \le 1$ và $\eta = 1$ gần $0$, rồi lấy $\eta_\varepsilon(x) = \eta(x / \varepsilon)$, với $\int |\nabla \eta_\varepsilon|^2 = \varepsilon^{n-2} \int |\nabla \eta|^2$. Với $n = 2$, lấy $\eta_\varepsilon(x) = \psi(\log |x| / \log \varepsilon)$ với $\varepsilon < 1$, trong đó $\psi$ trơn, bằng $0$ trên $(-\infty, 1]$ và bằng $1$ trên $[2, \infty)$. Khi đó $\eta_\varepsilon = 1$ khi $|x| \le \varepsilon^2$, $|\nabla \eta_\varepsilon| \le \lVert \psi' \rVert_\infty / (|x| \log(1/\varepsilon))$, và
$$ \int |\nabla \eta_\varepsilon|^2 \le \frac{\lVert \psi' \rVert_\infty^2}{\log^2 (1/\varepsilon)} \int_{\varepsilon^2 < |x| < \varepsilon} \frac{dx}{|x|^2} = \frac{2\pi \lVert \psi' \rVert_\infty^2}{\log (1/\varepsilon)} \to 0 . $$
Với $\varphi \in C_c^\infty(\mathbb{R}^n)$, hàm $(1 - \eta_\varepsilon) \varphi$ nằm trong $C_c^\infty(U)$, và $\eta_\varepsilon \varphi \to 0$ trong $H^1$, vì $\lVert \nabla(\eta_\varepsilon \varphi) \rVert \le \lVert \nabla \varphi \rVert_\infty \lVert \eta_\varepsilon \rVert + \lVert \varphi \rVert_\infty \lVert \nabla \eta_\varepsilon \rVert$. Vậy $Q_U$ chứa lõi của dạng $C_c^\infty(\mathbb{R}^n)$, $Q_U = H^1(\mathbb{R}^n)$, và theo @thm:qfrm-representation, $-\Delta_U = -\Delta_{\mathbb{R}^n}$: một màng rung không cảm nhận được một điểm. Với $n = 1$ điều này sai: $u(0)$ liên tục trên $H^1(\mathbb{R})$ (@ex:qfrm-point-form), nên $Q_U$ chứa trong $\{ u \in H^1(\mathbb{R}) : u(0) = 0 \}$. Không gian này còn bằng toàn bộ tập đó. Thật vậy, theo @exr:qfrm-half-line-friedrichs, thu hẹp của một hàm $u$ như vậy trên mỗi nửa đường thẳng là một giới hạn trong $H^1$ của các hàm thử trên chính nửa đường thẳng đó. Vậy $-\Delta_U$ là tổng của hai bản sao của toán tử trên nửa đường thẳng $A_D^{+}$ của Chương 4.
:::

Điều kiện Neumann cần một miền xác định của dạng lớn hơn. Gọi $H^1(R)$ là tập các $u \in L^2(R)$ mà các đạo hàm theo nghĩa phân bố $\partial_j u$ nằm trong $L^2(R)$.

::: proposition prop:qfrm-neumann-box (Toán tử Laplace Neumann của một hình hộp)
Cho $R$ là hình hộp của @ex:qfrm-box và, với $k_j \ge 0$, đặt $c_k(x) = \prod_j \nu_j \cos(k_j \pi x_j / a_j)$ với $\nu_j = a_j^{-1/2}$ khi $k_j = 0$ và $\nu_j = (2/a_j)^{1/2}$ khi $k_j \ge 1$, và $\mu_k = \pi^2 \sum_j k_j^2 / a_j^2$.

1. Các $c_k$ lập thành một dãy trực chuẩn đầy đủ trong $L^2(R)$.
2. Hàm $u \in L^2(R)$ nằm trong $H^1(R)$ khi và chỉ khi $\sum_k \mu_k |\langle c_k, u \rangle|^2 < \infty$, và khi đó $\int_R |\nabla u|^2 = \sum_k \mu_k |\langle c_k, u \rangle|^2$.
3. Dạng $\int_R |\nabla u|^2$ trên $H^1(R)$ là đóng. Toán tử của nó, toán tử Laplace Neumann $-\Delta_R^N$, có các vectơ riêng $c_k$ với các trị riêng $\mu_k$, cận dưới $0$ và giải thức compact.
:::

Chứng minh là @exr:qfrm-neumann-box. Dạng này không có điều kiện biên nào, nhưng $D(-\Delta_R^N)$ thỏa mãn $\partial_\nu u = 0$ trên các mặt, một điều kiện tự nhiên.

Để cắt bỏ các giá trị nhỏ của một hàm thực, với $\varepsilon > 0$ ta dùng
$$ G_\varepsilon(s) = \operatorname{sign}(s) \, g_\varepsilon(|s|) , \qquad g_\varepsilon(r) = \begin{cases} 0 , & r \le \varepsilon , \\ (r - \varepsilon)^2 / (2\varepsilon) , & \varepsilon \le r \le 2\varepsilon , \\ r - \frac32 \varepsilon , & r \ge 2\varepsilon . \end{cases} $$ {#eq:qfrm-cutoff}
Khi đó $G_\varepsilon$ thuộc lớp $C^1$ với $0 \le G_\varepsilon' \le 1$, $G_\varepsilon = 0$ trên $[-\varepsilon, \varepsilon]$, và $|G_\varepsilon(s) - s| \le 2\varepsilon$.

::: check chk:qfrm-dirichlet
1. Cho $v = \chi w$ trên hình chữ L như trong @sec:qfrm-opening. Chứng minh rằng $v \in Q_U$: các hàm $\chi G_\varepsilon(w)$, với $G_\varepsilon$ của @eq:qfrm-cutoff, thuộc lớp $C^1$ với giá compact trong $U$, và các gradient của chúng hội tụ trong $L^2$.
2. Chứng minh rằng $\lambda_1$ của hình chữ L nằm giữa $\pi^2 / 2$ và $5\pi^2 / 4$, bằng @prop:qfrm-domain-inclusion với hình chữ nhật $(-1, 1) \times (0, 1)$ nằm trong nó và hình vuông $(-1, 1)^2$ bao quanh nó.
:::
