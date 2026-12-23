---
title: "Lời giải"
source: content/N12-spectral-theory/06-quadratic-forms/solutions.md
source_hash: "7108147b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:qfrm-forms
1. Với cận dưới $m = -C$, $\lVert u \rVert^2 \le \lVert u \rVert_q^2 = q(u) + (1 + C) \lVert u \rVert^2 \le (1 + 2C) \lVert u \rVert^2$. Vậy chuẩn của dạng tương đương với chuẩn của $\mathcal{H}$, và $Q(q) = \mathcal{H}$ đầy đủ theo chuẩn đó.
2. Ta có $u_n - u = \frac1n \sin n\pi x$, nên $\lVert u_n - u \rVert^2 = \frac{1}{2n^2}$ và $\lVert u_n - u \rVert = \frac{1}{\sqrt 2 \, n} \to 0$. Nhưng $q(u_n - u) = \frac{1}{n^2} \int_0^1 n^2 \pi^2 \cos^2 n\pi x \, dx = \frac{\pi^2}{2}$ với mọi $n$, nên $u_n$ không hội tụ tới $u$ theo chuẩn của dạng.
:::

::: answer chk:qfrm-representation
1. Ta có $\langle u, A u \rangle = \sum_k (k\pi)^2 |u_k|^2$, và theo phần 3 của @thm:qfrm-representation dạng đóng là $q(u) = \sum_k (k\pi)^2 |u_k|^2$ trên $Q(q) = D(A^{1/2}) = \{ u \in \ell^2 : \sum_k k^2 |u_k|^2 < \infty \}$. Cận dưới là $\pi^2$.
2. Với $m = \pi^2$, dạng đã dịch chuyển là $q(u) + (1 - \pi^2) \lVert u \rVert^2$, có toán tử là $A + 1 - \pi^2$. Vậy $G = (A + 1 - \pi^2)^{-1}$ là phép nhân với $\big( (k^2 - 1)\pi^2 + 1 \big)^{-1}$ trên tọa độ thứ $k$. Chuẩn của nó là $1$, đạt được tại $k = 1$.
:::

::: answer chk:qfrm-friedrichs
1. Toán tử $A_F$ là một mở rộng đóng của $S$, nên nó mở rộng $\bar S$. Vì $\bar S$ tự liên hợp, mọi toán tử tự liên hợp mở rộng nó đều bằng nó theo @prop:sadj-maximal.
2. Vì $D(A_F) \subset Q(\bar q_S) = H_0^1(0, 1)$, mọi $u \in D(A_F)$ có $u(0) = 0$. Hàm $u = 1 + h x (1 - x)$ có $u'(0) = h = h u(0)$ và $u'(1) = -h = -h u(1)$, nên nó nằm trong miền xác định của toán tử Robin, và $u(0) = 1$.
:::

::: answer chk:qfrm-dirichlet
1. Hàm $w$ liên tục trên hình quạt đóng và bằng $0$ trên hai cạnh của nó, còn $\chi$ triệt tiêu với $|x| \ge \frac12$, nên tập đóng $\{ |w| \ge \varepsilon \} \cap \operatorname{supp} \chi$ là một tập con compact của $U$. Do đó $\chi G_\varepsilon(w)$ thuộc lớp $C^1$ với giá compact trong $U$, và nó nằm trong $Q_U$ theo phần 2 của @lem:qfrm-lattice. Gradient $G_\varepsilon(w) \nabla \chi + \chi G_\varepsilon'(w) \nabla w$ của nó dần tới $w \nabla \chi + \chi \nabla w$ trong $L^2$ theo định lý hội tụ bị trội, vì $|G_\varepsilon(w)| \le |w|$, $0 \le G_\varepsilon' \le 1$, $G_\varepsilon'(w) \to 1$ tại các điểm mà $w > 0$, và $|\nabla w| = \frac23 r^{-1/3}$ bình phương khả tích. Vậy $\chi G_\varepsilon(w) \to v$ theo chuẩn của dạng và $v \in Q_U$. Vì $\Delta v$ bị chặn, $v \in D(-\Delta_U)$ theo @eq:qfrm-dirichlet-domain.
2. Hình chữ nhật $(-1, 1) \times (0, 1)$ nằm trong $U$ và có trị riêng đầu tiên $\pi^2 (\frac14 + 1) = \frac{5\pi^2}{4}$ theo @ex:qfrm-box. Hình vuông $(-1, 1)^2$ chứa $U$ và có trị riêng đầu tiên $\pi^2 (\frac14 + \frac14) = \frac{\pi^2}{2}$. Theo @prop:qfrm-domain-inclusion, $4.93 \approx \frac{\pi^2}{2} \le \lambda_1 \le \frac{5\pi^2}{4} \approx 12.34$, và $9.6397$ nằm ở giữa.
:::

::: answer chk:qfrm-positivity
1. Số $\langle u, T u \rangle$ là thực vì $T$ tự liên hợp, và $|T u| \le T |u|$, nên $\langle u, T u \rangle \le \int |u| \, |T u| \, d\mu \le \langle |u|, T |u| \rangle$. Vì $\lVert |u| \rVert = \lVert u \rVert$, lấy $\lVert u \rVert^2$ trừ đi hai vế thì được bất đẳng thức cần chứng minh.
2. Cho $z_1 < \cdots < z_r$ là các không điểm. Trên mỗi khoảng giữa chúng, $|u| = \pm u$ thuộc lớp $C^1$ với $|u|' = \pm u'$. Vậy $|u|$ liên tục và thuộc lớp $C^1$ từng khúc, do đó liên tục tuyệt đối với đạo hàm $\operatorname{sign}(u) u'$ hầu khắp nơi. Đạo hàm này nằm trong $L^2$, và $|(|u|)'| = |u'|$ hầu khắp nơi, nên hai tích phân bằng nhau.
:::

