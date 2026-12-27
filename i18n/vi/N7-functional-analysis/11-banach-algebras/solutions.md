---
title: "Lời giải"
source: content/N7-functional-analysis/11-banach-algebras/solutions.md
source_hash: "b308c70c"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:gelf-examples
1. Ta có $\cos^2 t = \frac12 + \frac14 e^{2 i t} + \frac14 e^{-2 i t}$, nên $c_0 = \frac12$, $c_{\pm 2} = \frac14$, các hệ số khác bằng $0$, và chuẩn bằng $1$.
2. Lấy $f(t) = 1 - e^{i t} + e^{-i t} = 1 - 2 i \sin t$. Khi đó $\lVert f \rVert_W = 3$, và $|f(t)| = \sqrt{1 + 4 \sin^2 t} \le \sqrt5$, nên $\lVert f \rVert_\infty = \sqrt5 \approx 2.236$.
3. Giá trị trung bình là hệ số $c_0$ của $1/(2 + \cos t)$, tức là $\frac{1}{\sqrt3}$.
:::

::: answer chk:gelf-algebras
1. Ta có $(1 - a)^{-1} - 1 = \sum_{n \ge 1} a^n$, và $\lVert \sum_{n \ge 1} a^n \rVert \le \sum_{n \ge 1} \lVert a \rVert^n = \lVert a \rVert / (1 - \lVert a \rVert)$.
2. Phần tử $z - f$ khả nghịch trong $C[-1, 2]$ đúng khi nó không có không điểm, nên $\sigma(f) = f([-1, 2]) = [0, 4]$ và $r(f) = 4$. Ngoài ra $\lVert f^n \rVert^{1/n} = (4^n)^{1/n} = 4$.
3. Ta có $N^2 = 0$. Với $z \ne 0$, $(z - N)^{-1} = (z + N) / z^2$, và $N$ không khả nghịch. Vậy $\sigma(N) = \{0\}$ và $r(N) = 0$, trong khi $\lVert N \rVert = 1$.
:::

::: answer chk:gelf-characters
1. Cho $\varphi$ là một đặc trưng. Khi đó $\varphi(1) = 1$, nên $\ker \varphi$ là một không gian con có đối chiều $1$ không chứa $1$. Bao đóng của nó là một không gian con chứa $\ker \varphi$. Bao đóng này không chứa $1$, vì mỗi $a$ với $\lVert 1 - a \rVert < 1$ đều khả nghịch, nên $\varphi(a) \ne 0$. Vậy bao đóng chính là $\ker \varphi$.
2. Đó là iđêan $\{ f : f(\frac12) = 0 \}$, hạt nhân của $\delta_{1/2}$.
3. Không. Nó là một iđêan thực sự, và nó nằm trong iđêan $\{ f : f(0) = 0 \}$. Nó nhỏ hơn, vì $f(s) = s$ thuộc iđêan thứ hai mà không thuộc iđêan thứ nhất.
:::

::: answer chk:gelf-transform
1. Ta có $\hat{x}(e^{i t}) = e^{i t} + e^{-i t} = 2 \cos t$, nên $\sigma(x) = [-2, 2]$.
2. Không. Biến đổi $1 + w + w^2$ triệt tiêu tại $w = e^{2 \pi i / 3} \in \mathbb{T}$.
3. Theo @prop:gelf-disc và phần 3 của @thm:gelf-transform, $r(x) = \max_{|w| \le 1} |\sum_n x_n w^n| \ge \sum_n x_n = \lVert x \rVert_1$, với $w = 1$. Ngoài ra $r(x) \le \lVert x \rVert_1$.
:::

::: answer chk:gelf-c-star
1. Ta có $\lVert u \rVert^2 = \lVert u^* u \rVert = \lVert 1 \rVert = 1$, và theo cùng cách đó $\lVert u^* \rVert = 1$. Cho $z \in \sigma(u)$. Khi đó $|z| \le 1$, và $z \ne 0$ vì $u$ khả nghịch. Từ $z^{-1} - u^{-1} = z^{-1} u^{-1} (u - z)$ suy ra $z^{-1} \in \sigma(u^{-1})$, nên $|z^{-1}| \le \lVert u^* \rVert = 1$. Do đó $|z| = 1$.
2. Ta có $\lVert a \rVert^2 = \lVert a^* a \rVert \le \lVert a^* \rVert \lVert a \rVert$, nên $\lVert a \rVert \le \lVert a^* \rVert$. Áp dụng điều này cho $a^*$, với $(a^*)^* = a$.
3. Ta có $h^2 = I$, và $h$ có các trị riêng $1$ và $-1$, nên $\sigma(h) = \{1, -1\}$ và $r(h) = 1$. Vì $h$ hoán vị các tọa độ, $\lVert h \rVert = 1 = r(h)$.
:::

