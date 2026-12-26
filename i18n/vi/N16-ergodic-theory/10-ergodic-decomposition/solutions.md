---
title: "Lời giải"
source: content/N16-ergodic-theory/10-ergodic-decomposition/solutions.md
source_hash: "78ac39b9"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:edc-opening
1. Với $x$ vô tỉ, giới hạn là trung bình trên đường tròn, tức là $0$. Với $x = 0$ ánh xạ không di chuyển điểm, nên mỗi trung bình là $\cos 2\pi y$.
2. Đó là $g$, vì $g$ bất biến.
3. Không. Quỹ đạo ở lại trên đường tròn của điểm đầu tiên của nó.
:::

::: answer chk:edc-factors
1. Đó là nhân tử có một điểm, và chính hệ đó, sai khác một đẳng cấu.
2. Không. Mỗi tập $T^{-1}A$ cùng với $x$ cũng chứa $x + \frac12$. Tập $[0, \frac12)$ không trùng với tập nào như vậy, ngay cả khi bỏ qua một tập có độ đo không.
3. Cả hai vế là $\frac12$. Trung bình của $\cos^2 2\pi y$ trên đường tròn là $\frac12$, và $f(F(x, y)) = \cos^2 2\pi(y + x)$ có cùng trung bình theo $y$.
:::

::: answer chk:edc-disintegration
1. Ta có $\mu_x = \mu$ với mọi $x$ trong trường hợp thứ nhất, và $\mu_x = \delta_x$ trong trường hợp thứ hai.
2. Các phương trình @eq:edc-functional đúng ở ngoài một tập có độ đo không với mỗi cách chọn $f, g, p, q$. Khi có không đếm được cách chọn, hợp của các tập có độ đo không này không nhất thiết là một tập có độ đo không.
3. Đường thẳng đứng tại $x > 0$ nhận mật độ $\int_0^1 4xt \, dt = 2x$. Vậy trên đường đó $\mu_x$ có mật độ $\frac{4xt}{2x} = 2t$. Mật độ này không phụ thuộc vào $x$, nên $x$ và $y$ độc lập.
:::

::: answer chk:edc-ergodic
1. Các bội của $\frac25$ modulo $1$ là $0, \frac15, \dots, \frac45$. Vậy $\mu_x$ là độ đo đều trên năm điểm $x + \frac k5$.
2. Ta có $\mu_x = \delta_x$, vì mọi tập đều bất biến.
3. Trong phần thứ nhất giới hạn là $\frac56 \cdot 0.9 + \frac16 \cdot 0.5 = \frac56$. Trong phần thứ hai nó là $0$.
:::

::: answer chk:edc-unique
1. Ta có $P = \frac12 (\delta_{\nu_{0.3}} + \delta_{\nu_{0.6}})$. Entropy là trung bình của $0.8813$ và $0.9710$, tức là $0.9261$ bit.
2. Ta có $\{\rho, \rho'\} = \{\nu, \nu'\}$ theo phần 3 của @prop:edc-unique.
3. Không. Với một độ đo Bernoulli, xác suất để có hai mặt ngửa là bình phương của xác suất để có một mặt ngửa, và $0.225 \ne 0.45^2$.
:::

::: answer chk:edc-relative
1. Mỗi khối trong hai khối có bốn điểm, nên có tám điểm. Mỗi điểm có trọng số $\frac12 \cdot \frac12 \cdot \frac12 = \frac18$.
2. Tích phân này là $\int \lvert \mathbb{E}[f \mid \mathcal{Y}] \rvert^2 \, d\mu$. Vậy nó bằng $0$ khi và chỉ khi $\mathbb{E}[f \mid \mathcal{Y}] = 0$ hầu khắp nơi.
3. Tọa độ thứ hai của $F^n(x, y)$ là $y + nx + \frac{n(n-1)}2 \alpha$. Vậy $g \cdot U^n f$ là một hàm của $x$ có giá trị tuyệt đối $1$, và vế trái là $1$. Ở vế phải, hàm dưới dấu tích phân là $e^{-2\pi i(y - y')} e^{2\pi i(y - y')} = 1$.
:::