::: answer chk:qfrm-extensions
1. Với $u \in D(A_K)$, cho $b = u'(0) = u'(1) = u(1) - u(0)$. Tích phân từng phần cho $\langle u, A_K u \rangle = -\int_0^1 \bar u u'' = \int_0^1 |u'|^2 - \big( \overline{u(1)} - \overline{u(0)} \big) b = \int_0^1 |u'|^2 - |u(1) - u(0)|^2$. Theo bất đẳng thức Cauchy-Schwarz, $|u(1) - u(0)|^2 = |\int_0^1 u'|^2 \le \int_0^1 |u'|^2$, với dấu bằng chỉ khi $u'$ là hằng, tức là trên $\ker A_K$.
2. Giá trị $u(0)$ liên tục trên $H^1(0, 1)$ theo @eq:qfrm-trace-bound, nên $u(0) = 0$ xác định một không gian con đóng, và điều kiện này còn lại trong bao đóng. Đạo hàm $u'(0)$ không liên tục theo chuẩn của dạng: các hàm thuộc lớp $C^1$ với $u'(0) = u'(1) = 0$ trù mật trong $H^1(0, 1)$. Do đó, đưa điều kiện Neumann vào miền xác định thì được một dạng có bao đóng lại là $q_N$. Điều kiện này chỉ có thể xuất hiện từ toán tử.
:::

::: answer chk:qfrm-computing
1. Vì $V_\ell \subset Q_U$, giá trị nhỏ nhất của $q_U(u) / \lVert u \rVert^2$ trên $V_\ell$ ít nhất bằng cận dưới đúng $\lambda_1$ của nó trên $Q_U$. Giảm $\ell$ một nửa cho $V_\ell \subset V_{\ell/2}$, và giá trị nhỏ nhất trên một không gian lớn hơn thì nhỏ hơn.
2. Với các gradient $g_1 = (-1, 0)/\ell$, $g_2 = (1, -1)/\ell$, $g_3 = (0, 1)/\ell$ và diện tích $\ell^2/2$, các phần tử $\frac{\ell^2}{2} g_i \cdot g_j$ lập thành ma trận $\frac12 \begin{pmatrix} 1 & -1 & 0 \\ -1 & 2 & -1 \\ 0 & -1 & 1 \end{pmatrix}$. Phần tử ứng với $(0, 0)$ và $(\ell, \ell)$, hai đầu của đường chéo, là $0$. Trong tam giác kia, $(0, 0), (\ell, \ell), (0, \ell)$, các hàm lều tại hai đầu của đường chéo là $1 - y/\ell$ và $x/\ell$, với các gradient trực giao, nên ở đó phần tử này cũng là $0$.
:::

::: answer chk:qfrm-link-n11
1. Với $\varphi \in C_c^\infty(U)$, các tích phân của $|\varphi|^2$ và $|\nabla \varphi|^2$ trên $U$ và trên $\mathbb{R}^n$ bằng nhau, nên phép thác triển bởi $0$ là một phép đẳng cự từ $C_c^\infty(U)$ với chuẩn của $H^1(U)$ vào $H^1(\mathbb{R}^n)$. Nó thác triển thành một phép đẳng cự giữa các bao đóng. Giới hạn trong $H^1(\mathbb{R}^n)$ của các hàm đã thác triển bằng $0$ ngoài $U$ và bằng giới hạn trong $H^1(U)$ trên $U$. Vậy ánh xạ này vẫn là phép thác triển bởi $0$, và ảnh của nó là bao đóng $Q_U$.
2. Đó là mọi hàm với $\Delta u \in L^2$, và chúng là đúng các $u \in H_0^1 \cap H^2$ của hình vuông. Nếu $u \in H_0^1$ và $f = -\Delta u \in L^2$, thì $u$ là nghiệm yếu ứng với $f$, và @thm:edq-convex cho $u \in H^2$. Vậy $D(-\Delta_U) = H^2 \cap H_0^1$ với hình vuông.
:::

## Bài tập

::: solution exr:qfrm-multiplication
Chuẩn của dạng với $m = 0$ là $\lVert u \rVert_q^2 = \int (1 + g) |u|^2 \, d\mu$, nên $Q(q)$ là không gian $L^2((1 + g) \mu)$, một không gian đầy đủ. Với $u \in L^2$, cho $u_n = u \chi_{\{ g \le n \}} \in C$. Theo định lý hội tụ bị trội, $u_n \to u$ trong $L^2$, nên $C$ trù mật, và với $u \in Q(q)$ sự hội tụ này cũng xảy ra trong $L^2((1 + g)\mu)$, nên $C$ là một lõi của dạng. Nếu $g v \in L^2$, thì $q(u, v) = \langle u, g v \rangle$ với $u \in Q(q)$, và phần 4 của @thm:qfrm-representation cho $v$ nằm trong $D(A)$ với $A v = g v$. Ngược lại, nếu $q(u, v) = \langle u, f \rangle$ với mọi $u \in Q(q)$, lấy $u = \chi_E h$ với $E \subset \{ g \le n \}$ có độ đo hữu hạn và $h$ bị chặn. Khi đó $\int_E \bar h (g v - f) \, d\mu = 0$ với mọi $E$ và $h$ như vậy, nên $g v = f$ hầu khắp nơi trên $\{ g \le n \}$ với mọi $n$, và $g v = f \in L^2$.
:::

::: solution exr:qfrm-c1-closure
Chuẩn của dạng với $m = 0$ là chuẩn của $H^1(0, 1)$. Nếu $u_n \in C^1[0, 1]$ là một dãy Cauchy theo chuẩn này và $u_n \to 0$ trong $L^2$, thì $u_n$ hội tụ trong không gian đầy đủ $H^1(0, 1)$, giới hạn là $0$, và $q(u_n) \to 0$. Vậy @eq:qfrm-closable đúng. Bao đóng có miền xác định $\overline{C^1[0, 1]}$ trong $H^1(0, 1)$. Đây là toàn bộ $H^1(0, 1)$: với $u \in H^1(0, 1)$, chọn các hàm liên tục $g_n \to u'$ trong $L^2$ và cho $u_n(x) = u(0) + \int_0^x g_n$. Khi đó $u_n \in C^1[0, 1]$, $u_n' \to u'$ trong $L^2$, và $\sup |u_n - u| \le \lVert g_n - u' \rVert \to 0$. Vậy bao đóng là $q_N$, có toán tử là toán tử Neumann theo @ex:qfrm-interval-forms.

Với dạng thu hẹp, bao đóng của $\{ u \in C^1[0, 1] : u(0) = u(1) = 0 \}$ trong $H^1(0, 1)$ chứa $C_c^\infty(0, 1)$, do đó chứa $H_0^1(0, 1)$. Bao đóng này cũng nằm trong $H_0^1(0, 1)$, một tập đóng vì $u \mapsto u(0)$ và $u \mapsto u(1)$ liên tục theo @eq:ubd-sup-bound. Vậy bao đóng là $q_D$.
:::