::: answer chk:gelf-functional-calculus
1. Ta có $f(T) = \frac16 P_1 + P_2 = \frac{1}{30} \begin{pmatrix} 10 & -10 \\ -10 & 25 \end{pmatrix}$, với các hàng $(\frac13, -\frac13)$ và $(-\frac13, \frac56)$. Vì $\det T = 6$, ta có $T^{-1} = \frac16 \begin{pmatrix} 2 & -2 \\ -2 & 5 \end{pmatrix}$, cùng một ma trận.
2. Trên $\sigma(T) \subseteq \mathbb{R}$, ta có $\overline{u} = u$. Vậy $T^* = \overline{u}(T) = u(T) = T$.
3. Đánh chỉ số $\ell^2$ từ 1 như trong Chương 3. Khi đó $(S^*)^* S^* = S S^* = P$, phép chiếu trực giao lên $\{ x : x_1 = 0 \}$ (@prop:bop-shift-isometry). Toán tử $P$ dương với $P^2 = P$, nên $|S^*| = P$. Ảnh của $P$ đóng, trên đó $U (P x) = S^* x$, và $U e_1 = 0$. Vì $S^* e_1 = 0$, ta có $U = S^*$, một toán tử không unita.
:::

::: answer chk:gelf-applications
1. Ta có $\sigma(T_g) = g([0, 1]) = [0, \frac14]$.
2. Ta có $M_g^* M_g = M_{|g|^2} = I$ và $M_g M_g^* = I$, nên $M_g$ là unita. Theo @cor:gelf-multiplication, $\sigma(M_g) = \{ e^{i \theta} : 0 \le \theta \le \pi \}$, nửa trên của đường tròn.
3. Giá trị $(f * f)(x)$ là độ dài của $[0, 1] \cap [x - 1, x]$: nó bằng $x$ trên $[0, 1]$, bằng $2 - x$ trên $[1, 2]$ và bằng $0$ ở những chỗ khác. Ngoài ra $\varphi_\xi(f) = (1 - e^{-i \xi}) / (i \xi)$. Tích phân từng phần cho $\varphi_\xi(f * f) = (2 e^{-i \xi} - 1 - e^{-2 i \xi}) / \xi^2 = - (1 - e^{-i \xi})^2 / \xi^2$, tức là $\varphi_\xi(f)^2$.
:::

## Bài tập

::: solution exr:gelf-inverse-l1
1. Ta có $\lVert \frac12 e_1 \rVert_1 = \frac12 < 1$ và $e_1^n = e_n$. Theo @prop:gelf-units-open, nghịch đảo là $\sum_{n \ge 0} 2^{-n} e_n$. Thật vậy, $(e_0 - \frac12 e_1) * \sum_n 2^{-n} e_n = \sum_n 2^{-n} e_n - \sum_n 2^{-n-1} e_{n+1} = e_0$.
2. Trong $\ell^1(\mathbb{Z})$, ta có $e_1 - \frac12 e_0 = e_1 * (e_0 - \frac12 e_{-1})$. Ở đây $e_1$ có nghịch đảo $e_{-1}$, và $e_0 - \frac12 e_{-1}$ có nghịch đảo $\sum_{n \ge 0} 2^{-n} e_{-n}$ như trong phần 1. Vậy nghịch đảo là $\sum_{n \ge 0} 2^{-n} e_{-n-1}$. Trong $\ell^1(\mathbb{N})$, đặc trưng $\varphi_{1/2}$ của @prop:gelf-disc cho $\varphi_{1/2}(e_1 - \frac12 e_0) = 0$. Một phần tử khả nghịch $a$ có $\varphi(a) \varphi(a^{-1}) = 1$ với mỗi đặc trưng, nên $e_1 - \frac12 e_0$ không khả nghịch ở đó.
:::

::: solution exr:gelf-c2
1. Đặt $\epsilon_1 = (1, 0)$ và $\epsilon_2 = (0, 1)$. Với một đặc trưng $\varphi$, ta có $\varphi(\epsilon_j)^2 = \varphi(\epsilon_j)$, $\varphi(\epsilon_1) \varphi(\epsilon_2) = \varphi(0) = 0$, và $\varphi(\epsilon_1) + \varphi(\epsilon_2) = \varphi(1) = 1$. Vậy một trong hai giá trị bằng $1$ và giá trị kia bằng $0$, và $\varphi(a) = a_1$ hoặc $\varphi(a) = a_2$. Cả hai ánh xạ đều là đặc trưng, nên $\Delta(\mathbb{C}^2)$ có hai điểm, và $\sigma(a) = \{a_1, a_2\}$ theo phần 2 của @thm:gelf-transform.
2. Cho $E_{j k}$ là các ma trận sơ cấp, và cho $\varphi$ là một đặc trưng. Vì $E_{1 2}^2 = 0$, ta có $\varphi(E_{1 2}) = 0$, và theo cùng cách đó $\varphi(E_{2 1}) = 0$. Khi đó $\varphi(E_{1 1}) = \varphi(E_{1 2}) \varphi(E_{2 1}) = 0$, $\varphi(E_{2 2}) = \varphi(E_{2 1}) \varphi(E_{1 2}) = 0$, và $\varphi(I) = \varphi(E_{1 1} + E_{2 2}) = 0$. Nhưng $\varphi(I) = 1$ với một đặc trưng.
:::