::: answer chk:edc-joinings
1. Có. Phép quay có phổ rời rạc, và ánh xạ nhân đôi là trộn nên cũng trộn yếu.
2. Với các độ dài $2$ và $3$, ánh xạ tích có một chu trình có độ dài $6$. Độ đo xác suất bất biến duy nhất của nó là phép nối tích, nên các chu trình rời nhau. Với các độ dài $2$ và $4$, ánh xạ tích có hai chu trình có độ dài $4$. Độ đo đều trên một trong hai chu trình đó cũng là một phép nối, nên chúng không rời nhau.
3. Hàm $Pf$ có thể là một hàm riêng không phải là hằng. Với phép nối trên đường chéo, $Pf = f$.
:::

::: answer chk:edc-module
1. Công thức thứ nhất là bất đẳng thức Cauchy-Schwarz trong $L^2(\mu)$. Công thức thứ hai là toán tử tích phân $\int H(x, x') f(x') \, d\mu(x')$.
2. Ở đây $\mu_x = \delta_x$, nên $(H * f)(x) = H(x, x) f(x)$.
3. Cả hai tọa độ thứ hai tăng thêm cùng một $x$, nên $y - y'$ không đổi. Với $g = e^{2\pi i y}$ ta được $\int_0^1 e^{2\pi i (y - t)} e^{2\pi i t} \, dt = e^{2\pi i y}$.
:::

::: answer chk:edc-computing
1. Các phần $0, 0, -1$, và danh sách các kích thước chỉ có một số $2$.
2. Độ lệch chuẩn là $\sqrt{0.1 \cdot 0.9 / 10^4} = 0.003$.
3. Ta không biết những điểm nào nằm trong cùng một phần, nên ta không biết các dải. Các quỹ đạo dài của các điểm sẽ cho thấy điều đó.
:::

## Lời giải

::: solution exr:edc-permutation
Một độ đo bất biến có các trọng số bằng nhau trên mỗi chu trình. Vậy nó là $a \rho + (1 - a) \rho'$ với $0 \le a \le 1$, trong đó $\rho$ là độ đo đều trên $\{1, 2\}$ và $\rho'$ là độ đo đều trên $\{3, 4, 5\}$. Độ đo đều là $\frac25 \rho + \frac35 \rho'$. Các phần ergodic của nó là $\rho$ và $\rho'$.
:::

::: solution exr:edc-first-coordinate
Ta có $\mathbb{E}[f \mid \mathcal{Y}](x, y) = \int_0^1 (x + t)^2 \, dt = x^2 + x + \frac13$. Hàm này đo được theo $\mathcal{Y}$, và theo định lý Fubini nó có cùng tích phân như $f$ trên mỗi tập $C \times [0, 1]$.
:::

::: solution exr:edc-partition
Với $x \in A_i$ đặt $\mu_x(B) = \frac{\mu(B \cap A_i)}{\mu(A_i)}$. Với $f$ đo được bị chặn, hàm $x \mapsto \int f \, d\mu_x$ là hằng trên mỗi $A_i$, nên nó đo được theo $\mathcal{Y}$. Tích phân của nó trên $A_i$ là $\mu(A_i) \cdot \frac{1}{\mu(A_i)} \int_{A_i} f \, d\mu = \int_{A_i} f \, d\mu$. Mỗi tập của $\mathcal{Y}$ là một hợp của các tập $A_i$, nên hàm này là $\mathbb{E}[f \mid \mathcal{Y}]$.
:::

::: solution exr:edc-rational-rotation
Vì $p$ và $q$ không có ước chung, các bội của $\frac pq$ modulo $1$ là tất cả các $\frac kq$ với $0 \le k < q$. Vậy quỹ đạo của $x$ gồm $q$ điểm $x + \frac kq$, và $T$ là một chu trình trên chúng. Một tập là bất biến khi và chỉ khi cùng với $x$ nó chứa mọi điểm này. Vậy $\mathbb{E}[f \mid \mathcal{I}](x)$ là trung bình của $f$ trên các điểm đó. Thật vậy, trung bình này là một hàm bất biến. Nó cũng có cùng tích phân như $f$ trên mỗi tập bất biến, vì các phép quay theo $\frac kq$ bảo toàn $m$. Vậy $\mu_x$ là độ đo đều trên $q$ điểm này. Nó phụ thuộc vào $q$ chứ không phụ thuộc vào $p$.
:::

::: solution exr:edc-point-mass
Cho $\mathcal{Y} = \mathcal{B}$, sai khác các tập có độ đo không. Với $f$ trong tập đếm được trù mật $D$ của chứng minh của @thm:edc-disintegration, $\int f \, d\mu_x = \mathbb{E}[f \mid \mathcal{Y}](x) = f(x)$ với hầu mọi $x$. Ta chỉ cần một tập có độ đo không cho mọi $f \in D$, nên $\mu_x = \delta_x$ với hầu mọi $x$.

Ngược lại, cho hầu mọi $\mu_x$ là một khối lượng điểm, và cho $A \in \mathcal{B}$. Khi đó $\mu_x(A)$ là $0$ hoặc $1$ với hầu mọi $x$. Đặt $C = \{ x : \mu_x(A) = 1 \}$. Tập này thuộc $\mathcal{Y}$, và $\mathbb{E}[1_A \mid \mathcal{Y}] = 1_C$. Lấy tích phân trên $C$ và trên phần bù của nó: $\mu(A \cap C) = \mu(C)$ và $\mu(A \setminus C) = 0$. Vậy $A = C$, sai khác một tập có độ đo không.
:::

::: solution exr:edc-double-skew
Trên đường tròn của $x$ ánh xạ là phép quay theo $2x$, và số này vô tỉ khi và chỉ khi $x$ vô tỉ. Vậy với $x$ vô tỉ, các trung bình của mỗi hàm liên tục $f$ dần tới trung bình của nó trên đường tròn, như trong @sec:edc-opening. Điều này cho $\mathbb{E}[f \mid \mathcal{I}](x, y) = \int_0^1 f(x, t) \, dt$ hầu khắp nơi, và $\mu_x$ là độ đo Lebesgue trên đường tròn của $x$. Đây là một độ đo ergodic, vì phép quay vô tỉ là ergodic. Trên đường tròn $x = \frac12$, phép quay theo $1$ là ánh xạ đồng nhất, và ở đó các phần sẽ là các điểm. Nhưng đường tròn này có độ đo $0$, và các độ đo có điều kiện chỉ được xác định sai khác một tập có độ đo không.
:::

::: solution exr:edc-commute
Cho $A \in \mathcal{Y}$. Với $f = 1_A$ giả thiết cho $1_{T^{-1}A} = \mathbb{E}[1_A \mid \mathcal{Y}] \circ T = \mathbb{E}[1_{T^{-1}A} \mid \mathcal{Y}]$. Vậy $T^{-1}A$ trùng với một tập của $\mathcal{Y}$, sai khác một tập có độ đo không.

Bây giờ đặt $A' = TA$, một tập đo được, sai khác một tập có độ đo không, với $T^{-1}A' = A$. Với $f = 1_{A'}$ ta được $\mathbb{E}[1_{A'} \mid \mathcal{Y}] \circ T = \mathbb{E}[1_A \mid \mathcal{Y}] = 1_A = 1_{A'} \circ T$. Vì $T$ khả nghịch và bảo toàn $\mu$, điều này cho $\mathbb{E}[1_{A'} \mid \mathcal{Y}] = 1_{A'}$ hầu khắp nơi. Vậy $A'$ trùng với một tập $A'' \in \mathcal{Y}$, và $A = T^{-1}A'$ trùng với $T^{-1}A''$. Cả hai bao hàm thức đều đúng, nên $T^{-1}\mathcal{Y} = \mathcal{Y}$, sai khác các tập có độ đo không.
:::

::: solution exr:edc-mixture
Có một tập $A$ với $\nu(A) \ne \nu'(A)$. Cho $G$ là tập các $x$ mà $A_N 1_A(x)$ hội tụ tới $\nu(A)$. Tập này bất biến: các trung bình tại $x$ và tại $Tx$ khác nhau không quá $\frac2N$. Theo @thm:bkh-birkhoff $\nu(G) = 1$. Với $\nu'$-hầu mọi $x$ các trung bình hội tụ tới $\nu'(A)$, nên $\nu'(G) = 0$. Vậy $G$ có độ đo $a$ đối với $a \nu + (1 - a) \nu'$, và $0 < a < 1$.
:::

::: solution exr:edc-common-factor
Cho $\pi : X \to Z$ và $\pi' : X' \to Z$ là các ánh xạ nhân tử, và cho $\lambda$ là phép nối độc lập tương đối trên $Z$. Nó là một phép nối: với $A \in \mathcal{B}$ ta có $\lambda(A \times X') = \int \mu_z(A) \, d\zeta(z) = \mu(A)$, và điều tương tự đúng với $X'$. Theo phần 4 của @thm:edc-disintegration, $T \times T'$ chuyển $\mu_z \times \mu'_z$ thành $\mu_{Rz} \times \mu'_{Rz}$ với hầu mọi $z$, và $R$ bảo toàn $\zeta$. Vậy $T \times T'$ bảo toàn $\lambda$.

Cho $C$ là một tập đo được của $Z$. Với hầu mọi $z$ các độ đo $\mu_z$ và $\mu'_z$ nằm trên các thớ của $z$. Vậy
$$ \lambda(\pi^{-1}C \times \pi'^{-1}C) = \int 1_C(z) \, 1_C(z) \, d\zeta(z) = \zeta(C) . $$
Hai hệ rời nhau, nên $\lambda$ là phép nối tích, và số này cũng bằng $\mu(\pi^{-1}C) \, \mu'(\pi'^{-1}C) = \zeta(C)^2$. Vậy $\zeta(C)$ là $0$ hoặc $1$.
:::

::: solution exr:edc-everywhere
*Các độ đo.* Với $x$ cố định, ánh xạ $f \mapsto f^*(x)$ trên $C(K)$ tuyến tính và dương, với $1^* = 1$. Theo @thm:rmk-riesz có một độ đo xác suất $\mu_x$ với $f^*(x) = \int f \, d\mu_x$. Theo giả thiết đại lượng này liên tục theo $x$. Các trung bình của $f \circ T$ và $f$ tại $x$ khác nhau không quá $\frac2N \max \lvert f \rvert$, nên $(f \circ T)^* = f^*$ và $\mu_x$ bất biến. Tương tự $f^*(Tx) = f^*(x)$.

*Chúng là ergodic.* Cho $F$ là bao đóng của quỹ đạo của $x$. Vì $f^*$ liên tục và là hằng trên quỹ đạo, $f^* = f^*(x)$ trên $F$. Hơn nữa $\mu_x(F) = 1$: hàm $f(z) = \min(1, d(z, F))$ bằng $0$ trên quỹ đạo, nên $\int f \, d\mu_x = f^*(x) = 0$. Vậy với $\mu_x$-hầu mọi $z$ các trung bình $A_N f(z)$ hội tụ tới $f^*(z) = f^*(x) = \int f \, d\mu_x$, với mỗi $f \in C(K)$. Bước cuối trong chứng minh của @thm:edc-ergodic-decomposition cho thấy $\mu_x$ là ergodic.

*Không có độ đo nào khác.* Cho $\nu$ ergodic. Theo @thm:bkh-birkhoff có một $z$ sao cho $A_N f(z) \to \int f \, d\nu$ với mọi $f$ trong một tập đếm được trù mật. Với các $f$ này ta được $\int f \, d\mu_z = \int f \, d\nu$, nên $\nu = \mu_z$.

*Ánh xạ mở đầu.* Với $f(x, y) = \cos 2\pi y$ các trung bình hội tụ tại mỗi điểm, vì mỗi quỹ đạo trù mật hoặc hữu hạn trên đường tròn của nó. Nhưng $f^*(x, y) = 0$ với $x$ vô tỉ và $f^*(0, y) = \cos 2\pi y$. Vậy $f^*$ không liên tục, và giả thiết không thỏa mãn.
:::

::: solution exr:edc-self
Phân phối $\lambda$ của $(x, x)$ là một phép nối của hệ với chính nó, và $\lambda(A \times B) = \mu(A \cap B)$. Nếu hệ rời với chính nó, thì $\lambda = \mu \times \mu$, và $B = A$ cho $\mu(A) = \mu(A)^2$. Vậy $\mu(A)$ là $0$ hoặc $1$.

Ngược lại, cho mọi tập đo được có độ đo $0$ hoặc $1$, và cho $\lambda$ là một phép nối. Nếu $\mu(A) = 0$ hoặc $\mu(B) = 0$, thì $\lambda(A \times B) = 0 = \mu(A) \mu(B)$. Nếu cả hai là $1$, thì phần bù của $A \times B$ nằm trong $(A^c \times X) \cup (X \times B^c)$, và tập này có độ đo $0$. Vậy $\lambda(A \times B) = 1$. Do đó $\lambda = \mu \times \mu$.
:::

::: solution exr:edc-extremes
Theo @eq:edc-relative-integral $\lambda(A \times B) = \int \mathbb{E}[1_A \mid \mathcal{Y}] \, \mathbb{E}[1_B \mid \mathcal{Y}] \, d\mu$. Với $\mathcal{Y} = \{\emptyset, X\}$ đây là $\mu(A) \mu(B)$, nên $\lambda = \mu \times \mu$. Với $\mathcal{Y} = \mathcal{B}$ nó là $\mu(A \cap B)$, nên $\lambda$ là phân phối của $(x, x)$. Nó nằm trên đường chéo, tức là $X \times_Y X$ khi ánh xạ nhân tử là ánh xạ đồng nhất. Theo @exr:edc-self hai phép nối bằng nhau khi và chỉ khi mỗi tập đo được có độ đo $0$ hoặc $1$. Khi đó trên một không gian chuẩn $\mu$ là một khối lượng điểm theo @exr:edc-point-mass, vì $\mathcal{B} = \{\emptyset, X\}$, sai khác các tập có độ đo không và $\mu_x = \mu$.
:::

::: solution exr:edc-exchangeable
Theo @prop:mconv-de-finetti có một phân phối $\rho$ trên $[0, 1]$ sao cho với mỗi từ $w = w_0 \dots w_{n-1}$ có $k$ số một
$$ \mu(x_0 \dots x_{n-1} = w) = \int \theta^k (1 - \theta)^{n - k} \, d\rho(\theta) = \int \nu_\theta(x_0 \dots x_{n-1} = w) \, d\rho(\theta) . $$
Các tập trụ tạo thành một π-hệ sinh ra σ-đại số, nên $\mu(A) = \int \nu_\theta(A) \, d\rho(\theta)$ với mọi tập đo được $A$. Phép dịch bảo toàn mỗi $\nu_\theta$, nên nó bảo toàn $\mu$. Mỗi $\nu_\theta$ là ergodic theo @prop:mps-bernoulli-ergodic, cả với $\theta = 0$ và $\theta = 1$, khi nó là một khối lượng điểm tại một điểm bất động. Ảnh $P$ của $\rho$ qua $\theta \mapsto \nu_\theta$ là một độ đo trên các độ đo ergodic với trung bình $\mu$. Theo @prop:edc-unique đó là phân tích ergodic. Vậy các phần ergodic là các $\nu_\theta$, và $\theta$ là giới hạn của tỉ lệ các số một trong dãy.

Nếu phép dịch là ergodic đối với $\mu$, thì $P$ là khối lượng điểm tại $\mu$ theo tính duy nhất, nên $\mu = \nu_\theta$ với một $\theta$ nào đó. Không phải mọi độ đo ergodic đều thuộc loại này. Độ đo đều trên hai dãy $0101\dots$ và $1010\dots$ là ergodic. Từ $01$ có xác suất $\frac12$ tại các vị trí $0, 1$. Nếu đổi chỗ các vị trí $1$ và $2$ thì $x_0 x_2 = 01$ cũng phải có xác suất đó, nhưng xác suất này là $0$.
:::

::: solution exr:edc-adjoint
Đặt $H^*(x, x') = \overline{H(x', x)}$. Toán tử liên hợp là $g \mapsto H^* * g$. Cho $f, g \in L^2(\mu)$. Hàm $\lvert f(x') \, g(x) \rvert$ khả tích đối với $\lambda$, theo bất đẳng thức Cauchy-Schwarz và vì cả hai phép chiếu của $\lambda$ là $\mu$. Phần 2 của @prop:edc-relative cũng đúng với các hàm khả tích, bằng cách cắt cụt. Vậy
$$ \langle H * f, g \rangle = \int \int H(x, x') \, f(x') \, \overline{g(x)} \, d\mu_x(x') \, d\mu(x) = \int H(x, x') \, f(x') \, \overline{g(x)} \, d\lambda(x, x') . $$
Theo @eq:edc-relative-integral $\lambda$ không thay đổi khi ta đổi chỗ $x$ và $x'$. Vậy đại lượng này là
$$ \int H(x', x) \, f(x) \, \overline{g(x')} \, d\lambda(x, x') = \int f(x) \, \overline{\int \overline{H(x', x)} \, g(x') \, d\mu_x(x')} \, d\mu(x) = \langle f, H^* * g \rangle . $$
:::