::: solution exr:qfrm-half-line-friedrichs
Với $u \in C_c^\infty(0, \infty)$, $\langle u, S u \rangle = \int_0^\infty |u'|^2 \ge 0$, và chuẩn của dạng là chuẩn của $H^1(0, \infty)$. Cho $Q_0 = \{ u \in H^1(0, \infty) : u(0) = 0 \}$, một tập đóng vì $u \mapsto u(0)$ liên tục. Bao đóng của $C_c^\infty(0, \infty)$ nằm trong $Q_0$. Ngược lại, cho $u \in Q_0$. Với $\theta$ trơn, bằng $1$ trên $[0, 1]$ và bằng $0$ trên $[2, \infty)$, $\theta(x/R) u \to u$ trong $H^1$ khi $R \to \infty$ theo định lý hội tụ bị trội, vì đạo hàm của $\theta(x/R)$ không vượt quá $\lVert \theta' \rVert_\infty / R$. Một hàm trong $Q_0$ triệt tiêu trên $[b, \infty)$ thì nằm trong $H_0^1(0, b)$, và theo @exr:ubd-closure-cc, đổi tỉ lệ sang $(0, b)$, nó là giới hạn của các hàm trong $C_c^\infty(0, b)$. Vậy $Q(\bar q_S) = Q_0$.

Toán tử $A_D^{+}$ tự liên hợp, và nó mở rộng $S$, vì thác triển lẻ của $\varphi \in C_c^\infty(0, \infty)$ là trơn. Miền xác định của nó gồm các thu hẹp của các hàm lẻ trong $H^2(\mathbb{R})$, và các thu hẹp này nằm trong $H^1(0, \infty)$ và triệt tiêu tại $0$. Vậy $D(A_D^{+}) \subset Q(\bar q_S)$, và $A_D^{+} = A_F$ theo phần 4 của @thm:qfrm-friedrichs. Toán tử Neumann trên nửa đường thẳng, dựng từ thác triển chẵn như trong Chương 4, là một mở rộng không âm khác. Dạng của nó là $\int_0^\infty |u'|^2$ trên toàn bộ $H^1(0, \infty)$, như với $q_N$ trong @ex:qfrm-interval-forms.
:::

