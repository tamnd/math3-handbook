---
title: "Lời giải"
source: content/G12-lie-groups/12-lattices/solutions.md
source_hash: "43887031"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mahl-opening
1. Định thức là $2 \cdot \frac12 - 0 = 1$. Vì $(0, 1) = 2(1, \frac12) - (2, 0)$, điểm này nằm trong dàn. Các số $2$ và $-1$ không có ước chung, nên vectơ này nguyên thủy.
2. Trung bình chỉ phụ thuộc vào thể tích của $B$. Hai tập có cùng thể tích cho cùng trung bình, dù hình dạng của chúng là gì.
3. Khi số chiều bằng $1$, dàn duy nhất có đối thể tích $1$ là $\mathbb{Z}$. Không có sự chọn ngẫu nhiên nào, và số các số nguyên khác không trong một tập không phải là độ dài của tập đó.
:::

::: answer chk:mahl-lattices
1. Trong $\mathbb{Z}$ và trong $\mathbb{R}$, câu trả lời là như nhau: các nhóm $m\mathbb{Z}$ với $m \ge 1$. Các thương có $m$ phần tử và độ dài $m$. Nhóm $\{0\}$ có đối thể tích vô hạn trong cả hai.
2. Một nhóm con rời rạc là đóng, và ở đây nó compact và rời rạc, nên nó hữu hạn. Tập $F = G$ gặp mỗi lớp kề tại $|\Gamma|$ điểm, nên $\operatorname{covol}(\Gamma) = 1/|\Gamma|$ theo @lem:mahl-count.
3. Theo @eq:mahl-unfold, độ đo $\lambda$, và do đó đối thể tích, được nhân với $5$.
:::

::: answer chk:mahl-modular
1. $\begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix}$ và $\begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix}$, hoặc các ma trận đối của chúng.
2. Diện tích của phần $y > 2$ là $\int_2^\infty dy/y^2 = \frac12$. Tỉ lệ là $\frac12 \cdot \frac3\pi \approx 0.4775$.
3. Với $|\tau| = 1$, vectơ $\tau$ có cùng độ dài với vectơ $1$. Khi đó cơ sở có vectơ thứ nhất $\tau$ cũng có thể có hình dạng trong $\mathcal{F}$. Thật vậy, $\tau \mapsto -1/\tau$ đưa cung tròn vào chính nó.
:::

::: answer chk:mahl-siegel
1. Ở đây $a_1 = 1$, $a_2 = \frac{\sqrt3}{2}$ và $n_{12} = \frac12$. Vậy $a_1/a_2 = \frac{2}{\sqrt3}$, và cả hai điều kiện đúng với dấu bằng. Đối thể tích không quan trọng với chúng.
2. Chứng minh dùng $|w| \ge |v_1|$ với mọi $w \in \Lambda$ khác không. Điều này cho @eq:mahl-projection, và do đó cho cận dưới của $a_2/a_1$.
3. Các số $i(n - i)$ là $3$, $4$, $3$. Cận là $\frac{1}{36}(\frac{2}{\sqrt3})^{10} = \frac{1}{36}(\frac43)^5 \approx 0.1171$.
:::

::: answer chk:mahl-criterion
1. Với $c > (4/3)^{1/4}$, theo @cor:mahl-systole.
2. Theo @eq:mahl-ell, ta có $\ell(h\Lambda) \ge \ell(\Lambda)/\max_{h \in C}\lVert h^{-1} \rVert$. Mặt khác, tập này là ảnh của $C$ dưới một ánh xạ liên tục. Vậy nó compact, và tiêu chuẩn cho ta một số $r$ như vậy.
3. $\operatorname{diag}(1/t, 1/t, t^2)\mathbb{Z}^3$ khi $t \to \infty$. Ở đây $a_1 = a_2 = 1/t$.
:::

::: answer chk:mahl-mean-value
1. Vectơ $0$ nằm trong mọi dàn. Nó sẽ cộng thêm $f(0)$ vào vế trái, còn vế phải không đổi nếu $f$ được thay đổi tại một điểm.
2. Với $n = 1$, không gian $X_1$ là một điểm, và $\sum_{m \ne 0} f(m)$ không phải là $\int f$. Chứng minh dùng việc $G$ bắc cầu trên các vectơ khác không, còn $SL(1, \mathbb{R}) = \{1\}$ thì không.
3. Các điểm khác không trong $B$ đi thành từng cặp $\pm v$, nên số của chúng là chẵn. Nếu mọi dàn có một điểm như vậy thì số này ít nhất là $2$ và trung bình không thể là $1$.
:::

