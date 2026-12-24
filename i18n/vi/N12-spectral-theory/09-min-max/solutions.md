---
title: "Lời giải"
source: content/N12-spectral-theory/09-min-max/solutions.md
source_hash: "6b476cfd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mmax-opening
1. Đặt $I_j = \int x^{2j} e^{-ax^2} \, dx$, nên $I_{j+1} = \frac{2j+1}{2a} I_j$. Với $u = x e^{-ax^2/2}$, $\lVert u \rVert^2 = I_1$, $u' = (1 - a x^2) e^{-ax^2/2}$ cho $\lVert u' \rVert^2 = I_0 - 2a I_1 + a^2 I_2 = \frac{3a}{2} I_1$, và $\lVert x^2 u \rVert^2 = I_3 = \frac{15}{4a^2} I_1$. Đạo hàm $\frac32 - \frac{15}{2a^3}$ của thương bằng $0$ tại $a^3 = 5$, ở đó giá trị là $\frac32 5^{1/3} + \frac34 5^{1/3} = \frac94 \cdot 5^{1/3} \approx 3.8475$.
2. Không gian sinh bởi hàm Gauss chẵn tốt nhất và hàm thử lẻ tốt nhất. Hai hàm này trực giao trong $L^2$, và cũng trực giao đối với $q$, vì $u_1' \overline{u_2'}$ và $x^4 u_1 \overline{u_2}$ là các hàm lẻ. Vậy trên không gian sinh bởi chúng, thương là một trung bình có trọng số của $1.0817$ và $3.8475$, không quá $3.8475$, và @eq:mmax-mu với $k = 2$ cho $\mu_2 \le 3.85$.
:::

::: answer chk:mmax-principle
1. $\sigma(A) = [0, 1]$ không có điểm cô lập, nên $\sigma_{ess}(A) = [0, 1]$ và $\Sigma = 0$. Không có trị riêng nào ở dưới $0$, nên theo phần 2 của @thm:mmax-min-max mọi $\mu_k(A) = 0$. Với $u \ne 0$, $q(u) = \int_0^1 x |u|^2 \, dx > 0$, nên cận trên đúng trên mọi không gian con $L \ne 0$ là một số dương, và cận dưới đúng $0$ không đạt được.
2. Với giải thức compact, $\sigma_{ess}(A) = \emptyset$, nên $\Sigma = \infty$, mọi $\mu_k$ là một trị riêng, và $\mu_k \to \Sigma = \infty$ theo @thm:mmax-min-max.
:::

