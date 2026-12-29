---
title: "Lời giải"
source: content/C17-convex-analysis/06-variational-analysis/solutions.md
source_hash: "e78b77fd"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:vrnl-opening
1. Tại $(0, 2)$ ta có $x_1 = 0$ và $x_2 > 0$, nên các dưới gradient Fréchet lập thành $[-1, 1] \times \{ -1 \}$. Tại $(3, 0)$ ta có $x_2 = 0$, và không có dưới gradient nào.
2. Ngoài các trục, $\nabla g(x) = (\operatorname{sign} x_1, \operatorname{sign} x_2)$, với bốn giới hạn $(\pm 1, \pm 1)$ tại $0$. Hàm $g$ lồi, nên theo phần 5 của @prop:vrnl-limiting-subgradients các dưới gradient Fréchet của nó tại $0$ lập thành $\partial g(0) = [-1, 1]^2$.
3. $-f(x) = \lvert x_2 \rvert - \lvert x_1 \rvert$ là $f$ với hai tọa độ đổi chỗ cho nhau. Phép tính của @sec:vrnl-opening với hai tọa độ đổi chỗ cho $\partial_L (-f)(0) = \{ -1, 1 \} \times [-1, 1]$.
:::

::: answer chk:vrnl-clarke
1. Hàm này Lipschitz với hằng số $1$, nên $f^\circ(0; v) \le \lvert v \rvert$. Với $y = -t v$ tỉ số là $(-0 + \lvert t v \rvert)/t = \lvert v \rvert$. Vậy $f^\circ(0; v) = \lvert v \rvert$ và $\partial_C f(0) = [-1, 1]$.
2. Ngoài đường thẳng $x_1 = x_2$, một tập có độ đo không, gradient là $(1, 0)$ tại các điểm có $x_1 > x_2$ và là $(0, 1)$ tại các điểm có $x_2 > x_1$. Cả hai đều xuất hiện ở gần $0$, nên $\partial_C f(0)$ là đoạn thẳng từ $(1, 0)$ đến $(0, 1)$.
3. Ở đây $f(y) - f(x) = 0 = 2 \xi$, nên $\xi = 0$. Với $u \ne 0$, $\partial_C f(u) = \{ \operatorname{sign} u \}$ theo phần 7 của @prop:vrnl-clarke-properties, và $\partial_C f(0) = [-1, 1]$ theo phần 6. Vậy lựa chọn duy nhất là $u = 0$ và $\xi = 0$.
:::

::: answer chk:vrnl-normals
1. $C$ đóng và lồi, nên theo phần 5 của @prop:vrnl-limiting-subgradients cả hai nón đều bằng nón pháp tuyến lồi $\{ v : v_1 \le 0 , \ v_2 \le 0 \}$.
2. Với mỗi $v$, $(\sqrt{\lvert u \rvert} - v u)/\lvert u \rvert \ge 1/\sqrt{\lvert u \rvert} - \lvert v \rvert \to +\infty$ khi $u \to 0$. Vậy giới hạn dưới là $+\infty \ge 0$, và mọi $v$ đều là một dưới gradient Fréchet.
3. Theo @def:vrnl-limiting-subdifferential, $(v, -1) \in N_{\operatorname{epi} f}(0, 0)$ đúng khi $v \in \partial_L f(0) = [0, \infty)$, và $-1 \notin [0, \infty)$. Các pháp tuyến $(-1, -1)$ nằm tại các điểm $(1/k, 1 - 1/k)$ của đồ thị, và các điểm này dần tới $(0, 1)$ chứ không dần tới $(0, 0)$.
:::

::: answer chk:vrnl-extremal
1. $A \cap B = \{ 0 \}$. Với $a_k = (0, 1/k)$ tập $A - a_k = \{ x_2 \le -1/k \}$ không gặp $B \subseteq \{ x_2 \ge 0 \}$. Cả hai tập đều lồi, $N_A(0) = \mathbb{R}_+ (0, 1)$ và $N_B(0) = \mathbb{R}_+ (0, -1)$, nên $v = (0, 1)$.
2. $f + g = x + \iota_{[0, \infty)}$ lồi, và $\partial (f + g)(0) = (-\infty, 1]$. Ngoài ra $\partial_L f(0) = (-\infty, 0]$ và $\partial_L g(0) = [-1, 1]$, với tổng $(-\infty, 1]$. Hai vế bằng nhau.
3. Chúng cho $\lVert y_k - x \rVert^2 \le \lVert a_k \rVert$ và $\lVert z_k - x \rVert^2 \le \lVert a_k \rVert$. Vậy các điểm cực tiểu dần tới $x$ và nằm trong hình cầu mở, và ở đó chúng là các điểm cực tiểu địa phương của các hàm trong chứng minh. Không có các số hạng này thì các điểm cực tiểu có thể nằm ở các điểm khác của $U$, và các giới hạn sẽ là pháp tuyến tại những điểm đó.
:::

::: answer chk:vrnl-regularity
1. $F^{-1}(y) = \{ y/2 \}$, và $\lvert x - y/2 \rvert = \frac12 \lvert 2 x - y \rvert$. Vậy $\kappa = \frac12$ là hằng số tốt nhất.
2. $\frac12$. Ánh xạ $x \mapsto -x$ biến $F^{-1}(y)$ thành chính nó và giữ nguyên $F(x)$, nên các hằng số tại $-1$ cũng chính là các hằng số tại $1$.
3. Đặt $F(x) = x_1^2 + x_2^2 - 2$. Điểm cực tiểu là $\bar x = (-1, -1)$, tại đó $A = F'(\bar x) = (-2, -2)$ là toàn ánh lên $\mathbb{R}$. Khi đó $(1, 1) = y^* (-2, -2)$ cho $y^* = -\frac12$.
:::

