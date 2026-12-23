---
title: "Tính dương"
source: content/N12-spectral-theory/06-quadratic-forms/06-qfrm-positivity.md
source_hash: "2ac5f6fa"
translator: agent
reviewed_by: ""
---

Trên $\mathbb{R}^n$, $e^{t\Delta} f = K_t * f$ với nhân Gauss dương $K_t$ của @def:fpde-heat-kernel. Trên một tập mở tổng quát không có công thức nào cho nhân, và ta đọc tính dương từ dạng.

Cho $\mathcal{H} = L^2(X, \mu)$ với $\mu$ $\sigma$-hữu hạn. Một toán tử bị chặn $T$ bảo toàn tính dương nếu $f \ge 0$ kéo theo $T f \ge 0$ hầu khắp nơi. Khi đó $T$ đưa các hàm thực $f = f^+ - f^-$ thành các hàm thực, và $|T f| \le T |f|$, vì $\operatorname{Re}(e^{i\theta} T f) = T \operatorname{Re}(e^{i\theta} f) \le T |f|$ với $\theta$ thuộc một tập đếm được trù mật. Các giới hạn theo chuẩn của những toán tử như vậy cũng bảo toàn tính dương.

::: theorem thm:qfrm-beurling-deny (Tiêu chuẩn của Beurling và Deny)
Cho $A \ge m$ tự liên hợp trong $L^2(X, \mu)$, với dạng đóng $q$. Các điều sau tương đương.

1. Toán tử $e^{-tA}$ bảo toàn tính dương với mọi $t > 0$.
2. Nếu $u \in Q(q)$, thì $|u| \in Q(q)$ và $q(|u|) \le q(u)$.
3. Toán tử $(\lambda + A)^{-1}$ bảo toàn tính dương với mọi $\lambda > -m$.
:::

Phần 2 là **tiêu chuẩn Beurling-Deny** (@fig:qfrm-beurling-deny).

::: proof
Thay $A$ bởi $A - m$ thì $e^{-tA}$ được nhân với $e^{tm}$, $\lambda$ bị dịch chuyển, và cả hai vế trong phần 2 bị trừ đi $m \lVert u \rVert^2 = m \lVert |u| \rVert^2$, nên ta có thể giả sử $m = 0$.

*1 kéo theo 2.* Đặt $P_t = e^{-tA}$ và $q_t(u) = \frac1t \langle u, (1 - P_t) u \rangle$. Vì $\langle u, P_t u \rangle$ là số thực và $|P_t u| \le P_t |u|$,
$$ \langle u, P_t u \rangle \le \int |u| \, |P_t u| \, d\mu \le \langle |u|, P_t |u| \rangle , $$
nên $q_t(|u|) \le q_t(u) \le q(u)$ với $u \in Q(q)$ theo @eq:qfrm-form-limit, và khi $t \to 0$ cùng phương trình đó cho $|u| \in Q(q)$ và $q(|u|) \le q(u)$.

*2 kéo theo 3.* Cho $\lambda > 0$, $f \ge 0$ và $u = (\lambda + A)^{-1} f$. Dạng đóng $p = q + \lambda \lVert \cdot \rVert^2$ có toán tử là $\lambda + A$, nên $p(v, u) = \langle v, f \rangle$ với $v \in Q(q)$, và
$$ J(v) = p(v) - 2 \operatorname{Re} \langle f, v \rangle = p(v - u) - p(u) . $$
Vì $p(w) \ge \lambda \lVert w \rVert^2$, $u$ là điểm cực tiểu duy nhất của $J$ trên $Q(q)$. Theo phần 2, $p(|u|) \le p(u)$, và vì $f \ge 0$, $\operatorname{Re} \langle f, u \rangle \le \langle f, |u| \rangle$. Vậy $J(|u|) \le J(u)$, do đó $|u| = u$, và $u \ge 0$.

*3 kéo theo 1.* Toán tử $(1 + \frac tn A)^{-n} = (\frac nt)^n (\frac nt + A)^{-n}$ bảo toàn tính dương, và nó dần tới $e^{-tA}$ theo chuẩn theo @prop:ston-euler.
:::

::: figure fig:qfrm-beurling-deny {fig=n12-qfrm-beurling-deny width=0.95}
Hai hàm $u$ trong $H_0^1(0, 1)$ và môđun của chúng, với các năng lượng $\int |u'|^2$. (a) Với $u = \sin 2\pi x$, $|u|$ có một điểm gãy tại $\frac12$ và có cùng năng lượng $2\pi^2$. (b) Hàm $u = \sin(\pi x) e^{2\pi i x}$, vẽ qua phần thực và phần ảo của nó: $|u| = \sin \pi x$ có năng lượng $\pi^2 / 2$, nhỏ hơn $q(u) = 5\pi^2 / 2$.
:::

## Toán tử Laplace Dirichlet

Với $-\Delta_U$ ta cần $|u| \in Q_U$, và sự trội ở dưới cần thêm hai điều nữa. Chứng minh dùng hàm cắt $G_\varepsilon$ của @eq:qfrm-cutoff.

