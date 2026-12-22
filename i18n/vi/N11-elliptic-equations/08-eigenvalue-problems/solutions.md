---
title: "Lời giải"
source: content/N11-elliptic-equations/08-eigenvalue-problems/solutions.md
source_hash: "2b9f409c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:eei-opening
1. Không khác chút nào. Nếu $u(x)$ là một hàm riêng cho một dây thì $u(1 - x)$ là một hàm riêng cho dây kia, với cùng $\lambda$.
2. Khối lượng ở gần $x = \frac12$. Ở đó dây chuyển động nhiều nhất, còn ở gần $x = 0$ nó hầu như không chuyển động.
3. Nhân với $u$ và lấy tích phân: $\int_U A \nabla u \cdot \nabla u \, dx = \lambda \int_U \rho u^2 \, dx$. Vế trái dương, vì $u = 0$ trên $\partial U$ và $u \ne 0$.
:::

::: answer chk:eei-symmetric
1. Trong bước nói rằng $T$ tự liên hợp và $a$ là một tích vô hướng. Cả hệ đầy đủ lẫn công thức min-max đều phụ thuộc vào điều đó.
2. $\frac{1}{100} \lambda_1^0 \le \lambda_1 \le \lambda_1^0$ với giá trị $\lambda_1^0$ ứng với $\rho = 1$, theo @eq:eei-two-sided và phần 2 của @cor:eei-monotone. Với đĩa đơn vị, các cận này là $0.0578$ và $5.783$.
3. Một thương âm tăng khi $\rho$ tăng. Với $-u'' - 20u = \lambda \rho u$ trên $(0, 1)$, ta có $\lambda_1 = \frac{\pi^2 - 20}{\rho}$. Giá trị này là $-10.13$ với $\rho = 1$ và $-5.07$ với $\rho = 2$.
4. Có. Chúng là các tổng hữu hạn của các tích của hàm sin. Vậy dữ liệu trơn là điều kiện đủ để hàm riêng trơn, nhưng không phải là điều kiện cần.
:::

::: answer chk:eei-neumann
1. Nếu $\mu = 0$ thì hàm thử $u$ cho ta $\nabla u = 0$, và $u$ là hằng số vì $U$ liên thông. Vậy $0$ là một trị riêng đơn. Với hai đĩa, các hàm là hằng số trên từng đĩa lập thành một không gian có số chiều $2$, và $\mu_2 = 0$.
2. Lấy $v = 1$ trong @eq:eei-neumann-weak: $0 = \mu_k \int_U \psi_k \, dx$, và $\mu_k > 0$.
3. $\mu_2 = \pi^2 / a^2 > \pi^2$. Đây không phải là mâu thuẫn. Giá trị tăng lên với tập nhỏ hơn này và giảm xuống với một tập nhỏ hơn khác, nên không có quy tắc nào.
4. $H_0^1(U) \subset H^1(U)$ và các thương là như nhau. Vậy giá trị nhỏ nhất cho $\mu_k$ được lấy trên nhiều không gian $E$ hơn.
:::

::: answer chk:eei-principal
1. Vẫn là $\pi^2 + 4$. Ánh xạ $x \mapsto 1 - x$ đổi dấu của $u'$ và của $b$, và dòng trôi đẩy mực vào bức tường kia.
2. Trong khẳng định về các thừa số quá lớn. Khẳng định này loại trừ việc $u_R$ là một điểm bất động của chính $S$. Không có nó, ta không thể nói rằng $\lVert u_R \rVert = R$.
3. $\lambda_1$ trở thành $\lambda_1 + \beta$, và $\varphi_1$ giữ nguyên.
4. Theo phần 3 của @thm:eei-principal, $0$ không là trị riêng. Vậy @cor:esc-fredholm cho ta đúng một nghiệm. Nếu $f \ge 0$ thì $L(-u) \le 0$ và $-u = 0$ trên $\partial U$, và @thm:eei-maximum cho ta $-u \le 0$.
5. Không. Với một toán tử đối xứng, $w = \varphi_2$ có $\frac{Lw}{w} = \lambda_2 > \lambda_1$ tại mọi điểm như vậy.
:::

::: answer chk:eei-nodal
1. $u_t = 2 \sin x \sin y \, (\cos y + t \cos x)$. Với $|t| \le 1$, tập nút là đồ thị $y = \arccos(-t \cos x)$ trên $0 < x < \pi$, và nó cắt hình vuông thành hai phần. Với $|t| > 1$, tập nút là đồ thị của $x$ theo $y$.
2. Trị riêng là $8$, và danh sách $2, 5, 5, 8$ cho ta $k = 4$. Ở đây cận Courant đạt được.
3. Theo @eq:eei-piece, hàm $u \mathbf{1}_N$ có thương $\lambda$. Ta cần biết rằng nó thuộc $H_0^1(N)$. Giả sử $u > 0$ trong $N$, đặt $v = (u - \varepsilon)_+ \mathbf{1}_N$, và lấy $\zeta_j \in C_c^\infty(U)$ hội tụ tới $u$ trong $H^1(U)$. Các hàm $\min(v, (\zeta_j)_+)$ có giá compact trong $N$. Chúng bị chặn trong $H^1$ và hội tụ tới $v$ trong $L^2$. Vậy $v$ là một giới hạn yếu trong $H_0^1(N)$, và khi $\varepsilon \to 0$ ta được $u \mathbf{1}_N \in H_0^1(N)$.
4. Trong bước cuối cùng. Hàm $w$ có thể bằng $0$ trên một đĩa mà không bằng $0$ trên đĩa kia.
:::

