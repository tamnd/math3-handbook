---
title: "Lời giải"
source: content/N15-several-complex-variables/05-l2-estimates/solutions.md
source_hash: "020237b9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dbar-opening
1. Lấy $u = \bar z - 1$. Vì $\bar z$ trực giao với hằng số 1, tích phân bằng $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2} d\lambda + \int e^{-\lvert z \rvert^2} d\lambda = 2\pi$.
2. Với $u = \lvert z \rvert^2$, vế trái là $\int \lvert z \rvert^4 e^{-\lvert z \rvert^2} d\lambda = 2\pi$, và vế phải là $\int \lvert z \rvert^2 e^{-\lvert z \rvert^2} d\lambda = \pi$. Vậy bất đẳng thức sai đối với hàm $u$ này. Kết quả này không trả lời câu hỏi đã nêu, vì một nghiệm khác có thể nhỏ hơn. Chẳng hạn, $\lvert z \rvert^2 - 1$ có tích phân $(2 - 2 + 1) \pi = \pi$.
3. Ở đây $T^* f = (f_1, 0)$ và $\langle g, f \rangle = \bar f_2$. Bất đẳng thức không đúng với mỗi $f$ thỏa mãn $\lvert f_2 \rvert > C \lvert f_1 \rvert$. Với $f = (0, 1)$, bất đẳng thức không đúng dù $C$ là số nào.
:::

::: answer chk:dbar-operators
1. Tính đóng của $S$ cho ta $\ker S$ là một không gian con đóng, nên phân tích $f = f_1 + f_2$ thực hiện được. Tính đóng của $T$ được dùng trong bước cuối cùng, qua phần 2 của @lem:dbar-double-adjoint.
2. Đó là toàn bộ $H_2$, vì $\lvert (f, T u) \rvert \le \lVert f \rVert \, \lVert T \rVert \, \lVert u \rVert$.
3. Ta có $T(u - P u) = T u = g$. Mỗi nghiệm có dạng $u - P u + h$ với $h \in \ker T$. Vì $u - P u$ trực giao với $\ker T$, bình phương chuẩn của nghiệm đó là $\lVert u - P u \rVert^2 + \lVert h \rVert^2$, và số này nhỏ nhất khi $h = 0$.
:::

::: answer chk:dbar-one-variable
1. Ta có $\delta \alpha = \partial \bar z - \bar z \cdot \bar z = - \bar z^2$. Tiếp theo, $\delta \bar\partial \alpha = \delta 1 = - \bar z$ và $\bar\partial \delta \alpha = - 2 \bar z$. Hiệu là $\bar z = \varphi_{z \bar z} \, \alpha$ với $\varphi_{z \bar z} = 1$.
2. Ở đầu chứng minh, giả thiết này cho ta giá trị nhỏ nhất dương trên $K$, nên $f$ khả tích trên $K$. Trong bất đẳng thức đối ngẫu, ta chia cho $\sqrt{\varphi_{z \bar z}}$. Để $N$ hữu hạn, ta cũng cần $\varphi_{z \bar z}$ khác 0 ở những chỗ $f$ khác 0.
3. Trên đĩa bán kính $R$, lấy trọng $t \lvert z \rvert^2 / R^2$. Khi đó $\varphi_{z \bar z} = t / R^2$, và diện tích cho ta thêm một thừa số $R^2$. Vậy cận là $(e^t - 1) \pi R^4 / t^2$, với giá trị nhỏ nhất $4.851 \, R^4$ đạt tại cùng số $t$ đó.
:::

::: answer chk:dbar-weights
1. Ta có $\lvert f \rvert^2 = \lvert z_2 \rvert^2$. Ta có $\bar\partial f = d\bar z_2 \wedge d\bar z_1 = - d\bar z_1 \wedge d\bar z_2$, nên $\lvert \bar\partial f \rvert^2 = 1$.
2. Vế phải là $\sum_j \big( \bar z_j f_j - \partial_j f_j \big)$, vì $e^{\varphi} \partial_j(e^{-\varphi} f_j) = \partial_j f_j - \bar z_j f_j$.
3. Công thức cho ta $- \partial (1 - z \bar z) = \bar z$. Tiếp theo, $(f, T \bar z) = \int_\Delta (1 - \lvert z \rvert^2) \, d\lambda = \pi - \frac{\pi}{2} = \frac{\pi}{2}$. Số này bằng $(\bar z, \bar z) = \int_\Delta \lvert z \rvert^2 d\lambda = \frac{\pi}{2}$. Dạng này bằng 0 trên biên, và khó khăn của @ex:dbar-boundary-condition không xảy ra.
:::

::: answer chk:dbar-density
1. Trong cả hai số hạng sai số của Bước 1, cho $T^*$ và cho $S$. Hàm $\lvert f \rvert^2 e^{-\varphi_2}$ là một cận khả tích chung cho mọi $\nu$, và định lý hội tụ bị trội đòi hỏi điều đó.
2. Đạo hàm giao hoán với tích chập, nên $R_\varepsilon v = a \big( D_j (v * \kappa_\varepsilon) - (D_j v) * \kappa_\varepsilon \big) = 0$.
3. Số hạng thứ hai. Sai số của số hạng này không vượt quá $\int \lvert \bar\partial \eta_\nu \rvert^2 \lvert f \rvert^2 d\lambda$. Các hàm $\lvert \bar\partial \eta_\nu \rvert$ tăng ở gần đường tròn khi $\nu \to \infty$, và không có một cận khả tích chung cho mọi $\nu$. Với $n = 1$, toán tử $S$ bằng 0, và số hạng thứ nhất dần đến 0 theo định lý hội tụ bị trội.
:::

::: answer chk:dbar-identity
1. Với $n = 1$ ta có $\bar\partial f = 0$, vì không có dạng nào kiểu $(0, 2)$. Với $f = \alpha \, d\bar z$, đồng nhất thức chính là @lem:dbar-identity-one.
2. Vế trái bằng 0 và dạng Levi bằng 0. Vậy mọi $\bar\partial_k f_j$ đều bằng 0, và mỗi $f_j$ là một hàm nguyên có giá compact, sau khi mở rộng bằng 0. Do đó $f = 0$.
3. Ta được $T^* f = - \sum \delta_j f_j$, là công thức trong trường hợp các trọng bằng nhau. Số hạng cuối cùng của đánh giá bằng 0. Khi $\varepsilon \to 0$, tích phân của dạng Levi không vượt quá $\lVert T^* f \rVert_\varphi^2 + \lVert S f \rVert_\varphi^2$, và kết quả này cũng suy ra từ đồng nhất thức.
:::

