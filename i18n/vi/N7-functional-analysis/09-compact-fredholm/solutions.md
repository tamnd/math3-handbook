---
title: Lời giải
source: content/N7-functional-analysis/09-compact-fredholm/solutions.md
source_hash: "841edb44"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fred-examples
1. Ở đây $\int_0^1 y \cdot y \, dy = \frac13$, nên $(1 - \frac{\lambda}{3}) c = \frac13$ và $c = \frac{1}{3 - \lambda}$. Nghiệm là $f = x + \frac{\lambda x}{3 - \lambda} = \frac{3 x}{3 - \lambda}$.
2. Có, vì $\int_0^1 y (y^2 - \frac12) \, dy = \frac14 - \frac14 = 0$. Các nghiệm là $f = x^2 - \frac12 + t x$ với $t \in \mathbb{K}$.
3. Ta có $B_{11} = \int_0^1 1 = 1$, $B_{12} = B_{21} = \int_0^1 x \, dx = \frac12$ và $B_{22} = \int_0^1 x^2 \, dx = \frac13$.
:::

::: answer chk:fred-compact
1. Có, với hạng $1$: toán tử đó là $x \mapsto f_1(x) \, y_1$ với $f_1(x) = x_1$ và $y_1 = e_1 + e_2$.
2. Có. Các toán tử $Q^{-1}$ và $Q$ bị chặn, nên $Q^{-1} T Q$ compact theo @prop:fred-ideal.
3. Ta có $S^* S = I$, và toán tử này không compact, vì hình cầu đơn vị đóng của $\ell^2$ không compact (@cor:nsp-compact-ball). Ta có $S S^* x = (0, x_2, x_3, \ldots)$, nên $(I - S S^*) x = x_1 e_1$. Toán tử này có hạng $1$, và nó compact.
:::

::: answer chk:fred-schauder
1. Với $y \in \ell^1$ và $x \in c_0$, ta có $(D' y)(x) = y(D x) = \sum_n y_n x_n / n$. Vậy $D'$ là toán tử đường chéo trên $\ell^1$ với các phần tử $1/n$. Nó compact, theo @thm:fred-schauder hoặc theo @exr:fred-diagonal.
2. Ta có $c = \int_0^1 x \, d\delta_{1/2}(x) = \frac12$, nên $A' \delta_{1/2}$ là độ đo với mật độ $\frac{y}{2}$.
3. Toán tử $S'$ không compact, theo nửa đảo của @thm:fred-schauder. Theo nhận xét sau chứng minh, phép dịch trái $S^*$ cũng không compact. Trực tiếp, $S^* e_{n+1} = e_n$, và dãy $(e_n)$ không có dãy con hội tụ.
:::

::: answer chk:fred-riesz
1. Ta có $z - T = 0$, nên hạt nhân của nó là cả không gian, có số chiều vô hạn. Không có mâu thuẫn, vì $\frac12 I$ không compact trên một không gian vô hạn chiều (@cor:nsp-compact-ball).
2. Vectơ $e_2$: $(I - T) e_2 = -e_1 \ne 0$ và $(I - T)^2 e_2 = -(I - T) e_1 = 0$.
3. Ta có $(z - T)^2 = z^2 - 2 z T + T^2 = z^2 (I - \frac{2}{z} T)$. Vậy $T_2 = \frac{2}{z} T$, và $T_2 = 2 T$ khi $z = 1$.
:::

::: answer chk:fred-alternative
1. Có. Theo @thm:fred-schauder, $T'$ compact trên không gian Banach $X^*$. Theo phần 2 của @thm:fred-alternative, $\dim \ker(z - T') = \dim \ker(z - T) = 0$. Vậy $z - T'$ là đơn ánh, và nó là toàn ánh theo phần 1, áp dụng cho $T'$.
2. Điều kiện là $\int_0^1 y (a + y) \, dy = \frac{a}{2} + \frac13 = 0$, nên $a = -\frac23$.
3. Hệ là $(I - \lambda u v^{\mathsf{T}}) f = g$ với $u_i = x_i$ và $v_j = w_j x_j$, và định thức của nó là $1 - \lambda \sum_j w_j x_j^2 = 1 - 2 (\frac13 + \frac{h^2}{6}) = \frac{1 - h^2}{3}$. Định thức này bằng $0$ chỉ khi $h = 1$, tức là với $n = 2$ nút.
:::

