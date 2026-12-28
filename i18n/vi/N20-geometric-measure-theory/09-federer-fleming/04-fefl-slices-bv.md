---
title: "Lát cắt theo một phép chiếu"
source: content/N20-geometric-measure-theory/09-federer-fleming/04-fefl-slices-bv.md
source_hash: "956b8be1"
translator: agent
reviewed_by: ""
---

Mục 8.7 cắt một dòng bằng một hàm, và số chiều giảm một đơn vị. Khi dùng $m$ tọa độ cùng lúc, các lát cắt của một dòng $m$ chiều là các điểm. Ta chứng minh rằng các điểm này chuyển động chậm.

Cho $I = (i_1 < \dots < i_m)$, gọi $\pi(x) = (x_{i_1}, \dots, x_{i_m})$ là phép chiếu tọa độ $\mathbb{R}^n \to \mathbb{R}^m$, và đặt $dx^I = dx^{i_1} \wedge \dots \wedge dx^{i_m}$.

::: example ex:fefl-circle-slices (Các lát cắt của một đường tròn)
Cho $T$ là đường tròn đơn vị, chạy ngược chiều kim đồng hồ, và $\pi(x_1, x_2) = x_1$. Với $|y| < 1$, đặt $s = \sqrt{1 - y^2}$. Nửa dưới của đường tròn chạy sang phải và nửa trên chạy sang trái, nên
$$ T(\psi(x_1) \, \varphi \, dx^1) = \int_{-1}^1 \psi(y) \, \big( \varphi(y, -s) - \varphi(y, s) \big) \, dy . $$
Lát cắt tại $y$ là $[\![(y, -s)]\!] - [\![(y, s)]\!]$. Với $y$ gần $0$, hai điểm chuyển động chậm theo $y$. Ở gần $y = 1$ chúng chuyển động nhanh, với tốc độ $\frac{|y|}{s}$. Ở đó hình chiếu của độ đo độ dài có mật độ lớn $\frac2s$. Trong @fig:fefl-slices, một đường cong có một điểm trên một số vị trí và ba điểm trên các vị trí khác.
:::

::: figure fig:fefl-slices {fig=n20-fefl-slices width=0.95}
(a) Một đường cong và các điểm trên hai vị trí $y$ và $y'$, cùng với dấu của chúng. (b) Hàm $y \mapsto T_y(\varphi)$ với một hàm $\varphi$ nhô lên quanh điểm được đánh dấu. Nó có biến phân bị chặn.
:::

## Các lát cắt như những độ đo