::: solution exr:qfrm-robin-large
Với $0 \le h \le h'$, $q_h \le q_{h'}$ trên $H^1(0, 1)$, và theo phần 1 của @thm:qfrm-representation, $\lambda_1(h) \le \lambda_1(h')$. Trên $H_0^1(0, 1)$, $q_h = q_D$, nên $\lambda_1(h) \le \inf q_D(u) = \pi^2$, lấy trên các vectơ đơn vị. Hàm $u = \cos k (x - \frac12)$ có $u(0) = \cos \frac k2$ và $u'(0) = k \sin \frac k2$, nên $u'(0) = h u(0)$ là $k \tan \frac k2 = h$, còn $u'(1) = -h u(1)$ suy ra từ tính đối xứng. Trên $(0, \pi)$ hàm $k \tan \frac k2$ tăng từ $0$ tới $\infty$, nên với $h > 0$ có đúng một nghiệm ở đó. Các hàm lẻ $\sin k (x - \frac12)$ đòi hỏi $k \cot \frac k2 = -h < 0$, nên $k > \pi$, và một trị riêng dưới $\pi^2$ đến từ nghiệm chẵn. Vậy $\lambda_1(h) = k^2$ với nghiệm này.

Đặt $k = \pi - \delta$. Khi đó $\tan \frac k2 = \cot \frac\delta2 = \frac2\delta - \frac\delta6 + O(\delta^3)$, và phương trình trở thành $\frac{2\pi}{\delta} - 2 + O(\delta) = h$. Vậy $\delta = \frac{2\pi}{h + 2} + O(h^{-3}) = \frac{2\pi}{h} + O(h^{-2})$, và
$$ \lambda_1(h) = (\pi - \delta)^2 = \pi^2 - 2\pi\delta + \delta^2 = \pi^2 - \frac{4\pi^2}{h} + O(h^{-2}) . $$
Với $h = 100$ hai số hạng cho $9.4748$, so với $9.4865$. Với $h = 10$ chúng cho $5.92$, so với $6.9047$: số hạng $O(h^{-2})$ vẫn còn lớn. Dạng $\delta = 2\pi/(h + 2)$ cho $9.4864$ và $6.854$.
:::

::: solution exr:qfrm-lsc-weak
Cho $q(u_n) \to c$ theo một dãy con. Khi đó $\lVert u_n \rVert_q^2 = q(u_n) + (1 - m) \lVert u_n \rVert^2$ bị chặn. Không gian $Q(q)$ là một không gian Hilbert, do đó phản xạ, và theo phần 2 của @thm:wtop-reflexive-ball một dãy con tiếp theo hội tụ yếu trong $Q(q)$ tới một $v$ nào đó. Với $h \in \mathcal{H}$, ánh xạ $w \mapsto \langle h, w \rangle$ là một phiếm hàm tuyến tính bị chặn trên $Q(q)$, vì $\lVert w \rVert \le \lVert w \rVert_q$. Vậy $\langle h, u_n \rangle \to \langle h, v \rangle$, và ta cũng có $\langle h, u_n \rangle \to \langle h, u \rangle$. Do đó $u = v \in Q(q)$. Chuẩn của $Q(q)$ lồi và liên tục, nên @cor:wtop-lower-semicontinuous cho $\lVert u \rVert_q^2 \le \liminf \lVert u_n \rVert_q^2 = c + (1 - m) \lVert u \rVert^2$, vì $\lVert u_n \rVert \to \lVert u \rVert$. Vậy $q(u) \le c$.

Ngược lại, giả sử có tính chất này và cho $(u_n)$ là một dãy Cauchy theo chuẩn của dạng. Nó hội tụ trong $\mathcal{H}$ tới một $u$ nào đó. Với $n$ cố định, $u_k - u_n \to u - u_n$ trong $\mathcal{H}$ và $\liminf_k q(u_k - u_n) \le \varepsilon_n$ với $\varepsilon_n \to 0$, nên $u - u_n \in Q(q)$ với $q(u - u_n) \le \varepsilon_n$. Sau phép dịch chuyển làm cho $q \ge \lVert \cdot \rVert^2$, điều này nói rằng $u_n \to u$ theo chuẩn của dạng, nên $Q(q)$ đầy đủ.
:::

::: solution exr:qfrm-domain-inclusion
Một hàm $\varphi \in C_c^\infty(U)$, được thác triển bởi $0$, nằm trong $C_c^\infty(V)$, và xem như một hàm trên $\mathbb{R}^n$ nó vẫn là hàm đó, với cùng chuẩn trong $H^1(\mathbb{R}^n)$. Vậy bao đóng $Q_U$ của $C_c^\infty(U)$ trong $H^1(\mathbb{R}^n)$ nằm trong bao đóng $Q_V$ của $C_c^\infty(V)$, và cả hai dạng là $\int |\nabla u|^2$, nên $q_V = q_U$ trên $Q_U$. Theo phần 1 của @thm:qfrm-representation, $\inf \sigma(-\Delta_V)$ là cận dưới đúng của $q_V(u)$ trên các vectơ đơn vị của $Q_V$. Tập này lớn hơn tập các vectơ đơn vị của $Q_U$, nên cận dưới đúng không vượt quá $\inf \sigma(-\Delta_U)$. Dấu bằng có thể xảy ra với $U \ne V$: với $V = \mathbb{R}^n$ và $U = \mathbb{R}^n \setminus \{0\}$, $n \ge 2$, @ex:qfrm-punctured cho $-\Delta_U = -\Delta_V$, và cả hai cận dưới đều là $0$.
:::

::: solution exr:qfrm-neumann-box
*Phần 1.* Trên một khoảng $(0, a)$, cho $f \in L^2(0, a)$ trực giao với mọi $\cos(k\pi x/a)$, $k \ge 0$. Thác triển chẵn $F$ của nó lên $(-a, a)$ trực giao với các cosin, vì $\int_{-a}^a F \cos = 2 \int_0^a f \cos$, và với các sin, vì $F$ chẵn. Các hàm này lập thành cơ sở Fourier của $L^2(-a, a)$, nên $F = 0$ và $f = 0$. Các chuẩn cho các nhân tử $\nu_k$. Với hình hộp, các tích của các cơ sở theo từng biến là trực chuẩn, và tính đầy đủ suy ra từ định lý Fubini và quy nạp theo $n$, như trong @ex:qfrm-box. Cùng lập luận đó với thác triển lẻ cho thấy các hàm sin $\sin(k\pi x/a)$, $k \ge 1$, đầy đủ trong $L^2(0, a)$, nên các hàm $s_{k,j}$ với $k_j \ge 1$ lập thành một cơ sở trực chuẩn.

*Phần 2.* Cố định $j$ và $k$ với $k_j \ge 1$. Khi đó $s_{k,j} = \sigma(x_j) \tau(x')$, trong đó $\sigma$ là nhân tử sin, nằm trong $H_0^1(0, a_j)$, và $\tau$ là tích các nhân tử còn lại, trơn trên mặt đóng. Chọn $\sigma_m \in C_c^\infty(0, a_j)$ với $\sigma_m \to \sigma$ trong $H^1$, và $\tau_m$ trong $C_c^\infty$ của mặt mở với $\tau_m \to \tau$ trong $L^2$. Theo định nghĩa của đạo hàm yếu, $\langle \sigma_m \tau_m, \partial_j u \rangle = -\langle \sigma_m' \tau_m, u \rangle$, và qua giới hạn
$$ \langle s_{k,j}, \partial_j u \rangle = -\langle \partial_j s_{k,j}, u \rangle = -\frac{k_j \pi}{a_j} \langle c_k, u \rangle , $$
vì $\partial_j s_{k,j} = \frac{k_j \pi}{a_j} c_k$ và các nhân tử $\nu$ của sin và của cosin bằng nhau khi $k_j \ge 1$. Đẳng thức Parseval trong cơ sở $(s_{k,j})$ cho $\lVert \partial_j u \rVert^2 = \sum_{k_j \ge 1} (k_j \pi / a_j)^2 |\langle c_k, u \rangle|^2$, và tổng theo $j$ là $\sum_k \mu_k |\langle c_k, u \rangle|^2$. Ngược lại, nếu tổng này hữu hạn, đặt $g_j = -\sum_{k_j \ge 1} (k_j\pi/a_j) \langle c_k, u \rangle s_{k,j} \in L^2(R)$. Với $\varphi \in C_c^\infty(R)$, $\langle \partial_j \varphi, c_k \rangle = -\langle \varphi, \partial_j c_k \rangle = \frac{k_j\pi}{a_j} \langle \varphi, s_{k,j} \rangle$, nên $-\langle \partial_j \varphi, u \rangle = -\sum_k \langle \partial_j \varphi, c_k \rangle \langle c_k, u \rangle = \langle \varphi, g_j \rangle$. Vậy $\partial_j u = g_j$ theo nghĩa phân bố, và $u \in H^1(R)$.

*Phần 3.* Ánh xạ unita $u \mapsto (\langle c_k, u \rangle)_k$ lên $\ell^2$ chuyển dạng này thành $\sum_k \mu_k |x_k|^2$ trên miền xác định của nó, một dạng đóng có toán tử là phép nhân với $\mu_k$ theo @exr:qfrm-multiplication. Vậy $-\Delta_R^N c_k = \mu_k c_k$, và cận dưới là $\mu_0 = 0$. Vì với mỗi $C$ chỉ có hữu hạn $k$ thỏa mãn $\mu_k \le C$, các trị riêng có bội hữu hạn và dần tới $\infty$, tức là giải thức compact theo @thm:spub-compact-resolvent.
:::

::: solution exr:qfrm-half-line-robin
Với $u \in H^1(0, \infty)$, hàm $|u|^2$ có đạo hàm $2 \operatorname{Re}(\bar u u') \in L^1$, nên nó có giới hạn tại $\infty$, và giới hạn này là $0$ vì $|u|^2$ khả tích. Vậy $|u(0)|^2 = -2 \operatorname{Re} \int_0^\infty \bar u u' \le 2 \lVert u \rVert \lVert u' \rVert \le \varepsilon \lVert u' \rVert^2 + \varepsilon^{-1} \lVert u \rVert^2$. Với $\varepsilon = 1/(2|\alpha|)$ ta được $q(u) \ge \frac12 \lVert u' \rVert^2 - 2\alpha^2 \lVert u \rVert^2$, và cả $q(u) \le \frac32 \lVert u' \rVert^2 + 2\alpha^2 \lVert u \rVert^2$. Vậy $q$ bị chặn dưới và chuẩn của dạng tương đương với chuẩn của $H^1(0, \infty)$: $q$ đóng.

Cho $v$ nằm trong miền xác định của toán tử, với $q(u, v) = \langle u, f \rangle$ với mọi $u \in H^1(0, \infty)$. Các hàm thử cho $-v'' = f$ theo nghĩa phân bố, nên $v' \in H^1$ trên mỗi khoảng bị chặn theo @lem:sadj-weak-derivative, và $v \in H^2(0, \infty)$. Với $u \in H^1$ có giá bị chặn, $\int_0^\infty \bar u' v' = -\overline{u(0)} v'(0) - \int_0^\infty \bar u v''$, nên $q(u, v) - \langle u, f \rangle = \overline{u(0)} (\alpha v(0) - v'(0)) = 0$, và $v'(0) = \alpha v(0)$. Ngược lại, mọi $v \in H^2(0, \infty)$ với điều kiện này có $q(u, v) = \langle u, -v'' \rangle$, nên theo phần 4 của @thm:qfrm-representation toán tử là $-v''$ trên các $v$ này.

Với $\alpha < 0$, $v = e^{\alpha x}$ nằm trong $H^2(0, \infty)$, $v'(0) = \alpha = \alpha v(0)$, và $-v'' = -\alpha^2 v$. Với $\varepsilon = 1/|\alpha|$, $\alpha |u(0)|^2 \ge -\lVert u' \rVert^2 - \alpha^2 \lVert u \rVert^2$, nên $q(u) \ge -\alpha^2 \lVert u \rVert^2$, và trị riêng $-\alpha^2$ là điểm thấp nhất của phổ.
:::

::: solution exr:qfrm-form-sum
Ta có $q(u) \ge (m_1 + m_2) \lVert u \rVert^2$. Với cận dưới này, $\lVert u \rVert_q^2 = \lVert u \rVert_{q_1}^2 + \lVert u \rVert_{q_2}^2 - \lVert u \rVert^2$, và số này nằm giữa $\frac12 (\lVert u \rVert_{q_1}^2 + \lVert u \rVert_{q_2}^2)$ và $\lVert u \rVert_{q_1}^2 + \lVert u \rVert_{q_2}^2$, vì $\lVert u \rVert \le \lVert u \rVert_{q_i}$. Một dãy Cauchy đối với $q$ là dãy Cauchy đối với $q_1$ và $q_2$, nên nó hội tụ trong $Q(q_1)$ và trong $Q(q_2)$. Cả hai giới hạn này đều trùng với giới hạn $u$ của nó trong $\mathcal{H}$. Vậy $u \in Q(q)$ và dãy hội tụ tới $u$ theo chuẩn của dạng $q$.

Nếu $v \in D(A_1) \cap D(A_2)$ và $u \in Q(q_1) \cap Q(q_2)$, thì $q(u, v) = \langle u, A_1 v \rangle + \langle u, A_2 v \rangle$, và phần 4 của @thm:qfrm-representation cho $v \in D(A_1 \dotplus A_2)$ với $(A_1 \dotplus A_2) v = A_1 v + A_2 v$.

Dạng của $M_V$ là $\int V |u|^2$ trên $\{ V^{1/2} u \in L^2 \}$ theo @exr:qfrm-multiplication, và dạng của $-\Delta$ là $\int |\nabla u|^2$ trên $H^1(\mathbb{R}^n)$. Với $\varphi \in C_c^\infty(\mathbb{R}^n)$, $\int V |\varphi|^2 \le \lVert \varphi \rVert_\infty^2 \int_{\operatorname{supp} \varphi} V < \infty$, nên giao của hai miền xác định chứa $C_c^\infty(\mathbb{R}^n)$ và trù mật. Với $n = 1$, cho $(r_k)$ là một cách đánh số các số hữu tỉ và $V(x) = \sum_k 2^{-k} |x - r_k|^{-1/2}$. Trên một khoảng $I$, $\int_I |x - r|^{-1/2} \, dx \le 2 \sqrt{2|I|}$ với mọi $r$, nên $V$ khả tích trên các tập bị chặn. Nếu $u \in H^2(\mathbb{R})$ và $V u \in L^2$, thì $u$ liên tục, và $u(r_k) \ne 0$ sẽ cho $|V u|^2 \ge c |x - r_k|^{-1}$ gần $r_k$, một hàm không khả tích. Vậy $u = 0$ trên các số hữu tỉ và $u = 0$: $D(-\Delta) \cap D(M_V) = \{0\}$.
:::

::: solution exr:qfrm-ball
Hình lập phương $(-1/\sqrt n, 1/\sqrt n)^n$ có cạnh $2/\sqrt n$ nằm trong $B$, vì các đỉnh của nó có chuẩn $1$, và trị riêng đầu tiên của nó là $n \pi^2 / (2/\sqrt n)^2 = n^2 \pi^2 / 4$. Hình lập phương $(-1, 1)^n$ chứa $B$ và có trị riêng đầu tiên $n \pi^2 / 4$. @prop:qfrm-domain-inclusion cho hai cận. Với $n = 2$ chúng là $4.93 \le 5.7832 \le 9.87$, và cận dưới gần hơn nhiều. Hình vuông ngoài có diện tích $4$, gần diện tích $\pi$ của hình tròn, còn hình vuông trong có diện tích $2$, và một trị riêng thay đổi tỉ lệ nghịch với diện tích: $\lambda_1(t U) = t^{-2} \lambda_1(U)$.
:::

::: solution exr:qfrm-punctured-disk
Ta có $Q_U \subset Q_D$ theo @prop:qfrm-domain-inclusion. Vì $C_c^\infty(D)$ là một lõi của dạng $q_D$ và $Q_U$ đóng trong $H^1(\mathbb{R}^2)$, chỉ cần chứng minh $\varphi \in Q_U$ với $\varphi \in C_c^\infty(D)$. Cho $\eta_\varepsilon$ là hàm cắt của @ex:qfrm-punctured với $n = 2$. Khi đó $(1 - \eta_\varepsilon) \varphi \to \varphi$ trong $H^1$ khi $\varepsilon \to 0$, nên chỉ cần chứng minh $\psi = (1 - \eta_\varepsilon) \varphi \in Q_U$. Hàm $\psi$ triệt tiêu với $|x| \le \varepsilon^2$, nên giá của nó chỉ chứa hữu hạn điểm $p_k$ với $2^{-k} \ge \varepsilon^2$. Cho $\delta$ nhỏ hơn một nửa khoảng cách giữa hai điểm bất kỳ trong các điểm này và nhỏ hơn khoảng cách từ chúng tới $\{0\}$, và đặt $\psi_\delta = \psi \prod_k (1 - \eta_\delta(x - p_k))$ lấy theo các $k$ này. Giá của các nhân tử $\eta_\delta(\cdot - p_k)$ rời nhau, nên $\psi - \psi_\delta = \sum_k \eta_\delta(x - p_k) \psi$, và mỗi số hạng dần tới $0$ trong $H^1$ theo ước lượng của @ex:qfrm-punctured. Hàm $\psi_\delta$ nằm trong $C_c^\infty(U)$. Vậy $\psi \in Q_U$, và $Q_U = Q_D$ với cùng một dạng. Theo tính duy nhất trong @thm:qfrm-representation, $-\Delta_U = -\Delta_D$.
:::

::: solution exr:qfrm-krein-zero
Với $u, v \in D(A_K)$, đặt $b_u = u(1) - u(0) = u'(0) = u'(1)$ và $b_v$ tương tự. Tích phân từng phần cho
$$ \langle u, A_K v \rangle = \int_0^1 \bar u' v' - \big[ \bar u v' \big]_0^1 = \int_0^1 \bar u' v' - \overline{b_u} \, b_v , $$
và biểu thức này đối xứng theo $u$ và $v$ sai khác phép liên hợp, nên $A_K$ đối xứng. Nó có miền xác định trù mật vì $C_c^\infty(0, 1) \subset D(A_K)$. Với $u = v$, biểu thức là $\int |u'|^2 - |\int u'|^2 \ge 0$. Nếu $A_K u = 0$, thì $u'' = 0$, nên $u = a + b x$, và các hàm này thỏa mãn các điều kiện. Với $z = -1$ và $f \in L^2$, cho $u_p \in H^2(0, 1)$ là một nghiệm của $-u'' + u = f$. Nghiệm tổng quát là $u_p + \alpha e^x + \beta e^{-x}$, và hai điều kiện $u'(0) = u(1) - u(0)$ và $u'(1) = u(1) - u(0)$ là hai phương trình tuyến tính theo $(\alpha, \beta)$. Nếu $f = 0$ và $u$ thỏa mãn chúng, thì $0 = \langle u, (A_K + 1) u \rangle \ge \lVert u \rVert^2$, nên hệ thuần nhất chỉ có nghiệm không, hệ khả nghịch, và $A_K + 1$ là toàn ánh. Theo @prop:sadj-real-point, $A_K$ tự liên hợp.

Ánh xạ $u(x) \mapsto u(1 - x)$ bảo toàn $D(A_K)$ và giao hoán với $A_K$, nên các hàm riêng tách thành các hàm chẵn và các hàm lẻ quanh $\frac12$. Với $\lambda = k^2 > 0$, $u = \cos k(x - \frac12)$ có $u'(0) = k \sin \frac k2 = -u'(1)$, nên $\sin \frac k2 = 0$, $k = 2\pi j$, và khi đó $u(1) - u(0) = 0 = u'(0)$: đó là các trị riêng $4\pi^2 j^2$. Với $u = \sin k(x - \frac12)$, $u'(0) = u'(1) = k \cos \frac k2$ và $u(1) - u(0) = 2 \sin \frac k2$, nên điều kiện là $\tan \frac k2 = \frac k2$. Với $s = k/2$, phép chia đôi cho $\sin s - s \cos s$ trên $(\pi, \frac{3\pi}{2})$ cho $s \approx 4.49341$, nên $k \approx 8.98682$ và $\lambda \approx 80.763$. Nghiệm tiếp theo cho $\lambda \approx 238.72$, và cứ thế tiếp tục. Cùng với $0$ có bội $2$, phổ bắt đầu bằng $0, 0, 39.478, 80.763, 157.914$.
:::

::: solution exr:qfrm-interval-positivity
Với $U = (0, 1)$, $Q_U = H_0^1(0, 1)$ và $q_U = q_D$ theo @ex:qfrm-friedrichs-interval và phần thảo luận sau @def:qfrm-dirichlet-laplacian. Phần 1 của @lem:qfrm-lattice cho $|u| \in H_0^1(0, 1)$ với $q_D(|u|) \le q_D(u)$, nên $e^{-tA_D}$ bảo toàn tính dương theo @thm:qfrm-beurling-deny. Các hàm riêng $\sqrt 2 \sin k\pi x$ với các trị riêng $k^2 \pi^2$ cho nhân $2 \sum_{k \ge 1} e^{-k^2\pi^2 t} \sin k\pi x \sin k\pi y$. Với $t$ nhỏ, khoảng $t^{-1/2}$ số hạng có độ lớn gần giá trị lớn nhất của chúng, với dấu thay đổi theo $k$. Tính dương đến từ sự triệt tiêu mà chuỗi không cho thấy. Với $t$ lớn, $|\sin k\theta| \le k |\sin \theta|$ cho
$$ p_t(x, y) \ge 2 \sin \pi x \sin \pi y \Big( e^{-\pi^2 t} - \sum_{k \ge 2} k^2 e^{-k^2 \pi^2 t} \Big) , $$
và vế phải dương ngay khi $\sum_{k \ge 2} k^2 e^{-(k^2 - 1)\pi^2 t} < 1$, chẳng hạn với $t \ge 0.2$, khi tổng vào khoảng $0.011$.
:::

::: solution exr:qfrm-half-square
Trên $y = 0$ và trên $x = \pi$ cả hai số hạng triệt tiêu, và trên $y = x$ hai số hạng bằng nhau. Mỗi số hạng là một tích các hàm sin với $-\Delta = 1 + 4 = 5$. Với $\sin 2y = 2 \sin y \cos y$, $u = 2 \sin x \sin y (\cos y - \cos x)$, một hàm dương trên $T$, vì $0 < y < x < \pi$ cho $\cos y > \cos x$. Vậy $u|_T$ là hàm thực, liên tục, nằm trong $H^1$ khi được thác triển bởi $0$, và bằng $0$ ngoài $T$. Do đó nó nằm trong $Q_T$ theo phần 2 của @lem:qfrm-lattice, và trong $D(-\Delta_T)$ theo @eq:qfrm-dirichlet-domain. Vậy $5$ là một trị riêng của $-\Delta_T$ và $\lambda_1(T) \le 5$.

Cho $\sigma(x, y) = (y, x)$. Nếu $\varphi_m \in C_c^\infty(T)$ dần tới $v$ theo chuẩn của dạng, thì $\varphi_m - \varphi_m \circ \sigma \in C_c^\infty(W)$, với chuẩn bằng $\sqrt 2$ lần chuẩn của $\varphi_m$, nên các hàm này hội tụ trong $H^1$ tới thác triển $\tilde v$, và $\tilde v \in Q_W$. Cho $-\Delta_T v = \lambda v$ và cho $w \in C_c^\infty(W)$ là hàm thực. Viết $w = w_s + w_a$ với $w_s = \frac12 (w + w \circ \sigma)$ và $w_a = \frac12 (w - w \circ \sigma)$. Vì $\sigma$ bảo toàn độ đo và tích vô hướng của các gradient, và $\tilde v \circ \sigma = -\tilde v$, các tích phân của $\nabla w_s \cdot \nabla \tilde v$ và của $w_s \tilde v$ là $0$. Hàm $w_a$ triệt tiêu trên đường chéo và gần các cạnh khác của $T$, nên thu hẹp của $w_a$ trên $T$ nằm trong $Q_T$ theo phần 2 của @lem:qfrm-lattice. Vậy
$$ q_W(w, \tilde v) = 2 \int_T \nabla w_a \cdot \nabla v = 2 \lambda \int_T w_a v = \lambda \langle w, \tilde v \rangle . $$
Điều này cũng đúng với $w$ phức, và theo tính liên tục, với $w \in Q_W$. Phần 4 của @thm:qfrm-representation cho $-\Delta_W \tilde v = \lambda \tilde v$. Theo @ex:qfrm-box với $a = \pi$, các trị riêng của $W$ là $j^2 + k^2$. Trị riêng $2$ có không gian riêng sinh bởi $\sin x \sin y$, một hàm đối xứng, còn $\tilde v$ phản đối xứng và khác $0$. Vậy $\lambda \ne 2$, do đó $\lambda \ge 5$, và $\lambda_1(T) = 5$.
:::

::: solution exr:qfrm-friedrichs1934
1. Dạng $[u, v]$ tuyến tính theo $v$, và $\overline{[v, u]} = \overline{\langle v, S u \rangle} = \langle S u, v \rangle = \langle u, S v \rangle = [u, v]$ theo tính đối xứng. Bất đẳng thức $[u, u] \ge \lVert u \rVert^2$ là $S \ge 1$, nên dạng này là một tích trong.
2. Phép bao hàm có chuẩn không vượt quá $1$, nên nó thác triển thành $J : \mathcal{K} \to \mathcal{H}$ với $\lVert J \rVert \le 1$. Cho $x \in \mathcal{K}$ với $J x = 0$, là giới hạn của một dãy Cauchy $(u_n)$ trong $D(S)$ với $u_n \to 0$ trong $\mathcal{H}$. Khi đó $[u_n, u_n] \le C$. Cho $\varepsilon > 0$, lấy $N$ với $[u_n - u_m, u_n - u_m] \le \varepsilon^2$ khi $n, m \ge N$. Trong $[u_n, u_n] = [u_n, u_n - u_m] + \langle S u_n, u_m \rangle$, số hạng thứ nhất không vượt quá $C^{1/2} \varepsilon$ theo bất đẳng thức Cauchy-Schwarz, và số hạng thứ hai dần tới $0$ khi $m \to \infty$. Vậy $[u_n, u_n] \le C^{1/2} \varepsilon$ với $n \ge N$, và $x = \lim u_n = 0$.
3. Với $f \in \mathcal{H}$, $w \mapsto \langle f, J w \rangle$ là một phiếm hàm tuyến tính bị chặn trên $\mathcal{K}$, với chuẩn không vượt quá $\lVert f \rVert$. Theo @thm:hilb-riesz-frechet có đúng một $G f \in \mathcal{K}$ với $[G f, w] = \langle f, J w \rangle$, tức là $[w, G f] = \langle J w, f \rangle$. Như trong chứng minh của @thm:qfrm-representation, $[G f, G f] = \langle J G f, f \rangle \le \lVert G f \rVert_{\mathcal{K}} \lVert f \rVert$, nên $JG$ bị chặn trên $\mathcal{H}$ với chuẩn không vượt quá $1$. Vì $\langle J G g, f \rangle = [G g, G f] = \overline{[G f, G g]} = \langle g, J G f \rangle$, $JG$ tự liên hợp. Nếu $J G f = 0$, thì $G f = 0$, vì $J$ đơn ánh theo phần 2, nên $\langle J w, f \rangle = [w, G f] = 0$ với $w \in D(S)$, và $f = 0$ vì $D(S)$ trù mật trong $\mathcal{H}$. Vậy $JG$ đơn ánh, và ảnh của nó trù mật, vì $(\operatorname{ran} JG)^\perp = \ker JG = 0$ với toán tử tự liên hợp $JG$. Do đó nghịch đảo $A$ của $JG$ có miền xác định trù mật và đối xứng với ảnh $\mathcal{H}$, nên nó tự liên hợp theo @prop:sadj-real-point. Với $v, w \in D(S)$, $[w, v] = \langle w, S v \rangle = [w, G S v]$, và vì $D(S)$ trù mật trong $\mathcal{K}$, $v = G S v$. Vậy $v \in D(A)$ và $A v = S v$.
4. Không gian $J(\mathcal{K})$ với chuẩn của $\mathcal{K}$ là bổ sung đầy đủ của $D(S)$ theo chuẩn của dạng, tức là $Q(\bar q_S)$ theo phép dựng sau @eq:qfrm-closable. Vậy $D(A) = \operatorname{ran} JG \subset Q(\bar q_S)$, $A$ là một mở rộng tự liên hợp của $S$, và $A = A_F$ theo phần 4 của @thm:qfrm-friedrichs.
:::

::: solution exr:qfrm-beurlingdeny1958
1. Cho $p = q + \lambda \lVert \cdot \rVert^2$, một dạng đóng với toán tử $\lambda + A$. Vì $(\lambda + A) u = \lambda f$, $p(w, u) = \lambda \langle w, f \rangle$ với $w \in Q(q)$, và
$$ J(w) = p(w) - 2 \lambda \operatorname{Re} \langle f, w \rangle + \lambda \lVert f \rVert^2 = p(w - u) - p(u) + \lambda \lVert f \rVert^2 . $$
Vì $p(w - u) \ge \lambda \lVert w - u \rVert^2$, $u$ là điểm cực tiểu duy nhất. Vì $f$ là hàm thực, $J(\bar u) = J(u)$, nên $\bar u = u$ và $u$ là hàm thực.
2. Theo giả thiết, $q(\min(u, 1)) \le q(u)$. Tại các điểm mà $u \le 1$, $\min(u, 1) - f = u - f$. Tại các điểm mà $u > 1$, $|\min(u, 1) - f| = 1 - f < u - f$, vì $f \le 1$. Vậy $\lVert \min(u, 1) - f \rVert \le \lVert u - f \rVert$ và $J(\min(u, 1)) \le J(u)$. Theo tính duy nhất, $\min(u, 1) = u$, tức là $u \le 1$.
3. Theo phần 2, toán tử $T = \frac nt (\frac nt + A)^{-1}$ đưa các hàm thực $f \le 1$ thành các hàm thực $\le 1$, và $T^n = (1 + \frac tn A)^{-n}$ cũng vậy. Theo @prop:ston-euler, $T^n f \to e^{-tA} f$ trong $L^2$, một dãy con hội tụ hầu khắp nơi, và $e^{-tA} f \le 1$. Nếu có thêm $q(|u|) \le q(u)$, thì $e^{-tA}$ bảo toàn tính dương theo @thm:qfrm-beurling-deny, và $0 \le f \le 1$ cho $0 \le e^{-tA} f \le 1$.

Với $q_U$, phép liên hợp bảo toàn $C_c^\infty(U)$ và dạng, nên nó bảo toàn $Q_U$ và $q_U$. Điều kiện về $|u|$ là phần 1 của @lem:qfrm-lattice. Với $\min(u, 1)$, trong đó $u$ là hàm thực trong $Q_U$, cho $F_\varepsilon$ thuộc lớp $C^1$ với $F_\varepsilon(s) = s$ khi $s \le 1$, $0 \le F_\varepsilon' \le 1$ và $|F_\varepsilon(s) - \min(s, 1)| \le \varepsilon$. Chứng minh của quy tắc dây chuyền trong phần 2 của @lem:qfrm-lattice áp dụng được cho $F_\varepsilon$, nên $F_\varepsilon(u^+) \in H^1(\mathbb{R}^n)$ với $|\nabla F_\varepsilon(u^+)| \le |\nabla u^+|$, và $0 \le F_\varepsilon(u^+) \le |u|$, nên $F_\varepsilon(u^+) \in Q_U$ theo phần 3. Ta cũng có $u^- = \frac12 (|u| - u) \in Q_U$. Vậy $F_\varepsilon(u) = F_\varepsilon(u^+) - u^-$ nằm trong $Q_U$, với $\nabla F_\varepsilon(u) = F_\varepsilon'(u) \nabla u$ và $q_U(F_\varepsilon(u)) \le q_U(u)$. Khi $\varepsilon \to 0$, $F_\varepsilon(u) \to \min(u, 1)$ trong $L^2$, vì hiệu không vượt quá $\varepsilon$ và triệt tiêu tại các điểm mà $u \le 1$, một tập có phần bù với độ đo hữu hạn. @prop:qfrm-lower-semicontinuous cho $\min(u, 1) \in Q_U$ và $q_U(\min(u, 1)) \le q_U(u)$. Dạng $q_D$ là trường hợp $U = (0, 1)$.
:::

::: solution exr:qfrm-lshape-compute
Lệnh `go test -run TestTable -v` trong `examples/N12/forms` in ra các giá trị. Với hình chữ L chúng là $9.916549$, $9.728373$, $9.669817$ và $9.650416$. Các tốc độ tại $\ell = \frac1{32}$ và $\frac1{64}$ là $\log_2 (0.188176 / 0.058556) = 1.684$ và $\log_2 (0.058556 / 0.019401) = 1.594$, lớn hơn $\frac43$ và giảm dần. Nếu $\lambda_\ell = \lambda + c \ell^p$, thì $\lambda_{2\ell} - \lambda_\ell = c \ell^p (2^p - 1)$, nên $c \ell^p = (\lambda_{2\ell} - \lambda_\ell)/(2^p - 1)$ và $\lambda = \lambda_\ell - (\lambda_{2\ell} - \lambda_\ell)/(2^p - 1)$. Tại $\ell = \frac1{64}$, $p = \frac43$ cho $9.637651$, với sai số $-0.0021$, và giá trị đo được $p = 1.594$ cho $9.640803$, với sai số $+0.0011$. Chúng lần lượt tốt hơn khoảng năm và mười lần so với chính $\lambda_{1/64}$, vốn có sai số $0.0107$. Tại các bước lưới này, giá trị đúng của $p$ chưa đạt được, nên phép ngoại suy chỉ thành công một phần.

Với hình vuông, các giá trị là $20.505545$, $19.929790$, $19.786792$ và $19.751101$, với các tốc độ $2.010$ và $2.002$. Với $p = 2$, $\lambda \approx 19.751101 - 0.035691/3 = 19.739204$, so với $2\pi^2 = 19.739209$: sai số giảm từ $0.0119$ xuống $5 \cdot 10^{-6}$. Hàm riêng trơn làm cho khai triển $\lambda + c \ell^2 + O(\ell^4)$ chính xác, còn góc lõm của hình chữ L làm hỏng khai triển đó.
:::

::: solution exr:qfrm-lax-milgram
`IsCoercive.continuousLinearEquivOfBilin` là ánh xạ $u \mapsto f$ với $B u v = \langle f, v \rangle$, xem như một tương đương tuyến tính liên tục của $V$ với chính nó. Sự tồn tại của ánh xạ này là trường hợp bị chặn của định lý biểu diễn. Nghiệm có được khi áp dụng nghịch đảo của nó cho $f$. Về tính duy nhất, áp dụng tương đương này cho $u$ và so sánh các tích trong với mọi $v$.

```lean
import Mathlib

open scoped RealInnerProductSpace

variable {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V] [CompleteSpace V]

/-- Lax-Milgram: a coercive bounded bilinear form has a solution operator. -/
theorem laxMilgram_existsUnique (B : V →L[ℝ] V →L[ℝ] ℝ) (hB : IsCoercive B) (f : V) :
    ∃! u : V, ∀ v : V, B u v = ⟪f, v⟫ := by
  refine ⟨hB.continuousLinearEquivOfBilin.symm f, ?_, ?_⟩
  · intro v
    rw [← hB.continuousLinearEquivOfBilin_apply,
      ContinuousLinearEquiv.apply_symm_apply]
  · intro u hu
    apply hB.continuousLinearEquivOfBilin.injective
    rw [ContinuousLinearEquiv.apply_symm_apply]
    apply ext_inner_right ℝ
    intro v
    rw [hB.continuousLinearEquivOfBilin_apply, hu]
```

Đoạn mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