::: solution exr:edc-entropy
Cho $\xi$ là một phân hoạch hữu hạn có $k$ ô. Như trong @sec:kse-entropy, $\xi_m^n$ là phân hoạch mịn chung của các $T^{-j}\xi$ với $m \le j \le n$. Entropy $H(\xi_0^{n-1} \mid \mathcal{I})$ là tích phân của tổng các $-t \log t$ trên các giá trị $t = \mathbb{E}[1_A \mid \mathcal{I}](x) = \mu_x(A)$ với $A \in \xi_0^{n-1}$. Vậy $H(\xi_0^{n-1} \mid \mathcal{I}) = \int H_{\mu_x}(\xi_0^{n-1}) \, d\mu(x)$.

*Hai cận.* Theo phần 4 của @thm:kse-entropy-rules $H(\xi_0^{n-1} \mid \mathcal{I}) \le H(\xi_0^{n-1})$. Để có cận còn lại, cho $\mathcal{J}$ là σ-đại số sinh bởi các hàm $\mathbb{E}[1_A \mid \mathcal{I}]$ với $A \in \xi_0^{n-1}$. Quy tắc tháp cho $\mathbb{E}[1_A \mid \mathcal{J}] = \mathbb{E}[1_A \mid \mathcal{I}]$, nên $H(\xi_0^{n-1} \mid \mathcal{I}) = H(\xi_0^{n-1} \mid \mathcal{J})$. Theo @thm:bkh-birkhoff các hàm này hầu khắp nơi là các giới hạn của $\frac1N \sum_{j=n}^{n+N-1} 1_A(T^j x)$ khi $N \to \infty$. Các tập $T^{-j}A$ với $j \ge n$ thuộc $\xi_n^\infty$, nên $\mathcal{J} \subseteq \xi_n^\infty$, sai khác các tập có độ đo không. Bây giờ hãy dùng phần 4 của các quy tắc, quy tắc dây chuyền @eq:kse-chain $n$ lần, phần 6 của các quy tắc, và phần 2 của @prop:kse-rate:
$$ H(\xi_0^{n-1} \mid \mathcal{J}) \ge H(\xi_0^{n-1} \mid \xi_n^\infty) = \sum_{j = 0}^{n-1} H(T^{-j}\xi \mid \xi_{j+1}^\infty) = n \, H(\xi \mid \xi_1^\infty) = n \, h_\mu(T, \xi) . $$