::: answer chk:dbar-theorem
1. Trong Bước 1. Hàm $p$ có dạng Levi xác định dương tồn tại theo @thm:plsh-exhaustion vì $\Omega$ là giả lồi. Bước 2 dùng dạng Levi của hàm này để hấp thụ $\lvert \partial \psi \rvert^2$.
2. Giả thiết nói về $\lvert f \rvert_\varphi^2$, còn ta cần $f \in L^2_{(0,1)}(\Omega, \varphi_2)$. Thương $\lvert f \rvert^2 / \lvert f \rvert_\varphi^2$ có thể lớn bằng $\Lambda$, và $\Lambda$ không nhất thiết bị chặn trên $\Omega$.
3. Ma trận là ma trận đường chéo với các phần tử 1 và 2. Vậy $\lvert f \rvert_\varphi^2 = \frac{9}{1} + \frac{16}{2} = 17$.
4. Điều kiện là $\lvert \bar f_1 w_1 + \bar f_2 w_2 \rvert^2 \le H \lvert w_1 \rvert^2$ với mọi $w$. Với $w = (0, 1)$, ta được $f_2 = 0$. Với $f = a \, d\bar z_1$, hàm nhỏ nhất là $H = \lvert a \rvert^2$.
:::

::: answer chk:dbar-higher
1. Không có dạng nào kiểu $(0, 3)$, nên $a \wedge f = 0$. Tổng theo $K = (1)$ và $K = (2)$ bằng $\lvert \bar a_2 f_{21} \rvert^2 + \lvert \bar a_1 f_{12} \rvert^2 = \lvert a \rvert^2 \lvert f_{12} \rvert^2$. Vậy phương trình là $0 = \lvert a \rvert^2 \lvert f \rvert^2 - \lvert a \rvert^2 \lvert f \rvert^2$.
2. Với $K = (1)$, chỉ có $j = k = 2$ đóng góp và cho ta $3 \lvert f_{12} \rvert^2$. Với $K = (2)$, ta được $1 \cdot \lvert f_{12} \rvert^2$. Tổng là $4 \lvert f_{12} \rvert^2$. Ở đây $c = 1$ và $q c = 2$, nên $q c$ không phải là thừa số tốt nhất. Thừa số tốt nhất là tổng của hai trị riêng.
3. Nghiệm có chuẩn nhỏ nhất có chuẩn không vượt quá chuẩn của nghiệm trong định lý.
:::

::: answer chk:dbar-singular
1. Với $s \ge 1$. Ta có $e^{-\varphi} = \lvert z \rvert^{-2s}$, và $\int_0^r \varrho^{1 - 2s} d\varrho$ bằng vô cùng khi và chỉ khi $s \ge 1$. Với $s < 1$, hàm $u = 1$ có tích phân hữu hạn.
2. Tồn tại $u \in C^\infty(\mathbb{C})$ sao cho $\bar\partial u = g \, d\bar z$. Nghiệm này không nhất thiết có giá compact. Nếu một nghiệm có giá compact thì $\int g \, d\lambda = \int \frac{\partial u}{\partial \bar z} d\lambda = 0$. Vậy khi $\int g \, d\lambda \ne 0$ thì không có nghiệm nào như vậy.
3. Cận cho $u_m$ có trọng $\varphi_{\varepsilon_m}$, và $e^{-\varphi_{\varepsilon_m}} \le e^{-\varphi}$. Vì vậy ta không biết các tích phân của $\lvert u_m \rvert^2 e^{-\varphi}$ có bị chặn hay không. Các tích phân này có thể bằng vô cùng với mỗi $m$.
:::

## Bài tập

::: solution exr:dbar-gauss-adjoint
1. Theo @eq:dbar-delta-one, $- \delta \alpha = \bar z \alpha - \partial \alpha = z^k \bar z^{m+1} - k z^{k-1} \bar z^m$, trong đó số hạng cuối cùng bằng 0 khi $k = 0$.
2. Theo phần 1, $- \delta \alpha = \bar z^2$. Vế phải là $(\bar z^2, \bar z^2)_\varphi = \int \lvert z \rvert^4 e^{-\lvert z \rvert^2} d\lambda = 2\pi$. Vế trái là $(\bar z, 2 \bar z)_\varphi = 2 \int \lvert z \rvert^2 e^{-\lvert z \rvert^2} d\lambda = 2\pi$. Các hàm này không có giá compact, nhưng các tích phân trên một đường tròn lớn, xuất hiện từ phép tích phân từng phần, dần đến 0.
:::

::: solution exr:dbar-bar-form
Một nghiệm là $u = \frac12 \bar z^2$. Với một hàm nguyên $h$, tích $\overline{h} \, \bar z^2$ là liên hợp phức của $z^2 h$, là hàm có trung bình bằng 0 trên mỗi đường tròn quanh 0. Vậy $u$ trực giao với các hàm nguyên trong không gian, và là nghiệm có chuẩn nhỏ nhất. Với
$$ \int_{\mathbb{C}} \lvert z \rvert^{2m} e^{-t \lvert z \rvert^2} \, d\lambda = \frac{\pi \, m!}{t^{m+1}} $$
vế trái bằng $\frac14 \cdot \frac{2\pi}{t^3} = \frac{\pi}{2t^3}$, và vế phải bằng $\frac1t \cdot \frac{\pi}{t^2} = \frac{\pi}{t^3}$. Thương bằng $\frac12$. Phép thế $z \to z / \sqrt t$ biến trọng thành $e^{-\lvert z \rvert^2}$ và nhân hai vế với cùng một lũy thừa của $t$.
:::