::: answer chk:mahl-cocompact
1. $B(v, e) = 3v_1 - 3v_3$ và $Q(e) = 6$. Vậy $s_e(v) = v - (v_1 - v_3)(3, 0, 1) = (-2v_1 + 3v_3, \, v_2, \, -v_1 + 2v_3)$.
2. Một dãy số nguyên hội tụ là hằng số từ một lúc nào đó. Với $x^2 - \sqrt2y^2$, các hệ số của $Q \circ \gamma_k$ có dạng $a + b\sqrt2$ với các số nguyên $a$, $b$. Các số này trù mật trong $\mathbb{R}$, nên bước đó không còn đúng.
3. Không có gì mới: $H = SO(n)$ compact, và $H_{\mathbb{Z}}$ hữu hạn.
:::

::: answer chk:mahl-dani
1. Các vectơ là $(\frac q2 - p, q)$. Vectơ ngắn nhất là $(1, 0)$, nên $\ell(\Lambda_{1/2}) = 1$. Với $t$ lớn, vectơ ngắn nhất của $g_t\Lambda_{1/2}$ là ảnh của $(0, 2)$, và giới hạn là $2$.
2. $\lVert q(\alpha + 1) \rVert = \lVert q\alpha + q \rVert = \lVert q\alpha \rVert$ với mọi số nguyên $q$.
3. Khi $t \to -\infty$, vectơ $g_t(1, 0)$ có độ dài $e^t \to 0$, với mọi $\alpha$. Vậy quỹ đạo luôn đi vào điểm nhọn.
:::

::: answer chk:mahl-computing
1. Với $v = (4, 1)$, $w = (7, 2)$, ta có $\frac{30}{17}$, nên $m = 2$ và $u = (-1, 0)$. Khi đó $v = (-1, 0)$, $w = (4, 1)$, $m = -4$ và $u = (0, 1)$. Dàn này là $\mathbb{Z}^2$.
2. Hình dạng $x + iy$ nằm trong $\mathcal{F}$, nên $v$ là một vectơ ngắn nhất, và $|v| = y^{-1/2}$. Giá trị lớn nhất là $(4/3)^{1/4} \approx 1.0746$, với $y = \frac{\sqrt3}{2}$.
3. Nhân một dàn ngẫu nhiên có đối thể tích $1$ với $\sqrt5$.
:::

## Bài tập

::: solution exr:mahl-points
(a) $\tau = i$. (b) Lấy $(3, 1)$ trừ đi $(1, 2)$: cơ sở $(1, 2)$, $(2, -1)$ trực giao, và cả hai vectơ có độ dài $\sqrt5$. Vậy $\tau = i$. (c) Với $v = (1, 1)$ và $w = (3, 0) - (1, 1) = (2, -1)$, ta có $\langle v, w \rangle = 1$, $|v|^2 = 2$ và đối thể tích $3$. Vậy $|\operatorname{Re}\tau| = \frac12$ và $\operatorname{Im}\tau = \frac32$. Các điểm $\pm\frac12 + \frac32i$ là cùng một dàn. (d) $\langle v, w \rangle/|v|^2 = \frac12$ và $\operatorname{Im}\tau = 2\sqrt3/4$. Đây là đỉnh $\frac12 + \frac{\sqrt3}{2}i$, tức là dàn lục giác.
:::

::: solution exr:mahl-reduce
Cho $v = (8, 3)$ và $w = (13, 5)$. Khi đó $\frac{119}{73}$ cho $m = 2$ và $u = (-3, -1)$. Tiếp theo, $v = (-3, -1)$, $w = (8, 3)$ và $-\frac{27}{10}$ cho $m = -3$, $u = (-1, 0)$. Cuối cùng, $v = (-1, 0)$, $w = (-3, -1)$ cho $m = 3$, $u = (0, -1)$. Vậy dàn này là $\mathbb{Z}^2$. Ta cũng thấy điều này từ định thức $13 \cdot 3 - 5 \cdot 8 = -1$. Một ma trận nguyên có định thức $\pm 1$ có một nghịch đảo nguyên.
:::