::: answer chk:eei-shape
1. $\varphi'(l)^2 = \frac{2\pi^2}{l^3}$, và $V \cdot \nu$ bằng $l$ tại đầu bên phải và bằng $0$ tại đầu bên trái. Công thức cho ta $-\frac{2\pi^2}{l^2}$. Đây là đạo hàm của $\frac{\pi^2}{l^2 (1 + t)^2}$ tại $t = 0$.
2. $\varphi = 2 \sin \pi x \sin \pi y$ có $\partial_x \varphi = -2\pi \sin \pi y$ trên cạnh $x = 1$. Tích phân của bình phương là $2\pi^2$. Vậy tốc độ là $-2\pi^2$, và đạo hàm của hàm đã cho tại $0$ cũng bằng số này.
3. Chuyển động có thể tách trị riêng kép thành hai giá trị phụ thuộc trơn vào $t$ và cắt nhau tại $t = 0$. Hàm $\lambda_2(U_t)$ là giá trị nhỏ hơn trong hai giá trị đó, và đồ thị của nó có thể có một điểm góc tại đó.
4. $C_1 = 1$, nên $\lambda_1 \ge \frac{1}{|U|^2}$. Với một khoảng, giá trị đúng là $\frac{\pi^2}{|U|^2}$.
:::

::: answer chk:eei-ground-state
1. Ở nhiều chỗ. $\alpha = m^{1/(p-2)}$ cần $p \ne 2$. Trong phần 3, thừa số $\frac12 - \frac1p$ phải dương, và $\lVert w \rVert_{L^p}^{p-2} \ge m$ là một cận dưới của $\lVert w \rVert_{L^p}$ chỉ khi $p > 2$. Trong @eq:eei-ladder, khoảng cách tới $x_*$ tăng vì $p - 1 > 1$, nhưng với $p \le 2$ các giá trị cũng giảm.
2. $R^{-2/(p-2)} \, u(x/R)$. Miền lớn hơn có nghiệm nhỏ hơn.
3. Thừa số ở vế trái là $\frac14 + \frac12 = \frac34$. Lấy tích phân của $\frac12 u'^2 + \frac14 u^4 = \frac14 M^4$ trên $U$ và dùng $\int u'^2 = \int u^4$: ta được $\frac34 \int u^4 = \frac14 M^4$. Tại cả hai đầu, $u'^2 = \frac12 M^4$ và $x \cdot \nu = \frac12$, nên vế phải cũng là $\frac14 M^4$.
4. Hai lần tích phân từng phần cho ta $\lambda_1 \int_U u \varphi_1 \, dx = \mu \int_U u \varphi_1 \, dx + \int_U u^{p-1} \varphi_1 \, dx$. Tích phân cuối dương, nên $\lambda_1 > \mu$.
:::

::: answer chk:eei-stable
1. $u = 0$ không ổn định: $f'(0) = 1$, và trong một hình cầu lớn, trị riêng đầu tiên của $-\Delta$ nhỏ hơn $1$. $u = 1$ ổn định, vì $f'(1) = -2 < 0$.
2. Điều kiện là $\frac{\pi^2}{l^2} \ge 1$, nên $l \le \pi$.
3. Lấy $v = g' = \frac{1}{\sqrt2} (1 - g^2) > 0$. Đạo hàm của phương trình là $-v'' = f'(g) \, v$.
4. Ta chia cho $\varphi = u_y$, và bổ đề cần $\varphi > 0$. Sau đó ta dùng nó một lần nữa để có $g' > 0$, nhờ đó các giới hạn $g_-$ và $g_+$ tồn tại và khác nhau.
:::

::: answer chk:eei-computing
1. Có một số chưa biết, và ma trận là $(8)$. Vậy $\lambda_1 = 8$. Một vectơ có một phần tử thì có một thương, và thương này vừa là giá trị nhỏ nhất vừa là giá trị lớn nhất.
2. Mọi vectơ đều giữ dấu dương, và theo @exr:eei-perron chỉ trị riêng $\lambda_1$ có vectơ riêng dương.
3. Mỗi cặp điểm kề nhau được so sánh một lần, khi chương trình đi qua điểm thứ hai của cặp.
4. Ma trận là $\begin{pmatrix} 18 & 4.5 \\ -22.5 & 18 \end{pmatrix}$. Các trị riêng của nó là $18 \pm i \sqrt{101.25} = 18 \pm 10.06 \, i$. Chúng không thực, dù mọi trị riêng của toán tử vi phân đều thực.
:::

## Bài tập

::: solution exr:eei-neumann-rectangle
Đặt $u_{jk} = \cos \frac{j\pi x}{l} \cos \frac{k\pi y}{h}$. Khi đó $-\Delta u_{jk} = \mu_{jk} u_{jk}$ với các số của @eq:eei-rectangle, và $\partial_\nu u_{jk} = 0$ trên bốn cạnh. Với $v \in C^\infty$ trên bao đóng, công thức Green cho ta @eq:eei-neumann-weak. Các hàm $v$ này trù mật trong $H^1$, nên phương trình đúng với mọi $v \in H^1$.