::: answer chk:fred-spectrum
1. Có. Toán tử đường chéo trên $\ell^2$ với các phần tử $1/n$ là compact. Các trị riêng của nó là các số $1/n$, và $0$ nằm trong phổ theo phần 3 của @thm:fred-spectrum. Theo phần 1, không có điểm nào khác. Đoạn $[0, 1]$ không đếm được, nên theo phần 2 nó không là phổ của một toán tử compact.
2. Nếu $T x = z x$ với $x \ne 0$ thì $z x = T^2 x = z^2 x$, nên $z = 0$ hoặc $z = 1$. Theo phần 1 của @thm:fred-spectrum, $\sigma(T) \subseteq \{0, 1\}$. Trên một không gian vô hạn chiều, $\sigma(T)$ là $\{0\}$ hoặc $\{0, 1\}$, còn trên một không gian khác không hữu hạn chiều nó cũng có thể là $\{1\}$, với $T = I$. Một vectơ $y$ nằm trong ảnh của $T$ đúng khi $T y = y$, nên ảnh là $\ker(I - T)$, hữu hạn chiều theo @thm:fred-riesz.
3. Chỉ khi $\lambda = \pi^2$. Với $\lambda \ne n^2 \pi^2$ nghiệm là duy nhất, và nó là $\frac{\sin(\pi x)}{1 - \lambda / \pi^2}$. Nhân của $K$ đối xứng và thực, nên $K^* = K$. Với $\lambda = n^2 \pi^2$, theo @prop:fred-solvability, phương trình giải được đúng khi $\sin(\pi x)$ trực giao với $\sin(n \pi x)$. Điều này chỉ sai khi $n = 1$.
:::

::: answer chk:fred-index
1. Toán tử $P$ không là toán tử Fredholm, vì hạt nhân của nó, tập các $x$ với $x_1 = 0$, có số chiều vô hạn. Toán tử $I - P$ có hạt nhân sinh bởi $e_1$ và ảnh có đối chiều $1$, nên nó là một toán tử Fredholm với chỉ số $0$.
2. Có. Chỉ số bằng $0$ và hạt nhân là $\{0\}$, nên đối hạt nhân là $\{0\}$ và $F$ là toàn ánh. Nghịch đảo của nó bị chặn theo @thm:omap-bounded-inverse.
3. Có. Thu hẹp đó là $F \iota$, trong đó $\iota$ là phép bao hàm của $X_1$, với chỉ số $-c$. Theo @prop:fred-index-product, chỉ số là $\operatorname{ind} F - c$.
:::

::: answer chk:fred-fixed-point
1. Chuẩn, căn bậc hai và phép dịch đều liên tục, nên $f$ liên tục. Ngoài ra $\lVert f(x) \rVert^2 = 1 - \lVert x \rVert^2 + \lVert x \rVert^2 = 1$. Nếu $f(x) = x$ thì $\lVert x \rVert = 1$, nên $x_1 = 0$, rồi $x_2 = x_1 = 0$, $x_3 = x_2 = 0$, và cứ thế. Vậy $x = 0$, trái với $\lVert x \rVert = 1$. Hình cầu đóng, bị chặn và lồi, nhưng nó không compact, và $f(D)$ không compact tương đối: $f(e_n) = e_{n+1}$.
2. Với $a > 0$, lấy $u = 0$ trên $[0, a]$ và $u = (t - a)^2$ với $t \ge a$. Hàm này khả vi liên tục, và $u' = 2 (t - a) = 2 \sqrt{u}$ với $t \ge a$.
3. Vế phải là một hằng số $c$, nên $u = c$ với $c = \sin c$. Vì $|\sin c| < |c|$ với $c \ne 0$, nghiệm duy nhất là $u = 0$.
:::

## Bài tập

::: solution exr:fred-degenerate-rank
1. Hàm $T f = \sum_i \big( \int_0^1 b_i f \big) a_i$ nằm trong không gian sinh bởi các $a_i$. Giả sử các $b_i$ độc lập tuyến tính. Ánh xạ $f \mapsto (\int_0^1 b_1 f, \dots, \int_0^1 b_m f)$ vào $\mathbb{K}^m$ là toàn ánh. Nếu không, một $c \in \mathbb{K}^m$ khác không thỏa $\int_0^1 \big( \sum_i c_i b_i \big) f = 0$ với mọi $f$, và $f = \overline{\sum_i c_i b_i}$ cho $\sum_i c_i b_i = 0$. Vậy mỗi $\sum_i \gamma_i a_i$ nằm trong ảnh.
2. Ta có $(x + y)^2 = x^2 \cdot 1 + x \cdot 2 y + 1 \cdot y^2$, với $a = (x^2, x, 1)$ và $b = (1, 2 y, y^2)$. Cả hai bộ ba đều độc lập tuyến tính, nên ảnh là không gian sinh bởi $1, x, x^2$, và hạng là $3$.
3. Theo Mục 9.6, $K \sin(n \pi x) = \frac{\sin(n \pi x)}{n^2 \pi^2}$. Vậy ảnh chứa các hàm $\sin(n \pi x)$ với $n \ge 1$, và các hàm này độc lập tuyến tính.
:::

::: solution exr:fred-diagonal
Giả sử $d_n \to 0$, và gọi $d^{(N)}$ là dãy giữ $N$ phần tử đầu của $d$ và thay các phần tử còn lại bằng $0$. Khi đó $T_{d^{(N)}}$ có hạng hữu hạn, và $\lVert T_d - T_{d^{(N)}} \rVert = \sup_{n > N} |d_n| \to 0$. Vậy $T_d$ compact theo @prop:asc-compact-limit. Ngược lại, giả sử $d_n \not\to 0$. Có $\varepsilon > 0$ và $n_1 < n_2 < \cdots$ với $|d_{n_k}| \ge \varepsilon$. Khi đó $T_d e_{n_k} = d_{n_k} e_{n_k}$, và $\lVert d_{n_k} e_{n_k} - d_{n_j} e_{n_j} \rVert \ge \varepsilon$ với $k \ne j$, trong mỗi không gian. Vậy ảnh của dãy bị chặn $(e_{n_k})$ không có dãy con hội tụ, và $T_d$ không compact.
:::