::: solution exr:gelf-c-star-ck
1. Ánh xạ $f \mapsto \overline{f}$ liên hợp tuyến tính, $\overline{\overline{f}} = f$ và $\overline{f g} = \overline{g} \, \overline{f}$. Ngoài ra $\lVert \overline{f} f \rVert_\infty = \max |f|^2 = \lVert f \rVert_\infty^2$.
2. Ánh xạ này liên hợp tuyến tính, và $(x^*)^* = x$. Với tích, $((x * y)^*)_n = \sum_k \overline{x_k} \, \overline{y_{-n-k}} = \sum_k (x^*)_{-k} (y^*)_{n+k} = (y^* * x^*)_n$. Chuẩn được bảo toàn, vì $x^*$ có cùng các môđun như $x$. Với $x = e_0 + e_1 - e_2$, ta có $x^* = e_0 + e_{-1} - e_{-2}$. Tích của $1 + w - w^2$ và $1 + w^{-1} - w^{-2}$ là $3 - w^2 - w^{-2}$, nên $x^* x = 3 e_0 - e_2 - e_{-2}$. Khi đó $\lVert x^* x \rVert_1 = 5$ và $\lVert x \rVert_1^2 = 9$. Vậy $\ell^1(\mathbb{Z})$ với phép đối hợp này không là một C*-đại số.
:::

::: solution exr:gelf-weighted
1. Ánh xạ $x \mapsto (2^{|n|} x_n)$ là một phép đẳng cự từ $\ell^1_\omega(\mathbb{Z})$ lên $\ell^1(\mathbb{Z})$, nên không gian này đầy đủ. Vì $2^{|n|} \le 2^{|k|} \, 2^{|n - k|}$, phép tính của Mục 11.1 cho $\lVert x * y \rVert_\omega \le \lVert x \rVert_\omega \lVert y \rVert_\omega$. Phần tử đơn vị là $e_0$, có chuẩn $1$.
2. Cho $\varphi$ là một đặc trưng và $w = \varphi(e_1)$. Khi đó $w \ne 0$, vì $e_1$ có nghịch đảo $e_{-1}$. Theo @lem:gelf-character-norm, $|w|^n = |\varphi(e_n)| \le \lVert e_n \rVert_\omega = 2^{|n|}$ với mỗi $n \in \mathbb{Z}$. Cho $n \to \infty$ ta được $|w| \le 2$, và cho $n \to -\infty$ ta được $|w| \ge \frac12$. Các dãy hữu hạn là trù mật và $\varphi$ liên tục, nên $\varphi(x) = \sum_n x_n w^n$. Ngược lại, với $\frac12 \le |w| \le 2$ ta có $|w^n| \le 2^{|n|}$, nên chuỗi hội tụ tuyệt đối, và nó có tính nhân nhờ cách nhóm số hạng của Mục 11.1. Theo phần 2 của @thm:gelf-transform, $\sigma(e_1) = \{ w : \frac12 \le |w| \le 2 \}$.
3. Biến đổi $2 - w$ triệt tiêu tại $w = 2$, nên $2 e_0 - e_1$ không khả nghịch trong $\ell^1_\omega(\mathbb{Z})$. Trên $\mathbb{T}$, $2 - w$ không có không điểm, nên nó khả nghịch trong $\ell^1(\mathbb{Z})$, với nghịch đảo $\sum_{n \ge 0} 2^{-n-1} e_n$. Nghịch đảo này có $\lVert \cdot \rVert_\omega = \sum_n \frac12 = \infty$.
:::

::: solution exr:gelf-bidisc
1. Chứng minh cho $\ell^1(\mathbb{N})$ vẫn đúng với các cặp chỉ số: các tổng kép hội tụ tuyệt đối và có thể nhóm lại. Phần tử đơn vị là $e_{0 0}$.
2. Cho $\varphi$ là một đặc trưng, $w_1 = \varphi(e_{1 0})$ và $w_2 = \varphi(e_{0 1})$. Vì $e_{1 0}^n = e_{n 0}$ có chuẩn $1$, ta có $|w_1|^n \le 1$ và $|w_1| \le 1$, và theo cùng cách đó $|w_2| \le 1$. Vì $e_{j k} = e_{1 0}^j e_{0 1}^k$, ta có $\varphi(e_{j k}) = w_1^j w_2^k$, và tính liên tục cho công thức. Ngược lại, mỗi điểm của song đĩa đóng cho một đặc trưng, nhờ hội tụ tuyệt đối và việc nhóm lại. Ánh xạ từ song đĩa vào $\Delta$ là đơn ánh, vì $\varphi(e_{1 0})$ và $\varphi(e_{0 1})$ khôi phục lại điểm đó. Nó liên tục đối với tôpô yếu-sao, vì mỗi $\varphi(x)$ là một giới hạn đều của các đa thức theo $w_1$ và $w_2$. Theo @thm:tcpt-homeomorphism, nó là một phép đồng phôi.
3. Không. Biến đổi của nó, $1 - \frac12 w_1 - \frac12 w_2$, triệt tiêu tại $(1, 1)$.
:::