Các tích này đầy đủ trong $L^2$. Thật vậy, cho $u$ trực giao với tất cả các tích đó. Với $k$ cố định, hàm $\int_0^h u(x, y) \cos \frac{k\pi y}{h} \, dy$ của $x$ trực giao với mọi $\cos \frac{j\pi x}{l}$, nên nó bằng $0$ với hầu hết mọi $x$. Do đó với hầu hết mọi $x$, hàm $u(x, \cdot)$ trực giao với mọi $\cos \frac{k\pi y}{h}$, và nó bằng $0$.

Cho $u$ là một hàm riêng ứng với $\mu$. Lấy $v = u_{jk}$ trong phương trình của $u$, và $v = u$ trong phương trình của $u_{jk}$. Hai vế trái bằng nhau, nên $(\mu - \mu_{jk}) \int u \, u_{jk} = 0$. Nếu $\mu$ không có trong danh sách thì $u = 0$.

Giả sử $l \ge h$. Khi đó $\mu_2 = \frac{\pi^2}{l^2}$, và $\mu_3$ là số nhỏ hơn trong hai số $\frac{\pi^2}{h^2}$ và $\frac{4\pi^2}{l^2}$. Vậy $\mu_2 = \mu_3$ chỉ khi $l = h$, tức là với hình vuông.
:::

::: solution exr:eei-drift-length
Với $u = e^{bx/2} v$, phương trình $Lu = \lambda u$ trở thành $-v'' = \big( \lambda - \frac{b^2}{4} \big) v$ với $v(0) = v(l) = 0$. Vậy
$$ \lambda_1 = \frac{\pi^2}{l^2} + \frac{b^2}{4} , \qquad \varphi_1 = e^{bx/2} \sin \frac{\pi x}{l} . $$
Theo @thm:eei-maximum, nguyên lý cực đại đúng cho $L - \mu$ khi và chỉ khi $\mu < \lambda_1$. Điều này đúng với mọi độ dài khi và chỉ khi $\mu \le \frac{b^2}{4}$. Không có dòng trôi thì không $\mu > 0$ nào có tính chất này.
:::

::: solution exr:eei-product
Tập nút gồm các đường thẳng $x = \frac\pi2$, $y = \frac\pi3$ và $y = \frac{2\pi}{3}$. Có $2 \cdot 3 = 6$ miền nút. Trị riêng là $4 + 9 = 13$. Danh sách các số $j^2 + k^2$ bắt đầu với $2, 5, 5, 8, 10, 10, 13, 13$, nên $13$ ở vị trí $7$. Định lý cho phép tới $7$ miền, và ở đây có $6$.
:::

::: solution exr:eei-tanh
Ta có $u' = \frac{1}{\sqrt2} (1 - u^2)$, và vì vậy $u'' = -\sqrt2 \, u u' = -u (1 - u^2)$. Đây là $-u'' = u - u^3$.

Nếu $u$ là nghiệm của phương trình này thì $u(\sqrt\kappa \, x)$ là nghiệm của phương trình có thừa số $\kappa$. Vậy $\tanh \big( \sqrt{\frac\kappa2} \, x \big)$ là một nghiệm. Lớp chuyển tiếp giữa các giá trị gần $-1$ và gần $1$ có bề rộng cỡ $\kappa^{-1/2}$. Khi $\kappa \to \infty$, nó co về điểm $0$, và nghiệm hội tụ tới dấu của $x$ với $x \ne 0$.
:::

::: solution exr:eei-constants
1. Thương trong @eq:eei-minmax với $c = 0$ được nhân với $\frac\alpha\beta$. Vậy các trị riêng là $\frac\alpha\beta \lambda_k$.
2. Nếu $u$ là một hàm riêng trong $U$ ứng với $\lambda_k$, thì $v(x) = u(x/R)$ là một hàm riêng trong $RU$, vì mỗi đạo hàm cho một thừa số $\frac1R$. Các trị riêng là $\lambda_k / R^2$.
3. Khối lượng trên một đơn vị độ dài bằng $\frac14$ khối lượng cũ, nên $\lambda_k$ trở thành $4 \lambda_k$. Tần số $\omega_k = \sqrt{\lambda_k}$ tăng gấp đôi. Dây kêu cao hơn một quãng tám.
:::

::: solution exr:eei-second
Theo @prop:psv-first, $\lambda_1 < \lambda_2$, và $\varphi_1$ chỉ có một dấu, giả sử $\varphi_1 > 0$. Vì $\lambda_2 \ne \lambda_1$, hàm $u$ trực giao với $\varphi_1$. Vậy $\int_U u \varphi_1 \, dx = 0$ và $u \ne 0$, nên $u$ nhận cả hai dấu. Điều này cho ta ít nhất hai miền nút. @thm:eei-courant với $k = 2$ cho ta nhiều nhất hai.
:::