::: answer chk:mmax-consequences
1. $N(\lambda, A)$ là số các $k \ge 1$ với $\pi k < \sqrt\lambda$ khi $\lambda > 0$, và bằng $0$ khi $\lambda \le 0$. Vì $\sqrt{100}/\pi \approx 3.18$ nên $N(100, A) = 3$.
2. Cho $L \subset Q(A')$ có $q'(u) < \lambda \lVert u \rVert^2$ với mọi $u \in L$, $u \ne 0$. Khi đó $L \subset Q(A)$ và $q(u) \le q'(u) < \lambda \lVert u \rVert^2$. Vậy mọi không gian con được tính cho $A'$ trong @lem:mmax-glazman cũng được tính cho $A$, và $N(\lambda, A') \le N(\lambda, A)$.
:::

::: answer chk:mmax-bracketing
1. Các trị riêng Dirichlet của mỗi mảnh là $\pi^2 k^2$, $k \ge 1$, và các trị riêng Neumann là $\pi^2 k^2$, $k \ge 0$. Vậy $N_D(\lambda) = 2 \# \{ k \ge 1 : \pi^2 k^2 < \lambda \}$ và $N_N(\lambda) = 2 \# \{ k \ge 0 : \pi^2 k^2 < \lambda \}$. Với $(0, 2)$, các trị riêng là $\pi^2 k^2 / 4$. Tại $\lambda = 50$, $\lambda / \pi^2 \approx 5.07$, nên $N_D = 4$, $N(\lambda, -\Delta_{(0,2)}) = 4$ ($k = 1, \ldots, 4$), số đếm Neumann của $(0, 2)$ là $5$ ($k = 0, \ldots, 4$) và $N_N = 6$: $4 \le 4 \le 5 \le 6$.
2. Mỗi mảnh Neumann có trị riêng $0$, nên $N_N(\lambda) \ge m$ với mọi $\lambda > 0$. Một cận dưới $\mu_1 \ge \lambda$ cần có $N(\lambda) = 0$, và $N(\lambda) \le N_N(\lambda)$ không bao giờ cho điều đó.
:::

::: answer chk:mmax-ritz
1. $e^{-x^2/2}$ và $x^2 e^{-x^2/2}$ sinh ra cùng không gian với các hàm Hermite $g_0$ và $g_2$, là các vectơ riêng với các trị riêng $1$ và $5$. Trong cơ sở trực chuẩn $g_0, g_2$, phép nén là $\operatorname{diag}(1, 5)$, nên các giá trị Ritz là $1$ và $5$, cả hai đều chính xác.
2. $e = \frac{1 + 3}{2} = 2$, $\lVert A u \rVert^2 = \frac{1 + 9}{2} = 5$, và công thức cho $2 - \frac{1}{3} = \frac53 > 1 = \mu_1$. Giả thiết $\nu \le \inf(\sigma(A) \setminus \{ \mu_1 \}) = 3$ không thỏa mãn: $u$ có một thành phần theo $g_1$, và chỉ được dùng $\nu = 5$ trên các hàm chẵn.
:::

::: answer chk:mmax-bound-states
1. Khi các giá chồng lên nhau, các số hạng chéo $\langle \varphi_{R_j}, H \varphi_{R_k} \rangle$ có thể khác $0$, và chúng có thể dương. Khi đó thương trên không gian sinh bởi các hàm này không còn được kiểm soát bởi các thương của từng hàm, và các hàm thậm chí có thể không độc lập tuyến tính.
2. $c = 2$, nên $E(0.01) \approx -\frac{10^{-4}}{4} \cdot 4 = -10^{-4}$. Từ $k \tan k = \kappa$ với $k^2 + \kappa^2 = 0.01$, giá trị chính xác vào khoảng $-0.99 \cdot 10^{-4}$.
:::

::: answer chk:mmax-computing
1. Với $k = 3$, @eq:mmax-quartic-lower cho $\mu_4 \ge \frac34 \cdot 7^{4/3} \approx 10.04 > 10$, nên chỉ có $\mu_1, \mu_2, \mu_3$ có thể nằm dưới $10$.
2. Với $n = 2$, vectơ Ritz là $g_0$, vì $g_1$ lẻ. Khi đó $e = \frac54$ và $\lVert A g_0 \rVert^2 - e^2 = \frac72$, một phần dư lớn so với khoảng hở $\nu - e \approx 2.00$, nên cận là $1.25 - 1.75 = -0.50$.
:::

::: answer chk:mmax-link-n11
1. Với $c \ge 0$, $a(u, u) \ge 0$, và $\langle u, u \rangle_\rho \le \langle u, u \rangle_{\tilde \rho}$, nên thương với $\rho$ ít nhất bằng thương với $\tilde \rho$ với mọi $u$. Lấy giá trị lớn nhất trên $E$ rồi lấy giá trị nhỏ nhất theo $E$.
2. Với giải thức compact, giá trị nhỏ nhất đạt được tại không gian sinh bởi $k$ hàm riêng đầu tiên, và trên một không gian con hữu hạn chiều, thương đạt giá trị lớn nhất trên mặt cầu đơn vị compact. Trong @eq:mmax-mu, khi $\mu_k = \Sigma$, cận dưới đúng không nhất thiết đạt được (@chk:mmax-principle).
:::

::: solution exr:mmax-interval-trial
Với $u = x(1 - x) \in H_0^1(0, 1)$, $\lVert u' \rVert^2 = \int_0^1 (1 - 2x)^2 \, dx = \frac13$ và $\lVert u \rVert^2 = \frac{1}{30}$, nên thương là $10$. Với $u = \sin \pi x + b \sin 3\pi x$, hai số hạng trực giao trong $L^2$ và đối với $q$, nên thương là $\pi^2 \frac{1 + 9 b^2}{1 + b^2}$. Cả hai hàm thuộc $Q(A)$, nên theo @eq:mmax-mu với $k = 1$ các thương của chúng ít nhất là $\mu_1 = \pi^2$; thương thứ hai chỉ bằng $\pi^2$ khi $b = 0$.
:::

::: solution exr:mmax-two-dimensional
$L$ là một trong các không gian con trong @eq:mmax-mu với $k = 2$, nên $\mu_2 \le \sup_L q(u)/\lVert u \rVert^2$. Cho $u = x(1 - x)$ và $v = x(1 - x)(1 - 2x)$. Quanh $x = \frac12$, $u$ chẵn và $v$ lẻ, nên $\langle u, v \rangle = 0$ và $\langle u', v' \rangle = 0$. Với $t = x - \frac12$, $v = -2t(\frac14 - t^2)$, và $\lVert v \rVert^2 = \frac{1}{210}$, $\lVert v' \rVert^2 = \frac15$, nên $v$ có thương $42$. Với $w = \alpha u + \beta v$,
$$ \frac{q(w)}{\lVert w \rVert^2} = \frac{\frac13 |\alpha|^2 + \frac15 |\beta|^2}{\frac1{30} |\alpha|^2 + \frac1{210} |\beta|^2} $$
là một trung bình có trọng số của $10$ và $42$, với giá trị lớn nhất là $42$. Vậy $\mu_2 \le 42$, so với $4\pi^2 \approx 39.48$.
:::

::: solution exr:mmax-intervals
Với $u \in C_c^\infty(a, b)$, mở rộng bằng $0$ của nó thuộc $C_c^\infty(c, d)$ với cùng chuẩn $L^2$ của $u$ và của $u'$. Cả hai không gian là các bao đóng theo chuẩn của $H^1$, nên phép mở rộng đưa $H_0^1(a, b)$ vào $H_0^1(c, d)$ một cách đẳng cự và giữ nguyên $\lVert u' \rVert^2$. Phần 2 của @cor:mmax-monotone cho $\mu_k(c, d) \le \mu_k(a, b)$, tức là $\frac{\pi^2 k^2}{(d - c)^2} \le \frac{\pi^2 k^2}{(b - a)^2}$, đúng vì $d - c \ge b - a$.
:::

::: solution exr:mmax-square-count
Theo @ex:qfrm-box, các hàm $2 \sin \pi j x \sin \pi k y$, $j, k \ge 1$, lập thành một cơ sở trực chuẩn gồm các vectơ riêng với các trị riêng $\pi^2 (j^2 + k^2)$. Vậy $\operatorname{ran} E((-\infty, \lambda))$ sinh bởi các hàm có $\pi^2(j^2 + k^2) < \lambda$, và $N(\lambda)$ đếm các cặp. Với $\lambda = 100$, $j^2 + k^2 < 10.13$ cho $(1,1), (1,2), (2,1), (2,2), (1,3), (3,1)$, nên $N(100) = 6$. Với $\lambda = 200$, $j^2 + k^2 < 20.26$ thêm $(2,3), (3,2), (1,4), (4,1), (3,3), (2,4), (4,2)$, nên $N(200) = 13$. Các giá trị $\lambda / (4\pi)$ là $7.96$ và $15.92$. Các số đếm thấp hơn, với hiệu có bậc của số hạng biên $\sqrt\lambda / \pi$ trong @eq:eei-weyl-two.
:::

::: solution exr:mmax-core
1. $C$ nằm trong $H_0^1(0, 1)$, miền xác định của dạng của toán tử Laplace Dirichlet, và ở đó dạng Neumann là dạng Dirichlet. $C$ là một lõi của dạng Dirichlet, nên theo @prop:mmax-core cho toán tử Laplace Dirichlet, vế phải là trị riêng thứ $k$ của toán tử ấy, $\pi^2 k^2$, trong khi $\mu_k(A) = \pi^2 (k - 1)^2$.
2. Chứng minh ấy xấp xỉ một cơ sở trực chuẩn của một không gian con hữu hạn chiều bất kỳ $L \subset Q(A)$ theo chuẩn của dạng bằng các phần tử của $C$. Điều này không làm được khi $L$ sinh bởi $1$. Ở đây chuẩn của dạng là chuẩn của $H^1(0, 1)$. Bao đóng của $C$ theo chuẩn này là $H_0^1(0, 1)$, các phần tử của nó là những hàm liên tục có giá trị $0$ tại hai đầu, nên $1$ không phải là một giới hạn. Vậy $C$ không phải là một lõi của dạng của $A$.
:::

::: solution exr:mmax-monotone
1. Cho $C \subset Q(A)$ là một lõi của dạng $q'$ với $q \le q'$ trên $C$. Theo @prop:mmax-core cho $A'$, $\mu_k(A')$ là cận dưới đúng của $\sup_L q'(u)/\lVert u \rVert^2$ trên các không gian con $L \subset C$ có số chiều $k$. Mỗi $L$ như thế nằm trong $Q(A)$, nên theo @eq:mmax-mu $\mu_k(A) \le \sup_L q(u) / \lVert u \rVert^2 \le \sup_L q'(u)/\lVert u \rVert^2$. Lấy cận dưới đúng theo $L$. Nếu $A \le A'$, lấy $C = Q(A')$.
2. Theo @prop:qfrm-domain-inclusion, phép mở rộng bằng $0$ là một ánh xạ tuyến tính đơn ánh $Q_U \to Q_V$ giữ nguyên chuẩn và dạng. Nó đưa mọi không gian con $L \subset Q_U$ có số chiều $k$ thành một không gian con của $Q_V$ có số chiều $k$ với cùng các thương, nên $\mu_k(-\Delta_V) \le \sup_L q_U(u)/\lVert u \rVert^2$. Lấy cận dưới đúng theo $L$.
:::

