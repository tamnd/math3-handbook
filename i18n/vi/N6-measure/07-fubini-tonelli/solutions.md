---
title: Lời giải
source: content/N6-measure/07-fubini-tonelli/solutions.md
source_hash: "d6911513"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:fub-rectangles
1. Với $0 \le x \le 1$, $E_x = [0, x]$, và $E_x = \emptyset$ với các $x$ khác. Với $0 \le y \le 1$, $E^y = [y, 1]$, và $E^y = \emptyset$ với các $y$ khác.
2. Đường chéo là tập không điểm của ánh xạ liên tục $(x, y) \mapsto x - y$, nên nó đóng. Theo @prop:fub-borel-plane nó nằm trong $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R})$.
3. Có. Ánh xạ $(x, y) \mapsto x - y$ liên tục và $\mathbb{Q}$ là một tập Borel, nên $\{f = 1\}$ là một tập Borel. Lát cắt $f_x$ là hàm chỉ thị của $x + \mathbb{Q}$, một tập đếm được. Vậy $\int f_x \, dm = 0$ với mọi $x$.
:::

::: answer chk:fub-product-measure
1. Mỗi điểm có khối lượng $\frac12 \cdot \frac12 = \frac14$, nên đáp số là $\frac34$.
2. Ở bước cho phần bù. Hiệu $\nu(Y) - \nu(E_x)$ cần $\nu(Y) < \infty$, và các tích phân chỉ trừ được cho nhau khi chúng hữu hạn. Vậy ở đó $\mu$ cũng phải hữu hạn.
3. $\int_0^1 m(E_x) \, dx = \int_0^1 x \, dx = \frac12$, và $\int_0^1 m(E^y) \, dy = \int_0^1 (1 - y) \, dy = \frac12$.
:::

::: answer chk:fub-tonelli
1. $\int_0^1 (x + y)^2 \, dx = \frac{(1 + y)^3 - y^3}{3} = \frac13 + y + y^2$, và tích phân của nó theo $y$ là $\frac13 + \frac12 + \frac13 = \frac76$. Theo tính đối xứng, thứ tự kia cũng cho $\frac76$.
2. Hàm dưới dấu tích phân dương và liên tục, nên định lý Tonelli áp dụng được. Tích phân bên trong là $\int_0^1 (x + y)^{-3/2} \, dx = 2 y^{-1/2} - 2 (1 + y)^{-1/2}$, và tích phân của nó theo $y$ là $\big[ 4 \sqrt y - 4 \sqrt{1 + y} \big]_0^1 = 8 - 4 \sqrt 2 \approx 2.34$.
3. Chứng minh dùng các hàm đơn giản $\varphi_n \ge 0$ tăng tới $f$, và định lý hội tụ đơn điệu. Cả hai đều cần $f \ge 0$. Với một hàm có cả hai dấu, các tích phân còn có thể là $\infty - \infty$.
:::

::: answer chk:fub-fubini
1. $|f| \le (x + y) e^{-x - y}$, và theo định lý Tonelli $\int (x + y) e^{-x - y} = 2 \int_0^\infty x e^{-x} \, dx \int_0^\infty e^{-y} \, dy = 2$. Vậy $f$ khả tích. Khi đó $\int f = \int\!\!\int x e^{-x - y} - \int\!\!\int y e^{-x - y} = 1 - 1 = 0$.
2. Với $x$ trong một tập $\mu$-không, $f_x$ không nhất thiết khả tích. Khi đó $\int f_x^+ \, d\nu$ và $\int f_x^- \, d\nu$ có thể cùng bằng $\infty$, và hiệu của chúng không có nghĩa.
3. Với các phép chiếu $\pi_1(x, y) = x$ và $\pi_2(x, y) = y$, hàm $h$ là tích của $f \circ \pi_1$ và $g \circ \pi_2$, nên nó đo được. Định lý Tonelli cho $\int |h| = \int |f| \int |g| < \infty$. Khi đó @eq:fub-fubini cho $\int h = \int f(x) \big( \int g \big) dx = \int f \int g$.
:::