::: solution exr:eei-gradient-drift
1. Ta có $\nabla u = e^{-h} (\nabla v - v \nabla h)$ và
$$ \Delta u = e^{-h} \big( \Delta v - 2 \nabla h \cdot \nabla v - v \Delta h + |\nabla h|^2 v \big) . $$
Trong $-\Delta u - 2 \nabla h \cdot \nabla u$, các số hạng có $\nabla h \cdot \nabla v$ triệt tiêu nhau, và $-|\nabla h|^2 v + 2 |\nabla h|^2 v = |\nabla h|^2 v$. Các số hạng còn lại cho ta đúng khẳng định.
2. Thừa số $e^{-h}$ dương và trơn. Vậy $L$ có cùng các trị riêng với $-\Delta + q$ với $q = |\nabla h|^2 + \Delta h$. Giả sử $-\Delta v + qv = \lambda v$ với một hàm phức $v \ne 0$. Nhân với $\bar v$ và lấy tích phân: $\int (|\nabla v|^2 + q |v|^2) = \lambda \int |v|^2$, nên $\lambda$ thực. Trị riêng chính là trị riêng nhỏ nhất, và theo @eq:eei-minmax
$$ \lambda_1(L) = \min \Big\{ \int_U \big( |\nabla v|^2 + (|\nabla h|^2 + \Delta h) \, v^2 \big) \, dx : v \in H_0^1(U) , \ \lVert v \rVert = 1 \Big\} . $$
3. $-\operatorname{div}(e^{2h} \nabla u) = e^{2h} (-\Delta u - 2 \nabla h \cdot \nabla u) = e^{2h} Lu$. Vậy $Lu = \lambda u$ có nghĩa là $-\operatorname{div}(\rho \nabla u) = \lambda \rho u$ với $\rho = e^{2h}$.
4. Ở đó $-2h' = b$, nên $h = -\frac{bx}{2}$. Khi đó $h'^2 + h'' = \frac{b^2}{4}$ và $u = e^{bx/2} v$, như trong ví dụ.
:::

::: solution exr:eei-neumann-proof
*Phần 1.* Đặt $b(u, v) = \int_U (\nabla u \cdot \nabla v + uv) \, dx$. Đây là tích vô hướng của $H = H^1(U)$. Với $u \in L^2(U)$, gọi $Gu \in H$ là hàm thỏa mãn $b(Gu, v) = \int_U uv \, dx$ với mọi $v \in H$ (@thm:hilb-riesz-frechet). Hạn chế $T$ của $G$ lên $H$ là một toán tử compact, vì $H^1(U) \to L^2(U)$ compact với một miền Lipschitz (@thm:esm-rellich-kondrachov). Nó tự liên hợp, với $b(Tu, u) = \lVert u \rVert^2 > 0$ khi $u \ne 0$. Từ đây chứng minh của @thm:eei-spectrum dùng được nguyên văn. Nó cho ta các số $\kappa_k \to \infty$ và một hệ trực chuẩn đầy đủ $\psi_k$ với $b(\psi_k, v) = \kappa_k \int_U \psi_k v \, dx$. Đây là @eq:eei-neumann-weak với $\mu_k = \kappa_k - 1$. Công thức min-max cho $b$ có thương $\frac{\lVert \nabla u \rVert^2}{\lVert u \rVert^2} + 1$, và ta trừ đi $1$. Thương của bài toán Neumann là $\ge 0$, nên $\mu_1 \ge 0$. Theo câu trả lời cho câu hỏi đầu tiên của @chk:eei-neumann, $0$ là một trị riêng đơn.

*Phần 2.* Xem câu trả lời cuối cùng ở đó.

*Phần 3.* Viết $u = \sum_k c_k \psi_k$. Vì $\psi_1$ là hằng số, $u - u_U = \sum_{k \ge 2} c_k \psi_k$. Theo phần 2 của @thm:eei-spectrum áp dụng cho $b$, ta có $\lVert \nabla u \rVert^2 = \sum_k \mu_k c_k^2$. Vậy
$$ \lVert \nabla u \rVert^2 \ge \mu_2 \sum_{k \ge 2} c_k^2 = \mu_2 \, \lVert u - u_U \rVert^2 , $$
và có đẳng thức với $u = \psi_2$.
:::

::: solution exr:eei-simple
1. Theo @lem:esb-truncation, $|u| \in H_0^1(U)$ với $a(|u|, |u|) = a(u, u)$. Vậy $|u|$ cũng có thương $\lambda_1$. Với $|u| = \sum_i c_i \varphi_i$, điều này nói rằng $\sum_i (\lambda_i - \lambda_1) c_i^2 = 0$. Mọi số hạng đều $\ge 0$, nên $|u|$ là một tổng của các hàm riêng ứng với $\lambda_1$. Điều này cũng đúng với $u_+ = \frac12 (u + |u|)$, nên hàm này là một hàm riêng hoặc bằng $0$.
2. Lấy $\eta \in C_c^\infty(U)$ với $0 \le \eta \le 1$ và $\eta = 1$ trên $B$, và đặt $z = \log(w + \varepsilon)$. Hàm thử $\frac{\eta^2}{w + \varepsilon}$ thuộc $H_0^1(U)$, và nó cho ta
$$ \int_U \big( 2 \eta \, A \nabla z \cdot \nabla \eta - \eta^2 A \nabla z \cdot \nabla z \big) \, dx = \int_U (\lambda_1 \rho - c) \, \frac{w}{w + \varepsilon} \, \eta^2 \, dx . $$
Gọi $C$ là một cận của $|\lambda_1 \rho - c|$. Khi đó
$$ a_0 \int_U \eta^2 |\nabla z|^2 \, dx \le 2 a_1 \int_U \eta \, |\nabla z| \, |\nabla \eta| \, dx + C |U| \le \frac{a_0}{2} \int_U \eta^2 |\nabla z|^2 \, dx + \frac{2 a_1^2}{a_0} \int_U |\nabla \eta|^2 \, dx + C |U| . $$
Vậy $\int_B |\nabla z|^2 \, dx$ có một cận không chứa $\varepsilon$.
3. Hàm $z_\varepsilon = \log(1 + \frac w\varepsilon)$ sai khác $z$ một hằng số, và nó bằng $0$ ở nơi $w = 0$. @prop:esm-zero-set với $p = 2$ trong $B$ cho ta $\lVert z_\varepsilon \rVert_{L^2(B)} \le C'$ với mọi $\varepsilon$. Khi $\varepsilon \to 0$, hàm $z_\varepsilon$ tăng tới $\infty$ tại mỗi điểm có $w > 0$. Theo định lý hội tụ đơn điệu, các điểm này lập thành một tập có độ đo không trong $B$.
4. Cho $w \ge 0$ là một hàm riêng, và giả sử $w = 0$ trên một tập có độ đo dương. Khi đó điều này đúng trong một hình cầu nào đó, và $w = 0$ hầu khắp nơi trong hình cầu đó. Gọi $G$ là tập các điểm của $U$ mà quanh đó $w = 0$ hầu khắp nơi. Tập này mở và khác rỗng. Cho $x \in U$ là một giới hạn của các điểm của $G$, và cho $B$ là một hình cầu quanh $x$ có bao đóng trong $U$. Khi đó $w = 0$ trên một phần của $B$ có độ đo dương, nên $x \in G$ theo phần 3. Vì $U$ liên thông, $G = U$ và $w = 0$, và điều này sai. Vậy $w > 0$ hầu khắp nơi.

