---
title: "Lời giải"
source: content/N11-elliptic-equations/06-schauder-estimates/solutions.md
source_hash: "47911430"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:esc-opening
1. Ở đó $r g' = -1$ không tiến tới $0$. Laplacian là $-\frac{4xy}{r^2}$. Nó bị chặn nhưng không có giới hạn tại $0$.
2. $u(x_1, x_2, x_3) = x_1 x_2 \sqrt{-\log r}$ với $r^2 = x_1^2 + x_2^2$, ở gần trục $x_3$.
3. Không. Trên đường chéo, $\eta$ vào khoảng $\frac{1}{2s} = \frac{1}{2 |\log r|}$, và đại lượng này không bị chặn bởi $C r^\gamma$ với bất kỳ $\gamma > 0$ nào.
4. $\partial_{11}(xy \, g) = 3xy \, \frac{g'}{r} + \frac{x^3 y}{r} \big( \frac{g'}{r} \big)'$. Trên trục, nó bằng $0$. Trên đường chéo, và ở mọi nơi, nó không vượt quá $C s^{-1/2}$. Vậy nó bị chặn và tiến tới $0$. Chỉ đạo hàm hỗn hợp là không bị chặn.
:::

::: answer chk:esc-spaces
1. Với $m = 0$ và $m = 1$ thì với mọi $\gamma \le 1$, và với $m = 2$ thì với $\gamma \le \frac12$. Các đạo hàm cấp $m$ là thuần nhất bậc $\frac52 - m$.
2. Một hằng số. Mọi đạo hàm của nó tồn tại và bằng $0$.
3. Đặt $v(x) = u(\lambda x)$ trên $G_{r/\lambda}$ với $\delta / \lambda$ thay cho $\delta$. Mọi số hạng của bất đẳng thức thứ nhất nhận thừa số $\lambda$, và mọi số hạng của bất đẳng thức thứ hai nhận $\lambda^2$.
4. Bước cuối cùng. Với $\beta = \gamma$, số mũ $1 - \frac\beta\gamma$ của cận trên đúng bằng $0$, nên cận không trở nên nhỏ.
:::

::: answer chk:esc-campanato
1. Trung bình bằng $0$, và $J = \frac{|p|^2}{n} \int_{B_r} |x|^2 \, dx = \frac{\omega_n}{n+2} |p|^2 r^{n+2}$. Số mũ là $\gamma = 1$.
2. Nếu $r < \frac12 |y|$, thì gradient của $\log |x|$ không vượt quá $\frac{2}{|y|}$ trên hình cầu, nên $\big| \log|x| - \log|y| \big| \le 1$ và $J \le \omega_n r^n$. Nếu $r \ge \frac12 |y|$, thì $B_r(y) \subset B_{3r}(0)$, và $J \le (3r)^n J(\log|x|, B_1)$.
3. Một hằng số. Với $r \le R_0$, điều kiện cho $J \le M^2 R_0^{2(\gamma - 1)} r^{n+2}$. Theo định lý với số mũ $1$, $u$ là Lipschitz với hằng số $C M R_0^{\gamma - 1}$ trên các hình cầu nhỏ, và $R_0 \to 0$.
4. Tại một điểm lùi, $U_r(x)$ có độ đo quá nhỏ, nên $J$ nhỏ cả với một hàm xấu. Trong $\{ 0 < x_1 < 1, \ 0 < x_2 < x_1^m \}$ hàm $x_1^{-\epsilon}$ có $J \le C r^{m + 1 - 2\epsilon}$ tại $0$. Với $m \ge 1 + 2\gamma + 2\epsilon$, số này không vượt quá $C r^{2 + 2\gamma}$, nhưng hàm không bị chặn.
:::

::: answer chk:esc-decay
1. $\frac\pi4 r^4$ và $\frac\pi6 r^6$. Hàm thứ nhất cho thấy điều đó, vì $n + 2 = 4$.
2. Với $\varphi \in H_0^1(B_R)$, tích phân của một trường hằng nhân với $\nabla \varphi$ bằng $0$. Vậy $F$ và $F$ trừ đi trung bình của nó cho cùng một phương trình.
3. Có. Chọn $\theta$ với $A \theta^a \le \frac1{10}$. Khi đó $\varphi(\theta R) \le \frac15 \varphi(R)$, và $\varphi(\theta^k R) \le 5^{-k} \varphi(R)$. Nhưng lũy thừa của $r$ có thể nhỏ hơn $b$.
4. Có. Phần phản đối xứng của một ma trận hằng biến mất khỏi dạng yếu, nên ta có thể thay $A_0$ bằng phần đối xứng của nó.
:::