::: lemma lem:qfrm-lattice (Dàn các miền xác định của dạng)
Cho $U \subset \mathbb{R}^n$ là một tập mở.

1. Nếu $u \in Q_U$, thì $|u| \in Q_U$ và $\int |\nabla |u||^2 \le \int |\nabla u|^2$.
2. Nếu $u \in H^1(\mathbb{R}^n)$ triệt tiêu ngoài một tập con compact của $U$, thì $u \in Q_U$. Điều này cũng đúng nếu $u \in H^1(\mathbb{R}^n)$ là hàm thực, liên tục, có giá bị chặn, và $u = 0$ ngoài $U$.
3. Nếu $u \in Q_U$, $w \in H^1(\mathbb{R}^n)$ và $0 \le w \le |u|$, thì $w \in Q_U$.
:::

::: proof
*Phần 1.* Với $u \in C_c^\infty(U)$ và $\varepsilon > 0$, hàm $g = (|u|^2 + \varepsilon^2)^{1/2} - \varepsilon \in C_c^\infty(U)$ có $\nabla g = \operatorname{Re}(\bar u \nabla u) / (|u|^2 + \varepsilon^2)^{1/2}$, nên $|\nabla g| \le |\nabla u|$, và $g \to |u|$ đều khi $\varepsilon \to 0$. Theo @prop:qfrm-lower-semicontinuous, $|u| \in Q_U$ với $q_U(|u|) \le q_U(u)$. Với $u$ tổng quát, lấy $u_k \in C_c^\infty(U)$ với $u_k \to u$ theo chuẩn của dạng. Khi đó $|u_k| \to |u|$ trong $L^2$ và $q_U(|u_k|) \le q_U(u_k) \to q_U(u)$, và lại áp dụng cùng mệnh đề đó.

*Phần 2.* Với một hàm làm trơn $\varphi_\delta$ và $\delta$ nhỏ, $\varphi_\delta * u \in C_c^\infty(U)$, và $\hat \varphi_\delta \hat u \to \hat u$ trong $L^2((1 + |\xi|^2) \, d\xi)$ theo định lý hội tụ bị trội, nên $u \in Q_U$. Với khẳng định thứ hai, trước hết ta chứng minh $G_\varepsilon(u) \in H^1$ với $\nabla G_\varepsilon(u) = G_\varepsilon'(u) \nabla u$. Đặt $u_k = \varphi_{1/k} * u$, dãy này dần tới $u$ trong $H^1$ và, sau khi chuyển sang một dãy con, cả hầu khắp nơi. Khi đó $G_\varepsilon(u_k) \to G_\varepsilon(u)$ trong $L^2$, và
$$ G_\varepsilon'(u_k) \nabla u_k - G_\varepsilon'(u) \nabla u = G_\varepsilon'(u_k) (\nabla u_k - \nabla u) + (G_\varepsilon'(u_k) - G_\varepsilon'(u)) \nabla u \to 0 $$
trong $L^2$, trong đó với số hạng thứ hai ta dùng định lý hội tụ bị trội. Sau đó lấy tích phân từng phần $G_\varepsilon(u_k) \partial_j \varphi$ và chuyển qua giới hạn. Bây giờ $G_\varepsilon(u)$ triệt tiêu ngoài tập compact $\{ |u| \ge \varepsilon \} \subset U$, nên $G_\varepsilon(u) \in Q_U$ với $q_U(G_\varepsilon(u)) \le \int |\nabla u|^2$, và $G_\varepsilon(u) \to u$ trong $L^2$. @prop:qfrm-lower-semicontinuous cho $u \in Q_U$.

*Phần 3.* Lấy $u_k \in C_c^\infty(U)$ với $u_k \to u$ theo chuẩn của dạng, và $z_k = \min(w, |u_k|) = \frac12 (w + |u_k| - |w - |u_k||)$. Theo phần 1 cho $\mathbb{R}^n$, $z_k \in H^1(\mathbb{R}^n)$ với $\lVert \nabla z_k \rVert \le \lVert \nabla w \rVert + \lVert \nabla u_k \rVert$, một dãy bị chặn, và $z_k \in Q_U$ theo phần 2. Vì $|\min(w, a) - \min(w, b)| \le |a - b|$, $z_k \to \min(w, |u|) = w$ trong $L^2$, và @prop:qfrm-lower-semicontinuous cho $w \in Q_U$.
:::

Theo phần 1 và @thm:qfrm-beurling-deny, $e^{t\Delta_U}$ bảo toàn tính dương với mọi tập mở $U$.

::: proposition prop:qfrm-domination (Sự trội của các toán tử nhiệt)
Cho $U \subset V$ là các tập mở, $f \in L^2(U)$ được thác triển bởi $0$ lên $V$, và $t \ge 0$. Khi đó, hầu khắp nơi trên $V$,
$$ |e^{t\Delta_U} f| \le e^{t\Delta_V} |f| \le K_t * |f| , $$
với $e^{t\Delta_U} f$ được thác triển bởi $0$ ra ngoài $U$, và với $K_t$ là nhân nhiệt của @def:fpde-heat-kernel.
:::