::: answer chk:fub-counterexamples
1. Hàng $m$ chứa $b_{mm} = 1$ và $b_{m, m+1} = -1$, với tổng $0$. Cột $1$ chỉ chứa $b_{11} = 1$, và cột $n \ge 2$ chứa $b_{n-1, n} = -1$ và $b_{nn} = 1$. Vậy tổng theo hàng là $0$, và tổng theo cột là $1$. Bảng này là chuyển vị của $a_{mn}$, và các kết quả đổi chỗ cho nhau.
2. Theo quy tắc đạo hàm của thương, $\frac{\partial}{\partial y} \frac{y}{x^2 + y^2} = \frac{(x^2 + y^2) - 2 y^2}{(x^2 + y^2)^2} = \frac{x^2 - y^2}{(x^2 + y^2)^2}$.
3. Không tích phân nào. Mỗi tích phân là một câu trả lời hợp lý cho một thứ tự, và hai tích phân khác nhau. Độ đo tích của @thm:fub-product-measure cần cả hai độ đo σ-hữu hạn, và độ đo đếm trên $[0, 1]$ thì không.
:::

::: answer chk:fub-uses
1. Với $0 \le t < 1$, $\{x \in [0, 1] : x^2 > t\} = (\sqrt t, 1]$, có độ đo $1 - \sqrt t$. Với $t \ge 1$ tập này rỗng. Vậy $\int_0^1 x^2 \, dx = \int_0^1 (1 - \sqrt t) \, dt = 1 - \frac23 = \frac13$.
2. $(\mathbf{1}_{[0, 1]} * \mathbf{1}_{[0, 2]})(x) = m\big([x - 1, x] \cap [0, 2]\big)$. Hàm này bằng $x$ trên $[0, 1]$, $1$ trên $[1, 2]$, $3 - x$ trên $[2, 3]$ và $0$ ở những chỗ khác. Tích phân của nó là $\frac12 + 1 + \frac12 = 2 = 1 \cdot 2$, như @eq:fub-convolution nói.
3. Ở bước đổi thứ tự của $x$ và $s$. Định lý Tonelli cho phép điều đó mà không cần kiểm tra khả tích, vì hàm dưới dấu tích phân dương.
:::

::: answer chk:fub-link-p1
1. $U_3$ nhận các chữ số $d_r$ với $r = 8 (2j + 1)$, tức là $d_8, d_{24}, d_{40}, \dots$.
2. Các chữ số là $d_1 = 1$, $d_2 = 0$, $d_3 = 1$, $d_4 = 1$, $d_5 = 0$, $d_6 = 1$. $U_0$ bắt đầu bằng $d_1, d_3 = 1, 1$, và $U_1$ bắt đầu bằng $d_2, d_6 = 0, 1$.
3. $\mathbb{E}[X] = 2$. Ngoài ra $\mathbb{P}(X > t) = 1$ trên $[0, 1)$, $\frac23$ trên $[1, 2)$, $\frac13$ trên $[2, 3)$ và $0$ sau đó. Tích phân là $1 + \frac23 + \frac13 = 2$.
:::

::: answer chk:fub-strong-law
1. Các $X_i$ đều có cùng một phân phối, nên $\mathbb{P}(X_i > i) = \mathbb{P}(X_1 > i)$.
2. $1.5^n$ là $1.5$, $2.25$, $3.375$, $5.06$, $7.59$, nên $k_1, \dots, k_5 = 1, 2, 3, 5, 7$. Các $k_n$ tăng như $\alpha^n$, nên chỉ khoảng $\log_\alpha N$ số trong chúng là $\le N$. Điều này làm cho $\sum_n 1/k_n^2$ theo các $k_n \ge i$ nhỏ cỡ $c / i^2$.
3. Ở Bước 1, @prop:fub-tail-formula cần $X_1 \ge 0$. Ở Bước 2, $X_1 \mathbf{1}_{\{X_1 \le i\}}$ tăng theo $i$ chỉ khi $X_1 \ge 0$. Ở Bước 3, chặn $X_1^2 \cdot \frac{2}{\max(X_1, 1)} \le 2 X_1$ dùng $X_1 \ge 0$. Ở Bước 4, $T_m$ tăng theo $m$ vì $Y_i \ge 0$.
:::

## Bài tập

::: solution exr:fub-disc
Với $|x| \le 1$, $E_x = \big[-\sqrt{1 - x^2}, \sqrt{1 - x^2}\big]$, và $E_x = \emptyset$ với $|x| > 1$. Tương tự $E^y = \big[-\sqrt{1 - y^2}, \sqrt{1 - y^2}\big]$ với $|y| \le 1$. Vậy
$$ m_2(E) = \int_{-1}^{1} 2 \sqrt{1 - x^2} \, dx = \pi , $$
vì $\int_{-1}^1 \sqrt{1 - x^2} \, dx$ là diện tích $\frac{\pi}{2}$ của một nửa hình tròn. Với $x = \sin \theta$ nó là $\int_{-\pi/2}^{\pi/2} \cos^2 \theta \, d\theta = \frac{\pi}{2}$.
:::

