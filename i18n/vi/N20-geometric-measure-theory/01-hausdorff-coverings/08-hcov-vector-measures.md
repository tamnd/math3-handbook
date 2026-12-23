---
title: "Độ đo vectơ và các giới hạn của chúng"
source: content/N20-geometric-measure-theory/01-hausdorff-coverings/08-hcov-vector-measures.md
source_hash: "59d5f7b7"
translator: agent
reviewed_by: ""
---

Mục này thêm một hướng vào một độ đo Radon. Mục đích là tính compact: một dãy bị chặn các độ đo như vậy có một dãy con hội tụ. Các Chương 6, 9 và 10 bắt đầu bằng bước này.

## Các độ đo có hướng

::: definition def:hcov-vector-measure (Độ đo Radon vectơ)
Cho $\Omega \subset \mathbb{R}^n$ là một tập mở. Một **độ đo Radon vectơ** trên $\Omega$ với giá trị trong $\mathbb{R}^N$ là một ánh xạ $\nu$ gán cho mỗi tập Borel $B$ có bao đóng compact trong $\Omega$ một vectơ $\nu(B) \in \mathbb{R}^N$. Nếu $B$ là hợp của các tập Borel rời nhau $B_1, B_2, \dots$ thì $\nu(B) = \sum_j \nu(B_j)$. *Biến phân toàn phần* của nó là hàm
$$ |\nu|(B) = \sup \sum_j |\nu(B_j)| $$ {#eq:hcov-variation}
của các tập Borel $B \subset \Omega$. Cận trên đúng được lấy trên mọi họ đếm được các tập Borel rời nhau $B_j \subset B$ có bao đóng compact trong $\Omega$.
:::

Chẳng hạn, $\nu(B) = \int_B g \, dx$ là một độ đo Radon vectơ nếu $\int_K |g| \, dx < \infty$ với mọi tập compact $K \subset \Omega$. Với $g(x) = \operatorname{sign} x$ trên đường thẳng, không có giá trị $\nu(\mathbb{R})$. Đó là lý do $B$ phải có bao đóng compact.

::: proposition prop:hcov-polar (Dạng cực)
Cho $\nu$ là một độ đo Radon vectơ trên $\Omega$. Khi đó $|\nu|$ là một độ đo Radon, và có một hàm Borel $\sigma \colon \Omega \to \mathbb{R}^N$ với $|\sigma| = 1$ và
$$ \nu(B) = \int_B \sigma \, d|\nu| $$ {#eq:hcov-polar}
với mọi tập Borel $B$ có bao đóng compact trong $\Omega$. Hai hàm như vậy bằng nhau $|\nu|$-hầu khắp nơi.
:::

::: proof
Cho $\Omega' \subset \Omega$ là một tập mở có bao đóng compact trong $\Omega$. Các thành phần $\nu^1, \dots, \nu^N$ là các độ đo có dấu hữu hạn trên $\Omega'$. Gọi $\lambda$ là tổng các biến phân của chúng (@thm:radn-jordan). Nó là một độ đo hữu hạn, và theo @thm:radn-radon-nikodym có một hàm Borel $g$ với $\nu(B) = \int_B g \, d\lambda$ và $\int_{\Omega'} |g| \, d\lambda < \infty$. Ta khẳng định rằng $|\nu|(B) = \int_B |g| \, d\lambda$ với mọi tập Borel $B \subset \Omega'$. Bất đẳng thức $\le$ suy ra từ $|\nu(B_j)| \le \int_{B_j} |g| \, d\lambda$. Với bất đẳng thức kia, cho $\varepsilon > 0$, và chia $\mathbb{R}^N$ thành một số đếm được các tập Borel $Q_j$ có đường kính không quá $\varepsilon$. Trên $B_j = B \cap g^{-1}(Q_j)$, hàm $g$ khác một hằng số $q_j \in Q_j$ không quá $\varepsilon$. Vậy $|\nu(B_j)| \ge |q_j| \, \lambda(B_j) - \varepsilon \lambda(B_j) \ge \int_{B_j} |g| \, d\lambda - 2 \varepsilon \lambda(B_j)$. Lấy tổng theo $j$ và cho $\varepsilon \to 0$. Vậy $|\nu|$ là một độ đo hữu hạn trên $\Omega'$, và $\sigma = g / |g|$ có tính chất @eq:hcov-polar. Trên tập $\{ g = 0 \}$, có độ đo không đối với $|\nu|$, cho $\sigma$ là một vectơ đơn vị cố định.

Bây giờ cho $\Omega_1 \subset \Omega_2 \subset \dots$ là các tập mở thuộc loại này có hợp là $\Omega$, và đặt $R_m = \Omega_m \setminus \Omega_{m-1}$ với $\Omega_0 = \varnothing$. Nếu ta cắt một tập $B_j$ trong @eq:hcov-variation dọc theo các $R_m$ thì tổng không giảm. Vậy $|\nu|(B) = \sum_m |\nu|(B \cap R_m)$, và $|\nu|$ là một độ đo Radon. Trên $R_m$, lấy hàm $\sigma$ của $\Omega_m$. Nếu $\sigma'$ là một hàm thứ hai thì $\int_B (\sigma - \sigma') \, d|\nu| = 0$ với mọi $B$, nên $\sigma = \sigma'$ hầu khắp nơi.
:::

Với $\varphi \in C_c(\Omega; \mathbb{R}^N)$, một ánh xạ liên tục có giá compact, đặt $\int \varphi \cdot d\nu = \int \varphi \cdot \sigma \, d|\nu|$. Đây là một hàm tuyến tính của $\varphi$, và nó không quá $\sup |\varphi| \cdot |\nu|(\operatorname{supp} \varphi)$.

## Mỗi phiếm hàm bị chặn là một độ đo

::: theorem thm:hcov-vector-riesz (Biểu diễn bằng một độ đo vectơ)
Cho $L \colon C_c(\Omega; \mathbb{R}^N) \to \mathbb{R}$ là tuyến tính. Giả sử với mỗi tập compact $K \subset \Omega$ có một số $C_K$ sao cho $|L(\varphi)| \le C_K \sup |\varphi|$ với mọi $\varphi$ có giá trong $K$. Khi đó có đúng một độ đo Radon vectơ $\nu$ với $L(\varphi) = \int \varphi \cdot d\nu$ với mọi $\varphi$. Với mọi tập mở $V \subset \Omega$, ta có
$$ |\nu|(V) = \sup \big\{ L(\varphi) : \varphi \in C_c(V; \mathbb{R}^N) , \ |\varphi| \le 1 \big\} . $$ {#eq:hcov-variation-sup}
:::

::: proof
*Bước 1: một độ đo cho độ lớn.* Với $f \in C_c(\Omega)$ thỏa mãn $f \ge 0$, đặt $\lambda(f) = \sup \{ L(\varphi) : \varphi \in C_c(\Omega; \mathbb{R}^N) , \ |\varphi| \le f \}$. Số này hữu hạn, vì mọi $\varphi$ như vậy có giá trong $\operatorname{supp} f$. Ta có $\lambda(cf) = c \lambda(f)$ với $c \ge 0$. Ta khẳng định $\lambda(f_1 + f_2) = \lambda(f_1) + \lambda(f_2)$. Bất đẳng thức $\ge$ đúng vì $|\varphi_i| \le f_i$ cho $|\varphi_1 + \varphi_2| \le f_1 + f_2$. Ngược lại, cho $|\varphi| \le f_1 + f_2$. Đặt $\varphi_i = f_i \varphi / (f_1 + f_2)$ ở nơi mẫu số khác $0$, và $\varphi_i = 0$ ở những nơi khác. Các ánh xạ này liên tục vì $|\varphi_i| \le |\varphi|$, và $|\varphi_i| \le f_i$. Vậy $L(\varphi) = L(\varphi_1) + L(\varphi_2) \le \lambda(f_1) + \lambda(f_2)$.

*Bước 2: biểu diễn.* Với một vectơ đơn vị $e_\alpha$ của $\mathbb{R}^N$, đặt $\Lambda_\alpha(f) = \lambda(f) + L(f e_\alpha)$. Số này ít nhất là $0$, vì $|-f e_\alpha| \le f$. Cả $\lambda$ và $\Lambda_\alpha$ đều cộng tính trên các hàm không âm. Vậy chúng mở rộng thành các phiếm hàm tuyến tính dương trên $C_c(\Omega)$ nhờ $f = f^+ - f^-$. Theo @thm:rmk-riesz, có các độ đo Radon $\mu$ và $\mu_\alpha$ với $\lambda(f) = \int f \, d\mu$ và $\Lambda_\alpha(f) = \int f \, d\mu_\alpha$. Cho $\nu$ có các thành phần $\nu^\alpha = \mu_\alpha - \mu$. Với $\varphi = \sum_\alpha \varphi^\alpha e_\alpha$, ta được $L(\varphi) = \sum_\alpha \int \varphi^\alpha \, d\nu^\alpha = \int \varphi \cdot d\nu$.

*Bước 3: công thức.* Bất đẳng thức $\ge$ trong @eq:hcov-variation-sup suy ra từ $\varphi \cdot \sigma \le 1$. Với bất đẳng thức kia, cho $K \subset V$ là một tập compact, cho $V' \supset K$ là một tập mở có bao đóng compact trong $V$, và cho $\varepsilon > 0$. Theo @thm:rmk-cc-dense, có một $\psi \in C_c(V'; \mathbb{R}^N)$ với $\int_{V'} |\psi - 1_K \sigma| \, d|\nu| < \varepsilon$. Đặt $\varphi = \psi / \max(1, |\psi|)$. Đó là điểm gần $\psi$ nhất trong hình cầu đơn vị đóng. Ánh xạ đến điểm gần nhất không làm tăng khoảng cách, nên cũng có $\int_{V'} |\varphi - 1_K \sigma| \, d|\nu| < \varepsilon$, và $L(\varphi) = \int_{V'} \varphi \cdot \sigma \, d|\nu| \ge \int_K \sigma \cdot \sigma \, d|\nu| - \varepsilon = |\nu|(K) - \varepsilon$. Cho $\varepsilon \to 0$ và lấy cận trên đúng theo $K$. Độ đo $|\nu|$ là chính quy, nên điều này cho $|\nu|(V)$.

*Bước 4: tính duy nhất.* Nếu cả $\nu$ và $\nu'$ đều biểu diễn $L$ thì $\nu - \nu'$ biểu diễn $0$. Theo bước 3, biến phân toàn phần của nó là $0$.
:::

## Giới hạn yếu-sao

::: definition def:hcov-weak-star (Hội tụ yếu-sao)
Cho $\nu_j$ và $\nu$ là các độ đo Radon vectơ trên $\Omega$ với giá trị trong $\mathbb{R}^N$. **Hội tụ yếu-sao của các độ đo** $\nu_j \to \nu$ có nghĩa là
$$ \lim_{j \to \infty} \int \varphi \cdot d\nu_j = \int \varphi \cdot d\nu \qquad \text{với mọi } \varphi \in C_c(\Omega; \mathbb{R}^N) . $$ {#eq:hcov-weak-star}
Với các độ đo Radon có giá trị trong $[0, \infty]$, điều kiện là như vậy với $\varphi \in C_c(\Omega)$.
:::

Giới hạn là duy nhất theo @thm:hcov-vector-riesz. Hội tụ yếu của N6 trong @def:rmk-weak-convergence mạnh hơn, vì nó thử với mọi hàm liên tục bị chặn. Chẳng hạn, các khối lượng điểm $\delta_j$ trên đường thẳng hội tụ tới $0$ theo nghĩa của @eq:hcov-weak-star, nhưng không theo nghĩa của N6. Khối lượng có thể đi mất ra vô cực hoặc đến $\partial \Omega$.

::: theorem thm:hcov-weak-compactness (Tính compact)
Cho $\nu_j$ là các độ đo Radon vectơ trên $\Omega$ có $\sup_j |\nu_j|(K) < \infty$ với mọi tập compact $K \subset \Omega$. Khi đó có một dãy con hội tụ yếu-sao tới một độ đo Radon vectơ trên $\Omega$.
:::

::: proof
Cho $K_1 \subset K_2 \subset \dots$ là các tập compact sao cho mọi tập con compact của $\Omega$ nằm trong một $K_m$ nào đó. Gọi $X_m$ là không gian các $\varphi \in C_c(\Omega; \mathbb{R}^N)$ có giá trong $K_m$, với chuẩn $\sup |\varphi|$. Nó đầy đủ. Theo @cor:sw-separable, không gian $C(K_m)$ khả ly, nên $C(K_m; \mathbb{R}^N)$ và tập con $X_m$ của nó khả ly. Các phiếm hàm $\varphi \mapsto \int \varphi \cdot d\nu_j$ trên $X_m$ có chuẩn không quá $\sup_j |\nu_j|(K_m)$. Theo @prop:wtop-sequential, một dãy con của chúng hội tụ tại mọi $\varphi \in X_m$.

Hãy làm điều này với $m = 1$, rồi với $m = 2$ bên trong dãy con đã chọn, và cứ thế, rồi lấy dãy đường chéo. Dọc theo dãy đó, $\int \varphi \cdot d\nu_j$ hội tụ với mọi $\varphi \in C_c(\Omega; \mathbb{R}^N)$. Giới hạn $L(\varphi)$ là tuyến tính, và $|L(\varphi)| \le \sup_j |\nu_j|(K_m) \cdot \sup |\varphi|$ với $\varphi \in X_m$. Theo @thm:hcov-vector-riesz, nó là một độ đo Radon vectơ.
:::

::: proposition prop:hcov-weak-limits (Điều gì còn lại trong giới hạn)
Cho $\nu_j \to \nu$ hội tụ yếu-sao trên $\Omega$.

1. Biến phân toàn phần là *nửa liên tục dưới*: $|\nu|(V) \le \liminf_j |\nu_j|(V)$ với mọi tập mở $V \subset \Omega$.
2. Cho $\mu_j \to \mu$ với các độ đo Radon có giá trị trong $[0, \infty]$. Khi đó $\limsup_j \mu_j(K) \le \mu(K)$ với mọi tập compact $K \subset \Omega$. Nếu $B$ là một tập Borel có bao đóng compact trong $\Omega$ và $\mu(\partial B) = 0$ thì $\mu_j(B) \to \mu(B)$.
3. Giả sử thêm rằng $|\nu_j| \to \lambda$. Khi đó $|\nu| \le \lambda$. Nếu $B$ là một tập Borel có bao đóng compact trong $\Omega$ và $\lambda(\partial B) = 0$ thì $\nu_j(B) \to \nu(B)$.
:::

::: proof
*Phần 1.* Cho $\varphi \in C_c(V; \mathbb{R}^N)$ với $|\varphi| \le 1$. Khi đó $\int \varphi \cdot d\nu = \lim_j \int \varphi \cdot d\nu_j \le \liminf_j |\nu_j|(V)$. Lấy cận trên đúng theo $\varphi$ và dùng @eq:hcov-variation-sup.

*Phần 2.* Cho $U \supset K$ là một tập mở trong $\Omega$. Theo @thm:rmk-urysohn-lch, có một $f \in C_c(U)$ với $0 \le f \le 1$ và $f = 1$ trên $K$. Vậy $\limsup_j \mu_j(K) \le \lim_j \int f \, d\mu_j = \int f \, d\mu \le \mu(U)$. Lấy cận dưới đúng theo $U$. Với $B$, hãy dùng điều này cho bao đóng của $B$, và phần 1 cho phần trong của nó. Cả hai có độ đo là $\mu(B)$.

*Phần 3.* Cho $V$ là một tập mở có bao đóng compact trong $\Omega$. Theo phần 1 và 2, $|\nu|(V) \le \liminf_j |\nu_j|(V) \le \lambda(\overline{V})$. Một tập mở $W$ là hợp của một dãy tăng các tập mở $V_i$ có bao đóng compact trong $W$, nên $|\nu|(W) \le \lambda(W)$. Do tính chính quy, $|\nu| \le \lambda$ trên mọi tập Borel.

Bây giờ cho $\varepsilon > 0$. Tập $\partial B$ compact với $\lambda(\partial B) = 0$, nên nó có một lân cận mở $W$ có bao đóng compact trong $\Omega$ và $\lambda(\overline{W}) < \varepsilon$. Cho $\chi \in C_c(W)$ với $0 \le \chi \le 1$ và $\chi = 1$ trên $\partial B$. Hàm $f = (1 - \chi) 1_B$ liên tục và có giá compact, vì $1 - \chi$ tiến tới $0$ tại $\partial B$. Vậy $\int f \, d\nu_j \to \int f \, d\nu$, và $|\nu_j(B) - \nu(B)| \le | \int f \, d\nu_j - \int f \, d\nu | + |\nu_j|(W) + |\nu|(W)$. Theo phần 2, giới hạn trên của vế phải không quá $\lambda(\overline{W}) + \lambda(W) < 2\varepsilon$.
:::

::: example ex:hcov-oscillation (Khối lượng triệt tiêu lẫn nhau)
Trên đường thẳng, cho $\nu_j = \sin(jx) \, dx$, như trong @fig:hcov-oscillation. Một phép tịnh tiến $\frac\pi j$ đổi dấu của $\sin(jx)$. Vậy với $\varphi \in C_c(\mathbb{R})$, ta có
$$ 2 \int \varphi(x) \sin(jx) \, dx = \int \Big( \varphi(x) - \varphi \big( x + \tfrac\pi j \big) \Big) \sin(jx) \, dx \to 0 , $$
vì $\varphi$ liên tục đều. Do đó $\nu_j \to 0$. Nhưng $|\nu_j| = |\sin(jx)| \, dx$ hội tụ tới $\lambda = \frac2\pi \, dx$, vì $\frac2\pi$ là trung bình của $|\sin|$ trên mỗi chu kỳ. Vậy $|\nu| = 0$ nhỏ hơn ngặt so với $\lambda$.
:::

::: figure fig:hcov-oscillation {fig=n20-hcov-oscillation width=0.95}
(a) Các mật độ $\sin(jx)$ của các độ đo $\nu_j$ với $j = 2$ và $j = 8$ trên $[0, \pi]$. (b) Các hàm $\nu_j([0, x])$ tiến tới $0$. Các hàm $|\nu_j|([0, x])$ tiến tới $\frac{2x}{\pi}$, đường nét đứt.
:::

::: check chk:hcov-vector-measures
1. Tìm $|\nu|$ và $\sigma$ cho $\nu = 3 \delta_0 - 2 \delta_1$ trên đường thẳng.
2. Cho $\mu_j = \delta_{1/j}$ trên đường thẳng. Tìm giới hạn $\mu$. Những tập nào trong các tập $[0, 1]$, $(0, 1]$ và $[-1, 1]$ có $\mu_j(B) \to \mu(B)$?
3. Với $\nu_j = \delta_{1/j} - \delta_0$, có hội tụ $\nu_j \to \nu$ không? Hãy so sánh $|\nu|$ với giới hạn của $|\nu_j|$.
:::