::: solution exr:gelf-cos-squared
1. Hàm $(2 + \cos t)^2$ thuộc $W$ và không có không điểm, nên $f \in W$ theo @thm:gelf-wiener. Ngoài ra $f$ là tích của $1/(2 + \cos t)$ với chính nó, một hàm thuộc $W$ theo @eq:gelf-two-plus-cos, và $W$ đóng với phép nhân theo @eq:gelf-product.
2. Theo @eq:gelf-product, $c_n = \frac13 \sum_k (-r)^{|k| + |n - k|}$. Cho $n \ge 0$. Với $0 \le k \le n$, số mũ là $n$, và có $n + 1$ giá trị $k$ như vậy. Với $k = -j$ và $k = n + j$, $j \ge 1$, số mũ là $n + 2 j$. Vậy
$$ c_n = \frac13 (-r)^n \Big( n + 1 + \frac{2 r^2}{1 - r^2} \Big) = \frac13 (-r)^n \Big( n + \frac{1 + r^2}{1 - r^2} \Big) . $$
Ở đây $1 + r^2 = 8 - 4 \sqrt3 = 4 r$ và $1 - r^2 = 4 \sqrt3 - 6 = 2 \sqrt3 \, r$, nên phân số bằng $\frac{2}{\sqrt3}$. Điều này cho công thức với $n \ge 0$, và $c_{-n} = c_n$ vì $f$ chẵn. Về số, $c_0 = 0.384900$, $c_1 = -0.192450$ và $c_2 = 0.075499$.
3. Ta có $(-1)^n c_n = |c_n|$, nên $\lVert f \rVert_W = \sum_n (-1)^n c_n = f(\pi) = 1$.
:::

::: solution exr:gelf-not-dense
1. Chuỗi $\hat{x}(e^{i t}) = \sum_n x_n e^{i n t}$ hội tụ đều, và $\frac{1}{2 \pi} \int_0^{2 \pi} e^{i n t} \, dt = 0$ với $n \ge 1$. Vậy giá trị trung bình là $x_0 = \hat{x}(0)$.
2. Giả sử $\lVert \hat{x} - g \rVert_\infty < \frac12$. Vì $g(0) = 0$, ta có $|\hat{x}(0)| < \frac12$. Trên đường tròn $g = 1$, nên $\operatorname{Re} \hat{x}(e^{i t}) > \frac12$, và giá trị trung bình của phần 1 có phần thực $> \frac12$. Điều này mâu thuẫn với $|\hat{x}(0)| < \frac12$. Vậy $g \in C(\overline{\mathbb{D}})$ cách ảnh một khoảng ít nhất là $\frac12$.
:::

::: solution exr:gelf-c1
1. Ta có $(f g)' = f' g + f g'$, nên $\lVert f g \rVert \le \lVert f \rVert_\infty \lVert g \rVert_\infty + \lVert f' \rVert_\infty \lVert g \rVert_\infty + \lVert f \rVert_\infty \lVert g' \rVert_\infty \le \lVert f \rVert \lVert g \rVert$. Nếu $(f_n)$ là một dãy Cauchy, thì $f_n \to f$ và $f_n' \to h$ đều, và $f_n(x) = f_n(0) + \int_0^x f_n'$ cho $f(x) = f(0) + \int_0^x h$. Vậy $f \in A$, $f' = h$ và $f_n \to f$ trong $A$. Phần tử đơn vị là $1$, có chuẩn $1$.
2. Mỗi $\delta_s$ là một đặc trưng. Cho $\varphi$ là một đặc trưng và $s = \varphi(u)$. Với $z \notin [0, 1]$, $z - u$ có nghịch đảo $1/(z - x)$ trong $A$, nên $\varphi(u) \ne z$ và $s \in [0, 1]$. Khi đó $\varphi(p) = p(s)$ với mỗi đa thức $p$. Các đa thức trù mật trong $A$: cho $f$ và $\varepsilon > 0$, lấy một đa thức $q$ với $\lVert f' - q \rVert_\infty < \varepsilon$ (@thm:sw-stone-weierstrass), và $p(x) = f(0) + \int_0^x q$. Khi đó $\lVert f - p \rVert < 2 \varepsilon$. Vì $\varphi$ liên tục (@lem:gelf-character-norm), ta có $\varphi = \delta_s$.
3. Ta có $\hat{u} = u$ trên $[0, 1]$, nên $r(u) = \lVert \hat{u} \rVert_\infty = 1$, trong khi $\lVert u \rVert = 1 + 1 = 2$.
:::