*Một phân hoạch.* Chia cho $n$ và cho $n \to \infty$. Cận bên phải dần tới $h_\mu(T, \xi)$, nên $\frac1n \int H_{\mu_x}(\xi_0^{n-1}) \, d\mu(x)$ cũng vậy. Với hầu mọi $x$ độ đo $\mu_x$ bất biến, nên hàm dưới dấu tích phân $\frac1n H_{\mu_x}(\xi_0^{n-1})$ hội tụ tới $h_{\mu_x}(T, \xi)$. Nó nằm giữa $0$ và $\log k$. Theo định lý hội tụ bị trội, $h_\mu(T, \xi) = \int h_{\mu_x}(T, \xi) \, d\mu(x)$.

*Cận trên đúng.* Có đếm được tập $B_1, B_2, \dots$ sinh ra σ-đại số $\mathcal{B}$, vì $X$ là một tập con của một không gian mêtric compact. Cho $\xi_i$ là phân hoạch mịn chung của các phân hoạch $\{B_l, B_l^c\}$ với $l \le i$. Mỗi phân hoạch làm mịn phân hoạch trước nó, và cùng nhau chúng sinh ra $\mathcal{B}$. Theo phần 3 của @thm:kse-kolmogorov-sinai, các entropy với $\xi_i$ tăng tới $h_\mu(T)$ đối với $\mu$ và tới $h_{\mu_x}(T)$ đối với hầu mọi $\mu_x$. Vậy $h_{\mu_x}(T)$ đo được theo $x$, và định lý hội tụ đơn điệu cho công thức.
:::