::: proof
*Các giải thức.* Cho $\lambda > 0$, $f \ge 0$, $u = (\lambda - \Delta_U)^{-1} f \ge 0$ và $v = (\lambda - \Delta_V)^{-1} f \ge 0$ (@thm:qfrm-beurling-deny). Với $p(w) = \int |\nabla w|^2 + \lambda \lVert w \rVert^2$, $u$ và $v$ là các điểm cực tiểu duy nhất của $J(w) = p(w) - 2 \operatorname{Re} \langle f, w \rangle$ trên $Q_U$ và trên $Q_V \supset Q_U$ (@prop:qfrm-domain-inclusion). Vì $0 \le \min(u, v) = \frac12 (u + v - |u - v|) \le u$, phần 3 của @lem:qfrm-lattice cho biết hàm này nằm trong $Q_U$, và phần 1 cho biết $\max(u, v) = \frac12 (u + v + |u - v|)$ nằm trong $Q_V$. Theo đẳng thức hình bình hành và phần 1,
$$ p(\min(u, v)) + p(\max(u, v)) = \tfrac12 \big( p(u + v) + p(|u - v|) \big) \le \tfrac12 \big( p(u + v) + p(u - v) \big) = p(u) + p(v) , $$
còn các số hạng tuyến tính có tổng là $\langle f, u \rangle + \langle f, v \rangle$. Vậy $J(\min(u, v)) + J(\max(u, v)) \le J(u) + J(v)$. Cùng với $J(\min(u, v)) \ge J(u)$ và $J(\max(u, v)) \ge J(v)$, điều này buộc $\min(u, v) = u$, tức là $u \le v$.

*Các toán tử nhiệt.* Đặt $R_U = (\lambda - \Delta_U)^{-1}$ và $R_V = (\lambda - \Delta_V)^{-1}$. Nếu $0 \le g \le h$ và $g$ có giá trong $U$, thì $R_U g \le R_V g \le R_V h$, nên $R_U^k f \le R_V^k f$ với $f \ge 0$. Lấy $\lambda = k/t$ và cho $k \to \infty$: @prop:ston-euler cho $e^{t\Delta_U} f \le e^{t\Delta_V} f$. Với $f$ phức, $|e^{t\Delta_U} f| \le e^{t\Delta_U} |f| \le e^{t\Delta_V} |f|$. Bất đẳng thức thứ hai là bất đẳng thức thứ nhất áp dụng cho cặp $(V, \mathbb{R}^n)$. Thật vậy, $e^{t\Delta_{\mathbb{R}^n}}$ là nhân tử $e^{-4\pi^2 t |\xi|^2}$ theo @prop:spub-laplacian, và đây là biến đổi Fourier của $K_t$ (@def:fpde-heat-kernel), nên $e^{t\Delta_{\mathbb{R}^n}} |f| = K_t * |f|$ theo phần 1 của @thm:fpde-heat.
:::

Với nhân liên tục $p_t(x, y)$ của $(0, \pi)$ (@ex:spub-heat-interval), lấy $f \ge 0$ tập trung dần tại $y$ thì được $0 \le p_t(x, y) \le K_t(x - y)$ (@fig:qfrm-heat-domination).

::: figure fig:qfrm-heat-domination {fig=n12-qfrm-heat-domination width=0.95}
Nhân nhiệt Dirichlet $p_t(x, \pi/4)$ của $(0, \pi)$ (nét liền) và nhân tự do $K_t(x - \pi/4)$ (nét đứt), với $t = 0.05$, $0.2$ và $0.5$. Nhiệt thoát ra qua hai đầu mút: $\int_0^\pi p_t(x, \pi/4) \, dx$ là $0.99$, $0.79$ và $0.55$, trong khi tích phân của nhân tự do luôn bằng $1$.
:::

::: pitfall
Không phải mọi dạng đóng đều thỏa mãn tiêu chuẩn này. Cho $q(u) = \int_0^1 |u'|^2$ trên không gian con đóng $\{ u \in H^1(0, 1) : u(1) = -u(0) \}$ (@eq:ubd-sup-bound). Nếu $u(0) = 1$, thì $|u|$ không nằm trong đó. Toán tử của dạng này có các trị riêng $(2j + 1)^2 \pi^2$, với các hàm riêng $\cos (2j+1)\pi x$ và $\sin (2j+1)\pi x$. Với $f = \chi_{(0, 1/2)}$ và $t$ lớn, $e^{-tA} f \approx \frac{2}{\pi} e^{-\pi^2 t} (\cos \pi x + \sin \pi x)$, và hàm này âm gần $x = 1$.
:::

::: check chk:qfrm-positivity
1. Chứng minh rằng một toán tử tự liên hợp $T$ bảo toàn tính dương với $\lVert T \rVert \le 1$ thỏa mãn $\langle |u|, (1 - T) |u| \rangle \le \langle u, (1 - T) u \rangle$.
2. Cho $u \in C^1[0, 1]$ là hàm thực có số không điểm là hữu hạn. Chứng minh rằng $|u| \in H^1(0, 1)$ với $\int_0^1 |(|u|)'|^2 = \int_0^1 |u'|^2$.
:::