Bây giờ cho $u$ là một hàm riêng ứng với $\lambda_1$. Nếu cả $u_+$ và $u_-$ đều khác $0$ thì cả hai dương hầu khắp nơi, và điều này vô lý. Vậy $u$ chỉ có một dấu, và nó khác $0$ hầu khắp nơi. Nếu $\lambda_1$ không là đơn thì sẽ có hai hàm riêng với $\langle u, \tilde u \rangle_\rho = 0$. Nhưng $u \tilde u$ chỉ có một dấu.
:::

::: solution exr:eei-triangle
1. Cho $\xi \in C_c^\infty(U)$. Như trong chứng minh của @prop:eei-positive-stable, ta nhân $-\Delta w \ge \kappa w$ với $\xi^2 / w$ và được $\kappa \int \xi^2 \le \int |\nabla \xi|^2$. Các hàm này trù mật trong $H_0^1(U)$, nên trị riêng đầu tiên là $\ge \kappa$.
2. Chiều cao là $h = \frac{\sqrt3}{2}$, và $l_1 + l_2 + l_3 = h$ trong $U$. Các gradient của các $l_i$ là các vectơ đơn vị với $\nabla l_i \cdot \nabla l_j = -\frac12$ khi $i \ne j$. Vậy $\Delta w = 2 \sum l_k \cdot (-\frac12) = -h$. Theo bất đẳng thức giữa các trung bình, $w \le \big( \frac h3 \big)^3$. Do đó $\frac{-\Delta w}{w} \ge \frac{27}{h^2} = 36$.
3. $w$ là hàm Lipschitz và bằng $0$ trên $\partial U$, và $\int |\nabla w|^2 = \int w \, (-\Delta w) = h \int w$. Trung bình của $w$ là $\frac{2}{5!} h^3 = \frac{h^3}{60}$, và trung bình của $w^2$ là $\frac{2 \cdot 2^3}{8!} h^6 = \frac{h^6}{2520}$. Thương là $\frac{2520}{60 \, h^2} = \frac{42}{h^2} = 56$.
4. Mỗi số hạng của $v$ là sin của một hàm tuyến tính có gradient dài $\frac{2\pi}{h}$. Vậy $-\Delta v = \frac{4\pi^2}{h^2} v = \frac{16\pi^2}{3} v$. Ba góc $\frac{2\pi l_i}{h}$ có tổng bằng $2\pi$. Với các góc như vậy, tổng của các sin là một tích, và
$$ v = 4 \sin \frac{\pi l_1}{h} \sin \frac{\pi l_2}{h} \sin \frac{\pi l_3}{h} . $$
Trong $U$ ta có $0 < l_i < h$, nên $v > 0$, và $v = 0$ trên $\partial U$. Phần 1 với $w = v$ cho ta $\lambda_1 \ge \frac{16\pi^2}{3}$, và hàm thử nghiệm $v$ cho ta bất đẳng thức ngược lại.
:::