::: solution exr:edc-choquet
Cho $T$ là một ánh xạ liên tục của không gian mêtric compact $K$, và đặt $M = M(K, T)$. Nó là một tập con của không gian đối ngẫu của $C(K)$ với tôpô yếu-sao, và không gian này lồi địa phương. Theo @prop:uqe-set nó lồi và compact. Nó mêtric hóa được, vì $C(K)$ khả li. Theo @thm:uqe-extreme các điểm cực biên của nó là các độ đo ergodic. Cho $\mu \in M$. Định lý Choquet, mà ta lấy từ nguồn của nó, cho một độ đo xác suất $P$ trên tập các điểm cực biên sao cho $\varphi(\mu) = \int \varphi \, dP$ với mỗi phiếm hàm tuyến tính liên tục $\varphi$.

Với $f \in C(K)$ phiếm hàm $\varphi(\nu) = \int f \, d\nu$ tuyến tính và liên tục. Vậy $\int f \, d\mu = \int \big( \int f \, d\nu \big) dP(\nu)$. Ta cần điều này cho $f = 1_A$ với $A$ là một tập Borel. Với $A$ đóng, các hàm $f_n = \max(0, 1 - n \, d(\cdot, A))$ liên tục và giảm tới $1_A$. Theo định lý hội tụ bị trội, dùng hai lần, $\mu(A) = \int \nu(A) \, dP(\nu)$, và $\nu \mapsto \nu(A)$ đo được. Các tập $A$ có hai tính chất này tạo thành một hệ Dynkin, và các tập đóng tạo thành một π-hệ. Vậy theo @thm:salg-pi-lambda công thức đúng với mọi tập Borel. Do đó $\mu$ là trung bình của $P$, một độ đo trên các độ đo ergodic.
:::