::: solution exr:gelf-exponential
1. Ta có $\sum_n \lVert a^n \rVert / n! \le e^{\lVert a \rVert}$, nên chuỗi hội tụ tuyệt đối. Tích Cauchy của hai chuỗi hội tụ tuyệt đối và công thức nhị thức, đúng vì $a b = b a$, cho $e^a e^b = \sum_n \sum_k \frac{a^k b^{n-k}}{k! \, (n - k)!} = e^{a + b}$. Vậy $e^a e^{-a} = e^0 = 1$.
2. Với một đặc trưng $\varphi$, tính liên tục cho $\varphi(e^a) = \sum_n \varphi(a)^n / n! = e^{\varphi(a)}$. Theo phần 2 của @thm:gelf-transform, $\sigma(e^a) = \{ e^{\varphi(a)} : \varphi \in \Delta(A) \} = \{ e^z : z \in \sigma(a) \}$.
3. Phép đối hợp bảo toàn chuẩn (@chk:gelf-c-star), nên nó liên tục, và $(e^{i h})^* = \sum_n (-i h)^n / n! = e^{-i h}$. Đại số con đóng sinh bởi $1$ và $h$ là giao hoán, và phần 1 áp dụng trong đó cho $e^{i h} e^{-i h} = 1 = e^{-i h} e^{i h}$.
:::

::: solution exr:gelf-polar
1. Ma trận $T^* T$ là ma trận đường chéo với các phần tử $0$ và $1$, một phép chiếu, nên $|T| = T^* T$. Ảnh của nó được sinh bởi $e_2$, với $U e_2 = T e_2 = e_1$, và $U e_1 = 0$. Vậy $U = T$, và $T = T |T|$.
2. Ta có $M_g^* M_g = M_{|g|^2}$, và $M_{|g|}$ là dương với bình phương này, nên $|M_g| = M_{|g|}$ theo phần 1 của @prop:gelf-square-root. Đặt $Z = \{ g = 0 \}$, và đặt $v = g / |g|$ ngoài $Z$ và $v = 0$ trên $Z$. Khi đó $U = M_v$. Thật vậy, $M_v M_{|g|} = M_g$. Bao đóng của ảnh của $M_{|g|}$ là tập các $f$ với $f = 0$ trên $Z$: với một $f$ như vậy, $f_n = f \, \mathbf{1}_{\{|g| > 1/n\}} / |g|$ cho $M_{|g|} f_n \to f$. Trên tập đó $M_v$ bảo toàn chuẩn, và $M_v = 0$ trên phần bù trực giao của nó.
3. Cho $T$ chuẩn tắc. Khi đó $T^* T$ chuẩn tắc, và $|T| = f(T^* T)$ nằm trong $C^*(T)$, một đại số giao hoán. Vậy $|T|$ giao hoán với $T$ và với $|T|^{-1}$, và $|T| U = |T| T |T|^{-1} = T = U |T|$. Ngược lại, cho $U |T| = |T| U$, với $U$ unita theo phần 3 của @prop:gelf-square-root. Lấy liên hợp, ta được $|T| U^* = U^* |T|$. Khi đó $T T^* = U |T| \, |T| U^* = |T| U U^* |T| = |T|^2 = T^* T$.
:::

::: solution exr:gelf-real-mazur
1. Phép nhân có tính kết hợp, giao hoán và song tuyến tính phức, với $i (x + i y) = - y + i x$ và phần tử đơn vị $1 + i 0$. Đặt $\lVert x + i y \rVert_0 = \lVert x \rVert + \lVert y \rVert$. Khi đó $\lVert z w \rVert_0 \le \lVert z \rVert_0 \lVert w \rVert_0$ theo bất đẳng thức tam giác. Vectơ $e^{i \theta} (x + i y)$ bằng $(x \cos \theta - y \sin \theta) + i (x \sin \theta + y \cos \theta)$, nên $\lVert z \rVert_1 = \sup_\theta \lVert e^{i \theta} z \rVert_0$. Do đó $\lVert \lambda z \rVert_1 = |\lambda| \lVert z \rVert_1$ với $\lambda \in \mathbb{C}$, và $\lVert z \rVert_0 \le \lVert z \rVert_1 \le 2 \lVert z \rVert_0$, nên chuẩn này đầy đủ. Ngoài ra $\lVert e^{i \theta} z w \rVert_0 \le \lVert e^{i \theta} z \rVert_0 \lVert w \rVert_0 \le \lVert z \rVert_1 \lVert w \rVert_1$. Chuẩn $\lVert z \rVert_2 = \sup \{ \lVert z w \rVert_1 : \lVert w \rVert_1 \le 1 \}$ có tính nhân dưới, có $\lVert 1 \rVert_2 = 1$, và thỏa mãn $\lVert z \rVert_1 / \lVert 1 \rVert_1 \le \lVert z \rVert_2 \le \lVert z \rVert_1$.
2. Đặt $z = \alpha + i \beta$ và $q = a^2 - 2 \alpha a + \alpha^2 + \beta^2 \in A$. Khi đó $q = (a - z)(a - \overline{z})$ trong $B$. Nếu $q \ne 0$, thì $q$ có nghịch đảo trong $A$, do đó trong $B$, và $a - z$ khả nghịch trong $B$, vì $B$ giao hoán. Điều này mâu thuẫn với $z \in \sigma_B(a)$. Vậy $q = 0$. Phổ $\sigma_B(a)$ khác rỗng theo @prop:gelf-spectrum.
3. Cho $a \in A$ và $\alpha + i \beta \in \sigma_B(a)$. Nếu $\beta = 0$, thì $(a - \alpha)^2 = 0$, và $a = \alpha 1$, vì $A$ không có ước của không. Nếu $\beta \ne 0$, thì $j = (a - \alpha) / \beta$ thỏa mãn $j^2 = -1$. Vậy hoặc $A = \mathbb{R} 1$, hoặc $A$ chứa một $j$ nào đó với $j^2 = -1$. Trong trường hợp thứ hai, mỗi $a \notin \mathbb{R} 1$ có dạng $\alpha + \beta j'$ với $j'^2 = -1$. Khi đó $(j' - j)(j' + j) = 0$, nên $j' = \pm j$, và $A = \mathbb{R} 1 + \mathbb{R} j$, một đại số đẳng cấu với $\mathbb{C}$.
:::