::: solution exr:fub-xy-triangle
Trên hình vuông, cả hai thứ tự đều cho $\int_0^1 x \, dx \int_0^1 y \, dy = \frac14$. Trên tam giác,
$$ \int_0^1 x \Big( \int_0^x y \, dy \Big) dx = \int_0^1 \frac{x^3}{2} \, dx = \frac18, \qquad \int_0^1 y \Big( \int_y^1 x \, dx \Big) dy = \int_0^1 \frac{y - y^3}{2} \, dy = \frac12 \Big( \frac12 - \frac14 \Big) = \frac18 . $$
:::

::: solution exr:fub-dirac-product
Với một hình chữ nhật, $(\delta_a \otimes \delta_b)(A \times B) = \delta_a(A) \delta_b(B)$, bằng $1$ khi $a \in A$ và $b \in B$, và bằng $0$ trong các trường hợp còn lại. Đây là $\delta_{(a, b)}(A \times B)$. Hai độ đo hữu hạn này bằng nhau trên π-hệ các hình chữ nhật, π-hệ này chứa $X \times Y$ và sinh ra $\mathcal{A} \otimes \mathcal{B}$. Vậy chúng bằng nhau theo @thm:salg-uniqueness.

Với phần thứ hai, định lý Tonelli với $\mu = \delta_a$ cho $\int f \, d(\delta_a \otimes \nu) = \int_X g \, d\delta_a$ với $g(x) = \int f(x, y) \, d\nu(y)$. Với một hàm đo được $g \ge 0$, $\int g \, d\delta_a = g(a)$. Điều này rõ với $g$ đơn giản, và nó suy ra cho mọi $g \ge 0$ theo @thm:mct-monotone. Vậy tích phân bằng $g(a) = \int f(a, y) \, d\nu(y)$.
:::

::: solution exr:fub-rectangle-algebra
Gọi $\mathcal{E}$ là họ các hợp rời hữu hạn của các hình chữ nhật đo được. Nó chứa $X \times Y$.

- Hai hình chữ nhật giao nhau theo một hình chữ nhật: $(A \times B) \cap (A' \times B') = (A \cap A') \times (B \cap B')$. Vậy nếu $E = \bigcup_i R_i$ và $F = \bigcup_j S_j$ nằm trong $\mathcal{E}$, thì $E \cap F = \bigcup_{i, j} (R_i \cap S_j)$ là một hợp rời hữu hạn của các hình chữ nhật, và nằm trong $\mathcal{E}$.
- Phần bù của một hình chữ nhật là $(A \times B)^c = (A^c \times Y) \cup (A \times B^c)$, một hợp rời của hai hình chữ nhật. Vậy với $E = \bigcup_i R_i$ trong $\mathcal{E}$, $E^c = \bigcap_i R_i^c$ là một giao hữu hạn của các tập thuộc $\mathcal{E}$. Theo ý đầu, nó nằm trong $\mathcal{E}$.

Một họ chứa $X \times Y$ và đóng với phần bù và giao hữu hạn thì cũng đóng với hợp hữu hạn, vì $E \cup F = (E^c \cap F^c)^c$. Vậy $\mathcal{E}$ là một đại số.
:::

::: solution exr:fub-bad-cube
Với $x > 0$ cố định,
$$ \frac{\partial}{\partial y} \frac{y}{(x + y)^2} = \frac{(x + y) - 2y}{(x + y)^3} = \frac{x - y}{(x + y)^3} = f(x, y) . $$
Vậy $\int_0^1 f(x, y) \, dy = \frac{1}{(1 + x)^2}$, và $\int_0^1 \frac{dx}{(1 + x)^2} = 1 - \frac12 = \frac12$. Vì $f(y, x) = -f(x, y)$, thứ tự kia cho $-\frac12$. Hàm này liên tục và độ đo Lebesgue là σ-hữu hạn. Vậy điều kiện bị vi phạm là tính khả tích: $\int |f| \, dm_2 = \infty$. Nếu $f$ khả tích, @thm:fub-fubini sẽ cho hai đáp số bằng nhau.
:::