::: solution exr:fred-distance-compact
1. Theo @prop:wtop-orthonormal, $e_n \rightharpoonup 0$, nên $T e_n \to 0$ theo @prop:fred-weak-to-norm. Khi đó $\lVert S - T \rVert \ge \lVert S e_n - T e_n \rVert \ge 1 - \lVert T e_n \rVert \to 1$.
2. Ta có $\lVert u_n \rVert^2 = n \cdot \frac1n = 1$. Với $g \in L^2[0, 1]$, bất đẳng thức Cauchy-Schwarz cho $|\langle g, u_n \rangle| \le \sqrt{n} \cdot \frac{1}{\sqrt n} \big( \int_{1 - 1/n}^1 |g|^2 \big)^{1/2}$, và vế phải dần tới $0$ theo định lý hội tụ bị trội. Theo @thm:hilb-riesz-frechet, đó là tất cả các phiếm hàm, nên $u_n \rightharpoonup 0$. Tiếp theo, $(1 - \frac1n)^2 \le \lVert M u_n \rVert^2 = n \int_{1 - 1/n}^1 x^2 \, dx \le 1$, nên $\lVert M u_n \rVert \to 1$. Như trong phần 1, $\lVert M - T \rVert \ge \lVert M u_n \rVert - \lVert T u_n \rVert \to 1$.
:::

::: solution exr:fred-sum-kernel
1. Viết $x + y = x \cdot 1 + 1 \cdot y$, với $a_1 = x$, $b_1 = 1$, $a_2 = 1$ và $b_2 = y$. Khi đó
$$ B = \begin{pmatrix} \frac12 & 1 \\ \frac13 & \frac12 \end{pmatrix} , \qquad \det(I - \lambda B) = 1 - \lambda - \frac{\lambda^2}{12} , \qquad r = \Big( 1, \frac12 \Big) . $$
Nếu định thức $\Delta$ khác $0$, quy tắc Cramer cho $c_1 = \frac{1}{\Delta}$ và $c_2 = \frac{1}{\Delta} \big( \frac12 + \frac{\lambda}{12} \big)$, nên
$$ f = 1 + \lambda \, \frac{x + \frac12 + \frac{\lambda}{12}}{1 - \lambda - \frac{\lambda^2}{12}} . $$
Ta có $\Delta = 0$ khi $\lambda = -6 \pm 4 \sqrt3$. Khi đó ma trận có hạng $1$, và cột thứ hai $(-\lambda, 1 - \frac{\lambda}{2})$ của nó khác $0$. Định thức của $r$ và cột này là $1 - \frac{\lambda}{2} + \frac{\lambda}{2} = 1 \ne 0$, nên $r$ không nằm trong ảnh, và phương trình vô nghiệm. Không bao giờ có nhiều hơn một nghiệm.
2. Một nghiệm của $(I - \lambda_0 B) c = 0$ thỏa $c_1 = \frac{3 (1 - \lambda_0 / 2)}{\lambda_0} c_2 = \sqrt3 \, c_2$, vì $1 - \frac{\lambda_0}{2} = 4 - 2 \sqrt3$ và $\lambda_0 = 2 \sqrt3 (2 - \sqrt3)$. Vậy hạt nhân được sinh bởi $h = x + \frac{1}{\sqrt3}$. Nhân đối xứng, nên theo Mục 9.5 phương trình giải được đúng khi $\int_0^1 (a + b x) \, h(x) \, dx = 0$, tức là $a \big( \frac12 + \frac{1}{\sqrt3} \big) + b \big( \frac13 + \frac{1}{2 \sqrt3} \big) = 0$. Ngoặc thứ hai bằng $\frac{1}{\sqrt3}$ lần ngoặc thứ nhất, nên điều kiện là $a + \frac{b}{\sqrt3} = 0$.
:::

::: solution exr:fred-shift-powers
1. Theo @prop:fred-shift-index và @prop:fred-index-product, $\operatorname{ind} S^k = k \operatorname{ind} S = -k$ và $\operatorname{ind} (S^*)^k = k$.
2. Theo @prop:fred-index-product, $S^j (S^*)^k$ là một toán tử Fredholm với chỉ số $k - j$. Khi $j = k$, $S^k$ là đơn ánh, nên hạt nhân là $\ker (S^*)^k = \operatorname{span}(e_1, \dots, e_k)$.
3. Theo @thm:fred-index-stable, $S^k + T$ là một toán tử Fredholm với chỉ số $-k \ne 0$. Một toán tử khả nghịch có chỉ số $0$.
:::