::: solution exr:mmax-ritz
Với $u = \sum_j c_j \varphi_j$, $q(u) = \langle c, h c \rangle$ và $\lVert u \rVert = |c|$. Cho $c^{(1)}, \ldots, c^{(k)}$ là các vectơ riêng trực chuẩn của $h$ ứng với $\nu_1, \ldots, \nu_k$, và cho $M \subset L$ là không gian sinh bởi các $u$ tương ứng. Nó có số chiều $k$, và $\langle c, h c \rangle \le \nu_k |c|^2$ trên đó, nên @eq:mmax-mu cho $\mu_k(A) \le \nu_k$. Với $L \subset L'$, bổ sung cơ sở của $L$ thành một cơ sở trực chuẩn của $L'$. Khi đó $h$ là khối $n \times n$ phía trên bên trái của ma trận $h'$ của $L'$. Theo @thm:man-courant-fischer, $\nu'_k$ là giá trị nhỏ nhất, trên các không gian con có số chiều $k$ của $\mathbb{C}^{n'}$, của thương Rayleigh lớn nhất của $h'$. Các không gian con của $\mathbb{C}^n \times \{ 0 \}$ cho các giá trị ứng với $h$, nên $\nu'_k \le \nu_k$.
:::

::: solution exr:mmax-hydrogen
1. Theo @thm:cvar-polar, $\int_{\mathbb{R}^3} f(|x|) \, dx = 4\pi \int_0^\infty r^2 f(r) \, dr$. Vậy $\lVert u_a \rVert^2 = 4\pi \int_0^\infty r^2 e^{-ar^2} \, dr = (\pi/a)^{3/2}$. Vì $\nabla u_a = -a x u_a$ và mỗi tọa độ đóng góp $\frac{1}{2a} \lVert u_a \rVert^2$ nên $\lVert \nabla u_a \rVert^2 = a^2 \cdot \frac{3}{2a} \lVert u_a \rVert^2 = \frac{3a}{2} \lVert u_a \rVert^2$. Cuối cùng $\int |u_a|^2 / |x| \, dx = 4\pi \int_0^\infty r e^{-ar^2} \, dr = 2\pi/a$.
2. Với $u = e^{-b|x|}$, $\lVert u \rVert^2 = 4\pi \int_0^\infty r^2 e^{-2br} \, dr = \pi / b^3$, $|\nabla u| = b u$ cho $\lVert \nabla u \rVert^2 = \pi / b$, và $\int u^2 / |x| \, dx = 4\pi \int_0^\infty r e^{-2br} \, dr = \pi / b^2$. Vậy thương là $b^2 - b$, nhỏ nhất tại $b = \frac12$ với giá trị $-\frac14$. Với $r > 0$, $\Delta u = u'' + \frac2r u' = (b^2 - \frac{2b}{r}) u$, nên $-\Delta u - u/|x| = (-b^2 + \frac{2b - 1}{r}) u = -\frac14 u$ khi $b = \frac12$. Hàm này là hàm Lipschitz có gradient bị chặn, nên $\Delta u$ tính ở trên cũng là $\Delta u$ theo nghĩa phân bố trên $\mathbb{R}^3$, và nó thuộc $L^2$ vì $1/r^2$ khả tích gần $0$. Vậy $u \in H^2(\mathbb{R}^3) = D(H)$ và $H u = -\frac14 u$.
:::