::: answer chk:esc-interior
1. @lem:esc-iteration cần $b < a$, và ở đây $a = n$ và $b = n - 2\delta$.
2. Trong phương trình cho $w$: đạo hàm $\partial_k$ được chuyển qua $a_{ij}(x_0)$.
3. $[D^2 u]_\gamma \le C [f]_\gamma$ trên $\mathbb{R}^n$. Toán tử không có số hạng cấp thấp, nên ước lượng đúng với mọi $R$. Chia cho $R^{2+\gamma}$.
4. $u = 1$, hoặc $u = x_1$, với $L = -\Delta$.
:::

::: answer chk:esc-boundary
1. $\partial_n u$ không bằng $0$ trên mặt đáy phẳng, và ta không biết các giá trị của nó ở đó. Vì vậy không thể dùng phép phản xạ cho nó. Phương trình cho $\partial_{nn} u$ từ các đạo hàm khác.
2. Các đạo hàm với $i, j < n$.
3. Các $\tilde b_k$. Chúng chứa $\partial_{ij} \Psi_k$, và các đạo hàm này chỉ bị chặn.
4. $\lVert u \rVert_{C^{2,\gamma}} \le C ( \lVert f \rVert_{C^{0,\gamma}} + \lVert G \rVert_{C^{2,\gamma}} )$ trên một khoảng có độ dài $\ell$. Với $v = u - G$ ta có $-v'' = h$ với $h = f + G''$. Theo định lý Rolle, $v'$ có một không điểm, nên $|v'| \le \ell \sup |h|$ và $|v| \le \ell^2 \sup |h|$.
:::

::: answer chk:esc-continuity
1. Trong chuỗi Neumann, mà các tổng riêng tạo thành một dãy Cauchy trong $X$.
2. Không cần giả thiết điều đó. $L_0$ là một song ánh bị chặn với $\lVert x \rVert \le K \lVert L_0 x \rVert$. Vậy một dãy Cauchy trong $Y$ là ảnh của một dãy Cauchy trong $X$, và nó hội tụ.
3. Có. Lấy các hàm phức và $L_\tau u = -u'' - 20 \tau u$, và cho $\tau$ đi từ $0$ tới $1$ trong mặt phẳng phức vòng quanh điểm $\frac{\pi^2}{20}$. Trên đường đi này mọi $L_\tau$ có nghịch đảo, và chuẩn của nghịch đảo là một hàm liên tục trên một tập compact.
4. Hệ số cuối của $L_t$ là $(1 - t) \cdot 0 + tc$.
:::

::: answer chk:esc-bootstrap
1. $\Delta \log |x| = \frac{n-2}{|x|^2}$ và $e^u = |x|^{-2}$. Bình phương của $|\nabla u| = \frac{2}{|x|}$ khả tích khi và chỉ khi $n \ge 3$. Khi lấy tích phân từng phần ở ngoài $B_\varepsilon$, mặt cầu đóng góp nhiều nhất $C \varepsilon^{n-1} \cdot \frac1\varepsilon \to 0$.
2. Ở nơi $u \ne 0$, hàm $f$ trơn, nên $u$ trơn. Ở gần một không điểm của $u$, ta biết $u \in C^{1,\gamma}$, nên $f(u)$ thuộc $C^{0,1/2}$, và $u \in H^2$ thuộc lớp $C^{2,1/2}$ theo @exr:esc-strong. Ở đó cái thang kết thúc.
3. Phép dịch theo hướng $e_n$ ra khỏi nửa hình cầu, và $D_n^h w$ không bằng $0$ trên mặt đáy phẳng.
4. Sáu: $C^{1,\gamma}$, $C^{3,\gamma}$, $C^{5,\gamma}$, $C^{7,\gamma}$, $C^{9,\gamma}$, $C^{11,\gamma}$.
:::