::: solution exr:fub-power-log
Với $0 < x < 1$, $\frac{\partial}{\partial y} x^y = x^y \ln x$, nên
$$ \frac{x^b - x^a}{\ln x} = \int_a^b x^y \, dy . $$
Hàm $x^y$ liên tục và dương trên $(0, 1) \times [a, b]$. Theo định lý Tonelli,
$$ \int_0^1 \frac{x^b - x^a}{\ln x} \, dx = \int_a^b \Big( \int_0^1 x^y \, dx \Big) dy = \int_a^b \frac{dy}{1 + y} = \ln \frac{1 + b}{1 + a} . $$
:::

::: solution exr:fub-sinc
Với $x > 0$, $\int_0^\infty e^{-xy} \, dy = \frac1x$. Hàm $e^{-xy} \sin x$ liên tục, và theo định lý Tonelli
$$ \int_0^R \int_0^\infty e^{-xy} |\sin x| \, dy \, dx = \int_0^R \frac{|\sin x|}{x} \, dx \le R . $$
Vậy hàm này khả tích trên $(0, R) \times (0, \infty)$, và định lý Fubini cho phép dùng thứ tự kia. Theo đạo hàm theo $x$ của $-e^{-yx} \frac{y \sin x + \cos x}{1 + y^2}$, bằng $e^{-yx} \sin x$,
$$ \int_0^R e^{-xy} \sin x \, dx = \frac{1 - e^{-Ry} (y \sin R + \cos R)}{1 + y^2} . $$
Lấy tích phân theo $y$, với $\int_0^\infty \frac{dy}{1 + y^2} = \frac{\pi}{2}$, ta được công thức. Với giới hạn, $|y \sin R + \cos R| \le 1 + y$ và $\frac{1 + y}{1 + y^2} \le 1 + y$, nên tích phân cuối cùng không lớn hơn $\int_0^\infty e^{-Ry} (1 + y) \, dy = \frac1R + \frac{1}{R^2}$. Số này tiến tới $0$.
:::

::: solution exr:fub-layer-exp
Vế trái là $\int_0^\infty e^{-x} \, dx = 1$. Với $0 < t < 1$, $\{e^{-x} > t\} = [0, -\ln t)$, có độ đo $-\ln t$. Với $t \ge 1$ tập này rỗng. Vế phải là $\int_0^1 (-\ln t) \, dt = \big[ t - t \ln t \big]_0^1 = 1$.
:::

::: solution exr:fub-layer-powers
Với mỗi $x$,
$$ |f(x)|^p = \int_0^{|f(x)|} p t^{p - 1} \, dt = \int_0^\infty p t^{p - 1} \mathbf{1}_{\{|f(x)| > t\}} \, dt . $$
Tập $\{(x, t) : |f(x)| - t > 0\}$ nằm trong $\mathcal{A} \otimes \mathcal{B}(\mathbb{R})$, vì $|f(x)| - t$ là hiệu của hai hàm đo được của $(x, t)$. Vậy hàm dưới dấu tích phân đo được và $\ge 0$, và định lý Tonelli cho
$$ \int |f|^p \, d\mu = \int_0^\infty p t^{p - 1} \mu\{|f| > t\} \, dt = \int_0^\infty p t^{p - 1} \lambda_f(t) \, dt . $$
Với $p = 1$ đây là @eq:fub-layer-cake cho $|f|$.
:::

::: solution exr:fub-uniform-pair
Vì $X$ và $Y$ độc lập, phân phối đồng thời của $(X, Y)$ là $m \otimes m$ trên $[0, 1]^2$. Hàm $|x - y|$ đối xứng, nên
$$ \mathbb{E}[|X - Y|] = 2 \int_0^1 \int_0^x (x - y) \, dy \, dx = 2 \int_0^1 \frac{x^2}{2} \, dx = \frac13 . $$
Mật độ của $X + Y$ là $(\mathbf{1}_{[0, 1]} * \mathbf{1}_{[0, 1]})(s) = m\big([0, 1] \cap [s - 1, s]\big)$. Nó bằng $s$ trên $[0, 1]$, $2 - s$ trên $[1, 2]$ và $0$ ở những chỗ khác: đây là hàm lều của @sec:fub-uses.
:::

