---
title: "Nhóm đối ngẫu"
source: content/N8-fourier-analysis/10-pontryagin-duality/03-pont-dual.md
source_hash: "b46868c2"
translator: agent
reviewed_by: ""
---

## Các đặc trưng

::: definition def:pont-character (Đặc trưng của một nhóm LCA)
Một đặc trưng của một nhóm LCA $G$ là một đồng cấu liên tục $\chi \colon G \to \mathbb{T}$. Khi xem là một hàm có giá trị phức, nó liên tục và thỏa mãn @eq:pont-wave.
:::

::: lean def:pont-character
:::

Trên một nhóm hữu hạn mọi đồng cấu đều liên tục, và đây là các đặc trưng của A5 và của @def:fagr-character. Nhóm $\mathbb{R}$ còn có những đồng cấu vào $\mathbb{T}$ không liên tục (@exr:pont-dual-examples).

Tích $(\chi \psi)(x) = \chi(x) \psi(x)$ của hai đặc trưng là một đặc trưng. Hàm hằng $1$ là phần tử trung hòa, và nghịch đảo của $\chi$ là $\overline{\chi}$. Vậy các đặc trưng lập thành một nhóm abel, và ta cho nó một tôpô. Với một tập compact $K \subseteq G$ và $\varepsilon > 0$ cho
$$ W(K, \varepsilon) = \{ \chi : |\chi(x) - 1| < \varepsilon \text{ với mọi } x \in K \} . $$ {#eq:pont-neighbourhood}

::: definition def:pont-dual (Nhóm đối ngẫu)
Ta gọi **đối ngẫu Pontryagin** $\hat G$ của một nhóm LCA $G$ là nhóm các đặc trưng của nó với [[compact-open-topology|tôpô compact-mở]] (@def:fsp-compact-open).
:::

::: lean def:pont-dual
:::

Theo @thm:fsp-compact-open-metric đây là tôpô của sự hội tụ đều trên các tập compact. Các tập $\chi \, W(K, \varepsilon)$ lập thành một cơ sở lân cận của $\chi$, vì $|\chi \psi - \chi| = |\psi - 1|$. Các phép toán của nhóm liên tục, vì $|\chi \psi - \chi' \psi'| \le |\chi - \chi'| + |\psi - \psi'|$ và $|\overline{\chi} - \overline{\chi'}| = |\chi - \chi'|$. Vậy $\hat G$ là một nhóm tôpô, và nó là Hausdorff theo @prop:fsp-hausdorff.

@fig:pont-compact-open cho thấy một lân cận như vậy với $G = \mathbb{R}$. Một đặc trưng trong đó phải ở gần $1$ trên $K$, và nó có thể quấn quanh đường tròn ở ngoài $K$.

::: figure fig:pont-compact-open {fig=n8-pont-compact-open width=0.95}
Lân cận $W(K, \varepsilon)$ của đặc trưng tầm thường của $\mathbb{R}$ với $K = [-1, 1]$ và $\varepsilon = \frac12$. Các đường cong là các góc $2\pi x \xi$ của $e^{2\pi i x \xi}$, rút gọn về $(-\pi, \pi]$. Hình hộp là tích của $K$ với tập các góc có $|e^{i\alpha} - 1| < \frac12$, tức là $|\alpha| < 0.5054$. Đặc trưng với $\xi = 0.06$ (nét liền) ở trong hình hộp trên $K$, và đặc trưng với $\xi = 0.3$ (nét đứt) ra khỏi nó. Lân cận này là khoảng $|\xi| < 0.0804$.
:::

## Đối ngẫu của đường thẳng, đường tròn và các số nguyên

::: theorem thm:pont-dual-examples (Bốn đối ngẫu) {lean="none: Mathlib has no identification of the duals of R, Z, the circle and Z/n as topological groups"}
1. Các đặc trưng của $\mathbb{R}$ là $\chi_\xi(x) = e^{2\pi i x\xi}$, $\xi \in \mathbb{R}$, và $\xi \mapsto \chi_\xi$ là một đẳng cấu nhóm tôpô $\mathbb{R} \cong \hat{\mathbb{R}}$.
2. Các đặc trưng của $\mathbb{T}$ là $e_n(\theta) = e^{in\theta}$, $n \in \mathbb{Z}$, và $n \mapsto e_n$ là một đẳng cấu nhóm tôpô $\mathbb{Z} \cong \hat{\mathbb{T}}$.
3. Các đặc trưng của $\mathbb{Z}$ là $n \mapsto e^{in\theta}$, $\theta \in \mathbb{T}$, và điều này cho một đẳng cấu nhóm tôpô $\mathbb{T} \cong \hat{\mathbb{Z}}$.
4. Các đặc trưng của $\mathbb{Z}/N\mathbb{Z}$ là $\chi_k(j) = e^{2\pi i jk/N}$, $k \in \mathbb{Z}/N\mathbb{Z}$, và $k \mapsto \chi_k$ là một đẳng cấu $\mathbb{Z}/N\mathbb{Z} \cong \widehat{\mathbb{Z}/N\mathbb{Z}}$.
:::

::: proof
1. Mỗi $\chi_\xi$ là một đặc trưng, và $\xi \mapsto \chi_\xi$ là một đồng cấu đơn ánh. Cho $\chi$ là một đặc trưng của $\mathbb{R}$. Vì $\chi(0) = 1$ và $\chi$ liên tục, có $a > 0$ với $c = \int_0^a \chi(t) \, dt \ne 0$. Khi đó
$$ c \, \chi(x) = \int_0^a \chi(x + t) \, dt = \int_x^{x + a} \chi(t) \, dt . $$
Vế phải khả vi, nên $\chi$ cũng vậy. Lấy đạo hàm của $\chi(x + y) = \chi(x) \chi(y)$ theo $y$ tại $0$ ta được $\chi' = \lambda \chi$ với $\lambda = \chi'(0)$, nên $\chi(x) = e^{\lambda x}$. Vì $|\chi| = 1$, $\lambda$ là thuần ảo, và $\chi = \chi_\xi$ với $\lambda = 2\pi i \xi$. Với tôpô, cho $K = [-R, R]$. Nếu $|\xi| < \frac{\varepsilon}{2\pi R}$, thì $|e^{2\pi i x \xi} - 1| \le 2\pi |x| |\xi| < \varepsilon$ trên $K$, nên $\chi_\xi \in W(K, \varepsilon)$, và ánh xạ liên tục. Ngược lại, cho $\chi_\xi \in W([-1, 1], \varepsilon)$ với $\varepsilon \le 2$. Khi đó $|\xi| < \frac12$, vì nếu không thì $x = \frac{1}{2\xi}$ thuộc $[-1, 1]$ và $\chi_\xi(x) = -1$. Với $x = 1$ ta được $\varepsilon > |e^{2\pi i \xi} - 1| = 2 \sin \pi |\xi| \ge 4 |\xi|$. Vậy ánh xạ ngược liên tục.
2. Cho $\chi$ là một đặc trưng của $\mathbb{T}$. Khi đó $\theta \mapsto \chi(\theta)$ là một đặc trưng của $\mathbb{R}$, nên nó là $e^{i\lambda\theta}$ với $\lambda \in \mathbb{R}$ theo phần 1. Nó bằng $1$ tại $\theta = 2\pi$, nên $\lambda \in \mathbb{Z}$. Với $n \ne 0$ ta có $e_n(\frac{\pi}{n}) = -1$, nên $W(\mathbb{T}, 1) = \{1\}$. Do đó $\hat{\mathbb{T}}$ rời rạc, như $\mathbb{Z}$.
3. Một đặc trưng của $\mathbb{Z}$ được xác định bởi $\chi(1) = e^{i\theta}$, và mọi $\theta$ đều xuất hiện. Các tập con compact của $\mathbb{Z}$ là hữu hạn. Vậy tôpô của $\hat{\mathbb{Z}}$ là tôpô của sự hội tụ tại mỗi $n$. Vì $e^{in\theta}$ liên tục theo $\theta$, và $\chi \mapsto \chi(1)$ liên tục trên $\hat{\mathbb{Z}}$, song ánh này là một phép đồng phôi.
4. Ở đây $\chi(1)$ là một căn bậc $N$ của đơn vị $e^{2\pi i k/N}$, và nó xác định $\chi$. Cả hai nhóm là hữu hạn và Hausdorff, nên chúng rời rạc.
:::

Các đối ngẫu đi thành từng cặp, như @fig:pont-dual-pairs cho thấy. Các đẳng cấu là những lựa chọn tọa độ. Trên $\mathbb{R}$ ta cũng có thể viết các đặc trưng là $e^{ix\xi}$ (Mục 10.6).

::: figure fig:pont-dual-pairs {fig=n8-pont-dual-pairs width=0.8}
Bốn nhóm và các đối ngẫu của chúng. Một mũi tên đi từ một nhóm đến đối ngẫu của nó. Các nhóm compact có màu nhấn, và các nhóm rời rạc có khung đôi. Các mũi tên đổi chỗ hai tính chất này.
:::

## Các đặc trưng của đại số $L^1(G)$

Với $\ell^1(\mathbb{Z})$, N7 đã tìm ra rằng các đặc trưng của đại số Banach này là các điểm của đường tròn (@prop:gelf-l1-characters). Đường tròn có mặt ở đó với tư cách đối ngẫu của $\mathbb{Z}$, và điều tương tự đúng cho mỗi $G$. Ta gọi một phiếm hàm tuyến tính $\varphi \ne 0$ trên $L^1(G)$ với $\varphi(f * g) = \varphi(f) \varphi(g)$ là một [[banach-algebra-character|đặc trưng của đại số]] $L^1(G)$. N7 giả thiết có đơn vị ở đây. Ta chỉ có đơn vị khi $G$ rời rạc, nên ta chứng minh trực tiếp những gì cần dùng.

::: proposition prop:pont-gelfand (Các đặc trưng của $G$ và của $L^1(G)$) {lean="none: Mathlib has no characters of the algebra L1 of a group and no Gelfand transform for it"}
1. Với $\chi \in \hat G$ ánh xạ $\varphi_\chi(f) = \int_G f(x) \overline{\chi(x)} \, dx$ là một đặc trưng của đại số $L^1(G)$. Mỗi đặc trưng của $L^1(G)$ là $\varphi_\chi$ với đúng một $\chi \in \hat G$.
2. Tôpô compact-mở của $\hat G$ là tôpô yếu-sao của các phiếm hàm $\varphi_\chi$.
3. Đối ngẫu $\hat G$ là một nhóm LCA.
:::

::: proof
Phần 1. Ta có $|\varphi_\chi(f)| \le \lVert f \rVert_1$. Cho $f, g \in C_c(G)$. Vì $\varphi_\chi(\tau_y f) = \overline{\chi(y)} \, \varphi_\chi(f)$, @eq:pont-sums cho $\varphi_\chi(f * g)$ là giới hạn của các tổng $\sum_j c_j \overline{\chi(y_j)} \, \varphi_\chi(f)$. Ở đây $\sum_j c_j \overline{\chi(y_j)} = \int g \sum_j h_j \overline{\chi(y_j)}$. Nếu $|\chi - 1| < \varepsilon$ trên $V$, số này khác $\int g \overline{\chi} = \varphi_\chi(g)$ nhiều nhất là $\varepsilon \lVert g \rVert_1$. Vậy
$$ \varphi_\chi(f * g) = \varphi_\chi(f) \varphi_\chi(g) , $$ {#eq:pont-multiplicative}
và nhờ tính trù mật điều này đúng trên $L^1(G)$. Phiếm hàm này không phải là $0$, vì $\varphi_\chi(g\chi) = \int g > 0$ với một $g \ge 0$ nào đó trong $C_c(G)$. Nếu $\varphi_\chi = \varphi_\psi$, thì $\int f (\overline{\chi} - \overline{\psi}) = 0$ với mọi $f \in C_c(G)$, và $\chi = \psi$.

Cho $\varphi$ là một đặc trưng của $L^1(G)$. Khi đó $|\varphi(f)| \le \lVert f \rVert_1$. Nếu không thì có $f$ với $\lVert f \rVert_1 < 1$ và $\varphi(f) = 1$. Tổng $g$ của các lũy thừa $f, f * f, \dots$ hội tụ và thỏa mãn $g = f + f * g$, nên $\varphi(g) = 1 + \varphi(g)$, vô lý. Chọn $f \in C_c(G)$ với $\varphi(f) \ne 0$, và định nghĩa $\chi$ bởi $\overline{\chi(y)} = \varphi(\tau_y f) / \varphi(f)$. Nó liên tục theo @lem:pont-translation. Từ $\tau_y f * g = f * \tau_y g$ ta được $\varphi(\tau_y f) \varphi(g) = \varphi(f) \varphi(\tau_y g)$, nên
$$ \varphi(\tau_y g) = \overline{\chi(y)} \, \varphi(g) \qquad \text{với mọi } g \in L^1(G) . $$ {#eq:pont-translate-character}
Với $g = \tau_z f$ điều này cho $\chi(y + z) = \chi(y) \chi(z)$. Ngoài ra $|\chi| \le \lVert f \rVert_1 / |\varphi(f)|$. Một đồng cấu bị chặn vào nhóm các số phức khác không có $|\chi| = 1$, vì các lũy thừa của $\chi(y)$ và $\chi(-y)$ bị chặn. Vậy $\chi \in \hat G$. Phép tính của đoạn thứ nhất, với @eq:pont-translate-character, cho $\varphi(f * g) = \varphi(f) \varphi_\chi(g)$ với $g \in C_c(G)$. Do đó $\varphi = \varphi_\chi$.

Phần 2. Cho $f \in L^1(G)$ và $\varepsilon > 0$. Chọn $g \in C_c(G)$ với $\lVert f - g \rVert_1 < \varepsilon$ và cho $K = \operatorname{supp} g$. Nếu $\psi \in \chi W(K, \varepsilon)$, thì $|\varphi_\psi(f) - \varphi_\chi(f)| \le 2\varepsilon + \varepsilon \lVert g \rVert_1$. Vậy $\chi \mapsto \varphi_\chi(f)$ liên tục trên $\hat G$, và tôpô yếu-sao chứa trong tôpô compact-mở.

Với chiều ngược lại, cho $\hat G$ mang tôpô yếu-sao. Ta có
$$ |\varphi_\psi(\tau_y f) - \varphi_\chi(\tau_x f)| \le \lVert \tau_y f - \tau_x f \rVert_1 + |\varphi_\psi(\tau_x f) - \varphi_\chi(\tau_x f)| , $$
nên $(\psi, y) \mapsto \varphi_\psi(\tau_y f)$ liên tục trên $\hat G \times G$. Lấy $\chi \in \hat G$ và $f$ với $\varphi_\chi(f) \ne 0$. Theo @eq:pont-translate-character hàm $(\psi, y) \mapsto \psi(y)$ liên tục ở những chỗ $\varphi_\psi(f) \ne 0$, và tập này là một lân cận của $\{\chi\} \times G$. Cho $K \subseteq G$ là compact. Tập mở các $(\psi, y)$ với $|\psi(y) - \chi(y)| < \varepsilon$ chứa $\{\chi\} \times K$. Theo @thm:tcpt-tube nó chứa $U \times K$ với một lân cận yếu-sao $U$ của $\chi$, và $U \subseteq \chi W(K, \varepsilon)$.

Phần 3. Cho $D$ là tập mọi phiếm hàm tuyến tính $\varphi$ trên $L^1(G)$ có chuẩn nhiều nhất là $1$ với $\varphi(f * g) = \varphi(f) \varphi(g)$ với mọi $f, g$. Theo phần 1 nó gồm $0$ và các $\varphi_\chi$. Các điều kiện này là đóng theo tôpô yếu-sao, nên $D$ là một tập con đóng của hình cầu đơn vị, vốn compact theo định lý Banach-Alaoglu (@thm:wtop-alaoglu). Theo phần 2, $\hat G$ đồng phôi với tập con mở $D \setminus \{0\}$ của một không gian Hausdorff compact, nên nó compact địa phương. Ở trên ta đã thấy rằng nó là một nhóm tôpô Hausdorff.
:::

Với $G = \mathbb{Z}$ đặc trưng $\varphi_w(x) = \sum_n x_n w^n$ của N7 thuộc về $\chi$ có $\chi(1) = \overline{w}$. Luôn có đủ đặc trưng: với $x \ne 0$ trong một nhóm LCA có $\chi \in \hat G$ sao cho $\chi(x) \ne 1$. Điều này suy ra từ một định lý của Gelfand và Raikov về mọi nhóm compact địa phương [@gelfandraikov1943], mà chúng tôi không chứng minh. Với các nhóm của @thm:pont-dual-examples điều này thấy ngay từ danh sách.

::: check chk:pont-dual
1. Với những $\xi$ nào đặc trưng $\chi_\xi$ của $\mathbb{R}$ bằng $1$ trên toàn bộ $\mathbb{Z}$?
2. Tìm một tập compact $K \subseteq \mathbb{Z}$ và một $\varepsilon > 0$ sao cho $W(K, \varepsilon)$ là cung $|\theta| < \frac{\pi}{6}$ của $\hat{\mathbb{Z}} = \mathbb{T}$.
3. Vì sao ánh xạ $f \mapsto \int f$ là một đặc trưng của đại số $L^1(G)$, và nó thuộc về $\chi$ nào?
:::