Cho $T$ là một dòng chuẩn tắc có số chiều $m \ge 1$ với giá compact. Với $\varphi \in C_c^\infty(\mathbb{R}^n)$, dòng $T \llcorner \varphi$ là chuẩn tắc theo @eq:curr-product-rule. Ảnh của nó qua $\pi$ là một dòng chuẩn tắc có số chiều cao nhất trong $\mathbb{R}^m$. Vậy theo @thm:curr-top-dimension có một hàm $u_\varphi \in BV(\mathbb{R}^m)$ với
$$ \pi_\#( T \llcorner \varphi ) = [\![\mathbb{R}^m]\!] \llcorner u_\varphi , \qquad \int_{\mathbb{R}^m} \psi \, u_\varphi \, dy = T \big( (\psi \circ \pi) \, \varphi \, dx^I \big) $$ {#eq:fefl-slice-function}
với $\psi \in C_c^\infty(\mathbb{R}^m)$. Trong ví dụ trên, $u_\varphi(y)$ là giá trị của lát cắt tại $\varphi$. Trong trường hợp tổng quát ta dùng điều này làm định nghĩa. Đặt $\nu = \pi_\#( \lVert T \rVert + \lVert \partial T \rVert )$, một độ đo hữu hạn trên $\mathbb{R}^m$. *Hàm cực đại* của nó là
$$ M\nu(y) = \sup_{r > 0} \frac{\nu( \overline{B}(y, r) )}{\omega_m r^m} . $$ {#eq:fefl-maximal}

::: theorem thm:fefl-slices-bv (Lát cắt theo một phép chiếu) {lean="none: Mathlib has no currents and no functions of bounded variation of several variables"}
Cho $T$ là một dòng chuẩn tắc có số chiều $m \ge 1$ trên $\mathbb{R}^n$ với giá compact.

1. Với hầu hết mọi $y \in \mathbb{R}^m$ có một độ đo có dấu hữu hạn $T_y$ trên $\operatorname{supp} T \cap \pi^{-1}(y)$ sao cho với mỗi $\varphi \in C_c^\infty(\mathbb{R}^n)$ ta có $T_y(\varphi) = u_\varphi(y)$ với hầu hết mọi $y$. Các $T_y$ là duy nhất sai khác một tập có độ đo không các $y$, và $\int_{\mathbb{R}^m} \mathbf{M}(T_y) \, dy \le \mathbf{M}(T)$.
2. Ta có $|Du_\varphi| \le \sup |\varphi| \; \pi_\# \lVert \partial T \rVert + \sup |d\varphi| \; \pi_\# \lVert T \rVert$ với $\varphi \in C_c^\infty(\mathbb{R}^n)$.
3. Tồn tại một hằng số $c = c(m)$ và một tập có độ đo không $N$ sao cho với $y, y' \notin N$ và mọi hàm $\varphi$ có $|\varphi| \le 1$ và $\operatorname{Lip}(\varphi) \le 1$, ta có
$$ |T_y(\varphi) - T_{y'}(\varphi)| \le c \, |y - y'| \, \big( M\nu(y) + M\nu(y') \big) . $$ {#eq:fefl-slices-lipschitz}
:::

Ta viết $T_y = \langle T, \pi, y \rangle$ và gọi nó là *lát cắt* của $T$ trên $y$. Với $m = 1$ và $\pi(x) = x_i$, đây là lát cắt $\langle T, x_i, y \rangle$ của @def:curr-slice với hầu hết mọi $y$. Trong cả hai trường hợp, tích phân của $\psi(y)$ nhân với giá trị của lát cắt tại $\varphi$ là $T(\psi(x_i) \, \varphi \, dx^i)$, và các $T_y$ là duy nhất. Phần 3 nói rằng các lát cắt là một hàm Lipschitz của $y$ trên mỗi tập $\{M\nu \le \lambda\}$, nếu ta đo khoảng cách giữa chúng bằng các hàm thử $\varphi$ như trong chuẩn phẳng. Bổ đề sau cho thấy các tập như vậy là lớn.

::: lemma lem:fefl-maximal (Hàm cực đại) {lean="none: Mathlib has no functions of bounded variation of several variables"}

1. Cho $\nu$ là một độ đo hữu hạn trên $\mathbb{R}^m$. Với $\lambda > 0$, ta có $|\{ M\nu > \lambda \}| \le \frac{c}{\lambda} \, \nu(\mathbb{R}^m)$.
2. Cho $u \in BV(\mathbb{R}^m)$. Tồn tại một tập có độ đo không sao cho với mọi $y, y'$ nằm ngoài nó, ta có
$$ |u(y) - u(y')| \le c \, |y - y'| \, \big( M|Du|(y) + M|Du|(y') \big) . $$ {#eq:fefl-pointwise}
:::

::: proof
1. Tập $A = \{M\nu > \lambda\}$ là mở, vì một hình cầu lớn hơn một chút quanh một điểm lân cận vẫn có thương lớn hơn $\lambda$. Mỗi $y \in A$ là tâm của một hình cầu đóng $\overline{B}$ với $|\overline{B}| < \frac1\lambda \nu(\overline{B})$. Bán kính của các hình cầu này bị chặn. Theo @thm:hcov-besicovitch, $2 \cdot 9^m$ họ các hình cầu rời nhau thuộc loại này phủ $A$. Trong mỗi họ, tổng các thể tích không quá $\frac1\lambda \nu(\mathbb{R}^m)$.

2. Cho $y$ là một điểm Lebesgue của $u$ (@cor:hcov-lebesgue-points), và gọi $u_{y,r}$ là trung bình của $u$ trên $B(y, r)$. Theo @thm:fper-poincare, ta có
$$ |u_{y,r/2} - u_{y,r}| \le \frac{2^m}{\omega_m r^m} \int_{B(y, r)} |u - u_{y,r}| \, dx \le \frac{c \, r}{\omega_m r^m} \, |Du|(B(y, r)) \le c \, r \, M|Du|(y) . $$
Tổng trên các bán kính $r, \frac r2, \frac r4, \dots$ cho $|u(y) - u_{y,r}| \le 2c \, r \, M|Du|(y)$. Bây giờ đặt $r = |y - y'|$. Vì $B(y', r) \subset B(y, 2r)$, cùng ước lượng đó cho $|u_{y',r} - u_{y,2r}| \le c \, r \, M|Du|(y)$. Cộng ba hiệu $u(y) - u_{y,2r}$, $u_{y,2r} - u_{y',r}$ và $u_{y',r} - u(y')$.
:::

::: proof {of=thm:fefl-slices-bv}
*Phần 2.* Theo @eq:curr-product-rule, $\partial(T \llcorner \varphi) = (\partial T) \llcorner \varphi - T \llcorner d\varphi$. Phép chiếu không làm tăng khối lượng, và theo @thm:curr-top-dimension, $|Du_\varphi| = \lVert \pi_\# \partial (T \llcorner \varphi) \rVert$. Đây là khẳng định.

*Phần 1.* Gọi $g$ là đạo hàm của độ đo $\pi_\# \lVert T \rVert$ đối với độ đo Lebesgue. Theo @thm:hcov-differentiation, nó hữu hạn hầu khắp nơi, và $\int g \, dy \le \mathbf{M}(T)$. Theo @eq:fefl-slice-function và định lý Lebesgue về các điểm $y$, $|u_\varphi(y)| \le g(y) \sup |\varphi|$ hầu khắp nơi. Lấy $\mathcal{C}$ là một tập đếm được các hàm trong $C_c^\infty(\mathbb{R}^n)$ sao cho nó là một không gian vectơ trên $\mathbb{Q}$ và trù mật trong $C_c(\mathbb{R}^n)$ theo chuẩn đều. Ta chọn các hàm của nó sao cho với mỗi hình cầu $B(0, k)$, các hàm trong $\mathcal{C}$ có giá nằm trong $B(0, k)$ trù mật trong $C_c(B(0, k))$. Với hầu hết mọi $y$, ánh xạ $\varphi \mapsto u_\varphi(y)$, xét trên $\mathcal{C}$, là tuyến tính trên $\mathbb{Q}$, với cận $g(y) \sup |\varphi|$. Vì vậy nó mở rộng được lên $C_c(\mathbb{R}^n)$, và nó là một độ đo có dấu $T_y$ với $\mathbf{M}(T_y) \le g(y)$ theo @thm:hcov-vector-riesz.

Cho $\varphi \in C_c^\infty(\mathbb{R}^n)$, và cho $\varphi_j \in \mathcal{C}$ hội tụ đều tới $\varphi$. Khi đó $\int |u_{\varphi_j} - u_\varphi| \, dy \le \sup |\varphi_j - \varphi| \; \mathbf{M}(T) \to 0$. Do đó với một dãy con, $u_{\varphi_j}(y) \to u_\varphi(y)$ hầu khắp nơi. Vậy $u_\varphi(y) = T_y(\varphi)$ hầu khắp nơi. Các $T_y$ là duy nhất, vì các giá trị của chúng trên $\mathcal{C}$ được cho ở ngoài một tập có độ đo không.

Nếu giá của $\varphi$ không cắt $\operatorname{supp} T$ thì $u_\varphi = 0$. Dùng một số đếm được các $\varphi$, ta thấy $T_y$ tập trung trên $\operatorname{supp} T$ với hầu hết mọi $y$. Cho $\zeta \in C_c^\infty(\mathbb{R}^m)$. Theo @eq:fefl-slice-function, hàm ứng với $(\zeta \circ \pi) \varphi$ là $\zeta u_\varphi$, nên $T_y((\zeta \circ \pi) \varphi) = \zeta(y) T_y(\varphi)$. Dùng điều này cho một số đếm được các $\zeta$ và $\varphi$, trù mật theo chuẩn đều. Từ đó suy ra với hầu hết mọi $y$, $T_y$ tập trung trên $\pi^{-1}(y)$.

*Phần 3.* Xét tập mọi hàm trơn $\varphi$ có giá compact, $|\varphi| \le 1$ và $\operatorname{Lip}(\varphi) \le 1$. Nó có một tập con đếm được $\mathcal{L}$ trù mật trong nó đối với hội tụ đều trên $\operatorname{supp} T$. Với $\varphi \in \mathcal{L}$, phần 2 cho $|Du_\varphi| \le \nu$. Vì vậy @eq:fefl-pointwise chính là @eq:fefl-slices-lipschitz cho $\varphi$, ở ngoài một tập có độ đo không. Lấy hợp của các tập có độ đo không này với mọi $\varphi \in \mathcal{L}$. Mọi hàm Lipschitz $\varphi$ như trong phần 3 là giới hạn đều trên $\operatorname{supp} T$ của các hàm trong $\mathcal{L}$. Để thấy điều này, hãy làm trơn nó, rồi nhân nó với một hàm giảm chậm từ $1$ xuống $0$ ở xa. Tích có thể có hằng số Lipschitz $1 + \delta$ với $\delta$ nhỏ, nên hãy chia nó cho $1 + \delta$. Cả hai vế của @eq:fefl-slices-lipschitz đều qua được giới hạn.
:::

Theo @eq:fefl-slice-function, độ đo $T_I = \langle dx^I, \vec{T} \rangle \, \lVert T \rVert$ thỏa mãn $\int \varphi \, (\psi \circ \pi) \, dT_I = \int \psi(y) \, T_y(\varphi) \, dy$. Cả hai vế đều là độ đo khi xem như hàm của $\varphi$, nên với mỗi hàm Borel bị chặn $\varphi$, ta có
$$ \int_{\mathbb{R}^n} \varphi \, dT_I = \int_{\mathbb{R}^m} T_y(\varphi) \, dy . $$ {#eq:fefl-slice-measure}

## Lát cắt của các dòng khả trường

::: proposition prop:fefl-slices-whole (Lát cắt của dòng khả trường có số bội nguyên) {lean="none: Mathlib has no currents and no coarea formula"}
Cho $T$ là khả trường và chuẩn tắc, được cho bởi $E, \theta, \tau$, có số chiều $m \ge 1$. Với hầu hết mọi $y \in \mathbb{R}^m$, tập $E \cap \pi^{-1}(y)$ hữu hạn, và
$$ T_y = \sum_{x \in E, \, \pi(x) = y} \operatorname{sgn} \langle dx^I, \tau(x) \rangle \, \theta(x) \, [\![x]\!] . $$ {#eq:fefl-slices-whole}
:::

::: proof
Số $\langle dx^I, \tau(x) \rangle$ là định thức của $\pi$ trên một cơ sở trực chuẩn của $T_xE$, nên giá trị tuyệt đối của nó là Jacobi $J^E \pi(x)$. Theo @thm:rcfb-coarea với $k = m$, ta có
$$ \begin{aligned} T( (\psi \circ \pi) \, \varphi \, dx^I ) &= \int_E (\psi \circ \pi) \, \varphi \, \operatorname{sgn} \langle dx^I, \tau \rangle \, \theta \, J^E \pi \, d\mathcal{H}^m \\ &= \int_{\mathbb{R}^m} \psi(y) \sum_{x \in E, \, \pi(x) = y} \varphi(x) \operatorname{sgn} \langle dx^I, \tau(x) \rangle \, \theta(x) \, dy . \end{aligned} $$
Khi thay dấu và $\varphi$ bằng $1$, tích phân theo $y$ không quá $\mathbf{M}(T)$. Do đó với hầu hết mọi $y$, tổng của các $\theta(x)$ là hữu hạn, và có hữu hạn $x$. Khẳng định suy ra từ tính duy nhất trong phần 1 của @thm:fefl-slices-bv.
:::

Ta cũng có thể cắt theo từng tọa độ, lần lượt hết tọa độ này đến tọa độ khác. Cách này theo dõi được biên.

::: lemma lem:fefl-iterated (Lần lượt từng tọa độ) {lean="none: Mathlib has no currents"}
Cho $T$ là chuẩn tắc có số chiều $m \ge 2$ với giá compact, và cho $J = (i_1 < \dots < i_{m-1})$. Với hầu hết mọi $y \in \mathbb{R}^{m-1}$, các lát cắt
$$ S^1 = \langle T, x_{i_1}, y_1 \rangle , \quad S^2 = \langle S^1, x_{i_2}, y_2 \rangle , \quad \dots , \quad S_y = S^{m-1} = \langle S^{m-2}, x_{i_{m-1}}, y_{m-1} \rangle $$
tồn tại và là các dòng chuẩn tắc, và $\partial S_y = (-1)^{m-1} \, (\partial T)_y$, trong đó $(\partial T)_y$ là lát cắt của $\partial T$ theo các tọa độ trong $J$. Nếu $T$ là khả trường thì $S_y$ là một dòng khả trường có số chiều $1$ với hầu hết mọi $y_1$, rồi với hầu hết mọi $y_2$, và cứ thế.
:::

::: proof
Theo @thm:curr-slicing, hầu hết mọi lát cắt của một dòng chuẩn tắc là chuẩn tắc. Do đó với hầu hết mọi $y_1$, rồi với hầu hết mọi $y_2$, và cứ thế, các $S^k$ tồn tại. Theo phần 1 của định lý này, mỗi bước cho nhân tử $-1$. Vì vậy $\partial S_y$ là $(-1)^{m-1}$ nhân với dòng mà ta thu được từ $\partial T$ bằng cùng $m - 1$ lần cắt đó. Với $f$ trơn và $N$ chuẩn tắc, ta có $\int \psi(r) \langle N, f, r \rangle(\omega) \, dr = N(\psi(f) \, df \wedge \omega)$, như trong chứng minh của @prop:curr-integral-slices. Dùng điều này $m - 1$ lần. Áp dụng lát cắt cuối của $\partial T$ cho $\varphi$ rồi lấy tích phân với $\psi_1(y_1) \cdots \psi_{m-1}(y_{m-1})$, ta được $\partial T( \psi_1(x_{i_1}) \cdots \psi_{m-1}(x_{i_{m-1}}) \, \varphi \, dx^J )$. Theo @eq:fefl-slice-function, lát cắt $(\partial T)_y$ cho cùng số này. Vậy hai dòng đó trùng nhau với hầu hết mọi $y$. Nếu $T$ là khả trường thì mỗi $S^k$ cũng vậy, theo @prop:curr-integral-slices.

*Tính đo được.* Giá trị của một lát cắt $\langle N, f, r \rangle$ tại một dạng là giới hạn khi $k \to \infty$ của $N(\gamma_k(f - r) \, d\omega) - \partial N(\gamma_k(f - r) \, \omega)$, trong đó $\gamma_k$ liên tục và giảm tới hàm chỉ thị của $(-\infty, 0]$. Nếu $N$ phụ thuộc các biến trước đó theo cách Borel thì các số này là Borel theo các biến ấy và liên tục theo $r$. Do đó lát cắt cuối là một hàm Borel của $y$. Khi ấy định lý Fubini biến các phát biểu về dòng chuẩn tắc và biên của chúng cho $y_1$, rồi $y_2$, và cứ thế, thành các phát biểu về hầu hết mọi $y$.
:::

::: check chk:fefl-slices-bv
1. Cho $T = [\![0, a]\!]$ với $a = (3, 4)$ trong mặt phẳng. Tính các lát cắt của $T$ theo $x_1$ và theo $x_2$, và kiểm tra $\int \mathbf{M}(T_y) \, dy \le \mathbf{M}(T)$ cho cả hai.
2. Cho $T$ là luồng của @ex:curr-spread. Tìm $T_y$ với $\pi = x_1$, và với $\pi = x_2$.
3. Trong @ex:fefl-circle-slices, $\nu$ là gì với $\pi = x_1$? Khi $y \to 1$, $M\nu(y)$ có còn bị chặn không?
:::