::: solution exr:mmax-triangle
1. $T \subset S$, nên phần 2 của @cor:mmax-monotone áp dụng được.
2. Gọi hàm này là $w$. Mỗi số hạng bằng $0$ trên $x = 0$, $y = 0$, $x = 1$ và $y = 1$, và $w(x, x) = 0$, nên $w$ bằng $0$ trên $\partial T$, biên này nằm trên $y = 0$, $x = 1$ và $y = x$. Cả hai số hạng thỏa mãn $-\Delta w = \pi^2 (j^2 + k^2) w$. Hàm này trơn trên $\bar T$ và bằng $0$ trên biên của tập lồi $T$, nên $w \in Q_T$. Tích phân từng phần cho $q_T(v, w) = \langle v, -\Delta w \rangle$ với $v \in C_c^\infty(T)$, và do tính trù mật cũng với $v \in Q_T$, nên phần 4 của @thm:qfrm-representation cho $w \in D(-\Delta_T)$ với trị riêng $\pi^2(j^2 + k^2)$. Giá trị nhỏ nhất là $5\pi^2$, với $j = 2$, $k = 1$.
3. Với $u \in C_c^\infty(T)$, mở rộng $\tilde u$ thuộc $C_c^\infty(S)$, vì giá của $u$ cách đường chéo một khoảng dương, và $\lVert \tilde u \rVert^2 = 2 \lVert u \rVert^2$, $q_S(\tilde u) = 2 q_T(u)$. Do tính trù mật, phép mở rộng đưa $Q_T$ vào các hàm phản đối xứng của $Q_S$ với cùng các thương. Khai triển $\tilde u = \sum 2 c_{jk} \sin \pi j x \sin \pi k y$ như trong @ex:qfrm-box. Tính phản đối xứng cho $c_{kj} = -c_{jk}$, nên $c_{jj} = 0$, và theo @eq:mmax-form-measure
$$ q_S(\tilde u) = \sum_{j, k} \pi^2 (j^2 + k^2) |c_{jk}|^2 \ge 5\pi^2 \sum_{j, k} |c_{jk}|^2 = 5\pi^2 \lVert \tilde u \rVert^2 . $$
Vậy $q_T(u) \ge 5\pi^2 \lVert u \rVert^2$ trên $Q_T$, và $\mu_1(-\Delta_T) \ge 5\pi^2$. Cùng với phần 2, $\mu_1(-\Delta_T) = 5\pi^2$.
:::