::: solution exr:edc-zero-entropy
Cho $(X, \mu, T)$ có entropy $0$, cho $(Y, \nu, S)$ là phép dịch Bernoulli, và cho $\lambda$ là một phép nối. Cho $\xi$ là một phân hoạch hữu hạn của $X$ và $\eta$ là phân hoạch của $Y$ theo ký hiệu $y_0$. Ta xem cả hai là các phân hoạch của $X \times Y$. Mọi entropy là đối với $\lambda$ và ánh xạ $T \times S$. Với các phân hoạch của một nhân tử, chúng là các entropy của nhân tử đó.

*Một cận dưới.* Các ký hiệu độc lập, nên $H(\eta_0^{n-1}) = n H(\eta)$. Quy tắc dây chuyền cho
$$ H(\eta_0^{n-1} \mid \xi_0^{n-1}) = H(\xi_0^{n-1} \vee \eta_0^{n-1}) - H(\xi_0^{n-1}) \ge n H(\eta) - H(\xi_0^{n-1}) , $$
và $\frac1n H(\xi_0^{n-1}) \to h_\mu(T, \xi) = 0$.

*Một cận trên.* Cố định $k \ge 1$ và đặt $n = kr$. Phân hoạch $\eta_0^{n-1}$ là phân hoạch mịn chung của các phân hoạch được dịch $\eta_{ik}^{ik + k - 1}$ với $0 \le i < r$. Theo quy tắc dây chuyền và phần 4 của @thm:kse-entropy-rules, entropy của một phân hoạch mịn chung không quá tổng các entropy, và $\xi_0^{n-1}$ làm mịn $T^{-ik}\xi$. Vậy theo phần 6 của các quy tắc
$$ H(\eta_0^{n-1} \mid \xi_0^{n-1}) \le \sum_{i=0}^{r-1} H(\eta_{ik}^{ik+k-1} \mid T^{-ik}\xi) = r \, H(\eta_0^{k-1} \mid \xi) . $$
Chia cho $r$ và cho $r \to \infty$. Hai cận này cho $H(\eta_0^{k-1} \mid \xi) \ge k H(\eta) = H(\eta_0^{k-1})$. Vậy dấu bằng xảy ra. Theo trường hợp dấu bằng trong phần 4 của các quy tắc, với σ-đại số tầm thường, $\eta_0^{k-1}$ và $\xi$ độc lập đối với $\lambda$.