::: answer chk:vrnl-coderivative
1. Theo @exr:vrnl-smooth-coderivative, $D^* F(0 \mid 0)(w) = \{ F'(0) w \} = \{ 0 \}$. Vậy $0 \in D^* F(0 \mid 0)(1)$, tiêu chuẩn không thỏa mãn, và $F$ không chính quy mêtric tại $0$ ứng với $0$.
2. Đồ thị là nửa mặt phẳng đóng $\{ y \ge x \}$, nên $N_{\operatorname{gra} F}(0, 0) = \mathbb{R}_+ (1, -1)$. Khi đó $D^* F(0 \mid 0)(w) = \{ w \}$ với $w \ge 0$ và bằng $\varnothing$ với $w < 0$. Từ $0 \in D^* F(0 \mid 0)(w)$ ta được $w = 0$, nên $F$ chính quy mêtric. Tính trực tiếp, $\operatorname{dist}(x, F^{-1}(y)) = (x - y)_+ = \operatorname{dist}(y, F(x))$.
3. Ràng buộc là tích cực, và $\nabla g(1, 1) = (2, 2)$. Hướng $d = (-1, -1)$ có $\langle \nabla g(1, 1), d \rangle = -4 < 0$, nên MFCQ đúng.
:::

::: answer chk:vrnl-epi
1. Với $x_k \to x$, $f_k(x_k) \ge (k - \lvert x_k \rvert)^2 \to \infty$. Giới hạn epi là hằng $+\infty$, một hàm không chính thường.
2. Với $x \in \pi \mathbb{Z}$ các giá trị $\sin(k x)$ bằng $0$. Với các $x$ khác, các giá trị $\sin(k x)$ không có giới hạn. Giả sử chúng dần tới $s$. Khi đó $\sin((k + 1) x) - \sin((k - 1) x) = 2 \cos(k x) \sin x$ cho $\cos(k x) \to 0$, và $\cos(2 k x) = 2 \cos^2(k x) - 1 \to -1$, mâu thuẫn với $\cos(k x) \to 0$. Vậy giới hạn từng điểm chỉ tồn tại trên $\pi \mathbb{Z}$. Vì $f_k \ge x^2 - 1$ và $x^2$ liên tục, điều kiện thứ nhất đúng cho $x^2 - 1$. Có $x_k$ với $\lvert x_k - x \rvert \le 2 \pi/k$ và $\sin(k x_k) = -1$, và khi đó $f_k(x_k) \to x^2 - 1$. Vậy giới hạn epi là $x^2 - 1$.
3. $M_{\lambda f}(x) = x^2/(2 \lambda)$, và $f^* = 0$, nên $M_{\lambda^{-1} f^*}(x/\lambda) = \min_u \frac{\lambda}{2} (u - x/\lambda)^2 = 0$. Tổng là $x^2/(2 \lambda)$.
:::

::: answer chk:vrnl-descent
1. Với $x \ne 0$, $\partial_L f(x) = \{ \operatorname{sign} x \}$, nên $\operatorname{dist}(0, \partial_L f(x)) = 1$. Với $\varphi(s) = s$, $\eta = \infty$ và $U = \mathbb{R}$, vế trái của @eq:vrnl-kl bằng $1$.
2. Ở đây $x_{k+1} - x_k = -\gamma \nabla f(x_k)$. Theo @thm:cvxf-descent-lemma, $f(x_{k+1}) \le f(x_k) - \gamma \lVert \nabla f(x_k) \rVert^2 + \frac{L \gamma^2}{2} \lVert \nabla f(x_k) \rVert^2$, nên $a = 1/\gamma - L/2 > 0$. Với $w_{k+1} = \nabla f(x_{k+1})$, $\lVert w_{k+1} \rVert \le L \lVert x_{k+1} - x_k \rVert + \lVert \nabla f(x_k) \rVert$, nên $b = L + 1/\gamma$.
3. Bất đẳng thức KL chỉ đúng tại các điểm có $f(x) > f(\tilde x)$, và bước @eq:vrnl-length-step chia cho $\Delta_k$. Trong trường hợp $f(x_K) = \tilde f$ ta không dùng được cả hai, nhưng điều kiện 1 cho ngay kết luận.
:::

## Bài tập

::: solution exr:vrnl-clarke-max
Cả hai hàm đều không giảm và Lipschitz với hằng số $1$. Ngoài $0$ chúng thuộc lớp $C^1$, nên phần 7 của @prop:vrnl-clarke-properties cho $\partial_C f(x) = \{ 0 \}$ với $x < 0$ và $\{ 1 \}$ với $x > 0$, và $\partial_C g(x) = \{ 1 \}$ với $x < 0$ và $\{ 0 \}$ với $x > 0$.

Tại $0$, tính đơn điệu cho $0 \le f(y + t v) - f(y) \le t v$ với $v > 0$ và $t v \le f(y + t v) - f(y) \le 0$ với $v < 0$, và điều tương tự cho $g$. Vậy $f^\circ(0; v) \le \max(v, 0)$ và $g^\circ(0; v) \le \max(v, 0)$. Với $f$, $y = 0$ cho tỉ số $\max(v, 0)$. Với $g$ và $v > 0$, $y = -t v$ cho tỉ số $v$; với $v < 0$, $y = t \lvert v \rvert$ cho $0$. Vậy $f^\circ(0; v) = g^\circ(0; v) = \max(v, 0)$, và $\partial_C f(0) = \partial_C g(0) = [0, 1]$.

Với $\partial_L g(0)$: một dưới gradient Fréchet $v$ tại $0$ cần $0 \ge v u - o(u)$ với $u > 0$ và $u \ge v u - o(\lvert u \rvert)$ với $u < 0$. Hai điều này cho $v \le 0$ và $v \ge 1$, nên $\hat\partial g(0) = \varnothing$. Ở gần $0$ các dưới gradient Fréchet là $1$ với $x < 0$ và $0$ với $x > 0$. Vậy $\partial_L g(0) = \{ 0, 1 \}$, và $\operatorname{conv} \partial_L g(0) = [0, 1] = \partial_C g(0)$, đúng như @thm:vrnl-clarke-hull khẳng định.
:::

::: solution exr:vrnl-minus-abs
Một dưới gradient Fréchet $v$ tại $0$ cần $-\lvert u \rvert \ge v u - o(\lvert u \rvert)$. Với $u > 0$ điều này cho $v \le -1$, và với $u < 0$ nó cho $v \ge 1$. Vậy $\hat\partial f(0) = \varnothing$.

Trên đồ thị của hàm này là tập $\{ x : x_2 \ge -\lvert x_1 \rvert \}$ của ví dụ trong @sec:vrnl-normals, với $N_{\operatorname{epi} f}(0, 0) = \mathbb{R}_+ (-1, -1) \cup \mathbb{R}_+ (1, -1)$. Vectơ $(v, -1)$ thuộc nón này đúng khi $v = -1$ hoặc $v = 1$. Vậy $\partial_L f(0) = \{ -1, 1 \}$. Theo @exr:vrnl-clarke-minus, $\partial_C f(0) = -\partial_C \lvert \cdot \rvert (0) = [-1, 1]$, và tập này cũng là $\operatorname{conv} \partial_L f(0)$.
:::

::: solution exr:vrnl-square-corner
Hình vuông đóng và lồi, nên theo phần 5 của @prop:vrnl-limiting-subgradients, $\hat N_C(0) = N_C(0) = \{ v : v_1 \le 0 , \ v_2 \le 0 \}$.

Các nón chỉ phụ thuộc vào phần của tập ở gần điểm đang xét. Ở gần $0$ tập $S$ trùng với góc lõm $\mathbb{R}^2 \setminus (0, \infty)^2$ của @sec:vrnl-normals, nên $\hat N_S(0) = \{ 0 \}$ và $N_S(0) = \mathbb{R}_+ (1, 0) \cup \mathbb{R}_+ (0, 1)$. Tập lồi có nón Fréchet lớn hơn, và nón giới hạn của nó lồi.
:::

::: solution exr:vrnl-cube-map
Tại $0$: $F^{-1}(y) = \{ y^{1/3} \}$, nên với $x = 0$ bất đẳng thức @eq:vrnl-regular trở thành $\lvert y \rvert^{1/3} \le \kappa \lvert y \rvert$. Bất đẳng thức này không đúng với $y \ne 0$ nhỏ, dù $\kappa$ là số nào, vì $\lvert y \rvert^{-2/3} \to \infty$.

Tại $1$: $F$ thuộc lớp $C^1$, nên nó khả vi ngặt theo @prop:bder-c1-strict, với $A = F'(1) = 3$. Mỗi $y$ bằng $A x$ với $\lvert x \rvert = \lvert y \rvert / 3$, nên $c = \frac13$ là một hằng số của phần 2 của @thm:omap-open-mapping. @thm:vrnl-lyusternik-graves cho tính chính quy với mọi $\kappa > \frac13$.
:::

::: solution exr:vrnl-epi-intervals
Cho $x \notin [a, b]$ và $x_k \to x$. Khi đó $\operatorname{dist}(x, [a, b]) > 0$, và vì $a_k \to a$ và $b_k \to b$, $x_k \notin [a_k, b_k]$ với $k$ lớn. Vậy các giá trị dần tới $+\infty$, và cả hai điều kiện đều đúng tại $x$. Cho $x \in [a, b]$. Điều kiện thứ nhất đúng vì mọi giá trị đều không nhỏ hơn $0$. Các điểm $x_k = \min(\max(x, a_k), b_k) \in [a_k, b_k]$ dần tới $\min(\max(x, a), b) = x$, và $\iota_{[a_k, b_k]}(x_k) = 0$.

Với $\iota_{(0, 1/k)}$, giới hạn là $\iota_{\{ 0 \}}$. Tại $x \ne 0$, mỗi dãy $x_k \to x$ nằm ngoài $(0, 1/k)$ với $k$ lớn. Tại $0$ các giá trị không nhỏ hơn $0$, và $x_k = 1/(2 k)$ là một dãy khôi phục. Vậy giới hạn epi hữu hạn tại $0$, mặc dù mọi $\iota_{(0, 1/k)}$ có giá trị $+\infty$ tại $0$.
:::

::: solution exr:vrnl-clarke-minus
Đặt $y' = y + t v$. Khi đó $y' \to x$ khi $y \to x$ và $t \downarrow 0$, và
$$ \frac{-f(y + t v) + f(y)}{t} = \frac{f(y' - t v) - f(y')}{t} . $$
Lấy giới hạn trên thì được $(-f)^\circ(x; v) = f^\circ(x; -v)$. Vậy $\xi \in \partial_C (-f)(x)$ có nghĩa là $\langle v, \xi \rangle \le f^\circ(x; -v)$ với mọi $v$. Với $w = -v$ điều này trở thành $\langle w, -\xi \rangle \le f^\circ(x; w)$ với mọi $w$, tức là $-\xi \in \partial_C f(x)$.

Với $g = \lvert \cdot \rvert$, $\partial_L g(0) = \partial g(0) = [-1, 1]$ theo phần 5 của @prop:vrnl-limiting-subgradients, nên $-\partial_L g(0) = [-1, 1]$. Nhưng $\partial_L (-g)(0) = \{ -1, 1 \}$ theo @exr:vrnl-minus-abs.
:::

::: solution exr:vrnl-min-smooth
Cho $y$ ở gần $x$. Nếu $f_1(y) < f_2(y)$, thì $g = f_1$ ở gần $y$, và $\hat\partial g(y) = \{ \nabla f_1(y) \}$ theo @lem:vrnl-smooth-sum. Trường hợp $f_2(y) < f_1(y)$ cũng vậy. Nếu $f_1(y) = f_2(y)$ và $v \in \hat\partial g(y)$, thì $g \le f_i$ với đẳng thức tại $y$ cho $f_i(u) - f_i(y) - \langle v, u - y \rangle \ge g(u) - g(y) - \langle v, u - y \rangle$. Vậy $v \in \hat\partial f_i(y) = \{ \nabla f_i(y) \}$ với $i = 1, 2$.

Vậy mọi dưới gradient Fréchet ở gần $x$ đều là $\nabla f_1(y)$ hoặc $\nabla f_2(y)$ tại một điểm $y$ ở gần $x$. Vì $g$ liên tục, phần 1 của @prop:vrnl-limiting-subgradients cho $\partial_L g(x) \subseteq \{ \nabla f_1(x), \nabla f_2(x) \}$. Hàm $f_1 - f_2$ triệt tiêu tại $x$ với một gradient $d \ne 0$, nên $f_1 < f_2$ tại $x - t d$ và $f_1 > f_2$ tại $x + t d$ với $t > 0$ nhỏ. Tại các điểm này các dưới gradient là $\nabla f_1(x - t d) \to \nabla f_1(x)$ và $\nabla f_2(x + t d) \to \nabla f_2(x)$. Vậy cả hai gradient đều thuộc $\partial_L g(x)$. Hàm $g$ Lipschitz địa phương, và @thm:vrnl-clarke-hull cho $\partial_C g(x) = \operatorname{conv} \{ \nabla f_1(x), \nabla f_2(x) \}$.
:::

::: solution exr:vrnl-sphere
Đặt $F(x) = \lVert x \rVert^2 - 1$, một ánh xạ thuộc lớp $C^1$ với $F'(x) h = 2 \langle x, h \rangle$. Với $x \in S$ ánh xạ này là toàn ánh lên $\mathbb{R}$, và $F$ khả vi ngặt theo @prop:bder-c1-strict. @cor:vrnl-tangent-space cho $T_S(x) = \{ h : \langle x, h \rangle = 0 \}$.

Cho $v = \alpha x$. Với $u \in S$, $\langle v, u - x \rangle = \alpha (\langle x, u \rangle - 1) = -\frac{\alpha}{2} \lVert u - x \rVert^2$, nên $v \in \hat N_S(x)$. Ngược lại, cho $v \in \hat N_S(x)$, và viết $v = \alpha x + w$ với $\langle w, x \rangle = 0$. Nếu $w \ne 0$, đặt $e = w / \lVert w \rVert$ và $u_t = \cos t \, x + \sin t \, e \in S$. Khi đó $\langle v, u_t - x \rangle = \alpha (\cos t - 1) + \lVert w \rVert \sin t$ và $\lVert u_t - x \rVert = 2 \sin(t/2)$. Tỉ số dần tới $\lVert w \rVert > 0$ khi $t \downarrow 0$, mâu thuẫn. Vậy $\hat N_S(x) = \mathbb{R} x$. Một giới hạn của $v_k = \alpha_k x_k$ với $x_k \to x$ trong $S$ có $\alpha_k = \langle v_k, x_k \rangle \to \langle v, x \rangle$, nên $v = \langle v, x \rangle x$. Vậy $N_S(x) = \mathbb{R} x$.
:::

::: solution exr:vrnl-smooth-coderivative
Cho $F$ thuộc lớp $C^1$ trên một tập mở $U \ni \bar x$, và cho $W = U \times \mathbb{R}^m$. Ánh xạ $\Psi(x, y) = (x, y - F(x))$ là một song ánh thuộc lớp $C^1$ từ $W$ lên chính nó, với ánh xạ ngược $(x, z) \mapsto (x, z + F(x))$ cũng thuộc lớp $C^1$. Nó biến $G \cap W$ thành $U \times \{ 0 \}$, và ở gần $(\bar x, 0)$ tập này là không gian con $\mathbb{R}^n \times \{ 0 \}$. Theo phần 5 của @prop:vrnl-limiting-subgradients nón pháp tuyến của nó tại đó là $\{ 0 \} \times \mathbb{R}^m$. Đạo hàm là
$$ \Psi'(\bar x, \bar y) = \begin{pmatrix} I & 0 \\ -F'(\bar x) & I \end{pmatrix} , \qquad \Psi'(\bar x, \bar y)^{\mathsf T} (0, z) = (-F'(\bar x)^{\mathsf T} z, z) . $$
@lem:vrnl-diffeo cho $N_G(\bar x, \bar y) = \{ (-F'(\bar x)^{\mathsf T} z, z) : z \in \mathbb{R}^m \}$. Vậy $(v, -w) \in N_G(\bar x, \bar y)$ đúng khi $z = -w$ và $v = F'(\bar x)^{\mathsf T} w$.
:::

::: solution exr:vrnl-kappa-compute
Với hệ thứ nhất, $g(x) \le y$ có nghĩa là $-y_1 \le x_2 \le x_1^2 + y_2$, nên $\mathrm{Lo}(y, a) = -y_1$ và $\mathrm{Hi}(y, a) = a^2 + y_2$. Với hệ thứ hai, đặt $q = 2 + y_1 - a^2$. Phần của tập trên $a$ là rỗng khi $q < 0$. Trong trường hợp khác, $\mathrm{Lo}(y, a) = -\sqrt q$ và $\mathrm{Hi}(y, a) = \min(\sqrt q, 2 + y_2 - a)$.

Với $n = 7$, `KappaGrid` cho $5.5678$ khi $r = 0.1$ và $7.8103$ khi $r = 0.05$ đối với hệ thứ nhất. Nó cho $0.7071$ với cả hai bán kính đối với hệ thứ hai.

Trong hệ thứ nhất cả hai ràng buộc đều tích cực tại $0$, với các gradient $(0, -1)$ và $(0, 1)$. Không có $d$ nào thỏa mãn $-d_2 < 0$ và $d_2 < 0$, nên MFCQ không đúng, và theo @cor:vrnl-mfcq hệ này không chính quy. Cặp điểm lưới $x = 0$, $y = (0, -r/3)$ cho thấy sự tăng. Tập nghiệm là $\{ 0 \le x_2 \le x_1^2 - r/3 \}$, cách $0$ một khoảng $\sqrt{r/3}$, còn phần dư là $r/3$. Tỉ số là $\sqrt{3/r}$, tức là $5.477$ và $7.746$, và các giá trị trên lưới tăng khoảng $\sqrt 2$ lần khi $r$ giảm một nửa.

Trong hệ thứ hai cả hai ràng buộc đều tích cực tại $(1, 1)$, với các gradient song song $(2, 2)$ và $(1, 1)$. Hướng $d = (-1, -1)$ cho $-4 < 0$ và $-2 < 0$, nên MFCQ đúng và hệ này chính quy, mặc dù các gradient phụ thuộc tuyến tính. Cặp điểm lưới $x = (1, 1)$, $y = (r, -r)$ cho phần dư $r$. Nghiệm gần nhất là $(1 - r/2, 1 - r/2)$, cách một khoảng $r/\sqrt 2$, và điều này cho tỉ số $1/\sqrt 2$.
:::

::: solution exr:vrnl-exact-penalty
Lấy $U$, $V$ của @eq:vrnl-regular với $0 \in V$, và $\delta > 0$ sao cho $f$ Lipschitz với hằng số $L$ trên $B(\bar x, \delta)$ và $f(z) \ge f(\bar x)$ với $z \in F^{-1}(0) \cap B(\bar x, \delta)$. Cố định $\kappa'$ với $\kappa < \kappa'$ và $L \kappa' < \mu$. Vì $F$ liên tục với $F(\bar x) = 0$, có $\rho \le \delta/2$ với $B(\bar x, \rho) \subseteq U$ và $\kappa' \lVert F(x) \rVert < \delta/2$ khi $\lVert x - \bar x \rVert < \rho$.

Cho $\lVert x - \bar x \rVert < \rho$. Nếu $F(x) = 0$, thì $f(x) \ge f(\bar x)$. Trong trường hợp khác, $\operatorname{dist}(x, F^{-1}(0)) \le \kappa \lVert F(x) \rVert < \kappa' \lVert F(x) \rVert$, nên có $z \in F^{-1}(0)$ với $\lVert x - z \rVert < \kappa' \lVert F(x) \rVert < \delta/2$. Khi đó $z \in B(\bar x, \delta)$ và
$$ f(x) + \mu \lVert F(x) \rVert \ge f(z) - L \lVert x - z \rVert + \mu \lVert F(x) \rVert \ge f(\bar x) + (\mu - L \kappa') \lVert F(x) \rVert \ge f(\bar x) . $$
:::

::: solution exr:vrnl-penalty-epi
Đặt $f_k = f + k \operatorname{dist}(\cdot, C)^2$ và $g = f + \iota_C$. Với điều kiện thứ hai, lấy $x_k = x$. Nếu $x \in C$, thì $f_k(x) = f(x) = g(x)$. Nếu $x \notin C$, thì $g(x) = +\infty$ và không có gì phải chứng minh.

Với điều kiện thứ nhất, cho $x_k \to x$. Nếu $x \in C$, thì $f_k(x_k) \ge f(x_k)$, và tính nửa liên tục dưới cho $\liminf f_k(x_k) \ge f(x) = g(x)$. Nếu $x \notin C$, thì $\operatorname{dist}(x_k, C) \to \operatorname{dist}(x, C) > 0$, và $f$ bị chặn dưới ở gần $x$ vì nó nửa liên tục dưới với giá trị trong $(-\infty, +\infty]$. Vậy $f_k(x_k) \to +\infty = g(x)$.
:::

::: solution exr:vrnl-everywhere-square
Hàm dưới dấu tích phân có giá trị tuyệt đối $1$, nên $\lvert f(x) - f(y) \rvert \le \lvert x - y \rvert$. Theo định lý Lebesgue có một tập có độ đo không $N$ sao cho ngoài $N$, $f$ khả vi với $f' = 1$ trên $E$ và $f' = -1$ ngoài $E$. Cố định $x$. Mỗi khoảng $(x - 1/k, x + 1/k)$ gặp $E \setminus N$ và $(\mathbb{R} \setminus E) \setminus N$, vì các tập này có độ đo dương trong khoảng đó. Vậy có $x_k \to x$ ngoài $N$ với $f'(x_k) = 1$, và $x_k' \to x$ ngoài $N$ với $f'(x_k') = -1$. Mọi giới hạn của các đạo hàm ngoài $N$ đều thuộc $\{ -1, 1 \}$. @thm:vrnl-gradient-formula cho $\partial_C f(x) = \operatorname{conv} \{ -1, 1 \} = [-1, 1]$.

Để dựng $E$, liệt kê các khoảng mở có đầu mút hữu tỉ thành $I_1, I_2, \dots$. Giả sử đã chọn được các tập đóng không đâu trù mật rời nhau $A_1, B_1, \dots, A_{j-1}, B_{j-1}$ có độ đo dương. Hợp của chúng đóng và không đâu trù mật, nên $I_j$ trừ đi hợp đó chứa một khoảng mở $J$. Chọn trong $J$ hai tập đóng không đâu trù mật rời nhau $A_j$, $B_j$ có độ đo dương, chẳng hạn hai tập Cantor có độ đo dương trong hai nửa của $J$. Đặt $E = \bigcup_j A_j$. Mỗi khoảng mở $I$ chứa một $I_j$ nào đó, và $E \cap I \supseteq A_j$ và $I \setminus E \supseteq B_j$ có độ đo dương.
:::

::: solution exr:vrnl-perturbation
Đặt $\bar y = F(\bar x)$ và $G = F + g$. Cố định $\kappa' > \kappa$ với $q = \kappa' \mu < 1$. Cho $U \supseteq B(\bar x, \alpha)$ và $V \supseteq B(\bar y, \beta)$ là các lân cận của @eq:vrnl-regular với $\kappa$, và cho $g$ Lipschitz với hằng số $\mu$ trên $B(\bar x, \alpha)$. Thu nhỏ $\alpha$ để $\mu \alpha < \beta$. Theo tính liên tục của $G$, chọn $\varepsilon > 0$ đủ nhỏ để $\lVert x - \bar x \rVert < \varepsilon$ và $\lVert y - G(\bar x) \rVert < \varepsilon$ cho $r_0 = \lVert G(x) - y \rVert$ với $\varepsilon + \kappa' r_0 / (1 - q) < \alpha$ và $\varepsilon + \mu \alpha < \beta$.

Cố định $x$, $y$ như vậy, và đặt $x_0 = x$. Cho $x_0, \dots, x_j$ nằm trong $B(\bar x, \alpha)$. Khi đó $y_j = y - g(x_j)$ có $\lVert y_j - \bar y \rVert \le \lVert y - G(\bar x) \rVert + \lVert g(\bar x) - g(x_j) \rVert < \varepsilon + \mu \alpha < \beta$, nên $y_j \in V$. Nếu $x_j \in F^{-1}(y_j)$, thì $G(x_j) = y$, và ta dừng. Trong trường hợp khác, @eq:vrnl-regular cho $x_{j+1} \in F^{-1}(y_j)$ với $\lVert x_{j+1} - x_j \rVert \le \kappa' \lVert F(x_j) - y_j \rVert = \kappa' \lVert G(x_j) - y \rVert$. Với $j \ge 1$, $F(x_j) = y - g(x_{j-1})$, nên
$$ \lVert G(x_j) - y \rVert = \lVert g(x_j) - g(x_{j-1}) \rVert \le \mu \lVert x_j - x_{j-1} \rVert , \qquad \lVert x_{j+1} - x_j \rVert \le q \lVert x_j - x_{j-1} \rVert . $$
Vậy $\lVert x_{j+1} - x_j \rVert \le q^j \kappa' r_0$, và $\lVert x_{j+1} - x \rVert \le \kappa' r_0 / (1 - q)$. Khi đó $\lVert x_{j+1} - \bar x \rVert < \varepsilon + \kappa' r_0 / (1 - q) < \alpha$, và phép quy nạp đi tiếp được. Dãy này là dãy Cauchy, với một giới hạn $z$ trong $B(\bar x, \alpha)$. Theo tính liên tục $F(z) = y - g(z)$, nên $G(z) = y$, và
$$ \operatorname{dist}(x, G^{-1}(y)) \le \lVert z - x \rVert \le \frac{\kappa'}{1 - \kappa' \mu} \lVert G(x) - y \rVert . $$
Khi $\kappa' \downarrow \kappa$, hằng số $\kappa'/(1 - \kappa' \mu)$ giảm tới $\kappa/(1 - \kappa \mu)$.
:::

::: solution exr:vrnl-product-set
1. Tập $C$ là hợp của hai góc phần tư đóng $\{ x_1 \ge 0 \ge x_2 \}$ và $\{ x_1 \le 0 \le x_2 \}$. Nó chứa $(\pm t, 0)$ và $(0, \pm t)$, nên $\hat N_C(0) = \{ 0 \}$ như trong @exr:vrnl-square-corner. Tại $(t, 0)$ với $t > 0$ tập này về mặt địa phương là $\{ x_2 \le 0 \}$, với các pháp tuyến $\mathbb{R}_+ (0, 1)$. Tại $(-t, 0)$ nó là $\{ x_2 \ge 0 \}$, với $\mathbb{R}_+ (0, -1)$. Tại $(0, t)$ nó là $\{ x_1 \le 0 \}$, với $\mathbb{R}_+ (1, 0)$, và tại $(0, -t)$ nó là $\{ x_1 \ge 0 \}$, với $\mathbb{R}_+ (-1, 0)$. Tại các điểm trong, pháp tuyến duy nhất là $0$. Vậy $N_C(0) = \{ v : v_1 v_2 = 0 \}$, tức là hai trục. Nó chứa $(1, 0)$ và $(0, 1)$ nhưng không chứa tổng của chúng, nên nó không lồi.
2. Đồ thị của ánh xạ này chính là trên đồ thị của $h(x) = x_1 x_2$, một tập đóng. Ánh xạ $\Psi(x, y) = (x, y - h(x))$ biến nó thành $\mathbb{R}^2 \times [0, \infty)$, và nón pháp tuyến của tập này tại $(0, 0)$ là $\{ 0 \} \times (-\infty, 0]$. Vì $\nabla h(0) = 0$, $\Psi'(0, 0) = I$, và @lem:vrnl-diffeo cho $N_{\operatorname{gra} F}(0, 0) = \{ 0 \} \times (-\infty, 0]$. Vậy $(v, -w)$ là một pháp tuyến đúng khi $v = 0$ và $w \ge 0$, và $0 \in D^* F(0 \mid 0)(1)$. Theo @thm:vrnl-mordukhovich, $F$ không chính quy mêtric. Tính trực tiếp, $F^{-1}(-\varepsilon) = \{ x_1 x_2 \le -\varepsilon \}$, và $\lVert x \rVert^2 \ge 2 \lvert x_1 x_2 \rvert$ cho khoảng cách $\sqrt{2 \varepsilon}$ từ $0$, đạt được tại $(\sqrt\varepsilon, -\sqrt\varepsilon)$. Vì $\operatorname{dist}(-\varepsilon, F(0)) = \varepsilon$, tỉ số $\sqrt{2/\varepsilon}$ không bị chặn.
:::

::: solution exr:vrnl-distance
1. Cho $v \in \hat\partial d_C(x)$. Với $u \in C$, $d_C(u) = 0$, nên $\langle v, u - x \rangle \le o(\lVert u - x \rVert)$ và $v \in \hat N_C(x)$. Với $u = x + t v$, $d_C(u) \le t \lVert v \rVert$ cho $t \lVert v \rVert \ge t \lVert v \rVert^2 - o(t)$, nên $\lVert v \rVert \le 1$. Ngược lại, cho $v \in \hat N_C(x)$ với $\lVert v \rVert \le 1$. Với $u$ ở gần $x$, lấy một điểm gần nhất $p_u \in C$; điểm này tồn tại vì $C$ đóng. Khi đó $\lVert p_u - x \rVert \le \lVert p_u - u \rVert + \lVert u - x \rVert \le 2 \lVert u - x \rVert$, và
$$ \langle v, u - x \rangle = \langle v, u - p_u \rangle + \langle v, p_u - x \rangle \le d_C(u) + o(\lVert u - x \rVert) . $$
Vậy $v \in \hat\partial d_C(x)$.
2. Cho $p$ là một điểm gần nhất, và $u_t = x + t(p - x)$ với $t \in [0, 1]$. Khi đó $d_C(u_t) \le \lVert u_t - p \rVert = (1 - t) d_C(x)$, nên $-t d_C(x) \ge d_C(u_t) - d_C(x) \ge t \langle v, p - x \rangle - o(t)$. Suy ra $\langle v, x - p \rangle \ge d_C(x) = \lVert x - p \rVert$. Vì $d_C$ là $1$-Lipschitz, $\lVert v \rVert \le 1$, và đẳng thức trong bất đẳng thức Cauchy-Schwarz cho $v = (x - p)/d_C(x)$. Với $u \in C$, khai triển $\lVert x - u \rVert^2 \ge \lVert x - p \rVert^2$ thì được $\langle x - p, u - p \rangle \le \frac12 \lVert u - p \rVert^2$, nên $x - p \in \hat N_C(p)$.
3. Cho $v_k \in \hat\partial d_C(x_k)$, $x_k \to \bar x$ và $v_k \to v$. Nếu $x_k \in C$, thì $v_k \in \hat N_C(x_k) \cap \overline{B}$ theo phần 1. Nếu $x_k \notin C$, thì theo phần 2, $v_k$ là một bội dương của một pháp tuyến Fréchet tại một điểm gần nhất $p_k$, với $\lVert p_k - \bar x \rVert \le 2 \lVert x_k - \bar x \rVert$, và $\lVert v_k \rVert = 1$. Trong cả hai trường hợp $v_k \in \hat N_C(c_k) \cap \overline{B}$ với $c_k \to \bar x$ trong $C$, nên $v \in N_C(\bar x) \cap \overline{B}$. Theo phần 1 của @prop:vrnl-limiting-subgradients, $\partial_L d_C(\bar x) \subseteq N_C(\bar x) \cap \overline{B}$. Ngược lại, cho $v = \lim v_k$ với $v_k \in \hat N_C(x_k)$, $x_k \to \bar x$ trong $C$, và $\lVert v \rVert \le 1$. Khi đó $v_k / \max(1, \lVert v_k \rVert) \in \hat\partial d_C(x_k)$ theo phần 1, nó dần tới $v$, và $d_C(x_k) = 0 = d_C(\bar x)$. Vậy $v \in \partial_L d_C(\bar x)$.
:::

::: solution exr:vrnl-kl-rate
Ta dùng ký hiệu của chứng minh của @thm:vrnl-finite-length. Trong trường hợp B, cho $k \ge N$.

1. Ở đây $\varphi'(s) = c$, và @eq:vrnl-kl cùng với điều kiện 2 cho $1 \le c b \Delta_k$ với $k \ge N$. Điều này mâu thuẫn với $\Delta_k \to 0$. Vậy trường hợp B không thể xảy ra, và trường hợp A nói rằng dãy là hằng kể từ một chỉ số nào đó.
2. Trong trường hợp A, $S_k = 0$ với $k$ lớn. Trong trường hợp B, cộng các bất đẳng thức @eq:vrnl-length-step kể từ chỉ số $k$, với $\Phi_i \to 0$, thì được $2 S_k \le \Delta_k + S_k + \frac{b}{a} \Phi_k$, nên $S_k \le \Delta_k + \frac{b}{a} \Phi_k$. Bất đẳng thức KL cho $1 \le c (1 - \theta) r_k^{-\theta} b \Delta_k$, nên $r_k^\theta \le c (1 - \theta) b \Delta_k$. Với $r_k < 1$ và $\theta \le \frac12$ ta có $r_k^{1 - \theta} \le r_k^\theta$, nên $\Phi_k = c r_k^{1 - \theta} \le c^2 (1 - \theta) b \Delta_k$. Suy ra $S_k \le M \Delta_k = M (S_{k-1} - S_k)$, tức là $S_k \le \frac{M}{1 + M} S_{k-1}$. Vậy $S_k \le C q^k$ với $q = M/(1 + M)$, và $\lVert x_k - \tilde x \rVert \le S_k$.
:::

::: solution exr:vrnl-mexican-hat
1. Vì $0 \le g(r) < 1$ với $r < 1$, $1 - g \sin(\theta - s) \ge 1 - g > 0$, và $e^{-s} > 0$. Vậy $f > 0$ bên trong hình tròn và $f = 0$ trên đường tròn.
2. Đặt $u = \theta - s(r)$. Trên đường cong, $u = 0$, và
$$ \partial_r f = -s' e^{-s} (1 - g) , \qquad \partial_\theta f = -e^{-s} g . $$
Dòng $x' = -\nabla f(x)$ trong tọa độ cực là $r' = -\partial_r f$ và $\theta' = -r^{-2} \partial_\theta f$. Cho $r(t)$ là nghiệm của phương trình vô hướng $r' = s'(r) e^{-s(r)} (1 - g(r))$, và đặt $\theta(t) = s(r(t))$. Khi đó $\theta' = s' r' = s'^2 e^{-s} (1 - g)$, và đại lượng này bằng $e^{-s} g / r^2$ đúng khi $g/(1 - g) = r^2 s'^2$. Ở đây $1 - g = (1 - r^2)^4 / (4 r^4 + (1 - r^2)^4)$, nên $g/(1 - g) = 4 r^4 / (1 - r^2)^4$, và từ $s' = 2 r / (1 - r^2)^2$ ta được cùng giá trị đó cho $r^2 s'^2$. Theo tính duy nhất, $(r(t), \theta(t))$ là đường gradient, và $r' > 0$.
3. Nghiệm ở lại trong hình tròn đóng, nên nó tồn tại với mọi $t \ge 0$. Nó không thể tới đường tròn tại một thời điểm hữu hạn $T$: các điểm của đường tròn là điểm tới hạn, và theo tính duy nhất nghiệm đi qua $x(T)$ sẽ là hằng. Vậy $r(t) < 1$ tăng tới một giới hạn $r^* \le 1$. Nếu $r^* < 1$, thì $r' = s' e^{-s} (1 - g)$ bị chặn dưới bởi một số dương trên $[r_0, r^*]$, và điều này không thể xảy ra. Vậy $r(t) \to 1$ và $\theta(t) = s(r(t)) \to \infty$, và mọi điểm của đường tròn là một điểm giới hạn. Độ dài không nhỏ hơn $\int r \theta' \, dt \ge r_0 \int_0^\infty \theta' \, dt = \infty$.
4. Cho $p$ là một điểm của đường tròn, và giả sử @eq:vrnl-kl đúng tại $p$ với $\eta$, $U \supseteq B(p, \rho)$ với $\rho < 1$, và $\varphi$. Vì $f$ thuộc lớp $C^1$, $\partial_L f = \{ \nabla f \}$. Khi $x(t) \in B(p, \rho)$ và $0 < f(x(t)) < \eta$,
$$ \frac{d}{dt} \varphi(f(x(t))) = -\varphi'(f(x(t))) \lVert \nabla f(x(t)) \rVert^2 \le -\lVert \nabla f(x(t)) \rVert = -\lVert x'(t) \rVert . $$
Vì $f(x(t)) = e^{-s(r(t))} \to 0$, chọn $T$ với $f(x(t)) < \eta$ và $\varphi(f(x(t))) < \rho/2$ với $t \ge T$. Vì $p$ là một điểm giới hạn, có $t_1 \ge T$ với $x(t_1) \in B(p, \rho/2)$. Vì $r \to 1$ và $\theta \to \infty$, sau đó đường cong tới gần $-p$, cách $p$ một khoảng xấp xỉ $2 > \rho$. Vậy nó ra khỏi $B(p, \rho)$, và ta gọi $t_2$ là thời điểm thoát đầu tiên sau $t_1$. Cung trên $[t_1, t_2]$ có độ dài không nhỏ hơn $\rho/2$, và theo bất đẳng thức trên, không vượt quá $\varphi(f(x(t_1))) < \rho/2$. Mâu thuẫn này cho thấy tính chất KL không đúng tại $p$.
:::

::: solution exr:vrnl-lean
Ta lấy $\varepsilon/2$ cho mỗi hàm, lấy số nhỏ hơn trong hai số $\delta$, và cộng hai cận.

```lean
import Mathlib

def ClarkeBound {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    (f : E → ℝ) (x v : E) (c : ℝ) : Prop :=
  ∀ ε > 0, ∃ δ > 0, ∀ y, ‖y - x‖ < δ → ∀ t : ℝ, 0 < t → t < δ →
    (f (y + t • v) - f y) / t ≤ c + ε

theorem ClarkeBound.add {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
    {f g : E → ℝ} {x v : E} {a b : ℝ}
    (hf : ClarkeBound f x v a) (hg : ClarkeBound g x v b) :
    ClarkeBound (f + g) x v (a + b) := by
  intro ε hε
  obtain ⟨δ₁, hδ₁, h₁⟩ := hf (ε / 2) (by positivity)
  obtain ⟨δ₂, hδ₂, h₂⟩ := hg (ε / 2) (by positivity)
  refine ⟨min δ₁ δ₂, lt_min hδ₁ hδ₂, fun y hy t ht htδ => ?_⟩
  have e1 := h₁ y (lt_of_lt_of_le hy (min_le_left _ _)) t ht (lt_of_lt_of_le htδ (min_le_left _ _))
  have e2 := h₂ y (lt_of_lt_of_le hy (min_le_right _ _)) t ht (lt_of_lt_of_le htδ (min_le_right _ _))
  have : ((f + g) (y + t • v) - (f + g) y) / t
      = (f (y + t • v) - f y) / t + (g (y + t • v) - g y) / t := by
    simp only [Pi.add_apply]; ring
  rw [this]; linarith
```
:::