::: solution exr:mahl-not-lattice
Hai phần tử khác nhau của $\Gamma$ cách nhau ít nhất $1$ tại một vị trí của ma trận, nên $\Gamma$ rời rạc. Trong các tọa độ $g = kan$, phép nhân phải với phần tử ứng với số $m$ thay $x = n_{12}$ bằng $x + m$ và giữ nguyên $k$ và $a$. Vậy tập $F = \{ 0 \le x < 1 \}$ gặp mỗi lớp kề $g\Gamma$ tại đúng một điểm. Theo @lem:mahl-count và @eq:mahl-hyperbolic, đối thể tích là $\mu_G(F) = \int_0^\infty dy/y^2 = \infty$.
:::

::: solution exr:mahl-hexagonal
1\. Theo @eq:mahl-form-bound với $\ge$, một vectơ $m + k\tau$ có độ dài $1$ có $m^2 - |mk| + k^2 \le 1$, nên $(m, k)$ là một trong $\pm(1, 0)$, $\pm(0, 1)$, $\pm(1, 1)$, $\pm(1, -1)$. Các vectơ $\pm 1$ luôn có độ dài $1$. Các vectơ $\pm\tau$ có độ dài đó khi $|\tau| = 1$. Ta có $|1 \pm \tau|^2 = 1 \pm 2x + |\tau|^2$. Số này chỉ bằng $1$ khi $|\tau| = 1$ và $x = \mp\frac12$. Vậy có $6$ vectơ ngắn nhất tại các đỉnh, $4$ tại các điểm khác của cung tròn, và $2$ tại các điểm còn lại.

2\. Nếu $\gamma$ giữ cố định $\tau$ thì cơ sở mà $\gamma$ cho có cùng hình dạng với $1, \tau$ và cùng đối thể tích. Vậy nó là $\zeta, \zeta\tau$ với $|\zeta| = 1$, và $\zeta\Lambda = \Lambda$. Do đó $\zeta = \zeta \cdot 1$ là một vectơ ngắn nhất. Nếu chỉ có hai vectơ ngắn nhất thì $\zeta = \pm 1$ và $\gamma = \pm I$. Nếu có bốn thì chúng là $\pm 1, \pm\tau$. Với $\zeta = \pm\tau$, $\tau^2$ cũng là một trong số chúng. Mà $\tau \ne \pm 1$, nên $\tau^2 = -1$ và $\tau = i$.

3\. Chúng là các dàn lục giác (@cor:mahl-systole), nên chúng có $6$ vectơ ngắn nhất.
:::

::: solution exr:mahl-cocompact
Hàm $1$ nằm trong $C_c(G/\Gamma)$. Theo @lem:lhaa-fiber, có $u \ge 0$ trong $C_c(G)$ sao cho $\sum_\gamma u(g\gamma) = 1$ với mọi $g$. Cho $u'$ là một hàm khác như vậy. Vì $\nu$ bất biến phải,
$$ \int u \, d\nu = \int u(g)\sum_\gamma u'(g\gamma) \, d\nu(g) = \sum_\gamma \int u(g\gamma^{-1})u'(g) \, d\nu(g) = \int u' \, d\nu . $$ {#eq:mahl-same-mass}
Với $h \in G$, hàm $u'(g) = u(hg)$ có cùng tính chất như $u$. Vậy $\int u(hg) \, d\nu(g) = \int u \, d\nu > 0$. Theo @prop:lhaa-modular, một phép tịnh tiến trái nhân $\nu$ với một lũy thừa $\Delta_G(h)^{\pm 1}$. Thừa số này phải là $1$, nên $\Delta_G = 1$. Theo @thm:lhaa-quotient-measure, có một độ đo Radon bất biến $\lambda \ne 0$ trên $G/\Gamma$. Nó hữu hạn, vì $G/\Gamma$ compact.
:::

::: solution exr:mahl-finite-index
Có một hàm liên tục $f > 0$ trên $G$ với $\int f \, d\mu_G < \infty$, vì $G$ là hợp của đếm được các tập compact. Theo @eq:mahl-unfold, tổng $s(g) = \sum_{\gamma \in \Gamma} f(g\gamma)$ có tích phân hữu hạn trên $G/\Gamma$, nên nó hữu hạn hầu khắp nơi. Cho $\varphi = f/s$ tại những chỗ $s$ hữu hạn, và $\varphi = 0$ tại những chỗ khác. Khi đó $\sum_{\gamma \in \Gamma}\varphi(g\gamma) = 1$ hầu khắp nơi, và $\operatorname{covol}(\Gamma) = \int_G \varphi \, d\mu_G$ theo @eq:mahl-unfold.