::: solution exr:eei-translation
1. Với $V = e$, các tập $U_t$ là các bản tịnh tiến của $U$, nên $\lambda(t)$ là hằng số. Do đó $\int_{\partial U} (\partial_\nu \varphi)^2 \, \nu \cdot e \, dS = 0$ với mỗi $e$, tức là $\int_{\partial U} (\partial_\nu \varphi)^2 \, \nu \, dS = 0$. Với $V = (-y, x)$, ánh xạ $x \mapsto x + tV$ là hợp của một phép quay và phép vị tự tỉ số $\sqrt{1 + t^2}$. Vậy $\lambda(t) = \frac{\lambda}{1 + t^2}$ có đạo hàm bằng $0$ tại $t = 0$, và
$$ \int_{\partial U} (\partial_\nu \varphi)^2 \, (x \nu_2 - y \nu_1) \, dS = 0 . $$
2. Đặt $X = (e \cdot \nabla u) \nabla u - \frac12 |\nabla u|^2 e + F(u) e$. Khi đó
$$ \operatorname{div} X = \nabla (e \cdot \nabla u) \cdot \nabla u + (e \cdot \nabla u) \Delta u - \tfrac12 \, e \cdot \nabla |\nabla u|^2 + f(u) \, e \cdot \nabla u = 0 , $$
vì số hạng thứ nhất và thứ ba triệt tiêu nhau, và số hạng thứ hai và thứ tư cũng vậy. Trên $\partial U$ ta có $\nabla u = (\partial_\nu u) \nu$ và $F(u) = 0$, nên $X \cdot \nu = \frac12 (\partial_\nu u)^2 \, e \cdot \nu$. Định lý divergence cho ta khẳng định với mỗi $e$.
3. Chỉ khi $\partial_\nu u$ triệt tiêu trên toàn bộ $\partial U$. Thành phần đầu tiên của đồng nhất thức là một tích phân của $(\partial_\nu u)^2 \nu_1$, và chỉ các điểm có $\nu_1 > 0$ đóng góp vào đó. Vậy ở đó cũng có $\partial_\nu u = 0$. Trường hợp cuối này có xảy ra: trong một hình cầu, lấy $u = \psi - \psi(x_0)$ với một hàm riêng Neumann xuyên tâm $\psi$ và một điểm $x_0$ của biên.
:::