::: answer chk:esc-computing
1. $1$ và $\frac12$. Một hằng số không làm thay đổi dao độ.
2. Dao độ tiến tới một số dương khi $r \to 0$. Vậy thương tiến tới $1$, và lôgarit của nó tiến tới $0$.
3. $L_{t+d} = L_t - d (L_0 - L_1) = (I - dE) L_t$. Lấy nghịch đảo, và dùng chuỗi Neumann cho $(I - dE)^{-1}$.
4. Mỗi bước trừ bước cuối có độ dài ít nhất là $\frac{1}{2M}$. Vậy có nhiều nhất $2M + 1$ bước.
:::

## Bài tập

::: solution exr:esc-root
Với $0 \le s \le t$ ta có $t^\gamma - s^\gamma \le (t - s)^\gamma$: với $\lambda = \frac st$, đây là $1 \le \lambda^\gamma + (1 - \lambda)^\gamma$, và điều này đúng vì $\lambda^\gamma \ge \lambda$. Vậy $\big| |x|^\gamma - |y|^\gamma \big| \le \big| |x| - |y| \big|^\gamma \le |x - y|^\gamma$. Đẳng thức trong bước đầu tiên cần $\lambda = 0$ hoặc $\lambda = 1$. Vậy với $x \ne y$, thương bằng $1$ khi và chỉ khi một trong hai điểm là $0$.
:::

::: solution exr:esc-log
$u' = \log |x| + 1$ thuộc $L^p(-1, 1)$ với mọi $p < \infty$. Theo bất đẳng thức Hölder, $|u(x) - u(y)| \le \int_y^x |u'| \, dt \le |x - y|^{1 - 1/p} \lVert u' \rVert_{L^p}$. Lấy $p = \frac{1}{1 - \gamma}$. Nhưng $\frac{u(x) - u(0)}{x} = \log |x|$ không bị chặn, nên $u$ không Lipschitz.
:::

::: solution exr:esc-composition
$|f(u(x)) - f(u(y))| \le [f]_\beta |u(x) - u(y)|^\beta \le [f]_\beta \, [u]_\gamma^\beta \, |x - y|^{\beta\gamma}$. Với $u = |x|^\gamma$ trên $[-1, 1]$ và $f(s) = \min(|s|^\beta, 1)$, ta được $f(u) = |x|^{\beta\gamma}$, và theo @exr:esc-root cùng giá trị của hàm này tại $0$, không thể có số mũ nào lớn hơn.
:::

::: solution exr:esc-not-dense
So sánh các điểm $x > 0$ và $0$: $[u - v]_\gamma \ge x^{-\gamma} \, |x^\gamma - (v(x) - v(0))| \ge 1 - x^{-\gamma} |v(x) - v(0)|$. Vì $|v(x) - v(0)| \le x \sup |v'|$, vế phải tiến tới $1$ khi $x \to 0$. Vậy hình cầu bán kính $1$ quanh $u$ trong $C^{0,\gamma}[-1, 1]$ không chứa hàm nào thuộc lớp $C^1$, và các hàm trơn không trù mật.
:::