::: solution exr:dbar-monomials
1. Hàm $u = \frac{1}{k+1} \bar z^{k+1}$ là một nghiệm. Hàm này trực giao với mọi hàm nguyên $h$ trong không gian, vì $z^{k+1} h$ có trung bình bằng 0 trên các đường tròn. Vậy đó là nghiệm có chuẩn nhỏ nhất, và
$$ \lVert u \rVert_\varphi^2 = \frac{\pi \, (k+1)!}{(k+1)^2} = \frac{\pi \, k!}{k + 1} . $$
Cận là $\int \lvert z \rvert^{2k} e^{-\lvert z \rvert^2} d\lambda = \pi \, k!$. Cận này lớn gấp $k + 1$ lần.
2. Với $k = 0$, xem @sec:dbar-opening. Cho $k \ge 1$. Mọi nghiệm đều có dạng $z^k \bar z + h$ với $h$ là hàm nguyên. Ta thử $u = z^k \bar z - c z^{k-1}$. Cho $h = \sum c_m z^m$ là một hàm nguyên. Trung bình của $\bar h \, u$ trên đường tròn bán kính $r$ là $\bar c_{k-1} (r^{2k} - c \, r^{2k-2})$. Tích phân của trung bình này với trọng là $\pi \bar c_{k-1} (k! - c \, (k-1)!)$, và số này bằng 0 khi $c = k$. Vậy $u = z^k \bar z - k z^{k-1}$ là nghiệm có chuẩn nhỏ nhất. Vì $u$ trực giao với $z^{k-1}$,
$$ \lVert u \rVert_\varphi^2 = \lVert z^k \bar z \rVert_\varphi^2 - k^2 \lVert z^{k-1} \rVert_\varphi^2 = \pi (k+1)! - k^2 \pi (k-1)! = \pi \, k! . $$
Đây là vế phải của @eq:dbar-one-bound. Vậy hằng số 1 là tốt nhất với mỗi $z^k$.
:::

::: solution exr:dbar-log-levi
Ta có $\bar\partial \varphi = z / (1 + \lvert z \rvert^2)$ và
$$ \varphi_{z \bar z} = \frac{(1 + \lvert z \rvert^2) - z \bar z}{(1 + \lvert z \rvert^2)^2} = \frac{1}{(1 + \lvert z \rvert^2)^2} . $$
Vậy nghịch đảo là $(1 + \lvert z \rvert^2)^2$ và $\lvert f \rvert_\varphi^2 = (1 + \lvert z \rvert^2)^2 \lvert f \rvert^2$. Định lý cho ta một nghiệm thỏa mãn
$$ \int_{\mathbb{C}} \frac{\lvert u \rvert^2}{1 + \lvert z \rvert^2} \, d\lambda \le \int_{\mathbb{C}} \lvert f \rvert^2 (1 + \lvert z \rvert^2) \, d\lambda . $$
Đối với các hàm đã cho, $\bar\partial u = f$, như trong phép tính $\varphi_{z \bar z}$. Với $s = \lvert z \rvert^2$, vế trái là $\pi \int_0^\infty \frac{s}{(1+s)^3} ds = \pi (1 - \frac12) = \frac{\pi}{2}$, và vế phải là $\pi \int_0^\infty \frac{ds}{(1+s)^3} = \frac{\pi}{2}$. Hai vế bằng nhau.
:::