::: solution exr:fred-ideal-hilbert
1. Nếu $T$ compact thì $T^* T$ cũng vậy, theo @prop:fred-ideal. Ngược lại, giả sử $T^* T$ compact, và $\lVert x_n \rVert \le 1$. Có một dãy con với $T^* T x_{n_k}$ hội tụ. Khi đó
$$ \lVert T (x_{n_k} - x_{n_j}) \rVert^2 = \langle x_{n_k} - x_{n_j}, T^* T (x_{n_k} - x_{n_j}) \rangle \le 2 \lVert T^* T x_{n_k} - T^* T x_{n_j} \rVert \to 0 , $$
nên $(T x_{n_k})$ là một dãy Cauchy, và nó hội tụ.
2. Lấy $A \in \mathcal{J}$ và $x_0$ với $y_0 = A x_0 \ne 0$. Đặt $P x = \langle u, x \rangle x_0$ và $Q y = \langle y_0, y \rangle v / \lVert y_0 \rVert^2$, cả hai đều bị chặn. Khi đó $Q A P x = \langle u, x \rangle Q y_0 = \langle u, x \rangle v$, và $Q A P \in \mathcal{J}$. Theo @thm:hilb-riesz-frechet, một toán tử hạng hữu hạn là $x \mapsto \sum_i f_i(x) y_i$ với $f_i = \langle u_i, \cdot \rangle$, một tổng hữu hạn các toán tử như vậy.
3. Theo @prop:fred-finite-rank-limit, mỗi toán tử compact trên $\ell^2$ là một giới hạn theo chuẩn của các toán tử hạng hữu hạn. Các toán tử này nằm trong $\mathcal{J}$ theo phần 2, và $\mathcal{J}$ đóng.
:::

::: solution exr:fred-rank-two-spectrum
1. Ta có $T f = \sum_i c_i(f) \, a_i$ với $c_i(f) = \int_0^1 b_i f$. Giả sử $T f = z f$ với $f \ne 0$. Khi đó $f = z^{-1} \sum_j c_j(f) a_j$, và $c_i(f) = z^{-1} \sum_j B_{ij} c_j(f)$. Vậy $B c(f) = z \, c(f)$, và $c(f) \ne 0$ vì $f \ne 0$. Ngược lại, giả sử $B c = z c$. Khi đó $f = \sum_j c_j a_j$ thỏa $c(f) = B c$, và $T f = \sum_i (B c)_i a_i = z f$. Vì các $a_i$ độc lập tuyến tính, $c \mapsto \sum_j c_j a_j$ là một ánh xạ tuyến tính đơn ánh từ $\ker(z - B)$ vào $\ker(z - T)$, và $f \mapsto c(f)$ là một ánh xạ tuyến tính đơn ánh theo chiều ngược lại. Vậy các số chiều bằng nhau.
2. Ta có $\cos(x - y) = \cos x \cos y + \sin x \sin y$, và với các tích phân trên $[0, 2\pi]$, $B = \pi I$. Vậy $\pi$ là trị riêng khác không duy nhất, với không gian riêng sinh bởi $\cos x$ và $\sin x$. Ngoài ra $0 \in \sigma(T)$ theo phần 3 của @thm:fred-spectrum, với không gian riêng gồm các $f$ trực giao với $\cos x$ và $\sin x$. Vậy $\sigma(T) = \{0, \pi\}$.
:::

::: solution exr:fred-power-compact
1. Lấy $Q = \sum_{j=0}^{m-1} z^{m-1-j} T^j$. Tổng $(z - T) Q$ rút gọn liên tiếp thành $z^m - T^m$, và $Q$ giao hoán với $T$.
2. Với $0 \le t \le 1$, đặt $Q_t = \sum_{j=0}^{m-1} z^{m-1-j} t^j T^j$. Khi đó $(z - t T) Q_t = Q_t (z - t T) = z^m - t^m T^m$. Khi $t = 0$ toán tử này là $z^m$. Khi $t > 0$ nó là $t^m \big( (z/t)^m - T^m \big)$, một toán tử Fredholm theo ý 2 của Mục 9.7. Vậy $\ker(z - t T)$ nằm trong một không gian hữu hạn chiều, và $\operatorname{ran}(z - t T)$ chứa một không gian có đối chiều hữu hạn. Do đó mỗi $z - t T$ là toán tử Fredholm. Như trong chứng minh của @thm:fred-index-stable, @prop:fred-open làm cho chỉ số hằng địa phương trên $[0, 1]$, và do đó là hằng. Tại $t = 0$ chỉ số bằng $0$.
3. Với chỉ số $0$, $\dim \ker(z - T) = \dim \operatorname{coker}(z - T)$, nên $z - T$ là đơn ánh đúng khi nó là toàn ánh. Vậy mỗi $z \ne 0$ trong $\sigma(T)$ là một trị riêng. Nếu $T x = z x$ thì $T^m x = z^m x$. Theo @thm:fred-spectrum, $T^m$ chỉ có hữu hạn trị riêng $w$ với $|w| \ge \varepsilon^m$, và mỗi trị riêng đó có $m$ căn bậc $m$. Vậy $T$ chỉ có hữu hạn trị riêng với $|z| \ge \varepsilon$.
4. Ta có $T(0, e_n) = (e_n, 0)$, không có dãy con hội tụ, nên $T$ không compact. Ta có $T^2(x, y) = T(y, 0) = (0, 0)$. Với $z \ne 0$, $(z - T)(z^{-1} + z^{-2} T) = I - z^{-2} T^2 = I$, và các thừa số giao hoán. Toán tử $T$ không là đơn ánh, nên $\sigma(T) = \{0\}$.
:::