::: solution exr:gelf-isometric-transform
1. Nếu phép biến đổi bảo toàn chuẩn, thì $\lVert a^2 \rVert = \lVert \hat{a}^2 \rVert_\infty = \lVert \hat{a} \rVert_\infty^2 = \lVert a \rVert^2$. Ngược lại, quy nạp cho $\lVert a^{2^k} \rVert = \lVert a \rVert^{2^k}$. Vậy $r(a) = \lim_k \lVert a^{2^k} \rVert^{2^{-k}} = \lVert a \rVert$ theo @prop:gelf-radius, và $\lVert \hat{a} \rVert_\infty = r(a)$ theo phần 3 của @thm:gelf-transform.
2. Với $u(x) = x$, ta có $\lVert u^2 \rVert = 1 + 2 = 3$, và $\lVert u \rVert^2 = 4$.
:::

::: solution exr:gelf-wiener-two
Dùng $\ell^1(\mathbb{Z}^2)$, gồm các họ $(x_{m n})$ với $\sum |x_{m n}| < \infty$ và tích $(x * y)_{m n} = \sum_{j, k} x_{j k} \, y_{m - j, \, n - k}$. Như trong Mục 11.1, đó là một đại số Banach giao hoán với phần tử đơn vị $e_{0 0}$. Cho $\varphi$ là một đặc trưng, $w_1 = \varphi(e_{1 0})$ và $w_2 = \varphi(e_{0 1})$. Vì $e_{1 0}$ và nghịch đảo $e_{-1, 0}$ của nó có chuẩn $1$, ta có $|w_1| \le 1$ và $|w_1^{-1}| \le 1$, nên $|w_1| = 1$, và theo cùng cách đó $|w_2| = 1$. Theo tính liên tục, $\varphi(x) = \sum x_{m n} w_1^m w_2^n$, và mỗi điểm của $\mathbb{T}^2$ cho một đặc trưng. Với $w_1 = e^{i s}$ và $w_2 = e^{i t}$, biến đổi của $x = (c_{m n})$ là $f(s, t) \ne 0$. Theo phần 4 của @thm:gelf-transform, $x$ có một nghịch đảo $y$. Áp dụng đặc trưng tại $(s, t)$ cho $x * y = e_{0 0}$, ta được $f(s, t) \sum y_{m n} e^{i (m s + n t)} = 1$.
:::

::: solution exr:gelf-c-star-norm
1. Nếu $z - a$ có nghịch đảo $b$, thì $\pi(b)$ là nghịch đảo của $z - \pi(a)$, vì $\pi(1) = 1$. Vậy $\sigma(\pi(a)) \subseteq \sigma(a)$, và $r(\pi(a)) \le r(a)$.
2. Các phần tử $a^* a$ và $\pi(a^* a) = \pi(a)^* \pi(a)$ tự liên hợp. Theo @eq:gelf-c-star và phần 2 của @prop:gelf-self-adjoint-real, $\lVert \pi(a) \rVert^2 = \lVert \pi(a^* a) \rVert = r(\pi(a^* a)) \le r(a^* a) = \lVert a^* a \rVert = \lVert a \rVert^2$.
3. Nếu hai chuẩn cùng biến đại số thành một C*-đại số, thì ánh xạ đồng nhất là một ánh xạ như trong phần 2 theo cả hai chiều. Vậy mỗi chuẩn không vượt quá chuẩn kia.
:::