Cho $\Gamma$ là hợp rời của $\Gamma'\delta_1, \dots, \Gamma'\delta_m$, và cho $\psi(g) = \sum_i \varphi(g\delta_i)$. Khi đó $\sum_{\gamma' \in \Gamma'}\psi(g\gamma') = \sum_{\gamma \in \Gamma}\varphi(g\gamma) = 1$ với hầu mọi $g$. Do đó $\operatorname{covol}(\Gamma') = \int_G \psi \, d\mu_G$. Theo tính bất biến phải, số này là $m\int_G \varphi \, d\mu_G = m\operatorname{covol}(\Gamma)$.
:::

::: solution exr:mahl-unipotent
Nhóm $\Gamma$ gồm các ma trận có phần tử nguyên là rời rạc. Cho $g \in N$. Phép nhân phải với $I + mE_{ij}$, trong đó $i < j$, cộng $m$ lần cột $i$ của $g$ vào cột $j$. Điều này làm $g_{ij}$ thay đổi $m$, và ngoài ra trong cột $j$ chỉ làm thay đổi các phần tử phía trên hàng $i$. Với mỗi cột $j = 2, \dots, n$, ta lấy $i = j - 1, j - 2, \dots, 1$ theo thứ tự này và chọn $m \in \mathbb{Z}$ sao cho $g_{ij}$ mới nằm trong $[0, 1)$. Không bước nào về sau làm thay đổi một phần tử đã xong: các bước sau trong cùng cột chỉ làm thay đổi các phần tử ở các hàng phía trên, và các bước cho các cột khác không làm thay đổi cột $j$. Vậy mỗi lớp kề $g\Gamma$ gặp tập compact gồm các ma trận trong $N$ có các phần tử trong $[0, 1]$ phía trên đường chéo. Do đó $N/\Gamma$ compact, và $\Gamma$ là một dàn theo @exr:mahl-cocompact.
:::

::: solution exr:mahl-short
Theo @eq:mahl-ell-y, điều kiện $\ell < r$ nói rằng $y > r^{-2}$. Với $r \le 1$, ta có $r^{-2} \ge 1$, nên đây là cả dải $|x| \le \frac12$ phía trên $r^{-2}$. Diện tích của nó là $\int_{r^{-2}}^\infty dy/y^2 = r^2$, và tỉ lệ là $\frac3\pi r^2$.

Với $r \ge 1$, đường thẳng $y = r^{-2}$ gặp đường tròn đơn vị tại $x = \pm x_0$, và $x_0 \le \frac12$ vì $r^{-2} \ge \frac{\sqrt3}{2}$. Với $|x| \le x_0$, cung tròn nằm phía trên đường thẳng, và mọi $y \ge \sqrt{1 - x^2}$ được tính. Với $x_0 \le |x| \le \frac12$, mọi $y > r^{-2}$ được tính. Vậy diện tích là
$$ 2\int_0^{x_0} \frac{dx}{\sqrt{1 - x^2}} + 2\big( \tfrac12 - x_0 \big)r^2 = 2\arcsin x_0 + 2r^2\big( \tfrac12 - x_0 \big) , $$ {#eq:mahl-short-area}
và thừa số $\frac3\pi$ cho công thức. Với $r = 1$, nó là $\frac3\pi$, và với $r = (4/3)^{1/4}$, nó là $\frac6\pi\arcsin\frac12 = 1$.
:::

::: solution exr:mahl-bounded-basis
Cho $C$ là tập các $g \in SL(n, \mathbb{R})$ có các cột với độ dài nhiều nhất là $R$. Nó đóng và bị chặn trong không gian các ma trận, nên nó compact. Nếu mỗi $\Lambda \in M$ có một cơ sở như đã mô tả thì ta có thể đổi dấu một vectơ và được $\Lambda = g\mathbb{Z}^n$ với $g \in C$. Vậy $M$ nằm trong ảnh compact của $C$.

Đảo lại, cho bao đóng $L$ của $M$ compact. Các ảnh trong $X_n$ của các tập mở $\{ g : \lVert g \rVert < R \}$ là mở và phủ $X_n$. Chúng lớn dần theo $R$, nên một trong số chúng chứa $L$. Một cột của $g$ có độ dài nhiều nhất là $\lVert g \rVert$.
:::

::: solution exr:mahl-forms
1\. Như trong @lem:mahl-no-zero, chỉ cần chứng minh rằng $p \mid x^2 + y^2$ kéo theo $p \mid x$ và $p \mid y$. Khi đó $p^2 \mid pz^2$, nên $p \mid z$, và ta có thể chia nghiệm cho $p$. Giả sử $p$ không chia hết $y$. Khi đó $y$ có một nghịch đảo modulo $p$, và $s = xy^{-1}$ thỏa mãn $s^2 = -1$ modulo $p$. Vậy $s$ có cấp $4$ trong nhóm gồm $p - 1$ lớp khác không modulo $p$, và $4 \mid p - 1$. Điều này sai. Vậy $p \mid y$, và khi đó $p \mid x$.

2\. $1^2 + 2^2 = 5 \cdot 1^2$. Với $x^2 + y^2 - 7z^2$, phần 1 cho thấy không có không điểm nguyên nào ngoài $0$, nên các điểm nguyên là một dàn đối compact trong nhóm của dạng này. Với $x^2 + y^2 - 5z^2$, định lý không nói gì. Theo tiêu chuẩn Godement, các điểm nguyên không đối compact.
:::

::: solution exr:mahl-quadratic
1\. Ta có $\alpha + \alpha' = b/a$ và $\alpha\alpha' = c/a$, từ đó có công thức dạng tích. Các nghiệm là vô tỉ. Vậy $m + q\alpha = 0$ với các số nguyên $m$, $q$ kéo theo $q = 0$ và $m = 0$, và điều tương tự đúng với $\alpha'$.

2\. Cho $x = m + q\alpha$. Khi đó $m + q\alpha' = x - q(\alpha - \alpha') = -(\alpha - \alpha')\big( q - \frac{x}{\alpha - \alpha'} \big)$. Với $\beta = -1/(\alpha - \alpha')$, vectơ $M(m, q)$ là $(x, q + \beta x)$. Vậy $Q(m, q) = -a(\alpha - \alpha') \cdot X \cdot Y$, trong đó $(X, Y) = M(m, q)$. Ma trận $g_t$ bảo toàn tích $XY$, nên $h_t = M^{-1}g_tM$ bảo toàn $Q$.