::: solution exr:mmax-temple
Theo @prop:spub-integral, $\int t \, d\mu_u = e$ và $\int t^2 \, d\mu_u = \lVert A u \rVert^2 = \delta^2 + e^2$.

1. $\int (t - \alpha)(t - \beta) \, d\mu_u = \delta^2 + e^2 - (\alpha + \beta) e + \alpha\beta = \delta^2 - (e - \alpha)(\beta - e)$. Hàm dưới dấu tích phân $\ge 0$ ở bên ngoài $(\alpha, \beta)$. Nếu $\mu_u((\alpha, \beta)) = 0$ thì tích phân $\ge 0$ và $\delta^2 \ge (e - \alpha)(\beta - e)$.
2. Trên $\sigma(A) \subset (-\infty, \alpha] \cup \{ \mu \} \cup [\beta, \infty)$, cả $(t - \mu)(t - \beta)$ và $(t - \mu)(t - \alpha)$ đều $\ge 0$. Lấy tích phân thì được $\delta^2 + e^2 - (\mu + \beta) e + \mu\beta \ge 0$, tức là $\mu(\beta - e) \ge \beta e - e^2 - \delta^2$, nên $\mu \ge e - \frac{\delta^2}{\beta - e}$. Tương tự, $\mu (e - \alpha) \le e^2 + \delta^2 - \alpha e$, nên $\mu \le e + \frac{\delta^2}{e - \alpha}$.
3. Nếu $\alpha < \inf \sigma(A)$ thì điều kiện nói rằng $\mu = \mu_1 = \inf \sigma(A)$ và $\beta \le \inf(\sigma(A) \setminus \{ \mu_1 \})$, và $e > \alpha$ luôn đúng. Với $\beta = \nu$, bất đẳng thức bên trái là @eq:mmax-temple.
:::

::: solution exr:mmax-square-well
1. $\varphi_j$ liên tục, trơn từng khúc và bằng $0$ bên ngoài $(-1, 1)$, nên $\varphi_j \in H^1(\mathbb{R}) = Q(H_\lambda)$. Trên $(-1, 1)$, đây là các hàm riêng Dirichlet với các trị riêng $(j\pi/2)^2$, trực giao trong $L^2$ và đối với $\int u' \bar v'$. Với $u = \sum c_j \varphi_j$ lấy trên các $j$ có $j\pi/2 < \sqrt\lambda$, $q(u) = \sum |c_j|^2 ((j\pi/2)^2 - \lambda) \lVert \varphi_j \rVert^2 < 0$ nếu $u \ne 0$, và @lem:mmax-glazman với mức $0$ cho cận này.
2. $H_\lambda$ giao hoán với $u(x) \mapsto u(-x)$, nên mỗi không gian riêng chứa một hàm riêng chẵn hoặc lẻ $u \in H^2 \subset C^1$. Bên ngoài $[-1, 1]$, $u'' = \kappa^2 u$ và $u \in L^2$ buộc $u = B e^{-\kappa |x|}$, sai khác một dấu ở bên trái, nên $u'(1) = -\kappa u(1)$. Ở bên trong, $u'' = -(\lambda - \kappa^2) u$. Nếu $\lambda - \kappa^2 \le 0$ thì $(u^2)'' = 2u'^2 + 2 u u'' \ge 0$ trên $\mathbb{R}$, $u^2$ lồi và dần tới $0$, nên $u = 0$. Vậy $k^2 = \lambda - \kappa^2 \in (0, \lambda)$, và $u = \cos kx$ hoặc $u = \sin kx$ trên $(-1, 1)$. Điều kiện tại $1$ là $-k \sin k = -\kappa \cos k$, tức là $k \tan k = \kappa$, hoặc $k \cos k = -\kappa \sin k$, tức là $-k \cot k = \kappa$.
3. Trên $(0, \sqrt\lambda)$, $\kappa(k) = \sqrt{\lambda - k^2}$ giảm. $k \tan k$ chỉ dương khi $k$ thuộc các khoảng $(m\pi, m\pi + \frac\pi2)$, và trên mỗi khoảng ấy nó tăng từ $0$ tới $\infty$, nên $k \tan k - \kappa(k)$ có đúng một không điểm trên mỗi khoảng như thế có $m\pi < \sqrt\lambda$ (tại $k = \sqrt\lambda$, $\kappa = 0$). Tương tự, $-k \cot k = \kappa$ có một nghiệm trên mỗi khoảng $((m + \frac12)\pi, (m+1)\pi)$ có $(m + \frac12)\pi < \sqrt\lambda$. Hai phương trình không thể cùng đúng tại một $k$, vì không thể có $\tan^2 k = -1$, nên mỗi nghiệm là một trị riêng đơn. Số đếm là số các $j \ge 0$ với $j\pi/2 < \sqrt\lambda$: $j = 2m$ chẵn ứng với $\cos$ và $j = 2m + 1$ lẻ ứng với $\sin$. Phần 1 tìm được tất cả trừ một trị riêng.
:::