::: solution exr:gelf-gelfand1941
1. Theo phần 1 của @prop:gelf-maximal, các iđêan tối đại là các hạt nhân của các đặc trưng. Vậy $a$ thuộc căn đúng khi $\varphi(a) = 0$ với mỗi đặc trưng, tức là khi $\hat{a} = 0$. Theo phần 3 của @thm:gelf-transform và @prop:gelf-radius, điều này xảy ra đúng khi $\lVert a^n \rVert^{1/n} \to 0$.
2. Phép thế $y \mapsto x - y$ cho $f * g = g * f$. Theo định lý Fubini, $\int_0^1 |f * g| \le \int_0^1 |g(y)| \int_y^1 |f(x - y)| \, dx \, dy \le \lVert f \rVert_1 \lVert g \rVert_1$. Tính kết hợp được suy ra theo cùng cách đó.
3. Bằng quy nạp, $|f^{* n}(x)| \le \lVert f \rVert_\infty^n x^{n-1} / (n - 1)!$: bước quy nạp là $\int_0^x \lVert f \rVert_\infty \lVert f \rVert_\infty^n y^{n-1} / (n - 1)! \, dy = \lVert f \rVert_\infty^{n+1} x^n / n!$. Lấy tích phân trên $[0, 1]$.
4. Chuẩn có tính nhân dưới, vì $\lVert f * g + \lambda g + \mu f \rVert_1 + |\lambda \mu| \le (\lVert f \rVert_1 + |\lambda|)(\lVert g \rVert_1 + |\mu|)$, và phần tử đơn vị là $(0, 1)$. Cho $\varphi$ là một đặc trưng. Với $f$ bị chặn, phần 3 và @lem:gelf-character-norm cho $|\varphi(f, 0)|^n = |\varphi(f^{* n}, 0)| \le \lVert f \rVert_\infty^n / n!$. Vậy $|\varphi(f, 0)| \le \lVert f \rVert_\infty (n!)^{-1/n} \to 0$. Các hàm bị chặn trù mật trong $L^1[0, 1]$ và $\varphi$ liên tục, nên $\varphi(f, 0) = 0$ với mỗi $f$, và $\varphi(f, \lambda) = \lambda$. Căn là hạt nhân của đặc trưng duy nhất này, $L^1[0, 1] \times \{0\}$. Một đặc trưng $\psi$ của $L^1[0, 1]$ sẽ cho đặc trưng $(f, \lambda) \mapsto \psi(f) + \lambda$ của $A_1$, một đặc trưng không có dạng trên. Vậy $L^1[0, 1]$ hoàn toàn không có đặc trưng nào.
:::

::: solution exr:gelf-gelfandnaimark1943
1. Với $h = h^*$ và $t$ thực, $\lVert h + i t \rVert^2 = \lVert (h - i t)(h + i t) \rVert = \lVert h^2 + t^2 \rVert \le \lVert h \rVert^2 + t^2$. Viết $\omega(h) = \alpha + i \beta$. Khi đó $\alpha^2 + (\beta + t)^2 = |\omega(h + i t)|^2 \le \lVert h \rVert^2 + t^2$, nên $2 \beta t \le \lVert h \rVert^2$ với mọi $t$, và $\beta = 0$. Với $p = a^* a$ và $\lVert p \rVert \le 1$, ta có $\sigma(p) \subseteq [0, 1]$, nên $\lVert 1 - p \rVert = r(1 - p) \le 1$ theo phần 2 của @prop:gelf-self-adjoint-real. Khi đó $1 - \omega(p) = \omega(1 - p) \le 1$, và $\omega(p) \ge 0$. Co giãn cho $\omega(a^* a) \ge 0$ với mỗi $a$.
2. Ta có $\omega((a + \lambda b)^* (a + \lambda b)) \ge 0$ với mọi $\lambda \in \mathbb{C}$. Với $\lambda = 1$ và $\lambda = i$, điều này cho $\omega(b^* a) = \overline{\omega(a^* b)}$, và rồi chứng minh của bất đẳng thức Cauchy-Schwarz cho $|\omega(a^* b)|^2 \le \omega(a^* a) \, \omega(b^* b)$. Theo bất đẳng thức này, $N$ là tập các $a$ với $\omega(c^* a) = 0$ với mỗi $c \in A$, nên nó là một không gian con. Với $a \in N$ và $b \in A$, ta có $\omega((b a)^* (b a)) = \omega((b^* b a)^* a) = 0$.
3. Ta có $\sigma(a^* a) \subseteq [0, \lVert a \rVert^2]$, vì $r(a^* a) = \lVert a^* a \rVert = \lVert a \rVert^2$. Cho $C$ là đại số con đóng sinh bởi $1$ và $a^* a$, một C*-đại số giao hoán, và đặt $k = \lVert a \rVert^2 - a^* a$. Chứng minh của @lem:gelf-permanence vẫn đúng trong $A$ thay cho $B(H)$, nên $\sigma_C(k) = \sigma(k) \subseteq [0, \lVert a \rVert^2]$. Theo @thm:gelf-naimark, có một phần tử tự liên hợp $c \in C$ với $\hat{c} = \sqrt{\hat{k}}$, nên $c^2 = k$. Khi đó $\lVert a \rVert^2 b^* b - b^* a^* a b = (c b)^* (c b)$, và phần 1 cho bất đẳng thức.
4. Theo phần 3, $\lVert [a b] \rVert^2 = \omega(b^* a^* a b) \le \lVert a \rVert^2 \lVert [b] \rVert^2$. Vậy $\pi_\omega(a)$ được định nghĩa tốt trên $A / N$, bị chặn bởi $\lVert a \rVert$, và mở rộng được lên $H_\omega$. Nó tuyến tính và có tính nhân theo $a$. Ngoài ra $\langle [c], \pi_\omega(a) [b] \rangle = \omega(c^* a b) = \langle \pi_\omega(a^*) [c], [b] \rangle$, và $\langle [1], \pi_\omega(a) [1] \rangle = \omega(a)$.
5. Biến đổi của $a^* a$ trong $C$ nhận giá trị $\lVert a^* a \rVert = \lVert a \rVert^2$ tại một đặc trưng $\psi$ nào đó của $C$, vì $\sigma(a^* a) \subseteq [0, \lVert a \rVert^2]$ chứa $r(a^* a)$. Ở đây $\lVert \psi \rVert = 1 = \psi(1)$ theo @lem:gelf-character-norm. Theo dạng phức của @thm:hahn-norming (phần 3 của @exr:hahn-complex-real), $\psi$ mở rộng thành một ánh xạ tuyến tính $\omega$ trên $A$ với $\lVert \omega \rVert = 1$, một trạng thái. Khi đó $\lVert \pi_\omega(a) [1] \rVert^2 = \omega(a^* a) = \lVert a \rVert^2$ và $\lVert [1] \rVert^2 = \omega(1) = 1$, nên $\lVert \pi_\omega(a) \rVert \ge \lVert a \rVert$. Cùng với phần 4, tổng trực tiếp $\pi(a) = \bigoplus_\omega \pi_\omega(a)$ trên $\bigoplus_\omega H_\omega$ có $\lVert \pi(a) \rVert = \sup_\omega \lVert \pi_\omega(a) \rVert = \lVert a \rVert$.
:::