::: solution exr:fred-alternative-index
1. Ảnh $R$ của $I - T$ đóng theo @thm:fred-riesz. Nửa đầu của chứng minh phần 2 của @prop:fred-solvability cho thấy đối chiều của $R$ không vượt quá $\dim R^0 = \dim \ker(I - T')$. Theo @thm:fred-schauder, $T'$ compact, nên số chiều này hữu hạn theo @thm:fred-riesz.
2. Theo phần 1 và @thm:fred-riesz, $I - t T$ là một toán tử Fredholm với mọi $t$. Chỉ số của nó hằng địa phương theo $t$ theo @prop:fred-open, nên là hằng trên $[0, 1]$. Tại $t = 0$ nó bằng $\operatorname{ind} I = 0$.
3. Vì $\dim \ker(I - T) = \dim \operatorname{coker}(I - T)$, toán tử $I - T$ là đơn ánh đúng khi nó là toàn ánh, và @thm:omap-bounded-inverse chặn nghịch đảo. Với $z \ne 0$, áp dụng điều này cho $T / z$.
4. Gọi $k$ là đối chiều của $R$, với $X = R \oplus \operatorname{span}(x_1, \dots, x_k)$. Mỗi $f \in R^0$ được xác định bởi $f(x_1), \dots, f(x_k)$, nên $\dim R^0 \le k$. Cùng với phần 1, $k = \dim R^0 = \dim \ker(I - T')$, vì $R^0 = \ker(I - T')$. Theo phần 2, $\dim \ker(I - T) = k$. Với $z \ne 0$, áp dụng điều này cho $T / z$, vì $\ker(z - T') = \ker(I - (T/z)')$. Các chứng minh của @prop:fred-open và @prop:fred-index-product chỉ dùng đại số tuyến tính, định lý nghịch đảo bị chặn, chuỗi Neumann và @prop:hahn-finite-complemented, nên không bước nào dùng @thm:fred-alternative.
:::

::: solution exr:fred-schauder-weak-star
1. Tập $T(X)$ là hợp của các tập $T(n \overline{B}_X)$. Mỗi tập này compact tương đối, nên hoàn toàn bị chặn, và nó có một tập con đếm được trù mật gồm các $\frac1k$-lưới hữu hạn. Vậy $T(X)$ khả li, và bao đóng của nó cũng vậy.
2. Các thu hẹp của các $g_n$ lên $Y_0$ tạo thành một dãy bị chặn trong $Y_0^*$. Theo @prop:wtop-sequential, một dãy con hội tụ yếu-sao trong $Y_0^*$, tức là hội tụ tại mỗi điểm của $Y_0$.
3. Gọi $L$ là bao đóng của $T(\overline{B}_X)$, compact và chứa trong $Y_0$, và giả sử $\lVert g_n \rVert \le c$ với $c > 0$. Cho $\varepsilon > 0$, lấy một $\frac{\varepsilon}{3 c}$-lưới hữu hạn $y_1, \dots, y_r$ của $L$, và $k_0$ với $|g_{n_k}(y_i) - g_{n_j}(y_i)| < \frac{\varepsilon}{3}$ với $k, j \ge k_0$ và mọi $i$. Với $y \in L$, lấy $y_i$ với $\lVert y - y_i \rVert < \frac{\varepsilon}{3 c}$. Khi đó $|g_{n_k}(y) - g_{n_j}(y)| < \varepsilon$. Vậy $\lVert T' g_{n_k} - T' g_{n_j} \rVert = \sup_{\lVert x \rVert \le 1} |(g_{n_k} - g_{n_j})(T x)| \le \varepsilon$, và $(T' g_{n_k})$ hội tụ trong không gian Banach $X^*$.
4. Các phần 1 đến 3 áp dụng cho $S' \in B(Y^*, X^*)$ cho thấy $S''$ compact. Như trong chứng minh của @thm:fred-schauder, $J_Y S = S'' J_X$ với các phép nhúng chính tắc, nên $J_Y(S(B_X))$ nằm trong ảnh qua $S''$ của hình cầu đơn vị của $X^{**}$, và nó hoàn toàn bị chặn. Vì $J_Y$ là một phép đẳng cự (@prop:hahn-bidual-isometry), $S(B_X)$ hoàn toàn bị chặn, và bao đóng của nó trong không gian đầy đủ $Y$ là compact (@cor:cpt-closed-totally-bounded).
:::

::: solution exr:fred-coordinate-projections
1. Đại lượng $\lVert y - P_n y \rVert$ là chuẩn của phần đuôi của $y$, và nó dần tới $0$, còn $\lVert I - P_n \rVert \le 2$. Cho $\varepsilon > 0$, lấy một $\varepsilon$-lưới hữu hạn $y_1, \dots, y_r$ của $L$ và $N$ với $\lVert y_i - P_n y_i \rVert < \varepsilon$ với $n \ge N$ và mọi $i$. Với $y \in L$ và $\lVert y - y_i \rVert < \varepsilon$, ta có $\lVert y - P_n y \rVert \le \lVert (I - P_n)(y - y_i) \rVert + \lVert y_i - P_n y_i \rVert < 3 \varepsilon$.
2. Gọi $L$ là bao đóng của $T(\overline{B}_Z)$, compact vì $X$ đầy đủ. Khi đó $\lVert T - P_n T \rVert = \sup_{\lVert z \rVert \le 1} \lVert (I - P_n) T z \rVert \le \sup_{y \in L} \lVert y - P_n y \rVert \to 0$, và $P_n T$ có hạng không quá $n$.
3. Ta có $(T - T P_n) x = \big( \sum_{k > n} x_k \big) e_1$, với chuẩn không quá $\lVert x \rVert_1$, và chuẩn bằng $1$ khi $x = e_{n+1}$. Vậy $\lVert T - T P_n \rVert = 1$, dù $T$ có hạng $1$.
:::

::: solution exr:fred-fredholm1903
1. Ta có $k(x_i, x_j) = \sum_l a_l(x_i) b_l(x_j)$, nên ma trận $(k(x_i, x_j))$ là tích của ma trận $n \times m$ $(a_l(x_i))$ và ma trận $m \times n$ $(b_l(x_j))$. Theo công thức Cauchy-Binet, định thức của nó là $\sum_S \det(a_s(x_i))_{i, s \in S} \det(b_s(x_j))_{s \in S, j}$, lấy trên các tập $S \subseteq \{1, \dots, m\}$ có $n$ phần tử. Khai triển cả hai định thức theo các song ánh $\sigma, \tau$ từ $\{1, \dots, n\}$ lên $S$, rồi lấy tích phân. Số hạng ứng với $\sigma$ và $\tau$ cho $\operatorname{sgn} \sigma \operatorname{sgn} \tau \prod_i B_{\tau(i) \sigma(i)}$. Với $\sigma$ cố định, tổng theo $\tau$ là định thức con chính $\det(B_{s t})_{s, t \in S}$. Có $n!$ song ánh $\sigma$. Vậy $c_n = n! \, e_n(B)$, trong đó $e_n(B)$ là tổng các định thức con chính cấp $n$, và $e_n(B) = 0$ khi $n > m$. Vì $\det(I + t B) = \sum_n t^n e_n(B)$, ta có $d(\lambda) = \det(I - \lambda B)$.
2. Từ @chk:fred-examples, $B = \begin{pmatrix} 1 & \frac12 \\ \frac12 & \frac13 \end{pmatrix}$, nên $d(\lambda) = (1 - \lambda)(1 - \frac{\lambda}{3}) - \frac{\lambda^2}{4} = 1 - \frac{4 \lambda}{3} + \frac{\lambda^2}{12}$. Tính trực tiếp, $c_1 = \int_0^1 (1 + x^2) \, dx = \frac43$, và
$$ c_2 = \int_0^1 \!\! \int_0^1 \big( (1 + x^2)(1 + y^2) - (1 + x y)^2 \big) \, dx \, dy = \int_0^1 \!\! \int_0^1 (x - y)^2 \, dx \, dy = \frac16 . $$
Các ma trận $(k(x_i, x_j))$ có hạng không quá $2$, nên $c_n = 0$ với $n \ge 3$, và ta lại được $d(\lambda) = 1 - \frac43 \lambda + \frac{1}{12} \lambda^2$.
3. Các cột của $(k(x_i, x_j))$ có độ dài không quá $\sqrt{n} \, \beta$, nên $|\det| \le n^{n/2} \beta^n$, và $|c_n| \le n^{n/2} \beta^n$. Vì $e^n \ge n^n / n!$, ta có $n! \ge (n/e)^n$. Vậy số hạng bậc $n$ của $d(\lambda)$ có giá trị tuyệt đối không quá $(e \, \beta \, |\lambda| / \sqrt{n})^n$. Căn bậc $n$ của nó dần tới $0$, nên chuỗi hội tụ với mọi $\lambda$, và $d$ là hàm nguyên.
:::

::: solution exr:fred-riesz1918
Đặt $U = I - T$.

1. Lấy $q$ như đã cho. Toán tử $U$ biến $R_q$ lên $R_{q+1} = R_q$. Giả sử $y \ne 0$ nằm trong $R_q \cap N_1$. Như trong chứng minh phần 1 của @thm:fred-alternative, có các $y_k \in R_q$ với $U^{k-1} y_k = y$, và khi đó $y_k \in N_k$, $y_k \notin N_{k-1}$, trái với @prop:fred-chains. Vậy $R_q \cap N_1 = \{0\}$. Nếu $x \in N_{q+1}$ thì $U^q x \in R_q \cap N_1$, nên $x \in N_q$. Do đó $N_{q+1} = N_q$, và $p \le q$. Tiếp theo, với $x \in X$, ta có $U^q x \in R_q = R_{2 q}$, chẳng hạn $U^q x = U^{2 q} y$. Khi đó $x - U^q y \in N_q$, nên $X = N_q + R_q$. Vì $N_q = N_p$, mỗi $x = n + r$ với $n \in N_p$ và $r \in R_q$ thỏa $U^p x = U^p r \in R_{p + q} \subseteq R_{p+1}$. Vậy $R_p = R_{p+1}$, và $q \le p$.
2. Theo phần 1, $X = N_p + R_p$. Nếu $x \in N_p \cap R_p$ thì quy nạp theo $k$, dùng $R_p \cap N_1 = \{0\}$, cho $N_k \cap R_p = \{0\}$, nên $x = 0$. Toán tử $U$ giao hoán với $U^p$, nên nó biến $N_p$ vào $N_p$ và $R_p$ vào $R_{p+1} = R_p$. Điều tương tự đúng với $T = I - U$.
3. Toán tử $U$ biến $R_p$ lên $R_{p+1} = R_p$, và nó là đơn ánh trên đó vì $R_p \cap N_1 = \{0\}$. Theo @thm:fred-riesz, $R_p$ đóng, nên nghịch đảo bị chặn theo @thm:omap-bounded-inverse. Theo định nghĩa, $U^p = 0$ trên $N_p$.
4. Ta có $p = 3$, $N_3 = \operatorname{span}(e_1, e_2, e_3)$, và $R_3$ là tập các $x$ với $x_1 = x_2 = x_3 = 0$.
:::

::: solution exr:fred-nystrom-compute
1. Gọi `Nystrom(func(x, y float64) float64 { return x * y }, func(float64) float64 { return 1 }, lambda, Trapezoid(n))`, và so giá trị tại $1$ với $1 + \frac{3 \lambda}{2 (3 - \lambda)}$. Chương trình cho các sai số sau.

| $\lambda$ | $n = 10$ | $n = 100$ | $n = 1000$ |
| --- | --- | --- | --- |
| $1$ | $2.322 \cdot 10^{-3}$ | $1.913 \cdot 10^{-5}$ | $1.879 \cdot 10^{-7}$ |
| $2$ | $3.750 \cdot 10^{-2}$ | $3.061 \cdot 10^{-4}$ | $3.006 \cdot 10^{-6}$ |
| $2.9$ | $9.485$ | $6.445 \cdot 10^{-2}$ | $6.320 \cdot 10^{-4}$ |

Mỗi bước chia $h$ cho khoảng $10$ và chia sai số cho khoảng $100$. Theo Mục 9.5, giá trị Nyström tại $1$ là $1 + \frac{\lambda}{2} / (\Delta - \frac{\lambda h^2}{6})$ với $\Delta = 1 - \frac{\lambda}{3}$. Vậy sai số là
$$ \frac{\lambda}{2} \cdot \frac{\lambda h^2 / 6}{\Delta \, (\Delta - \lambda h^2 / 6)} \approx \frac{\lambda^2 h^2}{12 \Delta^2} = C h^2 , \qquad C = \frac{3 \lambda^2}{4 (3 - \lambda)^2} . $$
Hằng số $C$ bằng $0.1875$, $3$ và $630.75$ với ba giá trị của $\lambda$. Với $\lambda = 1$ và $n = 10$, $C h^2 = 2.315 \cdot 10^{-3}$.

2. Giá trị $\lambda = 2.9$ gần giá trị ngoại lệ $3$, tại đó $I - \lambda A$ không khả nghịch, và $\Delta = \frac{1}{30}$ nhỏ. Giá trị tại $1$ phụ thuộc vào công thức cầu phương qua $1 / (\Delta - \frac{\lambda h^2}{6})$, và đạo hàm của $1 / \Delta$ theo $\Delta$ có độ lớn $1 / \Delta^2 = 900$. Vậy sai số cầu phương $\frac{\lambda h^2}{6}$ bị nhân với khoảng $900 \cdot \frac{\lambda}{2}$, so với $\frac94 \cdot \frac{\lambda}{2}$ khi $\lambda = 1$. Với $n = 10$, độ thay đổi $\frac{\lambda h^2}{6} \approx 0.006$ thậm chí không nhỏ so với $\Delta$, nên $C h^2 \approx 7.8$ đánh giá thấp sai số.
:::

::: solution exr:fred-lean
```lean
import Mathlib.Analysis.Normed.Operator.Compact.FredholmAlternative
import Mathlib.Analysis.Complex.Basic

open Module End

example {X : Type*} [NormedAddCommGroup X] [NormedSpace ℂ X] [CompleteSpace X]
    {T : X →L[ℂ] X} (hT : IsCompactOperator T) {c : ℂ} (hc : c ≠ 0) :
    HasEigenvalue (T : End ℂ X) c ∨ c ∈ resolventSet ℂ T :=
  hT.hasEigenvalue_or_mem_resolventSet hc
```

Vị từ `HasEigenvalue` được phát biểu cho ánh xạ tuyến tính nằm dưới `T`, và phép ép kiểu `(T : End ℂ X)` cho ánh xạ đó. Một điểm của tập giải thức là một điểm nằm ngoài phổ, nên đây là phần 1 của @thm:fred-spectrum.
:::

::: solution exr:fred-completely-continuous
1. Giả sử $(x_n)$ bị chặn. Theo @thm:wtop-reflexive-ball, một dãy con hội tụ yếu tới một $x$ nào đó, và khi đó $T x_{n_k} \to T x$ theo chuẩn. Vậy $T$ compact.
2. Theo định lý Schur, $x_n \rightharpoonup x$ trong $\ell^1$ kéo theo $x_n \to x$ theo chuẩn, nên ánh xạ đồng nhất là hoàn toàn liên tục. Nó không compact, vì hình cầu đơn vị đóng của $\ell^1$ không compact (@cor:nsp-compact-ball). Vậy phần 1 cần tính phản xạ.
:::

::: solution exr:fred-diagonal-fredholm
1. Gọi $Z$ là tập các $n$ với $d_n = 0$. Giả sử $Z$ hữu hạn và $\liminf |d_n| > 0$. Khi đó $|d_n| \ge \delta > 0$ với $n \notin Z$. Hạt nhân của $T_d$ được sinh bởi các $e_n$ với $n \in Z$. Ảnh là không gian con gồm các $x$ với $x_n = 0$ khi $n \in Z$, vì $T_d$ biến không gian con này lên chính nó, với nghịch đảo có các phần tử $1/d_n$. Vậy $T_d$ là toán tử Fredholm với chỉ số $|Z| - |Z| = 0$. Nếu $Z$ vô hạn thì hạt nhân có số chiều vô hạn. Nếu $Z$ hữu hạn và $\liminf |d_n| = 0$, lấy $n_1 < n_2 < \cdots$ ngoài $Z$ với $|d_{n_k}| \le 1/k^2$, và $y = \sum_k \frac1k e_{n_k}$. Các tổng riêng của $y$ nằm trong ảnh, vì $\frac1k e_{n_k} = T_d \big( \frac{1}{k d_{n_k}} e_{n_k} \big)$. Nhưng $y = T_d x$ sẽ đòi hỏi $|x_{n_k}| = \frac{1}{k |d_{n_k}|} \ge k$. Vậy ảnh không đóng, và $T_d$ không là toán tử Fredholm, theo @lem:fred-closed-range.
2. Đặt $f_n = \mathbf{1}_{[1/n, 1]} / x$. Khi đó $M f_n = \mathbf{1}_{[1/n, 1]} \to 1$ trong $L^2[0, 1]$. Nhưng $M f = 1$ đòi hỏi $f = 1/x$ hầu khắp nơi, và hàm này không thuộc $L^2[0, 1]$. Vậy ảnh của $M$ không đóng, và $M$ không là toán tử Fredholm, theo @lem:fred-closed-range.
:::

::: solution exr:fred-bifurcation
1. Vế phải là $\lambda c x$ với $c = \int_0^1 y \sin u(y) \, dy$. Vậy $u = a x$ với $a = \lambda c$, và khi đó $c = \varphi(a)$. Ngược lại, mỗi $a$ với $a = \lambda \varphi(a)$ cho nghiệm $a x$.
2. Vì $|\sin s| \le |s|$, với dấu bằng chỉ khi $s = 0$, ta có $|\varphi(a)| < \int_0^1 y^2 |a| \, dy = \frac{|a|}{3}$ với $a \ne 0$. Khi đó $|a| = |\lambda| |\varphi(a)| < \frac{|\lambda| |a|}{3} \le |a|$ với $|\lambda| \le 3$, điều này không thể xảy ra. Vậy $a = 0$.
3. Tích phân từng phần cho $\varphi(a) = \psi(a) / a^2$ với $\psi(a) = \sin a - a \cos a$, khi $a \ne 0$. Vì $\psi(0) = 0$ và $\psi'(a) = a \sin a$, ta có $\psi > 0$ trên $(0, \pi]$. Ngoài ra $\psi(\frac{3 \pi}{2}) = -1$, nên $\psi$ có một không điểm đầu tiên $a^* \in (\pi, \frac{3 \pi}{2})$. Trên $(0, a^*)$, hàm $g(a) = a / \varphi(a) = a^3 / \psi(a)$ liên tục. Nó dần tới $3$ khi $a \to 0$, vì $\varphi(a) = \frac{a}{3} - \frac{a^3}{30} + \cdots$, và dần tới $\infty$ khi $a \to a^*$. Theo định lý giá trị trung gian, với mỗi $\lambda > 3$ có $a \in (0, a^*)$ với $g(a) = \lambda$. Khi đó $u = a x \ne 0$ là một nghiệm.
:::