*Mọi tập.* Cho $A \in \mathcal{B}$, và cho $C$ là một tập trụ của $Y$ phụ thuộc vào các vị trí từ $-l$ đến $l$. Khi đó $S^{-l}C$ phụ thuộc vào các vị trí từ $0$ đến $2l$, nên nó là một hợp của các ô của $\eta_0^{2l}$. Hãy dùng tính độc lập cho phân hoạch $\{T^{-l}A, (T^{-l}A)^c\}$:
$$ \lambda(A \times C) = \lambda(T^{-l}A \times S^{-l}C) = \mu(T^{-l}A) \, \nu(S^{-l}C) = \mu(A) \, \nu(C) . $$
Các tập $A \times C$ tạo thành một π-hệ sinh ra σ-đại số của $X \times Y$. Vậy $\lambda = \mu \times \nu$.
:::

::: solution exr:edc-cat-grid
Các hàm `CatGrid`, `Components` và `Order` trong `examples/N16/decomposition/` thực hiện phép đếm. Một số giá trị:

| $N$ | cấp của ma trận | số chu trình | số điểm trên các chu trình có độ dài đầy đủ | tỉ lệ |
| --- | --- | --- | --- | --- |
| $2$ | $3$ | $2$ | $3$ | $0.7500$ |
| $5$ | $10$ | $5$ | $20$ | $0.8000$ |
| $10$ | $30$ | $10$ | $60$ | $0.6000$ |
| $11$ | $5$ | $25$ | $120$ | $0.9917$ |
| $30$ | $60$ | $46$ | $480$ | $0.5333$ |
| $59$ | $29$ | $121$ | $3480$ | $0.9997$ |
| $60$ | $60$ | $138$ | $2400$ | $0.6667$ |