::: solution exr:mmax-weak-existence
Như trong @sec:mmax-bound-states, $V \in L^2$, nên $H_\lambda$ tự liên hợp trên $H^2$ với $\sigma_{ess} = [0, \infty)$ và dạng $\lVert u' \rVert^2 + \lambda \int V |u|^2$ trên $H^1$. Với $u = e^{-\varepsilon |x|}$, $\lVert u \rVert^2 = 1/\varepsilon$ và $\lVert u' \rVert^2 = \varepsilon$, nên
$$ \frac{q_\lambda(u)}{\lVert u \rVert^2} = \varepsilon^2 + \lambda \varepsilon \, I(\varepsilon) , \qquad I(\varepsilon) = \int V e^{-2\varepsilon |x|} \, dx . $$
Vì $|V e^{-2\varepsilon|x|}| \le |V|$ nên định lý hội tụ bị trội (@thm:mct-dominated) cho $I(\varepsilon) \to -c$ khi $\varepsilon \to 0$. Cố định $\lambda$ và lấy $\varepsilon < \lambda c/2$ nhỏ đến mức $I(\varepsilon) < -c/2$. Khi đó thương $< \varepsilon(\varepsilon - \lambda c/2) < 0$, nên $\mu_1(H_\lambda) < 0$ là một trị riêng theo @thm:mmax-min-max. Với $\varepsilon = \lambda c/2$, thương là $\frac{\lambda^2 c^2}{4} + \frac{\lambda^2 c}{2} I(\lambda c/2) = -\frac{\lambda^2 c^2}{4} + o(\lambda^2)$.
:::

::: solution exr:mmax-two-dimensions
1. $V$ bị chặn và có giá compact, nên $V \in L^2(\mathbb{R}^2)$, và @thm:essp-schrodinger với $n = 2$ áp dụng được. Như trong @sec:mmax-bound-states, dạng là $\lVert \nabla u \rVert^2 + \lambda \int V |u|^2$ trên $H^1(\mathbb{R}^2)$.
2. $\varphi$ là hàm Lipschitz có giá compact, nên $\varphi \in H^1$, và $\nabla \varphi = -x / (|x|^2 \log R)$ trên $1 < |x| < R$. Vậy $\lVert \nabla \varphi \rVert^2 = \int_1^R \frac{2\pi r}{r^2 \log^2 R} \, dr = \frac{2\pi}{\log R}$. Vì $0 \le \varphi \le 1$ và giá nằm trong hình tròn bán kính $R$ nên $\lVert \varphi \rVert^2 \le \pi R^2$.
3. $\varphi = 1$ trên giá của $V$, nên $q(\varphi) = \frac{2\pi}{\log R} - \lambda c$. Với $\log R = \frac{4\pi}{\lambda c}$, $q(\varphi) = -\frac{\lambda c}{2}$, và $\mu_1(H) \le q(\varphi)/\lVert \varphi \rVert^2 \le -\frac{\lambda c}{2\pi R^2} = -\frac{\lambda c}{2\pi} e^{-8\pi/(\lambda c)}$. Vì $\sigma_{ess}(H) = [0, \infty)$ nên đây là một trị riêng âm. Simon [@simon1976] chứng minh rằng $\log(-E) \sim -4\pi/(\lambda c)$ khi $\lambda \to 0$, nên số mũ $8\pi$ không phải là tốt nhất. Cách chọn $\log R = 2\pi(1 + \theta)/(\lambda c)$ cho $E \le -\frac{\lambda c \theta}{\pi (1 + \theta)} e^{-4\pi(1 + \theta)/(\lambda c)}$ với mọi $\theta > 0$.
4. Trong hai chiều, $\lVert \nabla u \rVert^2$ bất biến dưới $u(x) \mapsto u(x/R)$. Với $u = e^{-\varepsilon |x|}$, $\lVert \nabla u \rVert^2 = \frac\pi2$ với mọi $\varepsilon$, nên $q(u) \to \frac\pi2 - \lambda c$, chỉ âm khi $\lambda c > \frac\pi2$. Hàm lôgarit làm cho động năng nhỏ.
:::