3\. Cho $H$ là nhóm của $Q$. Theo @thm:mahl-anisotropic, quỹ đạo $H\mathbb{Z}^2$ compact, nên ảnh của nó dưới $M$ compact. Ảnh này chứa mọi dàn $Mh_t\mathbb{Z}^2 = g_tM\mathbb{Z}^2 = g_tB\Lambda_\alpha$, trong đó $B = \begin{pmatrix} 1 & 0 \\ \beta & 1 \end{pmatrix}$. Bây giờ $g_t\Lambda_\alpha = (g_tB^{-1}g_t^{-1})\,g_tB\Lambda_\alpha$, và thừa số thứ nhất $\begin{pmatrix} 1 & 0 \\ -\beta e^{-2t} & 1 \end{pmatrix}$ nằm trong một tập compact với $t \ge 0$. Theo @eq:mahl-ell, các số $\ell(g_t\Lambda_\alpha)$ có một cận dưới dương với $t \ge 0$. Theo @thm:mahl-dani, số $\alpha$ xấp xỉ kém.
:::

::: solution exr:mahl-sol
Ma trận $S$ đối xứng với định thức $1$ và vết $3$. Các trị riêng của nó là $\mu = \frac{3 + \sqrt5}{2}$ và $\mu^{-1}$, nên $PSP^{-1} = \operatorname{diag}(\mu, \mu^{-1}) = g_T$ với $T = \log\mu \approx 0.9624$ và một ma trận thực khả nghịch $P$.

Vì $g_{kT}P = PS^k$, ta có $(Pm, kT)(Pm', k'T) = (P(m + S^km'), (k + k')T)$, và tích này nằm trong $\Gamma$ vì $S^k$ có các phần tử nguyên. Nghịch đảo là $(-PS^{-k}m, -kT)$. Vậy $\Gamma$ là một nhóm con. Nó rời rạc, vì $P\mathbb{Z}^2$ rời rạc trong $\mathbb{R}^2$ và $T\mathbb{Z}$ rời rạc trong $\mathbb{R}$.