Tỉ lệ nhỏ nhất với $2 \le N \le 60$ là $\frac{480}{900}$ tại $N = 30$. Mọi điểm, trừ một điểm, đều nằm trên các chu trình có độ dài đầy đủ với $N = 4$ và với mỗi số nguyên tố $N \ne 5$ trong khoảng này. Điều này không đúng với $N \ge 2$ nào khác.

Với một số nguyên tố $N \ne 5$ có một lý do. Đa thức $t^2 - 3t + 1$ có biệt thức $5$, nên ma trận có hai trị riêng khác nhau $a$ và $a^{-1}$ trong một trường chứa các số nguyên modulo $N$. Nếu lũy thừa bậc $k$ của ma trận giữ cố định một điểm khác $0$, thì $a^k = 1$ hoặc $a^{-k} = 1$, nên cả hai đều bằng $1$. Ma trận chéo hóa được, nên lũy thừa bậc $k$ của nó là ma trận đơn vị. Vậy mỗi chu trình, trừ điểm bất động $0$, có độ dài bằng cấp của ma trận.
:::

::: solution exr:edc-lean
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving

open MeasureTheory

theorem preimage_ae_eq_of_inter {X : Type*} [MeasurableSpace X]
    {μ : Measure X} [IsFiniteMeasure μ] {T : X → X}
    (hT : MeasurePreserving T μ μ) {B : Set X} (hB : MeasurableSet B)
    (h : μ (B ∩ T ⁻¹' B) = μ B) : T ⁻¹' B =ᵐ[μ] B := by
  have hC : MeasurableSet (B ∩ T ⁻¹' B) := hB.inter (hT.measurable hB)
  have hTB : μ (T ⁻¹' B) = μ B := hT.measure_preimage hB.nullMeasurableSet
  have h1 : (B ∩ T ⁻¹' B : Set X) =ᵐ[μ] B :=
    ae_eq_of_subset_of_measure_ge Set.inter_subset_left h.ge
      hC.nullMeasurableSet (measure_ne_top μ B)
  have h2 : (B ∩ T ⁻¹' B : Set X) =ᵐ[μ] T ⁻¹' B :=
    ae_eq_of_subset_of_measure_ge Set.inter_subset_right (hTB.trans h.symm).le
      hC.nullMeasurableSet (measure_ne_top μ _)
  exact h2.symm.trans h1
```

Tập $B \cap T^{-1}B$ nằm trong $B$ và trong $T^{-1}B$, và cả ba có cùng độ đo hữu hạn. Vậy chúng trùng nhau, sai khác các tập có độ đo không. Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