::: solution exr:fub-graph-null
Ánh xạ $(x, y) \mapsto y - f(x)$ là hiệu của $\pi_2$ và $f \circ \pi_1$. Cả hai đều đo được đối với $\mathcal{B}(\mathbb{R}) \otimes \mathcal{B}(\mathbb{R})$, và σ-đại số này là $\mathcal{B}(\mathbb{R}^2)$ theo @prop:fub-borel-plane. Đồ thị $G$ là tập không điểm của ánh xạ này, nên nó là một tập Borel. Mỗi lát cắt $G_x = \{f(x)\}$ là một điểm, với $m(G_x) = 0$. Vì $m_2 = m \otimes m$ trên các tập Borel, @eq:fub-cavalieri cho $m_2(G) = \int m(G_x) \, dx = 0$.
:::

::: solution exr:fub-complete-proof
1. Một tập $\lambda$-không $E$ nằm trong một $N \in \mathcal{A} \otimes \mathcal{B}$ nào đó với $(\mu \otimes \nu)(N) = 0$. Theo @eq:fub-cavalieri, $\int \nu(N_x) \, d\mu = 0$, nên $\nu(N_x) = 0$ với hầu hết mọi $x$. Với các $x$ như vậy, $E_x \subseteq N_x$. Vì $\nu$ đầy đủ, $E_x$ là $\nu$-đo được với $\nu(E_x) = 0$.
2. Trước hết ta tìm $g$. Với $f = \mathbf{1}_F$, trong đó $F = G \cup M$, $G \in \mathcal{A} \otimes \mathcal{B}$ và $M$ nằm trong một tập không, lấy $g = \mathbf{1}_G$. Theo tính tuyến tính, cách này dùng được cho $f$ đơn giản. Một $f$ tổng quát là giới hạn của các hàm đơn giản $\varphi_n$ (@thm:mfn-simple-approx). Lấy $g_n$ cho $\varphi_n$, với $\varphi_n = g_n$ ngoài tập không $N_n$, và đặt $g = \limsup_n g_n$. Khi đó $f = g$ ngoài $\bigcup_n N_n$, một tập không.

   Gọi $E$ là tập không mà trên đó $f \ne g$. Theo ý 1, với hầu hết mọi $x$ tập $E_x$ là $\nu$-không. Với các $x$ như vậy, $f_x = g_x$ ngoài $E_x$. Lát cắt $g_x$ đo được theo @prop:fub-sections. Vì $\nu$ đầy đủ, @prop:mfn-ae-change cho thấy $f_x$ là $\nu$-đo được, và $\int f_x \, d\nu = \int g_x \, d\nu$.

   Bây giờ dùng @thm:fub-tonelli hoặc @thm:fub-fubini cho $g$. Hàm $x \mapsto \int g_x \, d\nu$ là $\mathcal{A}$-đo được, và nó bằng $\int f_x \, d\nu$ với hầu hết mọi $x$. Vì $\mu$ đầy đủ, $x \mapsto \int f_x \, d\nu$ đo được ở nơi nó được xác định. Cuối cùng, $\int f \, d\lambda = \int g \, d(\mu \otimes \nu)$, vì $f = g$ ngoài một tập $\lambda$-không. Điều này cho @eq:fub-tonelli hoặc @eq:fub-fubini cho $f$. Thứ tự kia làm tương tự.
:::

::: solution exr:fub-lebesgue-completion
Ký hiệu $\mathcal{L}_2$ là họ các tập Lebesgue của $\mathbb{R}^2$.