::: solution exr:gelf-fft-aliasing
1. Như trong Mục 11.1, với $s = \sqrt{a^2 - 1}$ và $r = a - s$, các nghiệm của $z^2 + 2 a z + 1$ là $-r$ và $-1/r$, và $1/r - r = 2 s$. Vậy $\frac{1}{a + \cos t} = \frac{1}{s} \sum_n (-r)^{|n|} e^{i n t}$.
2. Gọi `Inverse(Seq{Lo: -1, C: []float64{0.5, 2, 0.5}}, N)` và so sánh phần tử ứng với $n = 0$ với $1/\sqrt3$. Sai số là $\sum_{m \ne 0} d_{m N} = \frac{2}{\sqrt3} \frac{r^N}{1 - r^N}$, vì $N$ chẵn.

| $N$ | sai số của $d_0$ | công thức |
| --- | --- | --- |
| $4$ | $5.983064 \cdot 10^{-3}$ | $5.983064 \cdot 10^{-3}$ |
| $8$ | $3.068319 \cdot 10^{-5}$ | $3.068319 \cdot 10^{-5}$ |
| $16$ | $8.15283 \cdot 10^{-10}$ | $8.15283 \cdot 10^{-10}$ |
| $32$ | $0$ | $5.76 \cdot 10^{-19}$ |

Với $N = 32$, sai số nhỏ hơn sai số làm tròn của độ chính xác kép.

3. Với $a = 1.01$, ta có $s = 0.141774$ và $r = 0.868226$. Sai số là $\frac{2}{s} \frac{r^N}{1 - r^N}$: nó bằng $1.97 \cdot 10^{-7}$ với $N = 128$ và $2.75 \cdot 10^{-15}$ với $N = 256$. Vậy $N = 256$. Các không điểm $-r$ và $-1/r$ giờ nằm gần đường tròn, nên các hệ số giảm chậm, và nhân tử $1/s \approx 7.05$ lớn.
:::

::: solution exr:gelf-lean
```lean
import Mathlib.Analysis.Normed.Algebra.GelfandFormula
import Mathlib.Analysis.Complex.Basic

open Filter Topology ENNReal

example {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A] (a : A) :
    Tendsto (fun n : ℕ => (‖a ^ n‖₊ : ℝ≥0∞) ^ (1 / n : ℝ)) atTop
      (𝓝 (spectralRadius ℂ a)) :=
  spectrum.pow_nnNorm_pow_one_div_tendsto_nhds_spectralRadius a

example {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A] [NormOneClass A]
    (a : A) (n : ℕ) :
    spectralRadius ℂ a ≤ (‖a ^ (n + 1)‖₊ : ℝ≥0∞) ^ (1 / (n + 1) : ℝ) := by
  simpa using spectrum.spectralRadius_le_pow_nnNorm_pow_one_div ℂ a n
```

Mathlib lấy bán kính phổ trong `ℝ≥0∞`, nên các chuẩn được ép kiểu sang đó. Mệnh đề thứ hai là bất đẳng thức $r(a) \le \lVert a^{n+1} \rVert^{1/(n+1)}$, được suy ra từ $z^{n+1} \in \sigma(a^{n+1})$ với $z \in \sigma(a)$, và `NormOneClass A` là điều kiện $\lVert 1 \rVert = 1$ của @def:gelf-banach-algebra.
:::