::: solution exr:mmax-weyl-box
1. Các trị riêng Dirichlet của $R$ là $\pi^2 (j^2/a^2 + k^2/b^2)$ với $j, k \ge 1$, và các trị riêng Neumann cũng theo công thức ấy với $j, k \ge 0$ (@ex:qfrm-box, @prop:qfrm-neumann-box). Cho $Z = \{ (x, y) : x, y > 0, \ x^2/a^2 + y^2/b^2 < \lambda/\pi^2 \}$, có diện tích $\frac{ab}{4\pi} \lambda$. Một điểm $(j, k)$ với $j, k \ge 1$ trong $Z$ là góc trên bên phải của một hình vuông đơn vị nằm trong $Z$, nên số đếm Dirichlet không quá diện tích này. Các hình vuông đơn vị có góc dưới bên trái $(j, k)$, $j, k \ge 0$, $j^2/a^2 + k^2/b^2 < \lambda/\pi^2$, phủ $Z$, nên số đếm Neumann ít nhất bằng diện tích này. Hai số đếm khác nhau ở các điểm có $j = 0$ hoặc $k = 0$, nhiều nhất là $(a + b)\sqrt\lambda/\pi + 1$ điểm. Vậy cả hai bằng $\frac{ab}{4\pi}\lambda + O(\sqrt\lambda)$.
2. Cho $U$ gồm $m$ hình vuông $R_1, \ldots, R_m$ cạnh $s$, nên $|U| = m s^2$, và $W = U$. Phần 1 của @thm:mmax-bracketing cho $N_D(\lambda) \le N(\lambda, -\Delta_U)$ và phần 2 cho $N(\lambda, -\Delta_U) \le N_N(\lambda)$. Theo phần 1 của bài tập này, cả $N_D$ và $N_N$ bằng $m (\frac{s^2}{4\pi}\lambda + O(\sqrt\lambda)) = \frac{|U|}{4\pi}\lambda + O(\sqrt\lambda)$. Chia cho $\lambda$.
3. Cho $U_j^-$ là phần trong của hợp các hình vuông đóng của lưới nằm trong $U$, và $U_j^+$ là phần trong của hợp các hình vuông đóng của lưới cắt $\bar U$. Khi đó $U_j^- \subset U \subset U_j^+$, và tính đơn điệu theo miền dưới dạng $N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_V)$ với $U \subset V$ cho $N(\lambda, -\Delta_{U_j^-}) \le N(\lambda, -\Delta_U) \le N(\lambda, -\Delta_{U_j^+})$. Theo phần 2, giới hạn dưới và giới hạn trên của $N(\lambda, -\Delta_U)/\lambda$ nằm giữa $|U_j^-|/(4\pi)$ và $|U_j^+|/(4\pi)$. Một hình vuông đóng cắt $\bar U$ và không nằm trong $U$ là tập liên thông, chứa các điểm của $\bar U$ và của phần bù của $U$, nên nó cắt $\partial U$. Vậy $|U_j^+| - |U_j^-| \to 0$, và cả hai dần tới $|U|$.
:::

::: solution exr:mmax-fischer1905
1. Viết $\rho(u) = q(u)/\lVert u \rVert^2$. Cố định $y_1, \ldots, y_{k-1}$ và một không gian con $L \subset Q(A)$ có số chiều $k$. Các điều kiện $u \perp y_j$ cắt ra một không gian con của $L$ có số chiều $\ge 1$, nên cận dưới đúng ở vế phải không quá $\rho(u) \le \sup_L \rho$ với một $u \in L$ nào đó. Lấy cận dưới đúng theo $L$ rồi lấy cận trên đúng theo các $y_j$ thì được "$\ge$". Với "$\le$", cho $\varepsilon > 0$ và $P = E((-\infty, \mu_k - \varepsilon))$. Theo @eq:mmax-counting-mu, $\dim \operatorname{ran} P = N(\mu_k - \varepsilon, A) \le k - 1$, nên ta có thể chọn $y_1, \ldots, y_{k-1}$ sinh ra $\operatorname{ran} P$. Nếu $u \in Q(A)$ trực giao với chúng thì $\mu_u$ tập trung trên $[\mu_k - \varepsilon, \infty)$ và theo @eq:mmax-form-measure $\rho(u) \ge \mu_k - \varepsilon$. Cho $\varepsilon \to 0$.
2. Bất đẳng thức thứ nhất đúng vì có ít không gian con thử hơn trong @eq:mmax-mu. Với bất đẳng thức thứ hai, cho $L \subset Q(A)$ có số chiều $k + m$. $m$ điều kiện $u \perp z_j$ cắt ra một không gian con của $L$ có số chiều ít nhất là $k$, và mọi không gian con $k$ chiều $L'$ của nó có $\sup_{L'} \rho \le \sup_L \rho$. Vậy $\mu_k(A; z_1, \ldots, z_m) \le \sup_L \rho$. Lấy cận dưới đúng theo $L$.
:::