::: solution exr:esc-product-laplacian
$\Delta(Hg) = g \, \Delta H + 2 \nabla H \cdot \nabla g + H \, \Delta g$. Ở đây $\Delta H = 0$. Vì $\nabla g = g' \frac xr$ và $x \cdot \nabla H = mH$ theo hệ thức Euler, số hạng thứ hai là $\frac{2m}{r} g' H$. Số hạng thứ ba là $H \big( g'' + \frac{n-1}{r} g' \big)$. Với $H = xy$ trong mặt phẳng, $n = m = 2$, và $n - 1 + 2m = 5$.

Với $n \ge 2$, lấy $H = x_1 x_2$ và $g = (-\log r)^{1/2}$ với $r = |x|$. Theo các công thức trong chứng minh của @prop:esc-counterexample, $|g''| + \frac1r |g'| \le C r^{-2} s^{-1/2}$ với $s = -\log r$. Vậy $\Delta(Hg)$ tiến tới $0$ tại $0$. Trong $\partial_{12}(Hg)$, số hạng $g$ không bị chặn, còn mọi số hạng khác chứa $g'$ hoặc $g''$ và không vượt quá $C s^{-1/2}$.
:::

::: solution exr:esc-no-solution
Cho $v$ là một hàm như vậy, với $\rho \le \frac14$. Khi đó $\int v \, \Delta \varphi \, dx = -\int f \varphi \, dx$ với mọi $\varphi \in C_c^\infty(B_\rho)$. Theo @prop:esc-counterexample, điều tương tự đúng cho $u$. Vậy $\int (u - v) \, \Delta \varphi \, dx = 0$, và theo bổ đề Weyl (@thm:plp-weyl), $u - v$ điều hòa trong $B_\rho$. Khi đó $\partial_{12} u = \partial_{12} v + \partial_{12}(u - v)$ bị chặn ở gần $0$. Điều này sai.
:::

::: solution exr:esc-interpolation-line
1. Cho $x \in I$, và cho $[p, p + \delta] \subset \bar I$ chứa $x$. Theo định lý giá trị trung bình, trong đoạn đó có $\xi$ với $|u'(\xi)| = \frac1\delta |u(p + \delta) - u(p)| \le \frac2\delta M_0$. Khi đó $|u'(x)| \le |u'(\xi)| + \delta M_2$. Tương tự, có $\xi$ với $|u''(\xi)| \le \frac2\delta M_1$, và $|u''(x) - u''(\xi)| \le \delta^\gamma [u'']_\gamma$.
2. Dùng bất đẳng thức thứ nhất với $\frac\delta4$ thay cho $\delta$: $M_1 \le \frac8\delta M_0 + \frac\delta4 M_2$. Khi đó bất đẳng thức thứ hai cho $M_2 \le \frac{16}{\delta^2} M_0 + \frac12 M_2 + \delta^\gamma [u'']_\gamma$. Chuyển $\frac12 M_2$ sang vế trái.
:::

::: solution exr:esc-liouville
Hàm co giãn $v(y) = u(Ry)$ thỏa mãn cùng phương trình đó, vì $A$ là hằng và không có số hạng cấp thấp. Vậy @thm:esc-interior đúng cho $v$ với một hằng số không phụ thuộc vào $R$, và đây là @eq:esc-interior-scaled với $f = 0$. Dùng ước lượng này với một số mũ $\gamma \in (\beta, 1)$:
$$ [D^2 u]_{\gamma; B_{R/2}} \le C R^{-2-\gamma} \sup_{B_R} |u| \le C K R^{-2-\gamma} (1 + R)^{2 + \beta} \to 0 \qquad (R \to \infty) . $$
Vậy $[D^2 u]_\gamma = 0$ trên $\mathbb{R}^n$. Các đạo hàm cấp hai là hằng, và $u$ là một đa thức bậc không vượt quá $2$.
:::

::: solution exr:esc-harmonic-decay
1. $\Delta(v^2) = 2 |\nabla v|^2 \ge 0$. Các trung bình của một hàm điều hòa dưới trên các mặt cầu tâm $0$ tăng theo bán kính, và các trung bình trên hình cầu cũng vậy.
2. $s'(r) = \int 2 w \, \partial_r w \, d\theta = 2 r^{1-n} \int_{\partial B_r} w \, \partial_r w \, dS = 2 r^{1-n} \int_{B_r} |\nabla v|^2 \, dx$, vì $\operatorname{div}(w \nabla w) = |\nabla v|^2$. Mỗi $\partial_i v$ là hàm điều hòa. Vậy theo phần 1, $q(r) = r^{-n} \int_{B_r} |\nabla v|^2 \, dx$ là hàm tăng, và $s'(r) = 2 r q(r)$. Vì $s(0) = 0$, $\frac{s(r)}{r^2} = 2 \int_0^1 \tau \, q(\tau r) \, d\tau$ là hàm tăng.
3. Theo tính chất giá trị trung bình, $v(0)$ là trung bình của $v$ trên $B_r$. Vậy
$$ J(v, B_r) = \int_0^r \rho^{n-1} s(\rho) \, d\rho = r^{n+2} \int_0^1 \tau^{n+1} \, \frac{s(\tau r)}{(\tau r)^2} \, d\tau , $$
và tích phân cuối tăng theo $r$. Nó là hằng chỉ khi $q$ là hằng. Khi đó mọi trung bình của $|\nabla v|^2$ trên $B_r$ bằng nhau, nên $\Delta |\nabla v|^2 = 2 |D^2 v|^2$ bằng $0$, và $v$ là một đa thức bậc không vượt quá $1$.
:::

::: solution exr:esc-uniqueness-needed
1. Các hàm $t u_1$ có dữ liệu $f = 0$ và $G = 0$, nhưng các chuẩn của chúng không bị chặn.
2. Theo @eq:esc-global, chỉ cần chứng tỏ $\sup |u| \le C ( \lVert f \rVert + \lVert G \rVert )$. Nếu điều này sai, thì có các $u_j$ với $\sup |u_j| = 1$ và các dữ liệu $f_j$, $G_j$ có chuẩn tiến tới $0$. Theo @eq:esc-global, $u_j$ bị chặn trong $C^{2,\gamma}(\bar U)$. Theo @prop:esc-compact, một dãy con hội tụ trong $C^2(\bar U)$ tới một hàm $u$ với $Lu = 0$, $u = 0$ trên $\partial U$ và $\sup |u| = 1$. Theo @thm:esc-global, $u \in C^{2,\gamma}(\bar U)$. Điều này vô lý.
:::

::: solution exr:esc-dini
1. Theo @thm:edq-interior, $u$ thuộc $H^2$ trên các tập con compact. Hàm $w = \partial_k u$ thỏa mãn $-\Delta w = -\operatorname{div}(-f e_k)$ theo nghĩa yếu. Vì $J(f e_k, B_R) \le \omega_n R^n \omega(R)^2$, @lem:esc-comparison cho khẳng định sau khi lấy tổng theo $k$.
2. Đặt $r = \theta R$, và chia cho $|B_r|$. Khi đó $h_1^2 \le C_1 \theta^2 h_0^2 + C \theta^{-n} \omega(R)^2$. Lấy $\theta \le \frac12$ với $C_1 \theta^2 \le \frac14$. Điều tương tự đúng với mỗi $k$. Lấy tổng, ta được $\sum_{k \ge m} h_k \le 2 h_m + C \sum_{k \ge m} \omega(\theta^k R)$. Tổng ở vế phải là một tổng ứng với tích phân: $\omega(\theta^k R) \log \frac1\theta \le \int_{\theta^k R}^{\theta^{k-1} R} \frac{\omega(r)}{r} \, dr$. Vậy nó hội tụ.
3. Cho $K$ compact trong $B_1$, và chọn cùng một $R$ cho mọi $x_0 \in K$. Gọi $m_k(x_0)$ là trung bình. Như trong chứng minh của @thm:esc-campanato, $|m_{k+1} - m_k| \le \theta^{-n/2} h_k$. Các số $h_0$ bị chặn trên $K$. Theo hệ thức truy hồi, $h_m \le 2^{-m} h_0 + C \sum_{j < m} 2^{j - m} \omega(\theta^j R)$, và đại lượng này tiến tới $0$ đều. Vậy theo phần 2, các phần đuôi $\sum_{k \ge m} h_k$ tiến tới $0$ đều trên $K$. Mỗi $m_k$ liên tục theo $x_0$, nên giới hạn liên tục. Theo định lý Lebesgue, giới hạn này là $D^2 u$ hầu khắp nơi. Vậy các đạo hàm yếu cấp hai của $u$ liên tục. Bằng cách làm trơn, ta được $u \in C^2$.
:::

::: solution exr:esc-fredholm
Theo @thm:esc-solvability, $L + \sigma$ là một song ánh từ $X = \{ u \in C^{2,\gamma}(\bar U) : u = 0 \text{ trên } \partial U \}$ tới $Y$, và $S \colon Y \to X$ bị chặn.

*$S$ compact trên $Y$.* Cho $f_j$ bị chặn trong $Y$. Khi đó $S f_j$ bị chặn trong $C^{2,\gamma}(\bar U)$, và một dãy con hội tụ trong $C^2(\bar U)$. Vậy nó hội tụ trong $W^{1,p}(U)$ với mỗi $p$. Với $1 - \frac np \ge \gamma$, nó hội tụ trong $C^{0,\gamma}(\bar U)$ theo @thm:esm-embedding.

*Phương trình.* Với $u \in X$, $Lu = f$ có nghĩa là $(L + \sigma) u = f + \sigma u$, tức là $u - \sigma S u = S f$. Ngược lại, mỗi $u \in Y$ thỏa mãn phương trình này thuộc $X$, vì $S$ nhận giá trị trong $X$. Vậy các nghiệm của bài toán thuần nhất là hạt nhân của $I - \sigma S$ trên $Y$, và theo @thm:fred-alternative, số chiều của hạt nhân này hữu hạn.

*Hai khả năng.* Nếu hạt nhân là $\{0\}$, thì $I - \sigma S$ là toàn ánh. Vậy $Lu = f$ có đúng một nghiệm trong $X$ với mỗi $f \in Y$. Với các giá trị biên $G$, giải $L v = f - LG$ với $v \in X$, và đặt $u = v + G$. Nếu hạt nhân không phải là $\{0\}$, thì với mọi dữ liệu, nghiệm không duy nhất. Vậy đúng một trong hai trường hợp xảy ra.
:::

::: solution exr:esc-strong
Cố định $x_0 \in B_{3/4}$, và đặt $g = f + \sum_{i,j} (a_{ij} - a_{ij}(x_0)) \, \partial_{ij} u$. Như trong chứng minh của @thm:esc-interior, $w = \partial_k u \in H^1(B_1)$ thỏa mãn $-\operatorname{div}(A_0 \nabla w) = -\operatorname{div}(-g e_k)$. Hai lần lấy tích phân từng phần là hợp lệ với $u \in H^2$, nhờ xấp xỉ. Trên các hình cầu tâm $x_0$
$$ J(g e_k, B_R) \le C R^{n + 2\gamma} [f]_\gamma^2 + C R^{2\gamma} \int_{B_R} |D^2 u|^2 \, dx . $$
Đây là @eq:esc-frozen-error với $D^2 u$ thay cho $\nabla u$. Đặt $\varphi(r) = \int_{B_r} |D^2 u|^2 \, dx$ và $\psi(r) = J(D^2 u, B_r)$, và đặt $K = \lVert D^2 u \rVert_{L^2(B_1)} + \lVert f \rVert_{C^{0,\gamma}}$. Lấy tổng hai bất đẳng thức của @lem:esc-comparison theo $k$. Bây giờ các Bước 1, 2 và 3 của chứng minh của @thm:esc-divergence áp dụng nguyên văn. Chúng cho $\varphi(r) \le C K^2 r^{n - 2\delta}$, sau đó cho biết $D^2 u$ bị chặn và liên tục trong $B_{3/4}$, và cuối cùng cho $\psi(r) \le C K^2 r^{n + 2\gamma}$ với $x_0 \in B_{1/2}$. Vậy $D^2 u$ liên tục Hölder với số mũ $\gamma$ trên $\bar B_{1/2}$.
:::

::: solution exr:esc-neumann
1. Với $\varphi \in C_c^\infty(B_R)$, đặt $\varphi^*(x) = \varphi(x', x_n) + \varphi(x', -x_n)$. Hàm này triệt tiêu ở gần phần cong, nên nó được phép dùng, và $\int_{B_R} \nabla v \cdot \nabla \varphi \, dx = \int_{B_R^+} \nabla v \cdot \nabla \varphi^* \, dx = 0$. Thác triển chẵn thuộc $H^1(B_R)$, nên nó điều hòa theo @thm:plp-weyl.
2. Bây giờ $\partial_i v$ là hàm chẵn với $i < n$, và $\partial_n v$ là hàm lẻ. Vậy $J(\partial_i v, B_r^+) = \frac12 J(\partial_i v, B_r)$, và $\int_{B_r^+} |\partial_n v|^2 \, dx = \frac12 J(\partial_n v, B_r)$. Dùng @lem:esc-decay cho $\nabla v$.
3. Cho $k < n$ và đặt $w = \partial_k u$. Với $\varphi$ triệt tiêu ở gần phần cong, nhưng không nhất thiết trên mặt đáy phẳng, lấy tích phân từng phần theo hướng $e_k$, song song với mặt đáy phẳng. Ta được $\int \nabla w \cdot \nabla \varphi \, dx = -\int f \, \partial_k \varphi \, dx$, vì $\partial_n u = 0$ trên mặt đáy phẳng. Vậy $w$ thỏa mãn điều kiện Neumann yếu với trường $F = -f e_k$. Trong phép so sánh, lấy $z$ trong không gian các hàm thuộc $H^1(B_R^+)$ có vết $0$ trên phần cong. Vì $k < n$, ta vẫn có thể trừ khỏi $F$ một bội hằng của $e_k$. Bất đẳng thức Poincaré đúng trong không gian này: thác triển $z$ bằng phản xạ thành một hàm của $H_0^1(B_R)$. Với $J'$ thay cho $J_n$, phần còn lại không đổi. Các hình cầu ở xa mặt đáy phẳng không cần thay đổi gì, và $\partial_{nn} u = -f - \sum_{k<n} \partial_{kk} u$.
:::

::: solution exr:esc-potential
1. $\nabla \Phi(x) = -\frac{1}{n \omega_n} |x|^{-n} x$, nên $K(x) = -\frac{1}{n \omega_n} |x|^{-n} \big( \delta_{ij} - n \frac{x_i x_j}{|x|^2} \big)$. Trung bình của $\frac{x_i x_j}{|x|^2}$ trên một mặt cầu là $\frac{\delta_{ij}}{n}$.
2. $\partial_{ij} u(x) = \int \partial_i \Phi(x - y) \, \partial_j f(y) \, dy$. Lấy tích phân từng phần ở ngoài $B_\varepsilon(x)$. Ta được $\int_{|x - y| > \varepsilon} K(x - y) f(y) \, dy$ và một tích phân trên mặt cầu. Tích phân sau tiến tới $f(x)$ nhân với $\int_{\partial B_1} \partial_i \Phi \, \nu_j \, dS = -\frac{\delta_{ij}}{n}$. Theo phần 1, ta có thể thay $f(y)$ bằng $f(y) - f(x)$ trong mỗi hình cầu $B_R(x)$ với $R$ lớn, và khi đó được phép cho $\varepsilon \to 0$ vì $|K(x - y)| \, |f(y) - f(x)| \le C |x - y|^{1-n}$.
3. Đặt $\rho = |x - x'|$ và $H = [f]_\gamma$. Số hạng cuối thay đổi không quá $H \rho^\gamma$. Trong cả hai tích phân, phần trên $B_{2\rho}(x)$ không vượt quá $C H \int_0^{3\rho} s^{-n + \gamma} s^{n-1} \, ds = C H \rho^\gamma$; ở đây cần $\gamma > 0$. Trong tích phân tại $x'$, thay $B_R(x')$ bằng $B_R(x)$. Sai số tiến tới $0$ khi $R \to \infty$, vì $|K| \le C R^{-n}$ trên hiệu của hai hình cầu, và hiệu này có độ đo không vượt quá $C \rho R^{n-1}$. Hiệu của các phần ở ngoài $B_{2\rho}(x)$ là
$$ \int_{2\rho < |x - y| < R} \big( K(x - y) - K(x' - y) \big) \big( f(y) - f(x') \big) \, dy + \big( f(x') - f(x) \big) \int_{2\rho < |x - y| < R} K(x - y) \, dy . $$
Tích phân cuối bằng $0$. Trong tích phân đầu, biểu thức trong ngoặc chứa $K$ không vượt quá $C \rho |x - y|^{-n-1}$, và $|f(y) - f(x')| \le C H |x - y|^\gamma$. Vậy nó không vượt quá $C H \rho \int_{2\rho}^\infty s^{\gamma - 2} \, ds = C H \rho^\gamma$; ở đây cần $\gamma < 1$.
:::

::: solution exr:esc-kellogg
1. Đặt $z = |z| e^{i\theta}$. Theo công thức Poisson, $u(z) = \frac{1}{2\pi} \int P(z, t) \, g(\theta + t) \, dt$ với $P = \frac{1 - |z|^2}{|e^{i(\theta + t)} - z|^2}$. Gradient của $P$ theo $z$, với $\theta$ cố định, không vượt quá $C (d + |t|)^{-2}$ khi $|t| \le \pi$. Tích phân của $P$ theo $t$ không phụ thuộc vào $z$, nên ta có thể trừ đi $g(\theta)$:
$$ |\nabla u(z)| \le C [g]_\gamma \int_{-\pi}^\pi \frac{|t|^\gamma}{(d + |t|)^2} \, dt \le C [g]_\gamma \, d^{\gamma - 1} . $$
Theo các phương trình Cauchy-Riemann, $|F'| = |\nabla u|$.
2. Đặt $\rho = |z - z'|$. Nếu $\rho \ge \frac14$, so sánh cả hai điểm với $0$. Nếu $\rho < \frac14$, dịch cả hai điểm một đoạn $\rho$ về phía $0$, hoặc tới $0$ nếu chúng ở gần hơn. Trên một đường như vậy, tích phân của $|F'|$ không vượt quá $C [g]_\gamma \int_0^\rho t^{\gamma - 1} \, dt = C [g]_\gamma \rho^\gamma$. Các điểm mới có khoảng cách $d \ge \rho$ tới đường tròn và cách nhau không quá $3\rho$. Trên đoạn thẳng nối chúng, $|F'| \le C [g]_\gamma \rho^{\gamma - 1}$.
3. Hàm $\partial_\theta^2 u$ điều hòa với các giá trị biên $g''$. Nó là phần thực của $F_2 = -z (z F')'$, vì $\partial_\theta F = i z F'$. Theo phần 2, $F_2$ liên tục Hölder với số mũ $\gamma$ tới tận đường tròn. Vậy $(zF')' = -\frac{F_2}{z}$ có tính chất này với $|z| \ge \frac12$. Khi đó $zF'$ là Lipschitz ở đó, và do đó $F'' = \frac1z \big( (zF')' - F' \big)$ liên tục Hölder. Các đạo hàm cấp hai của $u$ là $\pm \operatorname{Re} F''$ và $-\operatorname{Im} F''$.
:::

::: solution exr:esc-gradient-exponent
1. Phương trình là $\frac1r (r A g')' = \frac{A g}{r^2}$. Đặt $m_j = 1 + \frac j2$. Các hệ số của $r^{j/2 - 1}$ cho $m_j ( m_j \alpha_j + m_{j-1} \alpha_{j-1} ) = \alpha_j + \alpha_{j-1}$, nên
$$ \alpha_j = \frac{1 - m_j m_{j-1}}{m_j^2 - 1} \, \alpha_{j-1} , \qquad \alpha_1 = -\frac25 , \quad \alpha_2 = \frac{4}{15} . $$
Vậy $\partial_1 u = g' \cos^2 \theta + \frac gr \sin^2 \theta = 1 - \frac25 r^{1/2} \big( 1 + \frac12 \cos^2 \theta \big) + \dots$. Gradient có số mũ $\frac12$ của hệ số, như trong @thm:esc-divergence, và không có số mũ nào lớn hơn.
2. Với $60$ số hạng của chuỗi:

| $k$ | $2$ | $4$ | $6$ | $8$ | $10$ | $12$ |
| --- | --- | --- | --- | --- | --- | --- |
| số mũ | $0.324$ | $0.398$ | $0.445$ | $0.471$ | $0.485$ | $0.493$ |

Giới hạn là $\frac12$, nhưng sự hội tụ chậm. Số hạng tiếp theo của chuỗi chỉ nhỏ hơn bởi một thừa số $r^{1/2}$. Vậy sai số ở thang $2^{-k}$ vào khoảng $2^{-k/2}$ nhân với một hằng số, và với $k = 4$ nó là $0.1$. Từ $k$ tới $k + 2$, sai số được chia cho gần $2$. Điều này cho thấy giới hạn rõ hơn một giá trị riêng lẻ.
:::

::: solution exr:esc-lean-scales
Đặt $C = y_0 + \frac{B}{\sigma - \theta}$. Khi đó $\theta C + B \le \sigma C$, và khẳng định được suy ra bằng quy nạp.

```lean
import Mathlib

theorem scales_decay {y : ℕ → ℝ} {θ σ B : ℝ} (hθ : 0 ≤ θ) (hσ : θ < σ)
    (hB : 0 ≤ B) (h₀ : 0 ≤ y 0) (h : ∀ k, y (k + 1) ≤ θ * y k + B * σ ^ k) (k : ℕ) :
    y k ≤ (y 0 + B / (σ - θ)) * σ ^ k := by
  have hd : 0 < σ - θ := sub_pos.mpr hσ
  have hs : 0 < σ := hθ.trans_lt hσ
  have hq : 0 ≤ B / (σ - θ) := div_nonneg hB hd.le
  have hC : θ * (y 0 + B / (σ - θ)) + B ≤ (y 0 + B / (σ - θ)) * σ := by
    have e : B / (σ - θ) * (σ - θ) = B := div_mul_cancel₀ B hd.ne'
    nlinarith [mul_nonneg h₀ hd.le]
  induction k with
  | zero => simpa using hq
  | succ k ih =>
    calc y (k + 1) ≤ θ * y k + B * σ ^ k := h k
      _ ≤ θ * ((y 0 + B / (σ - θ)) * σ ^ k) + B * σ ^ k := by gcongr
      _ = (θ * (y 0 + B / (σ - θ)) + B) * σ ^ k := by ring
      _ ≤ (y 0 + B / (σ - θ)) * σ * σ ^ k := by gcongr
      _ = (y 0 + B / (σ - θ)) * σ ^ (k + 1) := by ring
```
:::