::: solution exr:dbar-derivative-domains
Với $u, v \in H^1$, định lý Fubini cho ta quy tắc
$$ \int_0^1 (\bar v \, u' + \overline{v'} \, u) \, dx = \overline{v(1)} \, u(1) - \overline{v(0)} \, u(0) . $$
*Toán tử $A_0$.* Miền xác định chứa $C^\infty_c(0, 1)$, nên trù mật. Nếu $f \in H^1$ thì quy tắc cho ta $(f, u') = (- f', u)$ với $u \in H^1_0$. Vậy $f \in \operatorname{dom} A_0^*$ và $A_0^* f = - f'$. Bây giờ cho $f \in \operatorname{dom} A_0^*$, $g = A_0^* f$ và $G(x) = \int_0^x g \, dt$. Với $u \in H^1_0$, ta có $(f, u') = (g, u) = - (G, u')$ theo quy tắc. Vậy $f + G$ trực giao với mọi $u'$ có $u \in H^1_0$. Đó là tất cả các $h \in L^2(0, 1)$ thỏa mãn $\int_0^1 h \, dx = 0$, tức là phần bù trực giao của các hằng số. Vậy $f + G$ là một hằng số, và $f \in H^1$.

*Toán tử $A$.* Vì $\operatorname{dom} A \supseteq \operatorname{dom} A_0$, mỗi $f \in \operatorname{dom} A^*$ đều thuộc $\operatorname{dom} A_0^* = H^1$, và $A^* f = - f'$. Khi đó quy tắc nói rằng $\overline{f(1)} \, u(1) - \overline{f(0)} \, u(0) = 0$ với mọi $u \in H^1$. Với $u = x$ và $u = 1 - x$, ta được $f(1) = f(0) = 0$. Vậy $f \in H^1_0$. Ngược lại, với $f \in H^1_0$, quy tắc cho ta $f \in \operatorname{dom} A^*$.

*So sánh.* Cả hai toán tử liên hợp có cùng công thức $- \frac{d}{dx}$. Miền xác định lớn hơn của $A$ đặt một điều kiện biên lên miền xác định của $A^*$. Hàm $f = 1$ thuộc $\operatorname{dom} A_0^*$, và không thuộc $\operatorname{dom} A^*$. Trong @ex:dbar-boundary-condition, toán tử $T$ có miền xác định lớn nhất có thể, giống như $A$, và $d\bar z$ đóng vai trò của $f = 1$.
:::

::: solution exr:dbar-double-adjoint
*Miền xác định trù mật.* Cho $g \in H_2$ trực giao với $\operatorname{dom} T^*$. Khi đó $(T^* f, 0) = 0 = (f, g)$ với mọi $f \in \operatorname{dom} T^*$. Theo phần 2 của @lem:dbar-double-adjoint với $u = 0$, ta được $g = T 0 = 0$. Vậy $\operatorname{dom} T^*$ trù mật, theo @thm:hilb-decomposition.

*Đẳng thức.* Bây giờ $T^{**} = (T^*)^*$ được xác định. Với $u \in \operatorname{dom} T$ và $f \in \operatorname{dom} T^*$, ta có $(u, T^* f) = (T u, f)$. Số này có giá trị tuyệt đối không vượt quá $\lVert T u \rVert \, \lVert f \rVert$, nên $u \in \operatorname{dom} T^{**}$ và $T^{**} u = T u$. Nếu $u \in \operatorname{dom} T^{**}$ và $g = T^{**} u$ thì $(g, f) = (u, T^* f)$ với mọi $f \in \operatorname{dom} T^*$. Ta lấy liên hợp phức và dùng phần 2 của bổ đề: $u \in \operatorname{dom} T$ và $T u = g$.
:::

::: solution exr:dbar-range-not-closed
Ảnh chứa mọi tổng hữu hạn của các $e_k$, nên trù mật. Vectơ $g$ có bình phương chuẩn $\sum k^{-2} < \infty$. Nếu $T u = g$ thì $u_k = 1$ với mọi $k$, và vectơ $u$ này không thuộc $\ell^2$. Vậy $g$ không thuộc ảnh. Một không gian con trù mật khác với toàn không gian thì không đóng.

*Dùng bất đẳng thức.* Toán tử $T$ bị chặn với $T^* = T$, và ta có thể lấy $S = 0$. Với $f = \sum_{k \le m} k \, e_k$, ta có $(g, f) = m$ và $\lVert T^* f \rVert = \lVert \sum_{k \le m} e_k \rVert = \sqrt m$. Vậy @eq:dbar-dual-bound đòi hỏi $C \ge \sqrt m$ với mọi $m$, và không có số $C$ nào như vậy. Bất đẳng thức là điều kiện cần để có nghiệm.
:::

::: solution exr:dbar-parts
1. Với $\varphi$ thực, liên hợp phức của $\partial_j(e^{-\varphi} v)$ là $\bar\partial_j(e^{-\varphi} \bar v)$. Vậy quy tắc đạo hàm của tích cho ta
$$ \bar\partial_j \big( \bar v \, w \, e^{-\varphi} \big) = \bar v \, (\bar\partial_j w) \, e^{-\varphi} + \overline{\delta_j v} \; w \, e^{-\varphi} . $$
Hàm ở vế trái là đạo hàm của một hàm thuộc lớp $C^1$ có giá compact, nên tích phân của hàm đó bằng 0. Đây là công thức thứ nhất. Ta đổi chỗ $v$ và $w$ rồi lấy liên hợp phức: $(\bar\partial_j v, w)_\varphi = - (v, \delta_j w)_\varphi$. Đây là công thức thứ hai.
2. Cho $\eta \in C^\infty_c(\mathbb{C}^n)$ là một hàm thực thỏa mãn $\eta = 1$ ở gần 0, và đặt $\eta_R(z) = \eta(z / R)$. Phần 1 áp dụng cho $\eta_R v$ và $w$ nói rằng
$$ (\eta_R v, \bar\partial_j w)_\varphi = - (\eta_R \, \delta_j v, w)_\varphi - ((\partial_j \eta_R) \, v, w)_\varphi . $$
Mọi hàm ở đây đều là tích của đa thức và hàm bị chặn, và $\lvert \partial_j \eta_R \rvert \le C / R$. Tích của một đa thức và $e^{-\lvert z \rvert^2}$ là khả tích. Vậy khi $R \to \infty$, số hạng cuối cùng dần đến 0, và các số hạng khác hội tụ theo @thm:mct-dominated. Công thức thứ hai được chứng minh tương tự.
:::

::: solution exr:dbar-zero-origin
Trên $D = \mathbb{C} \setminus \{0\}$, đặt $\varphi = \lvert z \rvert^2 + \log \lvert z \rvert^2$. Hàm lôgarit này điều hòa trên $D$, nên $\varphi_{z \bar z} = 1$, và $e^{-\varphi} = \lvert z \rvert^{-2} e^{-\lvert z \rvert^2}$. Theo @thm:dbar-one-variable, tồn tại $u$ trên $D$ sao cho $\bar\partial u = f$ trên $D$ và $\int_D \lvert u \rvert^2 e^{-\varphi} d\lambda \le I$. Theo phần 1 của @thm:dbar-smooth, hàm $u$ trơn trên $D$.

*Điểm 0.* Theo @cor:hart-polydisc, tồn tại $v \in C^\infty(\mathbb{C})$ sao cho $\bar\partial v = f$. Hàm $h = u - v$ chỉnh hình trên $D$. Với $\lvert z \rvert < 1$, ta có $\lvert u \rvert^2 \le e \, \lvert u \rvert^2 e^{-\varphi}$, nên $h \in L^2(\Delta)$. Với $0 < \lvert z \rvert < \frac12$, đĩa bán kính $\lvert z \rvert$ quanh $z$ là tập con của $D$, và theo @eq:hsev-l2-mean ta có
$$ \pi \lvert z \rvert^2 \, \lvert h(z) \rvert^2 \le \int_{\lvert \zeta \rvert < 2 \lvert z \rvert} \lvert h \rvert^2 \, d\lambda \to 0 \qquad (z \to 0) . $$
Vậy $z \, h(z) \to 0$, và @thm:laur-riemann-removable thác triển $h$ đến điểm 0. Do đó $u = v + h$ trơn trên $\mathbb{C}$ và $\bar\partial u = f$. Ở gần 0, ta có $e^{-\varphi} \ge e^{-1} \lvert z \rvert^{-2}$, là hàm không khả tích trên bất kỳ lân cận nào của 0. Theo @lem:dbar-vanish, $u(0) = 0$.
:::

::: solution exr:dbar-poincare
Cho $\Omega \subseteq B(a, R)$ và $\varphi = - t \lvert z - a \rvert^2$ với $t > 0$. Theo @eq:dbar-parts và @eq:dbar-commutator-n, như trong chứng minh của @lem:dbar-identity-one, ta có
$$ \lVert \delta_j \alpha \rVert_\varphi^2 = \lVert \bar\partial_j \alpha \rVert_\varphi^2 + \int_\Omega \varphi_{j \bar j} \, \lvert \alpha \rvert^2 e^{-\varphi} \, d\lambda = \lVert \bar\partial_j \alpha \rVert_\varphi^2 - t \, \lVert \alpha \rVert_\varphi^2 . $$
Vế trái $\ge 0$. Ta lấy tổng theo $j$ và được $n t \, \lVert \alpha \rVert_\varphi^2 \le \lVert \bar\partial \alpha \rVert_\varphi^2$. Trên $\Omega$ ta có $1 \le e^{-\varphi} \le e^{t R^2}$, nên
$$ \int_\Omega \lvert \alpha \rvert^2 \, d\lambda \le \frac{e^{t R^2}}{n t} \int_\Omega \lvert \bar\partial \alpha \rvert^2 \, d\lambda . $$
Với $t = 1/R^2$, thừa số bằng $e R^2 / n$, và đây là giá trị nhỏ nhất của thừa số này.
:::

::: solution exr:dbar-strip
Đặt $z = x + i y$ và $\varphi = 2 t y^2$ với $t > 0$. Khi đó $\varphi_{z \bar z} = \frac14 \cdot 4 t = t$, và $e^{-2t} \le e^{-\varphi} \le 1$ trên dải. Theo @thm:dbar-one-variable,
$$ \int_D \lvert u \rvert^2 \, d\lambda \le e^{2t} \int_D \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac{e^{2t}}{t} \int_D \lvert f \rvert^2 \, d\lambda . $$
Hàm $e^{2t} / t$ có giá trị nhỏ nhất $2 e$ tại $t = \frac12$.

Đối với hình chữ nhật, $\lvert z \rvert^2 < M = L^2 + 1$. Trọng $t \lvert z \rvert^2$ cho ta thừa số $e^{tM} / t$, với giá trị nhỏ nhất $e (L^2 + 1)$ tại $t = 1 / M$. Thừa số này tăng theo chiều dài. Trọng $2 t y^2$ chỉ lớn theo hướng mà dải bị chặn.
:::

::: solution exr:dbar-ball
Mọi nghiệm đều có dạng $\bar z_1 + h$ với $h \in \mathcal{O}(B_n)$, theo @lem:dbar-weyl. Cho $h \in \mathcal{O}(B_n) \cap L^2(B_n)$. Hàm $z_1 h$ chỉnh hình và khả tích, và bằng 0 tại 0. Theo @eq:hsev-mean, $\int_{B_n} z_1 h \, d\lambda = 0$. Vậy $\bar z_1$ trực giao với $h$, và $\bar z_1$ là nghiệm có chuẩn nhỏ nhất. Theo tính đối xứng và với $\lambda(B_n) = \frac{\pi^n}{n!}$, từ đó $\lambda(\{ \lvert z \rvert < r \}) = \frac{\pi^n}{n!} r^{2n}$, ta có
$$ \int_{B_n} \lvert z_1 \rvert^2 \, d\lambda = \frac1n \int_{B_n} \lvert z \rvert^2 \, d\lambda = \frac1n \cdot \frac{\pi^n}{n!} \int_0^1 r^2 \cdot 2n \, r^{2n - 1} \, dr = \frac{\pi^n}{n!} \cdot \frac{2}{2n + 2} = \frac{\pi^n}{(n+1)!} . $$
Với $n = 1$, số này là $\frac{\pi}{2}$.
:::

::: solution exr:dbar-compute
1. Đạo hàm của $(e^t - 1)/t^2$ bằng 0 khi và chỉ khi $t e^t = 2 (e^t - 1)$. Hàm $t e^t - 2 (e^t - 1)$ bằng 0 tại 0. Đạo hàm $(t - 1) e^t$ của hàm này âm với $t < 1$ và dương với $t > 1$. Vậy có đúng một không điểm với $t > 0$, và không điểm đó lớn hơn 1. Phương pháp chia đôi cho ta $t = 1.594$ và cận $4.851$. Với $f$ tổng quát, trọng $t \lvert z \rvert^2$ cho ta $\int_\Delta \lvert u \rvert^2 \le \frac{e^t}{t} \int_\Delta \lvert f \rvert^2$, và thừa số nhỏ nhất là $e = 2.718$, đạt tại $t = 1$.
2. Hàm $u = \sum_j \frac{a_j}{j+1} \bar z \lvert z \rvert^{2j}$ là một nghiệm. Với $h \in \mathcal{O}(\Delta)$, trung bình của $\bar h u$ trên mỗi đường tròn bằng 0. Vậy $u$ là nghiệm có chuẩn nhỏ nhất, và
$$ \int_\Delta \lvert u \rvert^2 \, d\lambda = \pi \sum_{j,k=0}^m \frac{a_j \bar a_k}{(j+1)(k+1)(j+k+2)} , \qquad \int_\Delta \lvert f \rvert^2 \, d\lambda = \pi \sum_{j,k=0}^m \frac{a_j \bar a_k}{j + k + 1} . $$
Thương lớn nhất là trị riêng lớn nhất của $B^{-1} A$, trong đó $A$ và $B$ là các ma trận của hai tổng. Chương trình tìm trị riêng này bằng phép lặp lũy thừa.

```go file=examples/N15/dbar/dbar.go region=bound
// Bound is the right side of the estimate for f = 1 on the disc.
func Bound(t float64) float64 { return math.Pi * math.Expm1(t) / (t * t) }

// BestT finds the zero of the derivative of Bound: t e^t = 2 (e^t - 1).
func BestT() float64 {
    lo, hi := 1.0, 2.0
    for range 60 {
        t := (lo + hi) / 2
        if t*math.Exp(t) < 2*math.Expm1(t) {
            lo = t
        } else {
            hi = t
        }
    }
    return lo
}

// Quotient returns the largest value of ∫|u|² / ∫|f|² on the disc for the
// least solutions u and f = Σ a_j |z|^(2j) with j <= m.
func Quotient(m int) float64 {
    x := make([]float64, m+1)
    x[0] = 1
    q := 0.0
    for range 200 { // power iteration for B⁻¹A
        y := make([]float64, m+1)
        rows := make([][]float64, m+1)
        for j := range rows {
            rows[j] = make([]float64, m+1)
            for k := range x {
                y[j] += x[k] / float64((j+k+2)*(j+1)*(k+1))
                rows[j][k] = 1 / float64(j+k+1)
            }
        }
        x = solve(rows, y)
        q = 0
        for _, v := range x {
            q = max(q, math.Abs(v))
        }
        for j := range x {
            x[j] /= q
        }
    }
    return q
}
```

Chương trình cho ta $0.5$, $0.68958$, $0.69166$, $0.69166$, $0.69166$ với $m = 0, \ldots, 4$. Với $f = 1$, cận của phần 1 là $4.851 / \pi = 1.544$ thay cho $0.5$. Với mọi $f$, các trọng $t \lvert z \rvert^2$ cho ta thừa số $e = 2.718$, lớn gấp khoảng $3.9$ lần thương lớn nhất ở đây.

Cùng gói đó tìm nghiệm có chuẩn nhỏ nhất cho mỗi đa thức $f$ theo $z$ và $\bar z$, với phân số chính xác. Các lũy thừa của $z$ trực giao với nhau trên đĩa và trên mặt phẳng có trọng $e^{-\lvert z \rvert^2}$, nên phép chiếu là một tổng.

```go file=examples/N15/dbar/dbar.go region=least
// Poly is a polynomial in z and z̄: the key {a, b} stands for z^a z̄^b.
type Poly map[[2]int]*big.Rat

func (p Poly) add(a, b int, c *big.Rat) {
    k := [2]int{a, b}
    if p[k] == nil {
        p[k] = new(big.Rat)
    }
    if p[k].Add(p[k], c); p[k].Sign() == 0 {
        delete(p, k)
    }
}

// Moment gives the integral of |z|^(2k) divided by π.
type Moment func(k int) *big.Rat

// Disc is the moment for the unit disc, Plane for the weight exp(-|z|²).
func Disc(k int) *big.Rat { return big.NewRat(1, int64(k)+1) }

func Plane(k int) *big.Rat {
    return new(big.Rat).SetInt(new(big.Int).MulRange(1, int64(k)))
}

// Least returns the solution of du/dz̄ = f that is orthogonal to all powers
// of z. The powers of z are orthogonal to each other.
func Least(f Poly, mu Moment) Poly {
    u := Poly{}
    for k, c := range f {
        a, b := k[0], k[1]+1
        c = new(big.Rat).Mul(c, big.NewRat(1, int64(b)))
        u.add(a, b, c)
        if m := a - b; m >= 0 { // subtract the projection to z^m
            q := new(big.Rat).Quo(mu(a), mu(m))
            u.add(m, 0, q.Neg(q.Mul(q, c)))
        }
    }
    return u
}

// Norm2 returns the integral of |p|² divided by π.
func Norm2(p Poly, mu Moment) *big.Rat {
    s := new(big.Rat)
    for k, c := range p {
        for l, d := range p {
            if k[0]+l[1] == k[1]+l[0] {
                t := new(big.Rat).Mul(c, d)
                s.Add(s, t.Mul(t, mu(k[0]+l[1])))
            }
        }
    }
    return s
}
```

Các phép kiểm thử của gói cho ta các giá trị $\pi, \pi$ với $f = 1$ trên mặt phẳng, $\frac{\pi}{2}, \pi$ với $f = \bar z$ trên mặt phẳng, và $\frac{\pi}{2}, \pi$ với $f = 1$ trên đĩa.
:::

::: solution exr:dbar-bounded
Cho $a \in \Omega$ và $\varphi = \lvert z - a \rvert^2 / R^2$. Khi đó $\varphi - \lvert z \rvert^2 / R^2$ là phần thực của một đa thức bậc 1, nên là hàm đa điều hòa dưới. Theo @thm:dbar-higher với $c = 1 / R^2$, tồn tại một nghiệm thỏa mãn
$$ \int_\Omega \lvert u \rvert^2 e^{-\varphi} \, d\lambda \le \frac{R^2}{q} \int_\Omega \lvert f \rvert^2 e^{-\varphi} \, d\lambda . $$
Trên $\Omega$ ta có $\lvert z - a \rvert \le R$, nên $e^{-1} \le e^{-\varphi} \le 1$. Do đó $\int_\Omega \lvert u \rvert^2 d\lambda \le e \int_\Omega \lvert u \rvert^2 e^{-\varphi} d\lambda \le \frac{e R^2}{q} \int_\Omega \lvert f \rvert^2 d\lambda$.
:::

::: solution exr:dbar-exact-q
1. Các hệ số của $f$ là hằng số, nên công thức cho ta $(T^* f)_K = - \sum_j \delta_j f_{jK} = \sum_j \bar z_j f_{jK}$. Tổng này chỉ khác 0 khi $K = \{1, \ldots, q\} \setminus \{ i \}$ và $j = i$, và khi đó $f_{iK} = (-1)^{i-1}$. Vậy $T^* f = \sum_i (-1)^{i-1} \bar z_i \, d\bar z_K = q u$.
2. Cho $\eta \in C^\infty_c(\mathbb{C}^n)$ là một hàm thực có giá trị trong $[0, 1]$ và $\eta = 1$ ở gần 0, và đặt $\eta_\nu(z) = \eta(z / \nu)$. Dạng $\eta_\nu f$ trơn và có giá compact, nên thuộc $\operatorname{dom} T^*$, và
$$ (\eta_\nu f, f)_\varphi = (\eta_\nu f, \bar\partial v)_\varphi = (T^*(\eta_\nu f), v)_\varphi . $$
Các hệ số của $T^*(\eta_\nu f)$ là $\eta_\nu (T^* f)_K - \sum_j (\partial_j \eta_\nu) f_{jK}$. Vì $\lvert \partial_j \eta_\nu \rvert \le C / \nu$, các dạng này hội tụ đến $T^* f = q u$ trong $L^2_{(0,q-1)}(\mathbb{C}^n, \varphi)$. Khi $\nu \to \infty$, ta được $(f, f)_\varphi = (q u, v)_\varphi$.
3. Ta có $(f, f)_\varphi = \int e^{-\lvert z \rvert^2} d\lambda = \pi^n$ và $\lVert u \rVert_\varphi^2 = \frac{\pi^n}{q}$ theo @ex:dbar-sharp-q. Theo bất đẳng thức Cauchy-Schwarz,
$$ \pi^n = q \, (u, v)_\varphi \le q \, \Big( \frac{\pi^n}{q} \Big)^{1/2} \lVert v \rVert_\varphi , \qquad \text{nên} \quad \lVert v \rVert_\varphi^2 \ge \frac{\pi^n}{q} . $$
Khi dấu bằng xảy ra, $v = s u$ với một số $s$, và $\bar\partial v = f = \bar\partial u$ cho ta $s = 1$. Vậy $u$ là nghiệm có chuẩn nhỏ nhất, và trong @eq:dbar-higher không thể có hằng số nào nhỏ hơn $\frac{1}{qc}$.
:::

::: solution exr:dbar-entire-value
Giả sử $e^{-\varphi}$ khả tích trên $B(a, r)$ với $r \le 1$. Nói riêng, $\varphi$ không bằng $- \infty$ ở khắp nơi. Cho $\chi \in C^\infty_c(B(a, r))$ thỏa mãn $0 \le \chi \le 1$ và $\chi = 1$ trên $B(a, \frac r2)$. Ta giải $\bar\partial u = f$ cho $f = \bar\partial \chi$ với trọng
$$ \Phi = \varphi + 2n \log \lvert z - a \rvert . $$
Trọng này đa điều hòa dưới theo @ex:plsh-standard. Dạng $f$ bằng 0 khi $\lvert z - a \rvert < \frac r2$ và ở ngoài $B(a, r)$. Giữa hai miền đó, $\lvert z - a \rvert^{-2n} \le (2/r)^{2n}$. Vậy $\int \lvert f \rvert^2 e^{-\Phi} d\lambda \le C \int_{B(a, r)} e^{-\varphi} d\lambda < \infty$. Phần 3 của @thm:dbar-smooth cho ta một hàm trơn $u$ thỏa mãn
$$ \int_{\mathbb{C}^n} \lvert u \rvert^2 e^{-\varphi} \, \lvert z - a \rvert^{-2n} \, (1 + \lvert z \rvert^2)^{-2} \, d\lambda < \infty . $$
Ở gần $a$, hàm $\varphi$ bị chặn trên, nên ở đó $e^{-\Phi} \ge c \, \lvert z - a \rvert^{-2n}$ với $c > 0$. Thừa số $(1 + \lvert z \rvert^2)^{-2}$ có một cận dưới dương ở gần $a$. Theo @lem:dbar-vanish, $u(a) = 0$.

Đặt $F = \chi - u$. Khi đó $\bar\partial F = 0$, nên $F$ là hàm nguyên, và $F(a) = 1$. Tồn tại $C'$ sao cho $\lvert z - a \rvert^{2n} \le C' (1 + \lvert z \rvert^2)^n$ với mọi $z$. Vậy
$$ \int_{\mathbb{C}^n} \lvert u \rvert^2 e^{-\varphi} \, (1 + \lvert z \rvert^2)^{-n-2} \, d\lambda \le C' \int_{\mathbb{C}^n} \lvert u \rvert^2 e^{-\varphi} \, \lvert z - a \rvert^{-2n} \, (1 + \lvert z \rvert^2)^{-2} \, d\lambda < \infty . $$
Tích phân của $\lvert \chi \rvert^2 e^{-\varphi}$ hữu hạn theo cách chọn $r$. Vì $\lvert F \rvert^2 \le 2 \lvert \chi \rvert^2 + 2 \lvert u \rvert^2$, ta suy ra khẳng định.
:::

::: solution exr:dbar-donnelly-fefferman
Ta viết $\lVert g \rVert_*^2 = \int_\Omega \lvert g \rvert_\psi^2 e^{-\varphi} d\lambda$ với các dạng $g$ kiểu $(0, 1)$. Tại mỗi điểm, $\lvert \cdot \rvert_\psi$ là chuẩn của một tích trong, nên $\lVert \cdot \rVert_*$ thỏa mãn bất đẳng thức tam giác. Đặt $\lVert u \rVert^2 = \int_\Omega \lvert u \rvert^2 e^{-\varphi} d\lambda$ đối với các hàm.

1. Ta có $\bar\partial \psi = \frac{z}{1 - \lvert z \rvert^2} d\bar z$ và $\psi_{z \bar z} = \frac{1}{(1 - \lvert z \rvert^2)^2}$. Vậy $\lvert \bar\partial \psi \rvert_\psi^2 = \lvert z \rvert^2 < 1$. Với $\varphi = 0$, định lý cho ta một nghiệm trên đĩa thỏa mãn
$$ \int_\Delta \lvert u \rvert^2 \, d\lambda \le 4 \int_\Delta \lvert f \rvert^2 (1 - \lvert z \rvert^2)^2 \, d\lambda . $$
Ở đây $f$ có thể tăng ở gần đường tròn, và không nhất thiết thuộc $L^2(\Delta)$.
2. Vì $\psi$ bị chặn, các không gian $L^2(\Omega, \varphi + s\psi)$ với mọi số thực $s$ gồm cùng các hàm. Dạng Levi của $\varphi + t\psi$ không nhỏ hơn $t L_\psi$, nên $\lvert f \rvert_{\varphi + t\psi}^2 \le \frac1t \lvert f \rvert_\psi^2$ theo cách mô tả thứ hai trong @lem:dbar-levi-norm. Theo @thm:dbar-hormander, tồn tại một nghiệm trong không gian này, và do đó tồn tại nghiệm có chuẩn nhỏ nhất $u$. Quy tắc đạo hàm của tích cho ta $\bar\partial v = e^{t\psi} (f + t u \, \bar\partial \psi)$ với $v = u e^{t\psi}$. Với mỗi $h \in \mathcal{O}(\Omega)$ trong không gian, ta có
$$ \int_\Omega \bar h \, v \, e^{-\varphi - 2t\psi} \, d\lambda = \int_\Omega \bar h \, u \, e^{-\varphi - t\psi} \, d\lambda = 0 . $$
Vậy $v$ là nghiệm có chuẩn nhỏ nhất đối với trọng $\varphi + 2t\psi$.
3. Dạng Levi của $\varphi + 2t\psi$ không nhỏ hơn $2t L_\psi$. Nghiệm có chuẩn nhỏ nhất thỏa mãn cận của @thm:dbar-hormander, nên
$$ \lVert u \rVert^2 = \int_\Omega \lvert v \rvert^2 e^{-\varphi - 2t\psi} \, d\lambda \le \frac{1}{2t} \int_\Omega \lvert f + t u \, \bar\partial \psi \rvert_\psi^2 \, e^{-\varphi} \, d\lambda \le \frac{1}{2t} \big( \lVert f \rVert_* + t \lVert u \rVert \big)^2 , $$
vì $\lvert \bar\partial \psi \rvert_\psi \le 1$. Tất cả các số này đều hữu hạn. Ta lấy căn bậc hai rồi rút ra $\lVert u \rVert$:
$$ \big( \sqrt{2t} - t \big) \, \lVert u \rVert \le \lVert f \rVert_* . $$
Với $0 < t < 2$, thừa số này dương. Giá trị lớn nhất của thừa số là $\frac12$, đạt tại $t = \frac12$. Vậy $\lVert u \rVert^2 \le 4 \lVert f \rVert_*^2$.
4. Gọi $p$ là hàm trong @thm:plsh-exhaustion và đặt $\Omega_m = \{ p < m \}$. Các tập này giả lồi theo phần 5 của @prop:plsh-operations, và $\psi$ bị chặn trên mỗi tập đó. Theo phần 3, tồn tại các nghiệm $u_m$ trên $\Omega_m$ thỏa mãn $\int_{\Omega_m} \lvert u_m \rvert^2 e^{-\varphi} d\lambda \le 4 \lVert f \rVert_*^2$. Như trong Bước 4 của chứng minh @thm:dbar-hormander, một dãy con hội tụ yếu trong $L^2(\Omega_b, \varphi)$ với mọi $b$. Giới hạn là một nghiệm với cùng cận đó.
:::

::: solution exr:dbar-lean
Định lý thứ nhất là phần đầu của chứng minh @lem:dbar-functional. Trong định lý thứ hai, `s` là một ánh xạ tuyến tính chọn cho mỗi `y` thuộc ảnh của $T^*$ một vectơ thỏa mãn $T^* s(y) = y$.

```lean
import Mathlib.Analysis.InnerProductSpace.Adjoint
import Mathlib.Analysis.InnerProductSpace.Projection.Basic
import Mathlib.Analysis.Normed.Module.HahnBanach

open ContinuousLinearMap InnerProductSpace

variable {H₁ H₂ H₃ : Type*}
  [NormedAddCommGroup H₁] [InnerProductSpace ℂ H₁] [CompleteSpace H₁]
  [NormedAddCommGroup H₂] [InnerProductSpace ℂ H₂] [CompleteSpace H₂]
  [NormedAddCommGroup H₃] [InnerProductSpace ℂ H₃]

theorem bound_all (T : H₁ →L[ℂ] H₂) (S : H₂ →L[ℂ] H₃) (hST : ∀ u, S (T u) = 0)
    {g : H₂} (hg : S g = 0) {C : ℝ}
    (h : ∀ f, S f = 0 → ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖) (f : H₂) :
    ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖ := by
  have : CompleteSpace (LinearMap.ker S.toLinearMap) := S.isClosed_ker.completeSpace_coe
  obtain ⟨f₁, h₁, f₂, h₂, rfl⟩ :=
    (LinearMap.ker S.toLinearMap).exists_add_mem_mem_orthogonal f
  have hT : adjoint T f₂ = 0 := by
    refine ext_inner_right ℂ fun u => ?_
    rw [adjoint_inner_left, inner_zero_left]
    exact (Submodule.mem_orthogonal' _ _).1 h₂ (T u) (hST u)
  have hf : inner ℂ g f₂ = 0 := (Submodule.mem_orthogonal _ _).1 h₂ g hg
  rw [inner_add_right, hf, add_zero, map_add, hT, add_zero]
  exact h f₁ h₁

theorem exists_solution (T : H₁ →L[ℂ] H₂) (S : H₂ →L[ℂ] H₃) (hST : ∀ u, S (T u) = 0)
    {g : H₂} (hg : S g = 0) {C : ℝ} (hC : 0 ≤ C)
    (h : ∀ f, S f = 0 → ‖inner ℂ g f‖ ≤ C * ‖adjoint T f‖) :
    ∃ u, T u = g ∧ ‖u‖ ≤ C := by
  have hb := bound_all T S hST hg h
  let A : H₂ →ₗ[ℂ] H₁ := (adjoint T).toLinearMap
  obtain ⟨s, hs⟩ := A.rangeRestrict.exists_rightInverse_of_surjective A.range_rangeRestrict
  have hs' : ∀ y, adjoint T (s y) = y := fun y =>
    congrArg Subtype.val (LinearMap.congr_fun hs y)
  let ℓ : LinearMap.range A →L[ℂ] ℂ :=
    ((innerSL ℂ g).toLinearMap ∘ₗ s).mkContinuous C fun y => by
      have := hb (s y)
      rw [hs'] at this
      exact this
  obtain ⟨L, hL, hn⟩ := exists_extension_norm_eq (LinearMap.range A) ℓ
  refine ⟨(toDual ℂ H₁).symm L, ?_, ?_⟩
  · refine ext_inner_right ℂ fun f => ?_
    rw [← adjoint_inner_right, toDual_symm_apply]
    have h1 : L (adjoint T f) = inner ℂ g (s ⟨adjoint T f, f, rfl⟩) := hL ⟨adjoint T f, f, rfl⟩
    have h2 := hb (s ⟨adjoint T f, f, rfl⟩ - f)
    rw [map_sub, hs', sub_self, norm_zero, mul_zero, inner_sub_right] at h2
    rw [h1]
    exact sub_eq_zero.1 (norm_le_zero_iff.1 h2)
  · rw [LinearIsometryEquiv.norm_map, hn]
    exact LinearMap.mkContinuous_norm_le _ hC _
```

Bước mở rộng phiếm hàm là định lý Hahn-Banach. Trong một không gian Hilbert, bao đóng của ảnh và phép chiếu trực giao cũng cho ta kết quả đó.
:::