1. $\mathcal{L} \otimes \mathcal{L} \subseteq \mathcal{L}_2$. Cho $A \in \mathcal{L}$. Theo ý 3 và ý 5 của @thm:omeas-regularity, $A = B \cup M$ với $B$ là một tập Borel và $M \subseteq Z$, trong đó $Z$ là một tập Borel với $m(Z) = 0$. Khi đó $A \times \mathbb{R} = (B \times \mathbb{R}) \cup (M \times \mathbb{R})$. Tập thứ nhất là tập Borel. Tập thứ hai nằm trong $Z \times \mathbb{R}$, hợp của các tập Borel $Z \times [-n, n]$, mỗi tập có độ đo $(m \otimes m)(Z \times [-n, n]) = 0$. Vậy $m_2(Z \times \mathbb{R}) = 0$. Vì $m_2$ đầy đủ, $A \times \mathbb{R} \in \mathcal{L}_2$. Tương tự $\mathbb{R} \times A' \in \mathcal{L}_2$, nên mỗi hình chữ nhật $A \times A' \in \mathcal{L}_2$.
2. $m_2 = m \otimes m$ trên $\mathcal{L} \otimes \mathcal{L}$. Cả hai cho $A \times A'$ độ đo $m(A) m(A')$: với $m_2$, tập này khác hình chữ nhật Borel $B \times B'$ một phần nằm trong một tập không. Các hình chữ nhật tạo thành một π-hệ, và các hình vuông $(-n, n]^2$ có độ đo hữu hạn. Vậy @prop:salg-sigma-finite-uniqueness áp dụng được.
3. Bổ sung. Mỗi tập Lebesgue của mặt phẳng là một tập Borel cùng với một phần của một tập không Borel, cũng theo @thm:omeas-regularity, và chứng minh của định lý đó dùng được trong $\mathbb{R}^2$ như @sec:omeas-rn đã nêu. Các tập Borel nằm trong $\mathcal{L} \otimes \mathcal{L}$. Vậy mỗi tập của $\mathcal{L}_2$ nằm trong bổ sung của $\mathcal{L} \otimes \mathcal{L}$. Ngược lại, một tập của bổ sung là một tập của $\mathcal{L} \otimes \mathcal{L} \subseteq \mathcal{L}_2$ cùng với một phần của một tập không, và nó nằm trong $\mathcal{L}_2$ vì $m_2$ đầy đủ. Hai độ đo bằng nhau theo ý 2.
:::

::: solution exr:fub-parts
Đặt $\mu = \mu_F$, $\nu = \mu_G$ và $S = (a, b]^2$. Chia $S$ thành $S_1 = \{(x, y) \in S : y \le x\}$ và $S_2 = \{(x, y) \in S : x < y\}$, cả hai đều là tập Borel. Vì $G(x) = G(a) + \nu((a, x])$ với $x > a$, định lý Tonelli cho
$$ \int_{(a, b]} G \, d\mu = G(a) \big( F(b) - F(a) \big) + \int_{(a, b]} \nu\big((S_1)_x\big) \, d\mu(x) = G(a) \big( F(b) - F(a) \big) + (\mu \otimes \nu)(S_1) . $$
Các tập $(a, y - \frac1n]$ tăng tới $(a, y)$, nên $\mu((a, y)) = F(y-) - F(a)$, và tương tự
$$ \int_{(a, b]} F(y-) \, d\nu(y) = F(a) \big( G(b) - G(a) \big) + (\mu \otimes \nu)(S_2) . $$
Cộng hai dòng này. Vì $(\mu \otimes \nu)(S_1) + (\mu \otimes \nu)(S_2) = (\mu \otimes \nu)(S) = \big(F(b) - F(a)\big) \big(G(b) - G(a)\big)$, tổng bằng $F(b) G(b) - F(a) G(a)$.

Với $F = G = \mathbf{1}_{[0, \infty)}$, $\mu = \nu = \delta_0$. Vế trái là $G(0) + F(0-) = 1 + 0 = 1$, và vế phải là $1 \cdot 1 - 0 \cdot 0 = 1$. Nếu thay $F(y-)$ bằng $F(y)$ thì vế trái sẽ là $2$: điểm $(0, 0)$ của đường chéo sẽ bị đếm hai lần.
:::

::: solution exr:fub-normal
Đặt $d_k(x) = \lfloor b^k x \rfloor - b \lfloor b^{k-1} x \rfloor$. Như trong @thm:fub-binary-digits, tập $\{d_1 = a_1, \dots, d_n = a_n\}$ là một khoảng có độ dài $b^{-n}$. Vậy các chữ số độc lập và mỗi chữ số có phân phối đều trên $\{0, \dots, b - 1\}$.

Cố định một khối $w$ gồm $j$ chữ số và một số dư $r \in \{0, \dots, j - 1\}$. Đặt $Z_q = 1$ khi $j$ chữ số kể từ vị trí $qj + r + 1$ tạo thành $w$, và $Z_q = 0$ trong các trường hợp còn lại, với $q = 0, 1, \dots$. Các $Z_q$ dùng các tập chữ số rời nhau, nên chúng độc lập, với $\mathbb{P}(Z_q = 1) = b^{-j}$. Theo @thm:fub-strong-law, $\frac1Q \sum_{q < Q} Z_q \to b^{-j}$ với hầu hết mọi $x$. Số vị trí $p \le n$ có số dư $r$ là $\frac{n}{j} + O(1)$. Cộng theo $j$ số dư: số vị trí $p \le n$ mà tại đó $w$ bắt đầu là $j \cdot \frac{n}{j} b^{-j} + o(n) = n b^{-j} + o(n)$, với hầu hết mọi $x$. Có đếm được cơ số và khối, và một hợp đếm được của các tập không là một tập không.
:::