Cho $(v, t) \in G$. Ta nhân bên phải với $(0, kT)$ và được $(v, t')$ với $t' = t + kT \in [0, T)$. Rồi ta nhân với $(Pm, 0)$ và được $(v + g_{t'}Pm, t')$. Ta có thể chọn $m$ sao cho thành phần thứ nhất này nằm trong $g_{t'}P[0, 1]^2$. Vậy mỗi lớp kề gặp tập compact $\{ (g_sPx, s) : x \in [0, 1]^2, 0 \le s \le T \}$. Do đó $G/\Gamma$ compact, và $\Gamma$ là một dàn theo @exr:mahl-cocompact.

Từ đó suy ra $G$ đơn modula. Trong nhóm các ánh xạ $ax + b$, mỗi phép co giãn $x \mapsto ax$ với $a \ne 1$ làm cho các độ dài trong nhóm con chuẩn tắc lớn hơn hoặc nhỏ hơn. Ở đây $\det g_s = 1$: một hướng giãn ra, và hướng kia co lại theo cùng một tỉ lệ.
:::

::: solution exr:mahl-cusp-measure
Từ $a_i = a_1/(t_1 \cdots t_{i - 1})$ và $\prod_i a_i = 1$, ta được $a_1^n = \prod_{i = 2}^n t_1 \cdots t_{i - 1} = \prod_{i = 1}^{n - 1} t_i^{n - i}$.

*Cận trên.* Theo chứng minh của @thm:mahl-siegel, mọi dàn có $\ell < r$ có một cơ sở trong $\mathfrak{S}$ với $a_1 = \ell < r$. Vậy theo @lem:mahl-count, áp dụng cho $F = \{ g \in \mathfrak{S} : a_1 < r \}$, chỉ cần tìm cận trên cho $\mu_G(F)$. Cố định $t_2, \dots, t_{n - 1}$ và cho $q = \prod_{i \ge 2} t_i^{n - i}$. Điều kiện là $t_1^{n - 1} < r^n/q$, và
$$ \int_{t_1^{n - 1} < r^n/q} t_1^{n - 1} \, \frac{dt_1}{t_1} = \frac{r^n}{(n - 1)q} . $$ {#eq:mahl-cusp-integral}
Thừa số $1/q$ đổi số mũ của các $t_i$ khác từ $i(n - i)$ thành $(i - 1)(n - i) > 0$. Vậy các tích phân trên $0 < t_i \le \frac{2}{\sqrt3}$ với $2 \le i \le n - 1$ hội tụ, và $\mu_G(F) \le C'r^n$.

*Cận dưới.* Cho $F'$ là tập các $g \in \mathfrak{S}$ với $t_1^{n - 1} < r^n$ và $\frac12 \le t_i \le 1$ với $i \ge 2$. Trên $F'$, ta có $a_1^n \le t_1^{n - 1} < r^n$, nên $\ell < r$. Độ đo của $F'$ là $c'r^n$ với $c' > 0$. Ta chứng minh rằng số phần tử của $F'$ trong một lớp kề có một cận $m$ chỉ phụ thuộc vào $n$. Khi đó $\lambda(\ell < r) \ge c'r^n/m$ theo @lem:mahl-count.

Cho $v_1, \dots, v_n$ là một cơ sở từ $F'$. Vì $t_1 < 1$, ta có $a_1 < a_2 \le \dots \le a_n$. Một vectơ $\sum m_jv_j$ có hệ số khác không cuối cùng là $m_j$ có độ dài ít nhất là $a_j$. Vậy $\pm v_1$ là các vectơ ngắn nhất duy nhất, và $v_1$ duy nhất sai khác dấu. Trong $v_1^\perp$, các hình chiếu $v_2', \dots, v_n'$ là một cơ sở của $\Lambda'$. Theo cùng lập luận, $\ell(\Lambda') = a_2$, và $a_i \le 2^{n}a_2$ cho $|v_j'| \le n2^na_2$. Các quả cầu bán kính $\frac12a_2$ quanh các điểm của $\Lambda'$ không chồng lên nhau. Vậy số điểm của $\Lambda'$ trong quả cầu bán kính $n2^na_2$ có một cận chỉ phụ thuộc vào $n$. Với mỗi $v_j'$, có nhiều nhất hai $v_j \in \Lambda$ có hình chiếu là nó và có $|n_{1j}| \le \frac12$. Điều này cho một cận cho số các cơ sở.

Với mọi $r > 0$, tập $\{ \ell < r \}$ có độ đo dương, nên nó khác rỗng. Theo @thm:mahl-mahler, không gian $X_n$ không compact.
:::

::: solution exr:mahl-free
1\. Cho $X$ và $Y$ là các tập $|x| > |y|$ và $|x| < |y|$ trong mặt phẳng. Với $k \ne 0$ và $(x, y) \in Y$, ta có $|x + 2ky| \ge 2|y| - |x| > |y|$, nên $U^kY \subseteq X$. Tương tự, $L^kX \subseteq Y$. Cho $w = U^{k_1}L^{k_2}U^{k_3} \cdots U^{k_s}$ với các số mũ khác không, bắt đầu và kết thúc bằng một lũy thừa của $U$. Khi đó $wY \subseteq X$, nên $w \ne I$. Mọi từ rút gọn $\ne 1$ còn lại trở thành một từ như vậy nếu ta liên hợp nó bằng một lũy thừa thích hợp của $U$. Vậy không từ rút gọn nào cho $I$.

2\. Cho $S$ là tập các ma trận như đã mô tả. Tích và nghịch đảo của các ma trận như vậy thuộc cùng loại, nên $S$ là một nhóm. Nó chứa $U$ và $L$, nên $F \subseteq S$. Cho $g \in S$ có cột thứ nhất $(a, c)$, với $a$ lẻ và $c$ chẵn, nên $|a| \ne |c|$. Nếu $|a| > |c| > 0$ thì có một $U^kg$ có phần tử thứ nhất $a + 2kc$ với $|a + 2kc| \le |c|$, và thậm chí $< |c|$. Nếu $|c| > |a|$ thì có một $L^kg$ có phần tử thứ hai $c + 2ka$ với cỡ nhỏ hơn $|a|$. Các bước này làm cho $|a| + |c|$ nhỏ hơn, nên cuối cùng $c = 0$. Khi đó $a = \pm 1$, và $a = 1$ do số dư modulo $4$. Vậy ma trận cuối cùng là một lũy thừa của $U$, và $g \in F$.

3\. Nhóm $F$ chứa hạt nhân của đồng cấu từ $SL(2, \mathbb{Z})$ đến nhóm hữu hạn $SL(2, \mathbb{Z}/4)$. Vậy $F$ có chỉ số hữu hạn trong $SL(2, \mathbb{Z})$, và nó là một dàn theo @thm:mahl-modular và @exr:mahl-finite-index.
:::

::: solution exr:mahl-density
Cho $B$ là một quả cầu quanh $0$ có thể tích $V < 2\zeta(n)$. Theo @thm:mahl-siegel-formula, số trung bình các vectơ nguyên thủy trong $B$ là $V/\zeta(n) < 2$. Cùng với $v$, $-v$ cũng nằm trong $B$, nên số này là chẵn, và có một dàn không có vectơ nguyên thủy nào trong $B$. Khi đó nó không có vectơ khác không nào trong $B$, vì mỗi vectơ như vậy là một bội $mw$ của một vectơ nguyên thủy $w$ với $|w| \le |mw|$.

Vậy với mỗi $R$ nhỏ hơn bán kính $R_0$ của quả cầu có thể tích $2\zeta(n)$, có một dàn với $\ell \ge R$. Theo @cor:mahl-systole, hàm $\ell$ có một giá trị lớn nhất, và giá trị này $\ge R_0$. Cho $\Lambda$ là một dàn với $\ell(\Lambda) \ge R_0$. Các quả cầu bán kính $R_0/2$ quanh các điểm của nó không chồng lên nhau. Có một quả cầu cho mỗi ô có thể tích $1$, nên mật độ là thể tích của một quả cầu, $2\zeta(n)/2^n$.

Với $n = 2$, số này là $\frac{\pi^2}{12} \approx 0.8225$. Với dàn lục giác, $\ell^2 = \frac{2}{\sqrt3}$, và mật độ là $\frac\pi4 \cdot \frac{2}{\sqrt3} \approx 0.9069$.
:::

::: solution exr:mahl-matrix
Các vectơ khác không của $\Lambda_A$ là $(x, q)$ với $x = Aq + p$. Số $|x|^m|q|^n$ không đổi khi ta thay $(x, q)$ bằng $g_t(x, q) = (e^{t/m}x, e^{-t/n}q)$.

Cho $A$ xấp xỉ kém với hằng số $c$. Nếu $q \ne 0$ thì hai phần $x'$ và $q'$ của $g_t(x, q)$ thỏa mãn $|x'|^m|q'|^n \ge c$, nên phần dài hơn trong hai phần này có độ dài ít nhất là $c^{1/(m + n)}$. Nếu $q = 0$ thì $x = p$ và $|x'| \ge |p| \ge 1$ với $t \ge 0$. Vậy $\ell(g_t\Lambda_A) \ge \min(1, c^{1/(m + n)})$, và bao đóng compact theo @thm:mahl-mahler.

Đảo lại, cho $\ell(g_t\Lambda_A) \ge r$ với mọi $t \ge 0$, trong đó $0 < r \le 1$. Cho $q \ne 0$ và $x = Aq + p$. Chọn $t$ với $e^{-t/n}|q| = \frac r2$. Số $t$ này dương vì $|q| \ge 1$. Vectơ $g_t(x, q)$ có độ dài ít nhất là $r$, nên $e^{t/m}|x| \ge \frac{\sqrt3}{2}r \ge \frac r2$. Do đó $|x|^m|q|^n = (e^{t/m}|x|)^m(e^{-t/n}|q|)^n \ge (\frac r2)^{m + n}$, và $A$ xấp xỉ kém.
:::

::: solution exr:mahl-law
Phép kiểm thử của `examples/G12/lattices` cho các tỉ lệ này trong một lần chạy. Các giá trị chính xác là @eq:mahl-short và @eq:mahl-short-long.

| $r$ | tỉ lệ có $\ell < r$ | xác suất chính xác |
| --- | --- | --- |
| $0.5$ | $0.2412$ | $0.2387$ |
| $1$ | $0.9554$ | $0.9549$ |
| $1.02$ | $0.9792$ | $0.9791$ |
| $1.05$ | $0.9963$ | $0.9963$ |

Sai số chuẩn với $r = 0.5$ là $\sqrt{0.2387 \cdot 0.7613/100000} \approx 0.0013$. Độ lệch ở đó khoảng hai lần sai số chuẩn, và ở các hàng khác nó nhỏ hơn một lần.
:::

::: solution exr:mahl-lean
Một số chính phương có số dư $0$ hoặc $1$ khi chia cho $3$, nên `three_dvd` cho thấy rằng $3$ chia hết $x$ và $y$. Khi đó $3$ cũng chia hết $z$, và $(x/3, y/3, z/3)$ là một nghiệm. Chứng minh của @lem:mahl-no-zero lấy một nghiệm nhỏ nhất ở chỗ này. Trong Lean, một phép quy nạp theo một cận $n$ của $|z|$ dễ hơn, và `descent` chứng minh theo cách này rằng $z = 0$. Phần còn lại là $x^2 + y^2 = 0$.

```lean
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

theorem three_dvd {x y z : ℤ} (h : x ^ 2 + y ^ 2 = 3 * z ^ 2) :
    x % 3 = 0 ∧ y % 3 = 0 := by
  have hx : x % 3 = 0 ∨ x % 3 = 1 ∨ x % 3 = 2 := by omega
  have hy : y % 3 = 0 ∨ y % 3 = 1 ∨ y % 3 = 2 := by omega
  have h' : (x ^ 2 + y ^ 2) % 3 = 0 := by rw [h]; exact Int.mul_emod_right 3 _
  rcases hx with hx | hx | hx <;> rcases hy with hy | hy | hy <;>
    simp [pow_two, Int.add_emod, Int.mul_emod, hx, hy] at h' ⊢

theorem descent (n : ℕ) : ∀ x y z : ℤ, z.natAbs ≤ n → x ^ 2 + y ^ 2 = 3 * z ^ 2 → z = 0 := by
  induction n with
  | zero => intro x y z hz _; omega
  | succ n ih =>
    intro x y z hz h
    obtain ⟨hx, hy⟩ := three_dvd h
    obtain ⟨a, rfl⟩ := Int.dvd_of_emod_eq_zero hx
    obtain ⟨b, rfl⟩ := Int.dvd_of_emod_eq_zero hy
    have hz3 : z % 3 = 0 := by
      have h2 : (z ^ 2) % 3 = 0 := by
        rw [show z ^ 2 = 3 * (a ^ 2 + b ^ 2) by linarith]; exact Int.mul_emod_right 3 _
      have hc : z % 3 = 0 ∨ z % 3 = 1 ∨ z % 3 = 2 := by omega
      rcases hc with hc | hc | hc <;> simp [pow_two, Int.mul_emod, hc] at h2 ⊢
    obtain ⟨c, rfl⟩ := Int.dvd_of_emod_eq_zero hz3
    have hc : c = 0 := ih a b c (by omega) (by linarith)
    omega

example (x y z : ℤ) (h : x ^ 2 + y ^ 2 = 3 * z ^ 2) : x = 0 ∧ y = 0 ∧ z = 0 := by
  obtain rfl := descent z.natAbs x y z le_rfl h
  have hx : x ^ 2 = 0 := by linarith [sq_nonneg x, sq_nonneg y]
  have hy : y ^ 2 = 0 := by linarith [sq_nonneg x, sq_nonneg y]
  exact ⟨pow_eq_zero_iff (two_ne_zero) |>.mp hx, pow_eq_zero_iff (two_ne_zero) |>.mp hy, rfl⟩
```
:::