::: solution exr:eei-pohozaev-ball
1. Đặt $f(u) = \mu u + u^5$ và $F(u) = \frac\mu2 u^2 + \frac16 u^6$. Phép tính trong chứng minh của @thm:eei-pohozaev với $F(u)$ thay cho $\frac1p |u|^p$ cho ta
$$ \int_B \big( 3 F(u) - \tfrac12 |\nabla u|^2 \big) \, dx = \frac12 \int_{\partial B} (\partial_\nu u)^2 \, dS , \qquad \int_B |\nabla u|^2 \, dx = \int_B u f(u) \, dx . $$
Ở đây $3F(u) - \frac12 u f(u) = \mu u^2$, và đây là đồng nhất thức cần chứng minh. Theo @cor:emx-positive áp dụng cho $-\Delta - \mu$, ta có $\partial_\nu u < 0$ trên $\partial B$, nên $\mu > 0$. Trị riêng đầu tiên của hình cầu là $\pi^2$ với hàm riêng $\frac{\sin \pi r}{r}$. Câu hỏi cuối của @chk:eei-ground-state cho ta $\mu < \pi^2$.
2. Đặt $s = 1 + \frac{r^2}{3}$. Khi đó $w' = -\frac r3 s^{-3/2}$, và
$$ (r^2 w')' = -r^2 s^{-3/2} + \frac{r^4}{3} s^{-5/2} = -r^2 s^{-5/2} = -r^2 w^5 . $$
Vậy $-\Delta w = w^5$. Nghiệm xuyên tâm với $w(0) = 1$ là duy nhất, và nghiệm này dương với mọi $r$.
3. $-\Delta w_\varepsilon = \varepsilon^{-5/2} w(x/\varepsilon)^5 = w_\varepsilon^5$. Với $|x| = 1$ ta có $w_\varepsilon = \varepsilon^{1/2} \big( \varepsilon^2 + \frac13 \big)^{-1/2} \approx \sqrt3 \, \varepsilon^{1/2}$, tiến tới $0$. Tại tâm, $w_\varepsilon(0) = \varepsilon^{-1/2} \to \infty$. Vậy các hàm này gần như là các nghiệm có giá trị biên bằng không, và giá trị lớn nhất của chúng lớn tùy ý. Các nghiệm với $p$ nhỏ hơn $6$ một chút trông giống như chúng. Đây là nhánh đi ra vô cực trong hình.
:::

::: solution exr:eei-minimizer
1. Cho $\xi \in C_c^\infty(B)$. Hàm $s \mapsto E_B(u + s\xi)$ đạt giá trị nhỏ nhất tại $s = 0$. Đạo hàm cấp hai của nó tại đó là $\int (|\nabla \xi|^2 - (1 - 3u^2) \xi^2) \, dx \ge 0$, và $f'(u) = 1 - 3u^2$.
2. Dùng $\frac12 a^2 + \frac12 b^2 \ge ab$ với $a = w'$ và $b = \frac{1}{\sqrt2} (1 - w^2)$. Tích $ab$ là đạo hàm ở vế phải. Đẳng thức xảy ra ở nơi $w' = \frac{1}{\sqrt2} (1 - w^2)$, và đây là phương trình của biên dạng. Gọi $u$ là biên dạng, và lấy $B = (\alpha, \beta)$, $w = u + \xi$. Tích phân của vế phải chỉ phụ thuộc vào $w(\alpha) = u(\alpha)$ và $w(\beta) = u(\beta)$. Vậy $E_B(w)$ ít nhất là số này, và $E_B(u)$ bằng số này.
3. Trong $B_R$, hàm $0$ có năng lượng $\frac14 |B_R|$, tăng như $R^n$. Lấy $\xi \in C_c^\infty(B_R)$ với $0 \le \xi \le 1$, $\xi = 1$ trong $B_{R-1}$ và $|\nabla \xi| \le 2$. Năng lượng của $\xi$ chỉ đến từ lớp vỏ $B_R \setminus B_{R-1}$, và nó không vượt quá $C R^{n-1}$. Với $R$ lớn, số này nhỏ hơn. Các hằng số $1$ và $-1$ có năng lượng $0$, nên chúng là các hàm cực tiểu hóa.
:::

::: solution exr:eei-perron
1. Với $x \in \Sigma$, vectơ $Mx$ có các phần tử dương, vì $x \ge 0$ có một phần tử khác $0$. Ánh xạ $x \mapsto Mx / \sum_i (Mx)_i$ liên tục từ tập compact lồi $\Sigma$ vào chính nó. Vậy nó có một điểm bất động $x$, và $Mx = \mu x$ với $\mu = \sum_i (Mx)_i > 0$. Các phần tử của $x = \frac1\mu Mx$ dương.
2. Lấy $\ell$ có các phần tử dương với $\ell^{\mathsf T} M = \mu' \ell^{\mathsf T}$. Khi đó $\mu' \, \ell \cdot x = \ell \cdot Mx = \mu \, \ell \cdot x$ và $\ell \cdot x > 0$, nên $\mu' = \mu$. Giả sử $Mz = \lambda z$ với $z \ne 0$, và gọi $|z|$ là vectơ gồm các số $|z_i|$. Khi đó $|\lambda| \, |z_i| \le \sum_j M_{ij} |z_j|$. Nhân với $\ell_i$ và cộng lại: $|\lambda| \, \ell \cdot |z| \le \mu \, \ell \cdot |z|$.
3. Cho $y \ge 0$ là một vectơ riêng. Như trong phần 2, tích với $\ell$ cho thấy trị riêng của nó là $\mu$. Các phần tử của nó dương, vì $y = \frac1\mu My$. Gọi $s$ là số lớn nhất với $y - sx \ge 0$. Nếu $y - sx \ne 0$ thì $y - sx = \frac1\mu M(y - sx)$ có các phần tử dương, và $s$ có thể lớn hơn, mâu thuẫn. Vậy $y = sx$.
4. Phần 1 là bước dùng định lý Schauder. Ở đó tập các hàm dương có chuẩn bị chặn thay cho $\Sigma$, và ta cần hàm $w$ vì tích phân của $Gu$ không có cận dưới dương trên các hàm dương có tích phân bằng $1$. Phần 3 là phần 4 của định lý: hạ hoặc nâng một bội của hàm riêng cho tới khi nó chạm hàm kia. Điều kiện "dương ngặt" thay cho "các phần tử dương".
:::

::: solution exr:eei-general-domains
1. Với $w > 0$, bất đẳng thức $Lw \ge \lambda w$ trong $U$ có nghĩa là $\lambda \le \inf_U \frac{Lw}{w}$. Vậy đây là @cor:eei-min-max.
2. Một hàm $w$ được phép dùng cho $U_{j+1}$ với $\lambda$ thì cũng được phép dùng cho $U_j$ với cùng $\lambda$. Vậy $\lambda_1(L, U_j) \ge \lambda_1(L, U_{j+1}) \ge \lambda_1(L, U)$. Với $w = 1$, ta có thể lấy $\lambda = \min c$. Vậy dãy này có một giới hạn $\lambda_* \ge \lambda_1(L, U)$. Hàm $\varphi$ của phần 3 thỏa mãn $L\varphi = \lambda_* \varphi$. Nó được phép dùng trong định nghĩa, và điều đó cho ta $\lambda_1(L, U) \ge \lambda_*$.
3. Cố định $x_0 \in U_1$, và gọi $\varphi_j$ là hàm riêng chính trong $U_j$ với $\varphi_j(x_0) = 1$. Cho $K$ là một tập con compact liên thông của $U$ với $x_0 \in K$. Tập này nằm trong $U_j$ với $j$ lớn. Bất đẳng thức Harnack của Chương 10 cho $L - \lambda_1(L, U_j)$ chặn $\varphi_j$ trên $K$ bởi một số không phụ thuộc vào $j$. Khi đó, theo @thm:esc-interior, các $\varphi_j$ bị chặn trong $C^{2,\gamma}$ trên các tập con compact. Một dãy con chéo, cùng với các đạo hàm cấp một và cấp hai, hội tụ đều trên các tập con compact. Giới hạn thỏa mãn $\varphi \ge 0$, $\varphi(x_0) = 1$ và $L\varphi = \lambda_* \varphi$. Theo @cor:emx-positive, $\varphi > 0$. Theo phần 2, $\lambda_* = \lambda_1(L, U)$.

Bài báo chứng minh nhiều hơn: với một dạng yếu của điều kiện biên, hàm riêng là duy nhất sai khác một thừa số, và nguyên lý cực đại đúng khi và chỉ khi $\lambda_1 > 0$.
:::

::: solution exr:eei-three-dimensions
1. Đặt $W(u) = \frac14 (1 - u^2)^2$. Khi đó $W'(u) = -(u - u^3) = \Delta u$. Vậy
$$ \frac{d}{dt} E_R(u^t) = \int_{B_R} \big( \nabla u^t \cdot \nabla \partial_t u^t + \Delta u^t \, \partial_t u^t \big) \, dx = \int_{B_R} \operatorname{div} \big( \partial_t u^t \, \nabla u^t \big) \, dx . $$
2. Theo @prop:emx-bernstein, $|\nabla u|$ bị chặn bởi một hằng số $C$. Vì $\partial_t u^t > 0$, phần 1 cho ta
$$ E_R(u) \le E_R(u^T) + C \int_{\partial B_R} \int_0^T \partial_t u^t \, dt \, dS = E_R(u^T) + C \int_{\partial B_R} (u^T - u) \, dS . $$
Số hạng cuối không vượt quá $C' R^2$. Ta chứng tỏ $E_R(u^T) \to 0$ khi $T \to \infty$ với $R$ cố định. Các hàm liên tục $z = 1 - u^T$ giảm về $0$, nên theo định lý Dini chúng hội tụ đều trên $\bar B_{R+1}$. Chúng thỏa mãn $-\Delta z = -u^T (1 + u^T) \, z$, và vế phải cũng tiến đều tới $0$. Theo @thm:ecz-interior và @thm:esm-embedding với $p > 3$, ta cũng có $\nabla z \to 0$ đều trên $\bar B_R$.
3. Đặt $\varphi = \partial_3 u$ và $\sigma = \partial_i u / \partial_3 u$ với $i = 1, 2$. Như trong chứng minh của @thm:eei-de-giorgi-plane, $\operatorname{div}(\varphi^2 \nabla \sigma) = 0$. Ở đây $\int_{B_R} \varphi^2 \sigma^2 \le \int_{B_R} |\nabla u|^2 \le 2 E_R(u) \le C R^2$. Theo bổ đề, cả hai thương là hằng số. Vậy $\nabla u$ có hướng không đổi, và các tập mức là các mặt phẳng.
4. Khi không có điều kiện đó, các giới hạn của $u(x', x_3)$ khi $x_3 \to \pm\infty$ là các hàm của $x' \in \mathbb{R}^2$. Chúng là nghiệm của cùng phương trình đó, và chúng ổn định, vì $u$ ổn định. Trong mặt phẳng, mọi nghiệm ổn định bị chặn chỉ phụ thuộc vào một biến: tính ổn định cho ta một nghiệm dương $\varphi$ của phương trình tuyến tính, và nghiệm này thay cho $\partial_y u$ trong chứng minh của định lý. Vậy giới hạn khi $x_3 \to +\infty$ là $\pm 1$ hoặc một biên dạng. Năng lượng của nó trong một hình trụ có bán kính và chiều cao $R$ không vượt quá $C R^2$. Khi đó lập luận của phần 2 dùng được với giới hạn này thay cho $1$.
:::

::: solution exr:eei-compute-nodal
Mã dùng `NodalDomains` trên một lưới và so sánh số đếm với $jk$. Số đếm chỉ bằng vị trí ở các vị trí $1$, $2$ và $6$, tức là với $(j, k) = (1, 1)$, $(1, 2)$ và $(2, 3)$. Mười hàm riêng cuối có các vị trí $41$, $42$, $43$, $44$, $45$, $46$, $46$, $46$, $49$ và $49$, và các thương
$$ \frac{30}{41} , \ \frac{24}{42} , \ \frac{18}{43} , \ \frac{32}{44} , \ \frac{30}{45} , \ \frac{27}{46} , \ \frac{35}{46} , \ \frac{7}{46} , \ \frac{10}{49} , \ \frac{14}{49} . $$
Thương lớn nhất là $\frac{35}{46} = 0.761$, ứng với $(5, 7)$. Nó lớn hơn $0.692$. Đây không phải là mâu thuẫn: @eq:eei-pleijel là một phát biểu về giới hạn, và số hạng thứ hai trong @eq:eei-weyl-two vẫn còn lớn ở đây.

Với các hàm riêng dạng tích, thương $\frac{jk}{\text{vị trí}}$ có giới hạn trên $\frac2\pi = 0.637$. Theo bất đẳng thức giữa các trung bình, $\lambda \ge \frac{2\pi^2 jk}{ab}$ trên một hình chữ nhật có các cạnh $a$ và $b$, và luật Weyl cho ta vị trí $\approx \frac{ab \, \lambda}{4\pi} \ge \frac\pi2 jk$.
:::

::: solution exr:eei-lean-perron
Nghiệm lớn hơn của $\mu^2 - (a + d) \mu + ad - bc = 0$ là $\mu = \frac12 (a + d + s)$ với $s^2 = (a - d)^2 + 4bc$. Vì $s > |a - d|$, ta có $\mu > a$ và $\mu > 0$. Hàng đầu tiên của phương trình cho ta vectơ riêng $(b, \mu - a)$. Giả thiết về $a$ không được dùng.

```lean
import Mathlib

/-- A real 2 x 2 matrix with positive entries has a positive eigenvalue with a positive eigenvector. -/
theorem perron_two (a b c d : ℝ) (_ha : 0 < a) (hb : 0 < b) (hc : 0 < c) (hd : 0 < d) :
    ∃ μ x y : ℝ, 0 < μ ∧ 0 < x ∧ 0 < y ∧ a * x + b * y = μ * x ∧
      c * x + d * y = μ * y := by
  have hbc : 0 < b * c := mul_pos hb hc
  set s := Real.sqrt ((a - d) ^ 2 + 4 * (b * c))
  have h2 : s ^ 2 = (a - d) ^ 2 + 4 * (b * c) := Real.sq_sqrt (by positivity)
  have h1 : |a - d| < s := by
    rw [← Real.sqrt_sq_eq_abs]
    exact Real.sqrt_lt_sqrt (sq_nonneg _) (by linarith)
  have h3 := (abs_lt.mp h1).1
  have h4 := (abs_lt.mp h1).2
  refine ⟨(a + d + s) / 2, b, (a + d + s) / 2 - a, by linarith, hb, by linarith, by ring, ?_⟩
  linear_combination (-1 / 4) * h2
```
:::