::: solution exr:fub-fubini-1907
1. Độ đo Lebesgue trên $[0, 1]$ đầy đủ và hữu hạn. Theo @exr:fub-lebesgue-completion, bổ sung của $m \otimes m$ là $m_2$. Vậy @thm:fub-complete áp dụng được cho $f$, và cho công thức. Tích phân bên trong tồn tại với hầu hết mọi $x$.
2. Tập $\{\frac12\} \times V$ nằm trong $\{\frac12\} \times [0, 1]$, có $m_2$-độ đo $0 \cdot 1 = 0$. Vì $m_2$ đầy đủ, $f$ đo được Lebesgue với $\int f \, dm_2 = 0$. Nhưng $f_{1/2} = \mathbf{1}_V$, và hàm này không đo được Lebesgue. Tại mọi $x$ khác, $f_x = 0$. Vậy công thức đúng, nhưng chỉ với hầu hết mọi $x$.
:::

::: solution exr:fub-tonelli-1909
Định lý Tonelli cho $|f| \ge 0$ cho $\int |f| \, d(\mu \otimes \nu) = \int_X \big( \int_Y |f| \, d\nu \big) d\mu < \infty$. Vậy $f$ khả tích, và @thm:fub-fubini cho @eq:fub-fubini. Phép kiểm tra chỉ cần một tích phân lặp của $|f|$, theo thứ tự nào cũng được.

Với ví dụ, $|f| \le \frac{e^{-y}}{1 + x^2}$, và $\int_0^\infty \int_0^\infty \frac{e^{-y}}{1 + x^2} \, dy \, dx = \frac{\pi}{2}$. Vậy $f$ khả tích. Lấy tích phân theo $y$ trước: $\int_0^\infty e^{-y} \sin(xy) \, dy = \frac{x}{1 + x^2}$. Khi đó
$$ \int f = \int_0^\infty \frac{x}{(1 + x^2)^2} \, dx = \Big[ -\frac{1}{2 (1 + x^2)} \Big]_0^\infty = \frac12 . $$
:::

::: solution exr:fub-compute
Mỗi $X_i$ có phân phối mũ với kỳ vọng $1$, theo @prop:omeas-quantile. Vì $X_0$ và $X_1$ độc lập, $\mathbb{E}[X_0 X_1] = 1$ theo @thm:expectation-product-independent. Độ lệch chuẩn của chúng là $1$ và $\sqrt 3$, nên với $10\,000$ mẫu các trung bình sẽ cách $1$ không quá khoảng $0.03$ và $0.05$. Một lần chạy dùng các chữ số từ `Digits(n, s)` với các hạt giống $s = 1, \dots, 10\,000$, mỗi mẫu một hạt giống, và `Split` với $k = 4$ và $b = 30$.

Lần chạy đó cho các trung bình $1.004$, $1.018$, $1.020$ và $0.985$, và $1.020$ cho $X_0 X_1$. Trung bình chạy của $X_0$ sau $10$, $100$, $1000$ và $10\,000$ mẫu là $2.12$, $1.14$, $1.000$ và $1.004$. Với $b = 30$ chữ số, $U_i \le 1 - 2^{-30}$, nên $X_i \le 30 \ln 2 \approx 20.8$ luôn hữu hạn.
:::

::: solution exr:fub-lean
Mathlib phát biểu định lý Tonelli cho các độ đo s-hữu hạn, một lớp chứa các độ đo σ-hữu hạn. Định lý `lintegral_lintegral_swap` chỉ cần hàm của cặp đo được hầu khắp nơi.

```lean
import Mathlib

open MeasureTheory

theorem swap_order {α β : Type*} [MeasurableSpace α] [MeasurableSpace β]
    {μ : Measure α} {ν : Measure β} [SFinite μ] [SFinite ν]
    (f : α → β → ENNReal) (hf : Measurable (Function.uncurry f)) :
    ∫⁻ x, ∫⁻ y, f x y ∂ν ∂μ = ∫⁻ y, ∫⁻ x, f x y ∂μ ∂ν :=
  lintegral_lintegral_swap hf.aemeasurable
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::
