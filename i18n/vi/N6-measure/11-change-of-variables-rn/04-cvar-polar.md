---
title: "Tọa độ cực và mặt cầu"
source: content/N6-measure/11-change-of-variables-rn/04-cvar-polar.md
source_hash: "7c19daf0"
translator: agent
reviewed_by: ""
---

Trong mặt phẳng, ánh xạ $P(r, \theta) = (r \cos\theta, r \sin\theta)$ là một vi phôi lớp $C^1$ từ $(0, \infty) \times (0, 2\pi)$ lên mặt phẳng bỏ đi nửa đường thẳng $\{ (x, 0) : x \ge 0 \}$, và $\det DP(r, \theta) = r$. @fig:cvar-polar cho thấy một ô và ảnh của nó. Nửa đường thẳng là một tập không, nên @thm:cvar-change-of-variables và định lý Tonelli cho
$$ \int_{\mathbb{R}^2} f \, dm = \int_0^\infty \int_0^{2\pi} f(r \cos\theta, r \sin\theta) \, d\theta \; r \, dr $$ {#eq:cvar-polar-plane}
với mọi hàm đo được $f \ge 0$ và mọi hàm khả tích $f$ trên $\mathbb{R}^2$. N2 đã chứng minh công thức này cho các hàm liên tục trên các miền giữa hai đường cong cực (@thm:polar-integral), và công thức trong tọa độ cầu trong $\mathbb{R}^3$ (@thm:spherical-integral). Ở đây $f$ có thể là một hàm đo được bất kỳ, và định lý tiếp theo làm điều tương tự trong mọi số chiều $n$.

::: figure fig:cvar-polar {fig=n6-cvar-polar width=0.9}
Bên trái: một lưới trong mặt phẳng $(r, \theta)$ và ô $W = [2, 2.5] \times [\frac{\pi}{4}, \frac{\pi}{3}]$, có diện tích $0.5 \cdot \frac{\pi}{12} \approx 0.131$. Bên phải: các ảnh qua $P(r, \theta) = (r \cos\theta, r \sin\theta)$. Hình quạt vành khuyên $P(W)$ có diện tích $\frac{2.5^2 - 2^2}{2} \cdot \frac{\pi}{12} \approx 0.295$, bằng diện tích của $W$ nhân với bán kính giữa $2.25$.
:::

Trong $\mathbb{R}^n$ ta dùng mặt cầu đơn vị $S^{n-1} = \{ \xi \in \mathbb{R}^n : |\xi| = 1 \}$, với các tập Borel của nó. Ta viết $\omega_n = m(B(0, 1))$ cho [[unit-ball-volume|thể tích của quả cầu đơn vị]], số mà N2 đã tính bằng một công thức truy hồi (@thm:volume-ball). Theo @prop:omeas-jordan, độ đo Lebesgue của hình cầu là thể tích Jordan của nó. Mỗi $x \ne 0$ có dạng $x = r\xi$ với $r = |x| > 0$ và $\xi = x / |x| \in S^{n-1}$. Nón trên $A \subseteq S^{n-1}$ là $C_A = \{ r\xi : 0 < r < 1, \ \xi \in A \}$.

::: example ex:cvar-sector (Cung và hình quạt)
Trong mặt phẳng, cho $A$ là cung của đường tròn đơn vị với các góc trong $(0, \theta)$, trong đó $0 < \theta \le 2\pi$. Độ dài của nó là $\theta$. Nón $C_A$ là hình quạt mở bán kính $1$ và góc $\theta$, và @eq:cvar-polar-plane cho $m(C_A) = \int_0^1 \theta \, r \, dr = \frac{\theta}{2}$. Vậy độ dài của $A$ là $2 \, m(C_A)$.
:::

Trong $\mathbb{R}^n$ thừa số $2$ trở thành $n$, như N2 đã tìm ra với các lớp vỏ mỏng (@rem:cov-sphere-area).

::: definition def:cvar-surface-measure (Độ đo mặt)
**Độ đo mặt** trên $S^{n-1}$ là $\sigma(A) = n \, m(C_A)$ với các tập Borel $A \subseteq S^{n-1}$.
:::

Ánh xạ $x \mapsto (|x|, x / |x|)$ liên tục, nên $C_A$ là một tập Borel. Các tập $A$ rời nhau có các nón rời nhau, nên $\sigma$ là một độ đo, và $\sigma(S^{n-1}) = n \, m(B(0, 1) \setminus \{0\}) = n \omega_n$. Với $n = 2$, @ex:cvar-sector chứng tỏ rằng $\sigma$ là độ dài của các cung.

Định lý tiếp theo, **tích phân trong tọa độ cực**, tách một tích phân trên $\mathbb{R}^n$ thành một tích phân theo bán kính và một tích phân trên mặt cầu.

::: theorem thm:cvar-polar (Tích phân trong tọa độ cực)
Với mọi hàm Borel $f : \mathbb{R}^n \to [0, \infty]$,
$$ \int_{\mathbb{R}^n} f \, dm = \int_0^\infty \Big( \int_{S^{n-1}} f(r\xi) \, d\sigma(\xi) \Big) r^{n-1} \, dr . $$ {#eq:cvar-polar}
Điều tương tự đúng với mọi hàm Borel khả tích $f$. Độ đo $\sigma$ bất biến qua các phép quay: $\sigma(R(A)) = \sigma(A)$ với mọi ánh xạ tuyến tính $R$ có $|Rx| = |x|$ với mọi $x$.
:::

::: proof
Kế hoạch có ba bước. Viết $m$ như một độ đo ảnh trên $(0, \infty) \times S^{n-1}$. Chứng tỏ rằng nó bằng một độ đo tích, bằng cách kiểm tra trên các tập $[a, b) \times A$ và dùng tính duy nhất của độ đo. Sau đó áp dụng định lý Tonelli cho tích.

Cho $\Pi(x) = (|x|, x / |x|)$ trên $\mathbb{R}^n \setminus \{0\}$, một đồng phôi lên $(0, \infty) \times S^{n-1}$ với ánh xạ ngược $(r, \xi) \mapsto r\xi$. Cho $\mathcal{A}$ là tích của các σ-đại số Borel của $(0, \infty)$ và $S^{n-1}$. Vì $\Pi$ liên tục, độ đo ảnh $\mu = \Pi_* m$ được xác định trên $\mathcal{A}$ (@def:mfn-image). Cho $\rho$ là độ đo trên $(0, \infty)$ với $\rho(I) = \int_I r^{n-1} \, dr$.

Với $0 < a < b$ và một tập Borel $A \subseteq S^{n-1}$, tập $\Pi^{-1}([a, b) \times A)$ là $b C_A \setminus a C_A$. Theo @prop:omeas-dilation,
$$ \mu([a, b) \times A) = (b^n - a^n) \, m(C_A) = \frac{b^n - a^n}{n} \, \sigma(A) = (\rho \otimes \sigma)([a, b) \times A) . $$
Các tập này tạo thành một π-hệ sinh ra $\mathcal{A}$, và các tập $[\frac1k, k) \times S^{n-1}$ có độ đo hữu hạn và tăng tới toàn bộ không gian. Theo @prop:salg-sigma-finite-uniqueness, $\mu = \rho \otimes \sigma$.

Mỗi tọa độ $r \xi_i$ của ánh xạ ngược là tích của hai hàm $\mathcal{A}$-đo được, nên theo @prop:fub-borel-plane hàm $F(r, \xi) = f(r\xi)$ là $\mathcal{A}$-đo được. Điểm $0$ có độ đo không, nên theo @prop:lint-translation và định lý Tonelli
$$ \int_{\mathbb{R}^n} f \, dm = \int F \, d\mu = \int_0^\infty \int_{S^{n-1}} F(r, \xi) \, d\sigma(\xi) \, d\rho(r) , $$
và đây là @eq:cvar-polar theo @prop:radn-chain-rule. Với $f$ khả tích, dùng $f^+$ và $f^-$. Cuối cùng, $R(C_A) = C_{R(A)}$, nên $\sigma(R(A)) = \sigma(A)$ theo @prop:cvar-rotation.
:::

::: definition def:cvar-radial (Hàm xuyên tâm)
Một hàm $f$ trên $\mathbb{R}^n$ là **xuyên tâm** khi có một hàm $f_0$ trên $(0, \infty)$ với $f(x) = f_0(|x|)$ với mọi $x \ne 0$.
:::

Với một hàm Borel xuyên tâm $f \ge 0$, tích phân bên trong của @eq:cvar-polar là $f_0(r) \, \sigma(S^{n-1})$, nên
$$ \int_{\mathbb{R}^n} f \, dm = n \omega_n \int_0^\infty f_0(r) \, r^{n-1} \, dr . $$ {#eq:cvar-radial}

::: proposition prop:cvar-power-integrable (Các lũy thừa của $|x|$)
Cho $a \in \mathbb{R}$. Hàm $|x|^{-a}$ khả tích trên hình cầu đơn vị $B(0, 1)$ khi và chỉ khi $a < n$, và khi đó tích phân của nó là $\frac{n \omega_n}{n - a}$. Nó khả tích trên $\{ |x| > 1 \}$ khi và chỉ khi $a > n$, và khi đó tích phân của nó là $\frac{n \omega_n}{a - n}$.
:::

::: proof
Theo @eq:cvar-radial, tích phân trên hình cầu là $n \omega_n \int_0^1 r^{n - 1 - a} \, dr$, và nó hữu hạn khi và chỉ khi $n - 1 - a > -1$. Tích phân trên $\{ |x| > 1 \}$ là $n \omega_n \int_1^\infty r^{n - 1 - a} \, dr$, hữu hạn khi và chỉ khi $n - 1 - a < -1$.
:::

Vậy $|x|^{-1}$ khả tích gần $0$ trong mặt phẳng, nhưng không khả tích trên đường thẳng. Càng có nhiều chỗ gần $0$, điểm kỳ dị mà hàm có thể chứa càng lớn.

::: check chk:cvar-polar
1. Dùng @eq:cvar-polar-plane để tìm diện tích của hình tròn bán kính $R$.
2. Với $a$ nào thì $|x|^{-a}$ khả tích trên toàn bộ $\mathbb{R}^n$?
3. Tìm $\sigma(A)$ cho nửa mặt cầu $A = \{ \xi \in S^{n-1} : \xi_n > 0 \}$.
:::