::: solution exr:mmax-temple1928
1. Nếu $u = \alpha \varphi_1 + \beta \varphi_\nu$ với các vectơ riêng ứng với $\mu_1$ và $\nu$ thì $\mu_u = |\alpha|^2 \delta_{\mu_1} + |\beta|^2 \delta_\nu$, tích phân trong chứng minh của @thm:mmax-temple bằng $0$, và mọi bước đều là đẳng thức.
2. Nếu có một độ đo như thế thì chứng minh của @thm:mmax-temple cho bất đẳng thức. Giá của nó nằm trong $[\mu_1, \infty)$, nên $\mu_1 \le e$, và nếu $\mu_1 = e$ thì độ đo là $\delta_e$ với $s = e^2$. Ngược lại, cho $e - (s - e^2)/(\nu - e) \le \mu_1 < e$, đặt $t = e + (s - e^2)/(e - \mu_1)$ và $p = (t - e)/(t - \mu_1) \in (0, 1)$. Khi đó $p \delta_{\mu_1} + (1 - p) \delta_t$ có trung bình $e$ và phương sai $p(1 - p)(t - \mu_1)^2 = (t - e)(e - \mu_1) = s - e^2$, và $t \ge \nu$ chính là bất đẳng thức đã giả thiết.
3. Cho $m$ là giá trị Temple $e - (s - e^2)/(\nu - e)$, và lấy $t$ và $p$ của phần 2 với $\mu_1 = m$, nên $t = \nu$. Trên $\mathbb{C}^2$, cho $A = \operatorname{diag}(m, \nu)$ và $u = (\sqrt p, \sqrt{1 - p})$. Khi đó $\langle u, A u \rangle = e$, $\lVert A u \rVert^2 = s$, $\nu \le \inf(\sigma(A) \setminus \{ m \})$, và $\mu_1 = m$. Một cận dưới hợp lệ chỉ phụ thuộc vào $e$, $s$ và $\nu$ phải $\le m$ ở đây, nên nó không tốt hơn cận Temple.
:::

::: solution exr:mmax-compute-quartic
Với $\nu = \frac34 \cdot 3^{4/3} \approx 3.2450615332$, `Quartic` cho các cận $1.25$ và $-0.504$ khi $n = 2$, và $1.071091654200$ và $0.904398942895$ khi $n = 4$, nên $n = 4$ là số $n$ chẵn nhỏ nhất có cận dưới dương (và $n = 3$ là số nhỏ nhất trong mọi $n$). Khoảng cách giữa hai cận là $1.5 \cdot 10^{-5}$ tại $n = 24$ và $3.8 \cdot 10^{-6}$ tại $n = 26$, ở đó các cận là $1.060362156663$ và $1.060358352786$, nên $n = 26$ là số $n$ chẵn nhỏ nhất mà hai cận khớp nhau với sai số $10^{-5}$. Tại $n = 30$, khoảng cách là $6.1 \cdot 10^{-6}$: các cận dưới không tăng đều đặn, và hai cận khớp nhau với sai số $10^{-6}$ lần đầu tại $n = 34$.

Giá trị đúng của $\mu_2$ chỉ thay đổi mẫu số của @eq:mmax-temple. Khoảng cách từ $e$ tới cận dưới được nhân với $(\nu - e)/(\mu_2 - e)$, bằng $0.797$ khi $n = 4$ và $0.7975$ khi $n$ lớn. Vậy cận dưới tăng từ $0.9044$ lên $0.9383$ tại $n = 4$ và từ $1.0603468962$ lên $1.0603499884$ tại $n = 24$: một phần năm sai số mất đi, còn bậc độ lớn vẫn như cũ. Chính phần dư, không phải $\nu$, quyết định độ chính xác.
:::

::: solution exr:mmax-lean-top
Trên $\mathbb{R}$, `RCLike.re` là ánh xạ đồng nhất, nên mệnh đề của Mathlib trở thành mệnh đề ta cần sau `simp`.

```lean
import Mathlib

open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [FiniteDimensional ℝ E] [Nontrivial E]

/-- The largest Rayleigh quotient of a symmetric operator is an eigenvalue. -/
theorem iSup_rayleigh_hasEigenvalue (T : E →ₗ[ℝ] E) (hT : T.IsSymmetric) :
    Module.End.HasEigenvalue T (⨆ x : { x : E // x ≠ 0 }, ⟪T x, x⟫ / ‖(x : E)‖ ^ 2) := by
  simpa using hT.hasEigenvalue_iSup_of_finiteDimensional
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
